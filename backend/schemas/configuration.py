from pydantic import BaseModel


class ConfigurationResponse(BaseModel):
    key: str
    value: str

    model_config = {
        "from_attributes": True
    }


class ConfigurationUpdate(BaseModel):
    value: str
