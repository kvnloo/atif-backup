from atif.adapters.gemini_cli.conversation import Conversation


def find_parent(conversation: Conversation, mid: str, last_event_ids: dict[str, str]) -> str | None:
    """Find the message this one continues after.

    A parent that wrote no events, like a tool result, isn't added to `last_event_ids` and is
    replaced by its own parent.
    """
    parent_id = conversation.messages[mid].parent_id
    while parent_id and parent_id not in last_event_ids:
        parent_id = conversation.messages[parent_id].parent_id
    return parent_id


def to_branch(after_event_id: str | None) -> dict[str, str]:
    if after_event_id is None:
        return {"reason": "rewind"}
    return {"reason": "rewind", "after_event_id": after_event_id}
