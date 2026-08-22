from datetime import datetime

from sqlalchemy import DateTime, Enum, Float, Integer, String
from sqlalchemy.orm import Mapped, mapped_column

from database.base import Base
from database.enums import InspectionResult


class Inspection(Base):
    """
    Tabla que almacena el resultado de cada inspección realizada por la IA.
    """

    __tablename__ = "inspection"

    id: Mapped[int] = mapped_column(
        Integer,
        primary_key=True,
        autoincrement=True
    )

    piece_id: Mapped[int] = mapped_column(
        Integer,
        unique=True,
        nullable=False
    )

    timestamp: Mapped[datetime] = mapped_column(
        DateTime,
        default=datetime.utcnow,
        nullable=False
    )

    result: Mapped[InspectionResult] = mapped_column(
        Enum(InspectionResult),
        nullable=False
    )

    confidence: Mapped[float] = mapped_column(
        Float,
        nullable=False
    )

    inference_time_ms: Mapped[float] = mapped_column(
        Float,
        nullable=False
    )

    image_name: Mapped[str] = mapped_column(
        String(255),
        nullable=False
    )
