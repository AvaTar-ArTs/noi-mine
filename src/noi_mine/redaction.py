import re
from collections.abc import Mapping
from typing import Any

from .models import GateResult, RedactionResult

_SECRET_KEY = re.compile(r"(?i)(api[_-]?key|secret|password|passwd|token|authorization|cookie|private[_-]?key)")
_SECRET_VALUE = re.compile(r"(?i)\b(sk-[a-z0-9_-]{8,}|gh[pousr]_[a-z0-9_]{8,}|bearer\s+[a-z0-9._-]{12,})\b")
_RAW_KEYS = {"raw_content", "transcript", "messages", "base64", "embedded_image"}


def redact_mapping(value: Any, *, _path: str = "root") -> RedactionResult:
    reports: list[str] = []

    def visit(item: Any, path: str) -> Any:
        if isinstance(item, Mapping):
            output = {}
            for key, child in item.items():
                key_text = str(key)
                if _SECRET_KEY.search(key_text):
                    output[key] = "[REDACTED]"
                    reports.append(f"redacted secret-like field at {path}.{key_text}")
                else:
                    output[key] = visit(child, f"{path}.{key_text}")
            return output
        if isinstance(item, list):
            return [visit(child, f"{path}[{index}]") for index, child in enumerate(item)]
        if isinstance(item, str) and _SECRET_VALUE.search(item):
            reports.append(f"redacted secret-like value at {path}")
            return _SECRET_VALUE.sub("[REDACTED]", item)
        return item

    result = visit(value, _path)
    return RedactionResult(value=result, changed=bool(reports), report="; ".join(reports))


def validate_derived_record(value: Mapping[str, Any]) -> GateResult:
    errors: list[str] = []
    if value.get("redaction_status") != "redacted":
        errors.append("redaction_status must be redacted")
    provenance = value.get("provenance")
    if not isinstance(provenance, Mapping) or not provenance:
        errors.append("provenance must be a non-empty object")

    def walk(item: Any, path: str) -> None:
        if isinstance(item, Mapping):
            for key, child in item.items():
                key_text = str(key)
                child_path = f"{path}.{key_text}"
                if key_text in _RAW_KEYS:
                    errors.append(child_path)
                walk(child, child_path)
        elif isinstance(item, list):
            for index, child in enumerate(item):
                walk(child, f"{path}[{index}]")

    walk(value, "root")
    return GateResult(ok=not errors, errors=tuple(dict.fromkeys(errors)))
