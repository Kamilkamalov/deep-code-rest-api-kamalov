from fastapi import APIRouter, Depends
from sqlalchemy.ext.asyncio import AsyncSession

from app.core.database import get_session
from app.schemas.measurement import MeasurementCreate
from app.repositories.measurement_repo import create_measurement
from app.repositories.device_repo import get_or_create_device, bind_device_to_user

router = APIRouter()


@router.post("/devices/{device_id}/data")
async def add_data(
    device_id: str,
    data: MeasurementCreate,
    session: AsyncSession = Depends(get_session),
):
    await get_or_create_device(session, device_id)
    return await create_measurement(session, device_id, data)


@router.post("/devices/{device_id}/bind/{user_id}")
async def bind(device_id: str, user_id: int, session: AsyncSession = Depends(get_session)):
    await get_or_create_device(session, device_id)
    return await bind_device_to_user(session, device_id, user_id)