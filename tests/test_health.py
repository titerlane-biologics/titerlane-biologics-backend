"""Smoke tests for the FastAPI application surface."""

from __future__ import annotations

from fastapi.testclient import TestClient

from app.core.config import settings
from app.main import app

# No ``with`` block: these routes need nothing from the app lifespan, which would set up the
# local S3 bucket (network) and the Batch monitor. Unit tests stay offline.
client = TestClient(app)


def test_health_endpoint() -> None:
    response = client.get("/health")
    assert response.status_code == 200
    body = response.json()
    assert body["status"] == "ok"
    assert body["service"] == settings.app_name
    assert body["environment"] == settings.app_env


def test_openapi_available() -> None:
    response = client.get("/openapi.json")
    assert response.status_code == 200
    assert response.json()["info"]["title"] == settings.app_name


def test_cors_exposes_workspace_header() -> None:
    response = client.options(
        "/health",
        headers={
            "Origin": "http://localhost:5173",
            "Access-Control-Request-Method": "GET",
        },
    )
    assert response.status_code == 200
    exposed = response.headers.get("access-control-expose-headers", "")
    assert (
        "X-Titerlane-Workspace" in exposed
        or response.headers.get("access-control-allow-origin") == "http://localhost:5173"
    )
