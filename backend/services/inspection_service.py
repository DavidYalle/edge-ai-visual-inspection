from sqlalchemy.orm import Session

from database.models.inspection import Inspection
from schemas.inspection import InspectionCreate


def create_inspection(
    db: Session,
    inspection_data: InspectionCreate
) -> Inspection:
    """
    Crea y guarda una nueva inspección.
    """

    db_inspection = Inspection(
        piece_id=inspection_data.piece_id,
        result=inspection_data.result,
        confidence=inspection_data.confidence,
        inference_time_ms=inspection_data.inference_time_ms,
        image_name=inspection_data.image_name
    )

    db.add(db_inspection)
    db.commit()
    db.refresh(db_inspection)

    return db_inspection


def get_inspections(
    db: Session
) -> list[Inspection]:
    """
    Obtiene todas las inspecciones ordenadas
    desde la más reciente hasta la más antigua.
    """

    return (
        db.query(Inspection)
        .order_by(Inspection.timestamp.desc())
        .all()
    )


def get_inspection_by_piece_id(
    db: Session,
    piece_id: int
) -> Inspection | None:
    """
    Obtiene una inspección utilizando su piece_id.
    """

    return (
        db.query(Inspection)
        .filter(Inspection.piece_id == piece_id)
        .first()
    )
