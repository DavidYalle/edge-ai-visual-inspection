from enum import Enum


class EventType(str, Enum):
    """
    Tipos de eventos registrados por el sistema.
    """

    SYSTEM = "SYSTEM"
    MOTOR = "MOTOR"
    CAMERA = "CAMERA"
    AI = "AI"
    DATABASE = "DATABASE"
    COMMUNICATION = "COMMUNICATION"
