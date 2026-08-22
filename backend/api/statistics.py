from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from sqlalchemy import func

from database.dependencies import get_db
from database.models.inspection import Inspection
from database.enums import InspectionResult

from schemas.statistics import StatisticsResponse


router = APIRouter(
    prefix="/statistics",
    tags=["Statistics"]
)


@router.get(
    "/",
    response_model=StatisticsResponse
)
def get_statistics(
    db: Session = Depends(get_db)
):
    total_inspections = (
        db.query(func.count(Inspection.id))
        .scalar()
        or 0
    )

    good_count = (
        db.query(func.count(Inspection.id))
        .filter(
            Inspection.result == InspectionResult.GOOD
        )
        .scalar()
        or 0
    )

    defective_count = (
        db.query(func.count(Inspection.id))
        .filter(
            Inspection.result == InspectionResult.DEFECTIVE
        )
        .scalar()
        or 0
    )

    average_confidence = (
        db.query(func.avg(Inspection.confidence))
        .scalar()
        or 0.0
    )

    average_inference_time_ms = (
        db.query(func.avg(Inspection.inference_time_ms))
        .scalar()
        or 0.0
    )

    defective_percentage = (
        (defective_count / total_inspections) * 100
        if total_inspections > 0
        else 0.0
    )

    return StatisticsResponse(
        total_inspections=total_inspections,
        good_count=good_count,
        defective_count=defective_count,
        defective_percentage=defective_percentage,
        average_confidence=float(average_confidence),
        average_inference_time_ms=float(average_inference_time_ms)
    )
