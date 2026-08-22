from fastapi import APIRouter, Depends, Query
from sqlalchemy.orm import Session

from database.dependencies import get_db
from database.enums import InspectionResult

from schemas.history import HistoryResponse
from services.history_service import get_history


router = APIRouter(
    prefix="/history",
    tags=["History"]
)


@router.get(
    "/",
    response_model=list[HistoryResponse]
)
def get_history_endpoint(
    result: InspectionResult | None = Query(
        default=None,
        description="Filtrar por resultado de inspección"
    ),
    limit: int = Query(
        default=10,
        ge=1,
        le=100,
        description="Cantidad máxima de registros"
    ),
    offset: int = Query(
        default=0,
        ge=0,
        description="Cantidad de registros a omitir"
    ),
    db: Session = Depends(get_db)
):
    return get_history(
        db=db,
        result=result,
        limit=limit,
        offset=offset
    )
