from sqlalchemy import Boolean, Enum, Integer

from sqlalchemy.orm import Mapped, mapped_column

from database.base import Base
from database.enums import MotorStatus, SensorStatus


class System(Base):
    """
    Tabla que almacena el estado actual del sistema.
    """

    __tablename__ = "system"

    id: Mapped[int] = mapped_column(
        Integer,
        primary_key=True,
        autoincrement=True
    )

    running: Mapped[bool] = mapped_column(
        Boolean,
        nullable=False,
        default=False
    )

    motor_status: Mapped[MotorStatus] = mapped_column(
        Enum(MotorStatus),
        nullable=False,
        default=MotorStatus.OFF
    )

    sensor_status: Mapped[SensorStatus] = mapped_column(
        Enum(SensorStatus),
        nullable=False,
        default=SensorStatus.FREE
    )

    speed_desired: Mapped[int] = mapped_column(
        Integer,
        nullable=False,
        default=0
    )

    speed_actual: Mapped[int] = mapped_column(
        Integer,
        nullable=False,
        default=0
    )
