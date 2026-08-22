from datetime import datetime

from pydantic import BaseModel

from database.enums import EventType


class EventResponse(BaseModel):
    id: int
    timestamp: datetime
    event_type: EventType
    description: str

    model_config = {
        "from_attributes": True
    }
