import pytest
from api.routers.api import v1 as v1_module
from api.routers.api.v1 import dashboard as dashboard_module
from api.routers.api.v1 import require_caller
from conftest import build_app
from db.models.domotique_device import DomotiqueDevice
from fastapi.testclient import TestClient


def _device() -> DomotiqueDevice:
    return DomotiqueDevice(
        id=1,
        name="Thermostat Salon",
        brand="Tado",
        room="Salon",
        device_type="Thermostat",
        status="Chauffage actif",
        temperature_c=21.5,
        humidity_pct=45.0,
    )


def test_dashboard_requires_a_caller(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setattr(v1_module, "serving_token", lambda: None)
    client = TestClient(build_app())

    response = client.get("/api/v1/dashboard")

    assert response.status_code == 401


def test_dashboard_returns_simulated_devices(monkeypatch: pytest.MonkeyPatch) -> None:
    async def fake_list() -> list[DomotiqueDevice]:
        return [_device()]

    monkeypatch.setattr(dashboard_module, "list_domotique_devices", fake_list)
    app = build_app()
    app.dependency_overrides[require_caller] = lambda: "test-token"
    client = TestClient(app)

    response = client.get("/api/v1/dashboard")

    assert response.status_code == 200
    data = response.json()
    assert data["demo"] is True
    assert data["devices"] == [
        {
            "id": 1,
            "name": "Thermostat Salon",
            "brand": "Tado",
            "room": "Salon",
            "device_type": "Thermostat",
            "status": "Chauffage actif",
            "temperature_c": 21.5,
            "humidity_pct": 45.0,
            "power_w": None,
            "energy_kwh": None,
        }
    ]
