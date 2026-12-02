"""Tests for GET /api/v1/edition."""

from __future__ import annotations

from fastapi.testclient import TestClient

from app.main import app

# No ``with`` block: the route needs nothing from the app lifespan, which would set up the local
# S3 bucket (network) and the Batch monitor. Unit tests stay offline.
client = TestClient(app)


def test_community_edition_without_extensions() -> None:
    response = client.get("/api/v1/edition")
    assert response.status_code == 200
    assert response.json() == {"edition": "community", "features": []}


def test_edition_needs_no_credentials_or_workspace() -> None:
    # Clients read the edition before signing in; an unknown workspace header is ignored.
    response = client.get("/api/v1/edition", headers={"X-Titerlane-Workspace": "no-such-workspace"})
    assert response.status_code == 200
    assert response.json()["edition"] == "community"


def test_edition_rejects_other_methods() -> None:
    response = client.post("/api/v1/edition", json={"edition": "enterprise"})
    assert response.status_code == 405


def test_edition_contract() -> None:
    operation = app.openapi()["paths"]["/api/v1/edition"]["get"]
    assert operation["operationId"] == "get_edition"
    assert "security" not in operation
    schema = app.openapi()["components"]["schemas"]["EditionRead"]
    assert set(schema["required"]) == {"edition", "features"}
