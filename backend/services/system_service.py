from sqlalchemy.orm import Session

from database.models.system import System
from schemas.system import SystemStatusResponse


def get_system_status(
    db: Session
) -> SystemStatusResponse:
    """
    Obtiene el estado actual del sistema
    almacenado en PostgreSQL.
    """

    system = db.query(System).first()

    if system is None:
        system = System(running=False)

        db.add(system)
        db.commit()
        db.refresh(system)

    return SystemStatusResponse(
        status="running" if system.running else "stopped",
        version="1.0.0"
    )