from pydantic import BaseModel


class MotorStatusResponse(BaseModel):
    """
    Respuesta del estado del motor.
    """

    status: str
    speed: int
