import json
import subprocess
import sys

from noi_mine.atlas import atlas_from_mapping, atlas_to_json


def test_atlas_accepts_metadata_only_concept_current_records():
    atlas = atlas_from_mapping(
        {
            "schema_version": "0.1",
            "records": [
                {
                    "record_id": "creativeos-handoff",
                    "path": "/Users/steven/ideo-mcp/iDeoMine-Handoff.md",
                    "role": "architecture-handoff",
                    "evidence_state": "declared",
                    "concept_current": "stateful-creative-os",
                    "relation": "creative workflow layer",
                    "next_gate": "run bounded local tests",
                }
            ],
        }
    )
    assert atlas["schema_version"] == "0.1"
    assert atlas["records"][0]["evidence_state"] == "declared"
    assert json.loads(atlas_to_json(atlas))["records"][0]["record_id"] == "creativeos-handoff"


def test_atlas_rejects_raw_content_and_unknown_fields():
    base = {
        "schema_version": "0.1",
        "records": [
            {
                "record_id": "x",
                "path": "/tmp/x.md",
                "role": "source",
                "evidence_state": "observed",
                "concept_current": "continuity",
                "relation": "source",
                "next_gate": "review",
            }
        ],
    }
    for mutation in (
        {**base, "raw_content": "private"},
        {"schema_version": "0.1", "records": [{**base["records"][0], "transcript": "private"}]},
    ):
        try:
            atlas_from_mapping(mutation)
        except ValueError:
            pass
        else:
            raise AssertionError("expected raw content to be rejected")


def test_atlas_rejects_whitespace_and_runtime_proven_states():
    record = {
        "record_id": "x",
        "path": "/tmp/x.md",
        "role": "source",
        "evidence_state": "observed",
        "concept_current": "continuity",
        "relation": "source",
        "next_gate": "review",
    }
    for mutation in (
        {"schema_version": "0.1", "records": [{**record, "role": "   "}]},
        {"schema_version": "0.1", "records": [{**record, "evidence_state": "runtime-proven"}]},
    ):
        try:
            atlas_from_mapping(mutation)
        except ValueError:
            pass
        else:
            raise AssertionError("expected invalid atlas record to fail")

    result = subprocess.run(
        [sys.executable, "-m", "noi_mine.cli", "atlas", "fixtures/ecosystem-atlas.json"],
        capture_output=True,
        text=True,
        check=False,
        cwd="/Users/steven/noi-mine",
    )
    assert result.returncode == 0
    output = json.loads(result.stdout)
    assert output["records"]
    assert all("raw_content" not in record for record in output["records"])
