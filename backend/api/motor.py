from fastapi import APIRouter

from schemas.motor import MotorStatusResponse

router = APIRouter(
    prefix="/motor",
    tags=["Motor"]
)


@router.get(
    "/status",
    response_model=MotorStatusResponse
)
def motor_status():

    return MotorStatusResponse(
        status="stopped",
        speed=0
    )