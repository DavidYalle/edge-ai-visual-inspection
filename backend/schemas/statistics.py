from pydantic import BaseModel


class StatisticsResponse(BaseModel):
    """
    Estadísticas generales de las inspecciones.
    """

    total_inspections: int
    good_count: int
    defective_count: int
    defective_percentage: float
    average_confidence: float
    average_inference_time_ms: float
