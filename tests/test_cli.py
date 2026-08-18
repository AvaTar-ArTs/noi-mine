import json
import subprocess
import sys


def test_cli_inspect_outputs_normalized_package(tmp_path):
    source = tmp_path / "input.json"
    source.write_text(json.dumps({"schema_version": "0.1", "source": {"provider": "Noi"}, "messages": [{"role": "user", "content": "hi"}]}))

    result = subprocess.run(
        [sys.executable, "-m", "noi_mine.cli", "inspect", str(source)],
        capture_output=True,
        text=True,
        check=False,
    )

    assert result.returncode == 0
    output = json.loads(result.stdout)
    assert output["source"]["provider"] == "Noi"
    assert output["messages"][0]["role"] == "user"


def test_cli_intent_outputs_handoff_envelope(tmp_path):
    source = tmp_path / "input.json"
    source.write_text(json.dumps({"schema_version": "0.1", "source": {"provider": "Noi"}, "messages": []}))

    result = subprocess.run(
        [sys.executable, "-m", "noi_mine.cli", "intent", str(source), "research-evidence", "evidence-pack"],
        capture_output=True,
        text=True,
        check=False,
    )

    assert result.returncode == 0
    output = json.loads(result.stdout)
    assert output["role_id"] == "research-evidence"
    assert output["provenance"]["source_type"] == "conversation-package"


def test_cli_redact_outputs_safe_record(tmp_path):
    source = tmp_path / "input.json"
    source.write_text(json.dumps({"api_key": "sk-secret-value", "redaction_status": "raw"}))

    result = subprocess.run(
        [sys.executable, "-m", "noi_mine.cli", "redact", str(source)],
        capture_output=True,
        text=True,
        check=False,
    )

    assert result.returncode == 0
    assert "sk-secret-value" not in result.stdout
    assert "[REDACTED]" in result.stdout


def test_cli_rejects_non_object_package(tmp_path):
    source = tmp_path / "input.json"
    source.write_text(json.dumps(["not", "an", "object"]))

    result = subprocess.run(
        [sys.executable, "-m", "noi_mine.cli", "inspect", str(source)],
        capture_output=True,
        text=True,
        check=False,
    )

    assert result.returncode == 2
    assert "traceback" not in result.stderr.lower()


def test_cli_rejects_non_object_redact_input(tmp_path):
    source = tmp_path / "input.json"
    source.write_text(json.dumps(["not", "an", "object"]))

    result = subprocess.run(
        [sys.executable, "-m", "noi_mine.cli", "redact", str(source)],
        capture_output=True,
        text=True,
        check=False,
    )

    assert result.returncode == 2
    assert "traceback" not in result.stderr.lower()
