from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.models.measurement import Measurement
from app.schemas.measurement import MeasurementCreate


async def create_measurement(session: AsyncSession, device_id: str, data: MeasurementCreate):
    measurement = Measurement(
        device_id=device_id,
        x=data.x,
        y=data.y,
        z=data.z,
    )

    session.add(measurement)
    await session.commit()
    await session.refresh(measurement)

    return measurement


async def get_measurements_by_device(session: AsyncSession, device_id: str):
    result = await session.execute(
        select(Measurement).where(Measurement.device_id == device_id)
    )
    return result.scalars().all()