import json
from collections.abc import Mapping
from typing import Any

from .models import ConversationPackage, Message, SourceRef, ROLES


def package_from_mapping(value: Mapping[str, Any]) -> ConversationPackage:
    if not isinstance(value, Mapping):
        raise ValueError("package must be an object")
    allowed = {"schema_version", "source", "messages"}
    unknown = set(value) - allowed
    if unknown:
        raise ValueError(f"unknown package properties: {sorted(unknown)}")
    if value.get("schema_version") != "0.1":
        raise ValueError("schema_version must be '0.1'")
    source_value = value.get("source")
    messages_value = value.get("messages")
    if not isinstance(source_value, Mapping):
        raise ValueError("source must be an object")
    if not isinstance(messages_value, list):
        raise ValueError("messages must be a list")
    source_unknown = set(source_value) - {"provider", "session"}
    if source_unknown:
        raise ValueError(f"unknown source properties: {sorted(source_unknown)}")

    provider = source_value.get("provider")
    session = source_value.get("session")
    if not isinstance(provider, str) or not provider.strip():
        raise ValueError("source.provider must be a non-empty string")
    if session is not None and not isinstance(session, str):
        raise ValueError("source.session must be a string or null")

    messages = []
    for item in messages_value:
        if not isinstance(item, Mapping):
            raise ValueError("each message must be an object")
        unknown_message = set(item) - {"role", "content", "timestamp", "record_id"}
        if unknown_message:
            raise ValueError(f"unknown message properties: {sorted(unknown_message)}")
        role = item.get("role")
        content = item.get("content")
        timestamp = item.get("timestamp")
        record_id = item.get("record_id")
        if role not in ROLES:
            raise ValueError(f"message role must be one of {ROLES}")
        if not isinstance(content, str):
            raise ValueError("message content must be a string")
        if timestamp is not None and not isinstance(timestamp, str):
            raise ValueError("message.timestamp must be a string or null")
        if record_id is not None and not isinstance(record_id, str):
            raise ValueError("message.record_id must be a string or null")
        messages.append(Message(role=role, content=content, timestamp=timestamp, record_id=record_id))

    return ConversationPackage(schema_version="0.1", source=SourceRef(provider=provider.strip(), session=session), messages=tuple(messages))


def package_to_mapping(package: ConversationPackage) -> dict[str, Any]:
    return {
        "schema_version": package.schema_version,
        "source": {"provider": package.source.provider, "session": package.source.session},
        "messages": [
            {
                "role": message.role,
                "content": message.content,
                "timestamp": message.timestamp,
                "record_id": message.record_id,
            }
            for message in package.messages
        ],
    }


def package_to_json(package: ConversationPackage) -> str:
    return json.dumps(package_to_mapping(package), ensure_ascii=False, indent=2, sort_keys=True) + "\n"
