import json
from collections.abc import Mapping
from typing import Any

_EVIDENCE_STATES = {"observed", "declared", "inherited", "inferred", "possible", "unknown", "not_inspected"}
_RECORD_KEYS = {"record_id", "path", "role", "evidence_state", "concept_current", "relation", "next_gate"}


def atlas_from_mapping(value: Mapping[str, Any]) -> dict[str, Any]:
    if not isinstance(value, Mapping):
        raise ValueError("atlas must be an object")
    if set(value) != {"schema_version", "records"}:
        raise ValueError("atlas requires only schema_version and records")
    if value["schema_version"] != "0.1":
        raise ValueError("atlas schema_version must be '0.1'")
    if not isinstance(value["records"], list):
        raise ValueError("atlas records must be a list")

    records = []
    for record in value["records"]:
        if not isinstance(record, Mapping):
            raise ValueError("each atlas record must be an object")
        if set(record) != _RECORD_KEYS:
            raise ValueError("atlas records must contain exactly the metadata fields")
        for key in _RECORD_KEYS:
            if not isinstance(record[key], str) or not record[key].strip():
                raise ValueError(f"atlas record {key} must be a non-empty string")
        if record["evidence_state"] not in _EVIDENCE_STATES:
            raise ValueError("atlas record evidence_state is invalid")
        records.append({key: record[key].strip() for key in sorted(_RECORD_KEYS)})

    return {"schema_version": "0.1", "records": records}


def atlas_to_json(atlas: Mapping[str, Any]) -> str:
    return json.dumps(atlas_from_mapping(atlas), ensure_ascii=False, indent=2, sort_keys=True) + "\n"
