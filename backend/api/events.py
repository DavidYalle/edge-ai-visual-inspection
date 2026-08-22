from fastapi import APIRouter, Depends, Query
from sqlalchemy.orm import Session

from database.dependencies import get_db
from database.enums import EventType

from schemas.event import EventResponse
from services.event_service import get_events


router = APIRouter(
    prefix="/events",
    tags=["Events"]
)


@router.get(
    "/",
    response_model=list[EventResponse]
)
def get_events_endpoint(
    event_type: EventType | None = Query(
        default=None,
        description="Filtrar por tipo de evento"
    ),
    limit: int = Query(default=50, ge=1, le=200),
    offset: int = Query(default=0, ge=0),
    db: Session = Depends(get_db)
):
    return get_events(
        db=db,
        event_type=event_type,
        limit=limit,
        offset=offset
    )
