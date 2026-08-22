from collections.abc import Generator

from sqlalchemy.orm import Session

from database.session import SessionLocal


def get_db() -> Generator[Session, None, None]:
    """
    Proporciona una sesión de base de datos para cada petición.
    """

    db = SessionLocal()

    try:
        yield db
    finally:
        db.close()
