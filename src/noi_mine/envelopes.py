from typing import Any

from .models import ConversationPackage
from .redaction import validate_derived_record


def build_intent_envelope(package: ConversationPackage, *, role_id: str, requested_output: str) -> dict[str, Any]:
    if not isinstance(role_id, str) or not role_id.strip():
        raise ValueError("role_id must be a non-empty string")
    if not isinstance(requested_output, str) or not requested_output.strip():
        raise ValueError("requested_output must be a non-empty string")

    envelope = {
        "schema_version": "0.1",
        "role_id": role_id.strip(),
        "requested_output": requested_output.strip(),
        "source": {"provider": package.source.provider, "session": package.source.session},
        "provenance": {
            "source_type": "conversation-package",
            "message_count": len(package.messages),
        },
        "input_package": {
            "schema_version": package.schema_version,
            "source": {"provider": package.source.provider, "session": package.source.session},
            "message_count": len(package.messages),
            "record_ids": [message.record_id for message in package.messages if message.record_id is not None],
        },
        "redaction_status": "redacted",
    }
    gate = validate_derived_record(envelope)
    if not gate.ok:
        raise ValueError(f"intent envelope failed safety gate: {', '.join(gate.errors)}")
    return envelope
