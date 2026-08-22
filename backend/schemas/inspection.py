from datetime import datetime

from pydantic import BaseModel

from database.enums import InspectionResult


class InspectionCreate(BaseModel):
    piece_id: int
    result: InspectionResult
    confidence: float
    inference_time_ms: float
    image_name: str


class InspectionResponse(BaseModel):
    id: int
    piece_id: int
    timestamp: datetime
    result: InspectionResult
    confidence: float
    inference_time_ms: float
    image_name: str

    model_config = {
        "from_attributes": True
    }
