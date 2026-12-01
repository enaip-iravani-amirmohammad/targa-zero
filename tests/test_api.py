import pytest
from fastapi.testclient import TestClient

from targa_zero.api import create_app


@pytest.fixture
def client() -> TestClient:
    return TestClient(create_app())


def test_health(client: TestClient) -> None:
    assert client.get("/api/v1/health").json() == {"status": "ok"}


def test_valid_plate(client: TestClient) -> None:
    body = client.get("/api/v1/plates/validate", params={"plate": "ab 123-cd"}).json()
    assert body == {"valid": True, "normalized": "AB123CD", "display": "AB 123 CD"}


@pytest.mark.parametrize("plate", ["", "AB12CD", "IO123QU"])
def test_invalid_plate(client: TestClient, plate: str) -> None:
    body = client.get("/api/v1/plates/validate", params={"plate": plate}).json()
    assert body == {"valid": False, "normalized": None, "display": None}


def test_missing_plate_is_rejected(client: TestClient) -> None:
    assert client.get("/api/v1/plates/validate").status_code == 422
