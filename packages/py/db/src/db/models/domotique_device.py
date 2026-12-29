from sqlmodel import Field, SQLModel


class DomotiqueDevice(SQLModel, table=True):
    __tablename__ = "domotique_devices"

    id: int | None = Field(default=None, primary_key=True)
    name: str = Field(max_length=100)
    brand: str = Field(max_length=50)
    room: str = Field(max_length=100)
    device_type: str = Field(max_length=50)
    status: str = Field(max_length=100)
    temperature_c: float | None = None
    humidity_pct: float | None = None
    power_w: float | None = None
    energy_kwh: float | None = None
