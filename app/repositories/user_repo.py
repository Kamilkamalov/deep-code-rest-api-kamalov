from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
from fastapi import HTTPException

from app.models.user import User


async def create_user(session: AsyncSession, name: str):
    result = await session.execute(select(User).where(User.name == name))
    existing = result.scalar_one_or_none()

    if existing:
        raise HTTPException(status_code=400, detail="User already exists")

    user = User(name=name)
    session.add(user)

    await session.commit()
    await session.refresh(user)

    return user


async def get_user(session: AsyncSession, user_id: int):
    result = await session.execute(select(User).where(User.id == user_id))
    return result.scalar_one_or_none()