from noi_mine.capabilities import Capability, CapabilityRegistry, approval_decision
from noi_mine.envelopes import build_intent_envelope
from noi_mine.package import package_from_mapping


def test_intent_envelope_is_provider_neutral_and_traceable():
    package = package_from_mapping({"schema_version": "0.1", "source": {"provider": "Noi", "session": "s1"}, "messages": [{"role": "user", "content": "private"}]})
    envelope = build_intent_envelope(package, role_id="research-evidence", requested_output="evidence-pack")

    assert envelope["schema_version"] == "0.1"
    assert envelope["source"]["provider"] == "Noi"
    assert envelope["role_id"] == "research-evidence"
    assert envelope["requested_output"] == "evidence-pack"
    assert envelope["provenance"]["source_type"] == "conversation-package"
    assert envelope["input_package"]["message_count"] == 1
    assert "private" not in str(envelope)


def test_intent_envelope_rejects_empty_intent_fields():
    package = package_from_mapping({"schema_version": "0.1", "source": {"provider": "Noi"}, "messages": []})
    for role_id, requested_output in (("", "x"), ("x", "")):
        try:
            build_intent_envelope(package, role_id=role_id, requested_output=requested_output)
        except ValueError:
            pass
        else:
            raise AssertionError("expected empty intent field to fail")


def test_capability_registry_and_approval_are_deterministic():
    registry = CapabilityRegistry(
        (
            Capability("read-file", "read", "low", "canonical-source"),
            Capability("publish", "publish", "high", "canonical-source"),
        )
    )

    assert registry.get("read-file").risk == "low"
    assert approval_decision(registry.get("read-file")) == "allow"
    assert approval_decision(registry.get("publish")) == "confirm"
