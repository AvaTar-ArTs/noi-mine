# Changelog

## 0.1.0 — 2026-08-18

- Added deterministic conversation package model and JSON serialization.
- Added secret-like redaction and derived-record provenance gate.
- Added provider-neutral intent envelope.
- Added capability registry with explicit approval decisions.
- Added `noi-mine inspect` CLI command.
- Added JSON schemas and a redacted-safe fixture.
- Hardened package parsing to reject schema-invalid and unknown fields.
- Hardened intent envelopes to carry metadata only and pass the derived-record safety gate.
- Hardened nested raw-content detection and malformed CLI handling.
- Made all CLI JSON commands reject top-level arrays.
- Added a metadata-only ecosystem atlas from the bounded home-system review.
- Aligned atlas schema whitespace rules with the strict parser and added regression coverage for invalid evidence states.

## Preserved boundaries

- No Noi launch or IPC control.
- No private browser/database ingestion.
- No provider calls, credentials, publishing, or destructive operations.
