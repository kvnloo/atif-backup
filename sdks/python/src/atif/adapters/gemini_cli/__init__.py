from collections.abc import Iterator
from typing import Any, BinaryIO, ClassVar

from atif._version import __version__
from atif.adapters.gemini_cli.translator import translate_gemini_cli_to_atif_events
from atif.adapters.protocol import (
    ADAPTER_EXTENSION_NAMESPACE,
    AdapterInfo,
    ConvertOptions,
    ConvertResult,
)
from atif.adapters.streams import write_event_stream


class GeminiCliAdapter:
    format: ClassVar[str] = "gemini-cli"

    info: ClassVar[AdapterInfo] = AdapterInfo(
        format="gemini-cli",
        label="Gemini CLI",
        version=__version__,
        description="Gemini CLI chat session logs.",
        source="builtin",
        capabilities=("import",),
    )

    def iter_events(
        self, stream: BinaryIO, *, options: ConvertOptions | None = None
    ) -> Iterator[dict[str, Any]]:
        opts = options or ConvertOptions()
        raw = stream.read()
        yield from translate_gemini_cli_to_atif_events(
            raw,
            filename=opts.filename or "",
            session_id=opts.session_id or "",
            trajectory_id=opts.trajectory_id or "",
        )

    def import_stream(
        self,
        source: BinaryIO,
        destination: BinaryIO,
        *,
        options: ConvertOptions | None = None,
    ) -> ConvertResult:
        return write_event_stream(
            destination,
            self.iter_events(source, options=options),
            options=options,
            meta_extensions={
                ADAPTER_EXTENSION_NAMESPACE: {
                    "name": self.info.format,
                    "version": self.info.version,
                }
            },
        )


__all__ = ["GeminiCliAdapter"]
