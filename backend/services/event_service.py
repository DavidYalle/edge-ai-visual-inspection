from sqlalchemy.orm import Session

from database.models.history import History
from database.enums import EventType


def log_event(
    db: Session,
    event_type: EventType,
    description: str
) -> History:
    """
    Registra un evento del sistema (log de errores / eventos).
    Se usa desde otros services para dejar constancia de lo que pasa
    (arranques, paradas, fallas de comunicación, etc).
    """

    event = History(
        event_type=event_type,
        description=description
    )

    db.add(event)
    db.commit()
    db.refresh(event)

    return event


def get_events(
    db: Session,
    event_type: EventType | None = None,
    limit: int = 50,
    offset: int = 0
) -> list[History]:

    query = db.query(History)

    if event_type is not None:
        query = query.filter(History.event_type == event_type)

    return (
        query
        .order_by(History.timestamp.desc())
        .offset(offset)
        .limit(limit)
        .all()
    )
