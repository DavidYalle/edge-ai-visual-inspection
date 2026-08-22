from enum import Enum


class InspectionResult(str, Enum):
    """
    Posibles resultados de una inspección realizada por la IA.
    """

    GOOD = "GOOD"
    DEFECTIVE = "DEFECTIVE"
