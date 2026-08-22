from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from database.dependencies import get_db

from schemas.system import (
    SystemStatusResponse,
    SpeedUpdate,
    TelemetryUpdate
)
from services.system_service import (
    get_system_status,
    start_system,
    stop_system,
    reset_system,
    update_speed,
    update_telemetry
)


router = APIRouter(
    prefix="/system",
    tags=["System"]
)


@router.get(
    "/status",
    response_model=SystemStatusResponse
)
def system_status(
    db: Session = Depends(get_db)
):
    return get_system_status(db)


@router.post(
    "/start",
    response_model=SystemStatusResponse
)
def system_start(
    db: Session = Depends(get_db)
):
    return start_system(db)


@router.post(
    "/stop",
    response_model=SystemStatusResponse
)
def system_stop(
    db: Session = Depends(get_db)
):
    return stop_system(db)


@router.post(
    "/reset",
    response_model=SystemStatusResponse
)
def system_reset(
    db: Session = Depends(get_db)
):
    return reset_system(db)


@router.put(
    "/speed",
    response_model=SystemStatusResponse
)
def system_speed(
    data: SpeedUpdate,
    db: Session = Depends(get_db)
):
    return update_speed(db, data.speed_desired)


@router.put(
    "/telemetry",
    response_model=SystemStatusResponse
)
def system_telemetry(
    data: TelemetryUpdate,
    db: Session = Depends(get_db)
):
    """
    Endpoint interno usado por el proceso que se comunica con el
    Cortex-M33 (control embebido) para reflejar el estado real
    del motor y el sensor fotoeléctrico.
    """

    return update_telemetry(
        db,
        motor_status=data.motor_status,
        sensor_status=data.sensor_status,
        speed_actual=data.speed_actual
    )
