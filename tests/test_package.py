from noi_mine.package import package_from_mapping, package_to_json


def test_package_normalizes_messages_and_round_trips_deterministically():
    package = package_from_mapping(
        {
            "schema_version": "0.1",
            "source": {"provider": "Noi", "session": "demo"},
            "messages": [
                {"role": "user", "content": "Make a continuity package.", "timestamp": "2026-08-18T12:00:00Z"},
                {"role": "assistant", "content": "Done."},
            ],
        }
    )

    assert package.schema_version == "0.1"
    assert package.source.provider == "Noi"
    assert package.messages[1].timestamp is None
    assert package_to_json(package) == package_to_json(package)


def test_package_rejects_unknown_message_roles():
    try:
        package_from_mapping({"schema_version": "0.1", "source": {"provider": "x"}, "messages": [{"role": "system", "content": "x"}]})
    except ValueError as exc:
        assert "role" in str(exc)
    else:
        raise AssertionError("expected unknown role to fail")


def test_package_rejects_unknown_properties_and_wrong_optional_types():
    for value in (
        {"schema_version": "0.1", "source": {"provider": "x"}, "messages": [], "extra": True},
        {"schema_version": "0.1", "source": {"provider": "x", "session": 3}, "messages": []},
        {"schema_version": "0.1", "source": {"provider": "x"}, "messages": [{"role": "user", "content": "x", "timestamp": 3}]},
    ):
        try:
            package_from_mapping(value)
        except ValueError:
            pass
        else:
            raise AssertionError("expected schema-invalid package to fail")


def test_package_requires_schema_version():
    try:
        package_from_mapping({"source": {"provider": "x"}, "messages": []})
    except ValueError as exc:
        assert "schema_version" in str(exc)
    else:
        raise AssertionError("expected missing schema version to fail")
