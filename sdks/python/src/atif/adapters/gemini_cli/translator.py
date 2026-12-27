"""ATIF v2.0 event translator for Google Gemini CLI logs."""

from functools import partial
from typing import Any

from atif.adapters._common._helpers import fallback_id
from atif.adapters._common.events import make_atif_event
from atif.adapters.gemini_cli.conversation import (
    Conversation,
    parse_harness_logs,
    rebuild_conversation,
)
from atif.adapters.gemini_cli.rewind import find_parent, to_branch
from atif.adapters.gemini_cli.steps import to_step, to_tool_outputs


def translate_to_atif_events(
    conversation: Conversation, session_id: str, trajectory_id: str
) -> list[dict[str, Any]]:
    make_event = partial(make_atif_event, session_id=session_id, trajectory_id=trajectory_id)

    start_time = conversation.metadata.get("startTime", "")
    agent = {"agent": {"name": "gemini-cli"}}
    events = [make_event(event_id=f"{trajectory_id}:init", timestamp=start_time, trajectory=agent)]

    last_event_ids = {}
    previous_id = None

    for mid, message in conversation.messages.items():
        step = to_step(message)
        if not step:
            continue

        parent_id = find_parent(conversation, mid, last_event_ids)
        is_rewind = parent_id != previous_id
        branch = to_branch(last_event_ids.get(parent_id)) if is_rewind else None

        timestamp = message.record["timestamp"]
        events.append(make_event(event_id=mid, timestamp=timestamp, step=step, branch=branch))
        for output in to_tool_outputs(message):
            call_id, end_time = output["action_id"], output["end_time"]
            events.append(make_event(event_id=call_id, timestamp=end_time, action=output))

        last_event_ids[mid] = events[-1]["event"]["event_id"]
        previous_id = mid

    return events


def translate_gemini_cli_to_atif_events(
    raw_data: bytes,
    *,
    session_id: str = "",
    trajectory_id: str = "",
    filename: str = "",
) -> list[dict[str, Any]]:
    records = parse_harness_logs(raw_data)
    conversation = rebuild_conversation(records)
    session_id = (
        session_id or conversation.metadata.get("sessionId") or fallback_id("gemini-cli", raw_data)
    )
    trajectory_id = trajectory_id or session_id
    events = translate_to_atif_events(
        conversation,
        session_id,
        trajectory_id,
    )
    return events
