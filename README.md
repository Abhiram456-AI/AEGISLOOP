# AEGISLOOP

Local-first AI security tooling. Day 1 establishes a small, reproducible Python foundation for development on Apple Silicon.

## Requirements

- Python 3.12.6 or newer
- [uv](https://docs.astral.sh/uv/getting-started/installation/)
- Git

The project currently has no third-party runtime or test dependencies. Python's built-in `unittest` runs the smoke test.

## Set up

From the project directory:

```sh
uv sync
```

This creates the local `.venv` and the tracked `uv.lock` file. The lockfile records the project's dependency state.

## Run

```sh
uv run python main.py
uv run python main.py --version
```

## Verify

```sh
uv run python -m unittest discover -s tests -v
```

The test checks that the CLI version matches the version declared in `pyproject.toml`.

## Architecture

The first architecture decision is recorded in [ADR 0001](docs/architecture/0001-local-first-foundation.md). It sets the local-first, deterministic foundation and defers model and infrastructure choices until a feature requires them.
