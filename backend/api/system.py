from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from database.dependencies import get_db

from schemas.system import SystemStatusResponse
from services.system_service import get_system_status


router = APIRouter(
    prefix="/system",
    tags=["System"]
)


@router.get(
    "/status",
    response_model=SystemStatusResponse
)
def system_status(
    db: Session = Depends(get_db)
):
    return get_system_status(db)