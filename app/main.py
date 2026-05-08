from fastapi import FastAPI

from app.core.database import engine, Base
from app.api.v1 import routes_devices, routes_stats, routes_users

app = FastAPI(title="Device Stats Service")


@app.on_event("startup")
async def startup():
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)


app.include_router(routes_devices.router)
app.include_router(routes_stats.router)
app.include_router(routes_users.router)


@app.get("/")
async def root():
    return {"status": "ok"}