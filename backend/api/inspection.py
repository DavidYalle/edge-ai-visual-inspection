from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from database.dependencies import get_db
from schemas.inspection import (
    InspectionCreate,
    InspectionResponse
)
from services.inspection_service import (
    create_inspection,
    get_inspections,
    get_inspection_by_piece_id
)


router = APIRouter(
    prefix="/inspection",
    tags=["Inspection"]
)


@router.post(
    "/",
    response_model=InspectionResponse
)
def create_inspection_endpoint(
    inspection: InspectionCreate,
    db: Session = Depends(get_db)
):
    return create_inspection(
        db,
        inspection
    )


@router.get(
    "/",
    response_model=list[InspectionResponse]
)
def get_inspections_endpoint(
    db: Session = Depends(get_db)
):
    return get_inspections(db)


@router.get(
    "/{piece_id}",
    response_model=InspectionResponse
)
def get_inspection_by_piece_id_endpoint(
    piece_id: int,
    db: Session = Depends(get_db)
):
    inspection = get_inspection_by_piece_id(
        db,
        piece_id
    )

    if inspection is None:
        raise HTTPException(
            status_code=404,
            detail=f"No se encontró una inspección para piece_id={piece_id}"
        )

    return inspection