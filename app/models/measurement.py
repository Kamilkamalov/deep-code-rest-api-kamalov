from sqlalchemy import Column, Float, Integer, String, DateTime
from datetime import datetime

from app.core.database import Base


class Measurement(Base):
    __tablename__ = "measurements"

    id = Column(Integer, primary_key=True, index=True)
    device_id = Column(String, index=True)
    timestamp = Column(DateTime, default=datetime.utcnow)

    x = Column(Float)
    y = Column(Float)
    z = Column(Float)