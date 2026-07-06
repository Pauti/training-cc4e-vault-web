# CLAUDE.md — training-cc4e-vault-web

This file is project memory. Claude Code reads it on every session.

## What This Project Is

A small FastAPI web client for the Vault (the upstream Python project at
`training-cc4e-vault`). Renders Markdown notes, supports adding new notes
through a form. Uses HTMX for swap-on-submit, no JavaScript framework.

## Conventions

- Python 3.11+, dependencies in `pyproject.toml`, managed by `uv`
- Server-side rendering: Jinja2 templates in `templates/`
- HTMX is loaded via CDN in `templates/base.html`; no JS bundle
- The Vault HTTP API base URL comes from the env var `VAULT_API_URL` (defaults to `http://localhost:8001`)
- The API contract lives in `app/models.py` as Pydantic models. **Keep these
  in sync with the Vault's own models** — drift here is the BP-1-style trap
  this module's lab teaches.

## Hooks

Pre-commit runs:

- `ruff check` (lint)
- `ruff format --check` (format)
- `mypy app/` (types)
- `pytest tests/` (tests)

A commit will not pass any of these failing. This is intentional; see Module 6.

## Running Locally

```shell
uv sync
uv run uvicorn app.main:app --reload --port 8000
```

The Vault must be running on `VAULT_API_URL` (default `:8001`).

## What Is Deliberately Unfinished

This stub omits a few things on purpose. The lab in Module 10 fills them in:

- `source_url` field on notes is not handled (not in model, not in form, not in render)
- The form on `templates/index.html` has no submit endpoint wired
- The `vault_client.write_note()` method exists but raises `NotImplementedError`

Resist the urge to "fix" these before the lab walks the attendee through them.
