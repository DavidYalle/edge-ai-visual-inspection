from pydantic import BaseModel


class SystemStatusResponse(BaseModel):
    """
    Respuesta del estado general del sistema.
    """

    status: str
    version: str