from dataclasses import dataclass
from typing import Optional, Tuple


ROLES = ("user", "assistant", "tool")


@dataclass(frozen=True, slots=True)
class SourceRef:
    provider: str
    session: Optional[str] = None


@dataclass(frozen=True, slots=True)
class Message:
    role: str
    content: str
    timestamp: Optional[str] = None
    record_id: Optional[str] = None


@dataclass(frozen=True, slots=True)
class ConversationPackage:
    schema_version: str
    source: SourceRef
    messages: Tuple[Message, ...]


@dataclass(frozen=True, slots=True)
class RedactionResult:
    value: object
    changed: bool
    report: str


@dataclass(frozen=True, slots=True)
class GateResult:
    ok: bool
    errors: Tuple[str, ...]
