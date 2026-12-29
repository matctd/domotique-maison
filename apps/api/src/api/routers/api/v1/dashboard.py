from typing import Literal

from db.accessors.domotique_device import list_domotique_devices
from fastapi import APIRouter
from pydantic import BaseModel, ConfigDict


class DeviceResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    name: str
    brand: str
    room: str
    device_type: str
    status: str
    temperature_c: float | None = None
    humidity_pct: float | None = None
    power_w: float | None = None
    energy_kwh: float | None = None


class DashboardResponse(BaseModel):
    demo: Literal[True]
    devices: list[DeviceResponse]


router = APIRouter()


@router.get("", operation_id="domotiqueDashboard", response_model=DashboardResponse)
async def domotique_dashboard() -> DashboardResponse:
    devices = await list_domotique_devices()
    return DashboardResponse(
        demo=True,
        devices=[DeviceResponse.model_validate(device) for device in devices],
    )
