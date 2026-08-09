from sqlalchemy import text

from database.session import engine


try:
    with engine.connect() as connection:
        result = connection.execute(text("SELECT version();"))

        print("===================================")
        print("Conexión exitosa con PostgreSQL")
        print(result.scalar())
        print("===================================")

except Exception as e:
    print("Error de conexión:")
    print(e)