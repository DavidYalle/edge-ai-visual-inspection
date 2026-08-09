from sqlalchemy import Boolean, Integer

from sqlalchemy.orm import Mapped, mapped_column

from database.base import Base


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