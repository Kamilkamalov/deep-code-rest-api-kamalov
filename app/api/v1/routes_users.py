from fastapi import APIRouter, Depends
from sqlalchemy.ext.asyncio import AsyncSession

from app.core.database import get_session
from app.schemas.user import UserCreate
from app.repositories.user_repo import create_user

router = APIRouter()


@router.post("/users")
async def create(user: UserCreate, session: AsyncSession = Depends(get_session)):
    return await create_user(session, user.name)