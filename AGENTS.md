# AGENTS.md

## Quickstart

```bash
python app.py
```

App runs at http://127.0.0.1:5000. The endpoint `/hola` returns "Hola mundo".

## Running tests

No test suite is configured. To manually verify, use:

```bash
curl http://127.0.0.1:5000/hola
```

Expected output: `Hola mundo`

## Project structure

- `app.py` — Flask app, entrypoint. Contains a single route `/hola`.
- `README.md` — High-level project description.
- `LEARN.md` — OpenCode TUI commands and agent invocations.
- `.gitignore` — Standard Python/Flask ignores (`.venv`, `__pycache__`, `.coverage`, etc.).

## Commands

| Action | Command |
|---|---|
| Start dev server | `python app.py` |
| Check route | `curl http://127.0.0.1:5000/hola` |

## Quirks & gotchas

- No test framework or CI configured. If adding tests, prefer `pytest` if one is introduced.
- Flask's default dev server is not production-grade. Use a WSGI server (Gunicorn, etc.) for deploy.
- Environment variables (if any) should be loaded from `.env`; the `.gitignore` already excludes it.