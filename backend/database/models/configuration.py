from sqlalchemy import Integer, String

from sqlalchemy.orm import Mapped, mapped_column

from database.base import Base


class Configuration(Base):
    """
    Tabla de configuración general del sistema (clave-valor).
    """

    __tablename__ = "configuration"

    id: Mapped[int] = mapped_column(
        Integer,
        primary_key=True,
        autoincrement=True
    )

    key: Mapped[str] = mapped_column(
        String(50),
        unique=True,
        nullable=False
    )

    value: Mapped[str] = mapped_column(
        String(255),
        nullable=False
    )
