import argparse
import json
import sys
from collections.abc import Mapping
from pathlib import Path

from .envelopes import build_intent_envelope
from .atlas import atlas_from_mapping, atlas_to_json
from .package import package_from_mapping, package_to_json
from .redaction import redact_mapping


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(prog="noi-mine", description="Local-first AI continuity and evidence bridge")
    subparsers = parser.add_subparsers(dest="command", required=True)
    inspect_parser = subparsers.add_parser("inspect", help="normalize and print a conversation package")
    inspect_parser.add_argument("input", type=Path)
    redact_parser = subparsers.add_parser("redact", help="redact a JSON record and print it")
    redact_parser.add_argument("input", type=Path)
    intent_parser = subparsers.add_parser("intent", help="build a provider-neutral intent envelope")
    intent_parser.add_argument("input", type=Path)
    intent_parser.add_argument("role_id")
    intent_parser.add_argument("requested_output")
    atlas_parser = subparsers.add_parser("atlas", help="validate and print a metadata-only ecosystem atlas")
    atlas_parser.add_argument("input", type=Path)
    return parser


def _read_json(path: Path) -> dict:
    return json.loads(path.read_text(encoding="utf-8"))


def main(argv: list[str] | None = None) -> int:
    args = build_parser().parse_args(argv)
    try:
        value = _read_json(args.input)
        if args.command == "inspect":
            print(package_to_json(package_from_mapping(value)), end="")
        elif args.command == "redact":
            if not isinstance(value, Mapping):
                raise ValueError("redact input must be an object")
            print(json.dumps(redact_mapping(value).value, ensure_ascii=False, indent=2, sort_keys=True))
        elif args.command == "intent":
            package = package_from_mapping(value)
            envelope = build_intent_envelope(package, role_id=args.role_id, requested_output=args.requested_output)
            print(json.dumps(envelope, ensure_ascii=False, indent=2, sort_keys=True))
        elif args.command == "atlas":
            print(atlas_to_json(atlas_from_mapping(value)), end="")
        return 0
    except (OSError, TypeError, AttributeError, json.JSONDecodeError, ValueError) as exc:
        print(f"noi-mine: {exc}", file=sys.stderr)
        return 2


if __name__ == "__main__":
    raise SystemExit(main())
