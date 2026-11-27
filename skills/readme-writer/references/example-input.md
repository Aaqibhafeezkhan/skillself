pyproject.toml:
[build-system]
requires = ["setuptools>=68"]
build-backend = "setuptools.build_meta"

[project]
name = "catalog-api"
requires-python = ">=3.11"
dependencies = ["fastapi>=0.110", "uvicorn>=0.29"]

[project.optional-dependencies]
test = ["pytest>=8"]

[project.scripts]
catalog-serve = "catalog.main:run"

[tool.setuptools.packages.find]
where = ["src"]

src/catalog/__init__.py:

src/catalog/main.py:
from fastapi import FastAPI
app = FastAPI()

@app.get("/health")
def health():
    return {"status": "ok"}

def run():
    import uvicorn
    uvicorn.run("catalog.main:app", host="127.0.0.1", port=8000)

tests/test_health.py:
from fastapi.testclient import TestClient
from catalog.main import app

def test_health():
    response = TestClient(app).get("/health")
    assert response.status_code == 200
    assert response.json() == {"status": "ok"}

LICENSE:
MIT License
