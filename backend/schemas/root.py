from pydantic import BaseModel


class RootResponse(BaseModel):
    """
    Respuesta principal de la API.
    """

    project: str
    status: str
    version: str
