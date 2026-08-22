from sqlalchemy.orm import Session

from database.models.system import System
from database.enums import MotorStatus, SensorStatus, EventType
from schemas.system import SystemStatusResponse
from services.event_service import log_event


def _get_or_create_system(db: Session) -> System:
    system = db.query(System).first()

    if system is None:
        system = System()

        db.add(system)
        db.commit()
        db.refresh(system)

    return system


def get_system_status(
    db: Session
) -> SystemStatusResponse:
    """
    Obtiene el estado actual del sistema
    almacenado en PostgreSQL.
    """

    system = _get_or_create_system(db)

    return SystemStatusResponse(
        status="running" if system.running else "stopped",
        version="1.0.0",
        motor_status=system.motor_status,
        sensor_status=system.sensor_status,
        speed_desired=system.speed_desired,
        speed_actual=system.speed_actual
    )


def start_system(db: Session) -> SystemStatusResponse:
    system = _get_or_create_system(db)

    system.running = True
    system.motor_status = MotorStatus.ON

    db.commit()
    db.refresh(system)

    log_event(db, EventType.SYSTEM, "Sistema iniciado (START)")

    return get_system_status(db)


def stop_system(db: Session) -> SystemStatusResponse:
    system = _get_or_create_system(db)

    system.running = False
    system.motor_status = MotorStatus.OFF

    db.commit()
    db.refresh(system)

    log_event(db, EventType.SYSTEM, "Sistema detenido (STOP)")

    return get_system_status(db)


def reset_system(db: Session) -> SystemStatusResponse:
    system = _get_or_create_system(db)

    system.running = False
    system.motor_status = MotorStatus.OFF
    system.sensor_status = SensorStatus.FREE
    system.speed_desired = 0
    system.speed_actual = 0

    db.commit()
    db.refresh(system)

    log_event(db, EventType.SYSTEM, "Sistema reiniciado (RESET)")

    return get_system_status(db)


def update_speed(
    db: Session,
    speed_desired: int
) -> SystemStatusResponse:
    system = _get_or_create_system(db)

    system.speed_desired = speed_desired

    db.commit()
    db.refresh(system)

    return get_system_status(db)


def update_telemetry(
    db: Session,
    motor_status: MotorStatus | None,
    sensor_status: SensorStatus | None,
    speed_actual: int | None
) -> SystemStatusResponse:
    """
    Actualiza el estado REAL reportado por el Cortex-A35 / Cortex-M33.
    Solo modifica los campos que llegan con valor (no pisa los demás).
    """

    system = _get_or_create_system(db)

    if motor_status is not None:
        system.motor_status = motor_status

    if sensor_status is not None:
        system.sensor_status = sensor_status

    if speed_actual is not None:
        system.speed_actual = speed_actual

    db.commit()
    db.refresh(system)

    return get_system_status(db)
