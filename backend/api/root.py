from fastapi import APIRouter

from schemas.root import RootResponse

router = APIRouter(
    tags=["Root"]
)


@router.get(
    "/",
    response_model=RootResponse
)
def root():

    return RootResponse(
        project="Sistema Inteligente de Inspección Visual Industrial con Edge AI",
        status="running",
        version="1.0.0"
    )
