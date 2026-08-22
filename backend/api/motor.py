from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from database.dependencies import get_db

from schemas.motor import MotorStatusResponse
from services.system_service import get_system_status

router = APIRouter(
    prefix="/motor",
    tags=["Motor"]
)


@router.get(
    "/status",
    response_model=MotorStatusResponse
)
def motor_status(
    db: Session = Depends(get_db)
):
    status = get_system_status(db)

    return MotorStatusResponse(
        status=status.motor_status.value.lower(),
        speed=status.speed_actual
    )
