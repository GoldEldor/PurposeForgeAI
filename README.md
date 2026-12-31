# PurposeForgeAI

**2026 Prototype — first public implementation**

PurposeForgeAI is an experimental, local-first conversational assistant prototype. This first version demonstrates a working chat loop, lightweight session memory, simple intent handling, and automated tests.

> **Honest capability note:** this release uses a deterministic Python response engine. It is not a trained neural language model and does not claim human-like understanding, consciousness, or access to live internet services.

## Features

- Interactive command-line chat
- Per-session conversation history
- Simple intent detection (greetings, help, time, identity, and general fallback)
- Clear, inspectable Python implementation
- Automated tests using Python's standard library
- No API key, payment card, or external service required

## Requirements

- Python 3.10 or newer
- No third-party packages required

## Run

From the repository root:

```bash
python app.py
```

Type `/help` for commands and `/quit` to exit.

## Test

```bash
python -m unittest discover -s tests -v
```

## Project layout

```
purpose_forge/
  __init__.py
  core.py
  memory.py
app.py
tests/
  test_core.py
README.md
LICENSE
```

## Roadmap

1. Keep the local prototype reliable and tested.
2. Add a provider interface for optional language-model backends.
3. Add persistent storage only with clear user control.
4. Add safety, privacy, and capability checks before expanding tools.

## Release record

The repository's initial prototype documentation is dated **2026-12-31**. This is the project start record, not a claim that an earlier release occurred.
