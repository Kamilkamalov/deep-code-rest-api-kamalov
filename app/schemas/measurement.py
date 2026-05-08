from pydantic import BaseModel, Field


class MeasurementCreate(BaseModel):
    x: float = Field(..., example=10.0)
    y: float = Field(..., example=20.0)
    z: float = Field(..., example=30.0)