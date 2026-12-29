# AEGISLOOP

**Local-first AI security tooling.**

AEGISLOOP (Autonomous Evidence-Grounded Intelligent Security Loop) is a research-oriented project exploring an evidence-grounded, multi-agent framework for autonomous vulnerability discovery, risk assessment, remediation and independent verification.

The central research objective is to ensure that security remediation is not considered successful merely because an AI agent claims to have fixed a vulnerability. Independent, executable evidence must establish whether the correction works without introducing regressions.

The project is being developed incrementally, beginning with a reproducible Python foundation.

## Requirements

- Python 3.12.6 or newer.
- [uv](https://docs.astral.sh/uv/getting-started/installation/).
- Git.

The project currently has no third-party runtime or test dependencies. Configuration, logging, CLI functionality and automated tests use Python's standard library.

## Project Structure

```text
AEGISLOOP/
│
├── aegisloop/
│   ├── __init__.py
│   ├── config.py
│   └── logging_config.py
│
├── tests/
│   ├── test_main.py
│   ├── test_config.py
│   └── test_logging.py
│
├── docs/
│   └── architecture/
│       └── 0001-local-first-foundation.md
│
├── main.py
├── pyproject.toml
├── uv.lock
├── .python-version
├── .gitignore
└── README.md
```

## Installation and Setup

Clone the repository:

```bash
git clone https://github.com/Abhiram456-AI/AEGISLOOP.git
cd AEGISLOOP
```

Synchronise the project environment:

```bash
uv sync --locked
```

This creates the local `.venv` environment and installs dependencies according to the committed lockfile.

## Running the Application

Start AEGISLOOP:

```bash
uv run --locked python main.py
```

Display the application version:

```bash
uv run --locked python main.py --version
```

## Configuration

AEGISLOOP uses environment variables for application configuration.

Configuration is managed centrally through `AppConfig` in `aegisloop/config.py`.

| Environment variable | Default | Accepted values |
|---|---|---|
| `AEGISLOOP_ENVIRONMENT` | `development` | `development`, `testing`, `production` |
| `AEGISLOOP_MODE` | `OBSERVE` | `OBSERVE`, `PROPOSE`, `VERIFY` |
| `AEGISLOOP_LOG_LEVEL` | `INFO` | `DEBUG`, `INFO`, `WARNING`, `ERROR`, `CRITICAL` |

### Configuration Examples

Run using the default configuration:

```bash
uv run --locked python main.py
```

Select the testing environment:

```bash
AEGISLOOP_ENVIRONMENT=testing uv run --locked python main.py
```

Change the execution mode:

```bash
AEGISLOOP_MODE=PROPOSE uv run --locked python main.py
```

Enable detailed logging:

```bash
AEGISLOOP_LOG_LEVEL=DEBUG uv run --locked python main.py
```

Invalid configuration values are rejected during application startup.

### Execution Modes

| Mode | Intended purpose |
|---|---|
| `OBSERVE` | Read-only observation and inventory |
| `PROPOSE` | Generate proposals for human review and approval |
| `VERIFY` | Controlled verification in an isolated environment |

**Important:** These modes currently represent configuration values. They do not yet implement security permissions, sandbox isolation or autonomous remediation controls. Those safeguards will be developed as separate components.

## Logging

Centralised logging is implemented in `aegisloop/logging_config.py` using Python's built-in `logging` module.

Supported severity levels:

| Level | Purpose |
|---|---|
| `DEBUG` | Detailed diagnostic information |
| `INFO` | Normal application events |
| `WARNING` | Unexpected or potentially problematic conditions |
| `ERROR` | Failed operations |
| `CRITICAL` | Severe application failures |

Example output:

```text
2026-12-28 23:03:56 | INFO     | aegisloop | Application startup initialized
```

The logging configuration supports runtime severity overrides and prevents duplicate handlers during reconfiguration.

The current implementation writes to the console. Persistent security audit logging and tamper-evident evidence records are future development objectives.

## Testing

AEGISLOOP uses Python's built-in `unittest` framework.

Run the complete test suite:

```bash
uv run --locked python -m unittest discover -s tests -v
```

Run individual test modules:

```bash
uv run --locked python -m unittest tests.test_config -v

uv run --locked python -m unittest tests.test_logging -v

uv run --locked python -m unittest tests.test_main -v
```

### Current Test Coverage

| Test module | Tests |
|---|---:|
| `test_config.py` | 7 |
| `test_logging.py` | 5 |
| `test_main.py` | 4 |
| **Total** | **16** |

The tests cover configuration defaults, environment overrides, invalid values, logging configuration, message filtering, duplicate-handler prevention and application startup behaviour.

## Architecture

AEGISLOOP follows a local-first, deterministic foundation.

Architectural decisions are recorded in:

[ADR 0001 — Local-First Foundation](docs/architecture/0001-local-first-foundation.md)

The initial decision establishes:
- Local-first development.
- Deterministic and testable core functionality.
- Deferred model, database and infrastructure decisions.
- Separation between AI integrations and deterministic security controls.

Future AI integrations must not bypass the application's policy controls or independent verification mechanisms.


## Core Data Contracts

AEGISLOOP uses Pydantic models to define and validate its
core security data structures.

| Contract | Responsibility |
|---|---|
| Asset | Represents an asset within the authorised assessment scope. |
| Evidence | Records observations with provenance and timestamps. |
| Finding | Represents a potential security issue supported by evidence references. |
| FindingContext | Validates relationships between assets, evidence and findings. |

### Design Principles

- Reject unexpected fields.
- Validate required fields and enumerated values.
- Require timezone-aware timestamps.
- Validate SHA-256 digest formatting.
- Prevent duplicate evidence references.
- Keep evidence and findings immutable.
- Distinguish observations from confirmed vulnerabilities.
- Validate cross-record relationships before accepting a finding context.

These contracts provide the data-validation foundation for
future discovery, risk assessment and independent verification
components.

They do not yet implement vulnerability scanning, evidence
authenticity verification, persistent storage or remediation.


## Development Philosophy

Development follows an incremental engineering process:

**Build → Verify → Ship**

Every development milestone should produce a tangible improvement, supported by tests or other appropriate evidence and documented architectural decisions.

Meaningful, verified changes are committed to the project's GitHub repository.

## Repository

GitHub: https://github.com/Abhiram456-AI/AEGISLOOP

## License

License information will be added when the project's licensing decision is finalised.
