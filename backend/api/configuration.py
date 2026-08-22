from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from database.dependencies import get_db
from schemas.configuration import ConfigurationResponse, ConfigurationUpdate
from services.configuration_service import (
    get_all_configurations,
    update_configuration
)


router = APIRouter(
    prefix="/configuration",
    tags=["Configuration"]
)


@router.get(
    "/",
    response_model=list[ConfigurationResponse]
)
def get_configurations_endpoint(
    db: Session = Depends(get_db)
):
    return get_all_configurations(db)


@router.put(
    "/{key}",
    response_model=ConfigurationResponse
)
def update_configuration_endpoint(
    key: str,
    data: ConfigurationUpdate,
    db: Session = Depends(get_db)
):
    config = update_configuration(db, key, data.value)

    if config is None:
        raise HTTPException(
            status_code=404,
            detail=f"No existe configuración con clave '{key}'"
        )

    return config
