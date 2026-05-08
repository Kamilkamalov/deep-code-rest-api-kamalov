from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select

from app.models.device import Device


async def get_or_create_device(session: AsyncSession, device_id: str):
    result = await session.execute(
        select(Device).where(Device.device_id == device_id)
    )
    device = result.scalar_one_or_none()

    if device:
        return device

    device = Device(device_id=device_id)
    session.add(device)

    await session.commit()
    await session.refresh(device)
    return device


async def bind_device_to_user(session: AsyncSession, device_id: str, user_id: int):
    result = await session.execute(
        select(Device).where(Device.device_id == device_id)
    )
    device = result.scalar_one()

    device.user_id = user_id
    await session.commit()

    return device