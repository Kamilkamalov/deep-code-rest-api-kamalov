from fastapi import APIRouter, Depends
from sqlalchemy.ext.asyncio import AsyncSession

from app.core.database import get_session
from app.repositories.measurement_repo import get_measurements_by_device
from app.services.stats_service import calculate_stats

from app.repositories.user_repo import get_user
from app.models.device import Device
from sqlalchemy import select

router = APIRouter()


@router.get("/devices/{device_id}/stats")
async def device_stats(device_id: str, session: AsyncSession = Depends(get_session)):
    measurements = await get_measurements_by_device(session, device_id)

    x = [m.x for m in measurements]
    y = [m.y for m in measurements]
    z = [m.z for m in measurements]

    return {
        "x": calculate_stats(x),
        "y": calculate_stats(y),
        "z": calculate_stats(z),
    }


@router.get("/users/{user_id}/stats")
async def user_stats(user_id: int, session: AsyncSession = Depends(get_session)):
    user = await get_user(session, user_id)
    if not user:
        return {"error": "user not found"}

    devices = await session.execute(
        select(Device).where(Device.user_id == user_id)
    )

    all_measurements = []

    for d in devices.scalars().all():
        ms = await get_measurements_by_device(session, d.device_id)
        all_measurements.extend(ms)

    x = [m.x for m in all_measurements]
    y = [m.y for m in all_measurements]
    z = [m.z for m in all_measurements]

    return {
        "x": calculate_stats(x),
        "y": calculate_stats(y),
        "z": calculate_stats(z),
    }