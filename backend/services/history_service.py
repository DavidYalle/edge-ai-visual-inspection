from sqlalchemy.orm import Session

from database.models.inspection import Inspection
from database.enums import InspectionResult


def get_history(
    db: Session,
    result: InspectionResult | None = None,
    limit: int = 10,
    offset: int = 0
) -> list[Inspection]:

    query = db.query(Inspection)

    if result is not None:
        query = query.filter(
            Inspection.result == result
        )

    return (
        query
        .order_by(Inspection.timestamp.desc())
        .offset(offset)
        .limit(limit)
        .all()
    )
