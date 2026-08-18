from noi_mine.redaction import redact_mapping, validate_derived_record


def test_redaction_removes_secret_like_values_without_echoing_them():
    raw = {"prompt": "hello", "api_key": "sk-test-secret-value", "nested": {"token": "abc123secret"}}
    result = redact_mapping(raw)

    assert result.value["api_key"] == "[REDACTED]"
    assert result.value["nested"]["token"] == "[REDACTED]"
    assert "sk-test-secret-value" not in result.report
    assert "abc123secret" not in result.report


def test_derived_record_requires_redaction_and_provenance():
    result = validate_derived_record({"redaction_status": "redacted", "provenance": {"source_ref": "fixture-1"}})
    assert result.ok is True


def test_derived_record_holds_nested_raw_content():
    result = validate_derived_record({"redaction_status": "redacted", "provenance": {"x": 1}, "nested": {"raw_content": "PRIVATE"}})
    assert result.ok is False
    assert "root.nested.raw_content" in result.errors
