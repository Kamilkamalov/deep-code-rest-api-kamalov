from sqlalchemy import Column, Integer, String, ForeignKey
from app.core.database import Base


class Device(Base):
    __tablename__ = "devices"

    id = Column(Integer, primary_key=True, index=True)
    device_id = Column(String, unique=True, index=True)

    user_id = Column(Integer, ForeignKey("users.id"), nullable=True)