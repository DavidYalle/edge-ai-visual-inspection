from database.base import Base
from database.session import engine

# Importa todos los modelos para que SQLAlchemy los registre
import database.models


def create_tables():
    """
    Crea todas las tablas definidas en los modelos ORM.
    """

    Base.metadata.create_all(bind=engine)

    print("===================================")
    print("Tablas creadas correctamente.")
    print("===================================")


if __name__ == "__main__":
    create_tables()