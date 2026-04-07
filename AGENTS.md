# AGENTS.md

## Cursor Cloud specific instructions

### Project Overview

This is a **Stocks API** — a FastAPI-based REST service for stock market data and portfolio management. It uses an in-memory data store (no external database required).

### Services

| Service | Command | Port | Notes |
|---------|---------|------|-------|
| Stocks API (dev) | `uvicorn app.main:app --reload` | 8000 | Swagger docs at `/docs` |

### Development Commands

All commands assume the virtualenv is activated (`source .venv/bin/activate`).

- **Lint:** `ruff check .`
- **Type check:** `mypy app/`
- **Test:** `pytest tests/ -v`
- **Dev server:** `uvicorn app.main:app --reload`

See `README.md` for full setup instructions.

### Gotchas

- The data store is in-memory (`app/store.py`). All data resets on server restart.
- `uv` is installed in `~/.local/bin` — ensure `PATH` includes it (`export PATH="$HOME/.local/bin:$PATH"`).
