from pydantic import BaseModel, Field

from database.enums import MotorStatus, SensorStatus


class SystemStatusResponse(BaseModel):
    """
    Respuesta del estado general del sistema.
    """

    status: str
    version: str
    motor_status: MotorStatus
    sensor_status: SensorStatus
    speed_desired: int
    speed_actual: int


class SpeedUpdate(BaseModel):
    """
    Velocidad deseada (% PWM) enviada desde el Dashboard.
    """

    speed_desired: int = Field(..., ge=0, le=100)


class TelemetryUpdate(BaseModel):
    """
    Estado real reportado por el Cortex-A35 / Cortex-M33.
    Todos los campos son opcionales: solo se actualiza lo que llega.
    """

    motor_status: MotorStatus | None = None
    sensor_status: SensorStatus | None = None
    speed_actual: int | None = Field(default=None, ge=0, le=100)
