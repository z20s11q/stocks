# stocks

A simple stock market data and portfolio management API built with FastAPI.

## Setup

```bash
uv venv .venv
source .venv/bin/activate
uv pip install -e ".[dev]"
```

## Run

```bash
uvicorn app.main:app --reload
```

Then visit http://localhost:8000/docs for the interactive API docs.

## Lint & Type Check

```bash
ruff check .
mypy app/
```

## Test

```bash
pytest tests/ -v
```
