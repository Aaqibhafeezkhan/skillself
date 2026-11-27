# Catalog API

Catalog API is a FastAPI service that exposes a health endpoint.

## Why it exists

It provides a small HTTP service boundary for catalog-related integration work.

## Quick start

Install the project and its test tools with `python -m pip install -e '.[test]'`, then run `catalog-serve`.

## Usage

Request `GET /health`. The tested response is `{"status":"ok"}`.

## Project structure

- `src/catalog/main.py` defines the application and run entry point.
- `tests/test_health.py` checks the health response.

## Configuration

The run entry point binds to `127.0.0.1:8000` in the inspected source.

## Contributing

Add focused tests for behavior changes and run `pytest -q` from the repository root.

## License

MIT
