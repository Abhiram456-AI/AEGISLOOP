# ADR 0001: Local-first project foundation

- **Status:** Accepted
- **Date:** 2026-12-28

## Context

AEGISLOOP is being developed first on an Apple Silicon MacBook with a local-first goal. Day 1 is for establishing a reproducible base, before adding model runtimes, containers, databases, or other services.

The project direction includes discovery, risk assessment, remediation, and verification coordinated by an orchestrator. A controlled security lab and an evidence store are future parts of that design; this decision does not implement them.

## Decision

- Use Python 3.12.6 or newer and `uv` to manage the project environment and lockfile.
- Keep the initial foundation free of third-party runtime and test dependencies.
- Build deterministic, testable behavior before adding optional AI integrations.
- Treat discovery, risk, remediation, verification, orchestration, lab execution, and evidence storage as separate responsibilities as the project grows.
- Defer model, database, API, and sandbox choices until a concrete feature needs them.

## Consequences

The foundation is small and can be set up without downloading services or model weights. New dependencies and infrastructure must be justified by a feature and covered by tests. Future AI integrations should remain replaceable and must not bypass deterministic policy checks or independent verification.
