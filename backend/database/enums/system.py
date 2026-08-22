from enum import Enum


class MotorStatus(str, Enum):
    """
    Estado del motor de la banda transportadora.
    """

    ON = "ON"
    OFF = "OFF"


class SensorStatus(str, Enum):
    """
    Estado del sensor fotoeléctrico.
    """

    FREE = "FREE"
    DETECTING = "DETECTING"
