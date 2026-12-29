
from enum import Enum

from pydantic import BaseModel, ConfigDict, Field  # pyright: ignore[reportMissingImports]

class AssetType(str, Enum):
    API_ENDPOINT = "api_endpoint"
    HOST = "host"
    WEB_APPLICATION = "web_application"
    REPOSITORY = "repository"


class Asset(BaseModel):

    model_config = ConfigDict(
        extra="forbid",
        str_strip_whitespace=True,
    )

    asset_id: str = Field(
        min_length=1,
        max_length=128,
    )

    asset_type: AssetType

    name: str = Field(
        min_length=1,
        max_length=200,
    )

    target: str = Field(
        min_length=1,
        max_length=2048,
    )

    description: str | None = None

    tags: list[str] = Field(default_factory=list)
