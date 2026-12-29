from sqlmodel import select

from db.engine import get_session_maker
from db.models.domotique_device import DomotiqueDevice


async def list_domotique_devices() -> list[DomotiqueDevice]:
    async with get_session_maker()() as session:
        result = await session.execute(
            select(DomotiqueDevice).order_by(DomotiqueDevice.room, DomotiqueDevice.name)
        )
        return list(result.scalars().all())
