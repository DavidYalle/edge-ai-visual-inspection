from fastapi import FastAPI

from core.config import settings
from api.system import router as system_router
from api.motor import router as motor_router
from api.inspection import router as inspection_router
from api.history import router as history_router
from api.statistics import router as statistics_router
from api.events import router as events_router
from api.configuration import router as configuration_router
from api.root import router as root_router

app = FastAPI(
    title=settings.PROJECT_NAME,
    description="Backend del proyecto de inspección visual industrial desarrollado con FastAPI.",
    version=settings.VERSION
)

app.include_router(root_router)
app.include_router(system_router)
app.include_router(motor_router)
app.include_router(inspection_router)
app.include_router(history_router)
app.include_router(statistics_router)
app.include_router(events_router)
app.include_router(configuration_router)
