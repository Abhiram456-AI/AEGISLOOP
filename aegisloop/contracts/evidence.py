
from datetime import datetime
from enum import Enum

from pydantic import (
    BaseModel,
    ConfigDict,
    Field,
    field_validator,
)


class EvidenceType(str, Enum):
    HTTP_RESPONSE = "http_response"
    CONFIGURATION = "configuration"
    SCAN_OUTPUT = "scan_output"
    SOURCE_CODE = "source_code"
    TEST_RESULT = "test_result"
    LOG_RECORD = "log_record"
    MANUAL_OBSERVATION = "manual_observation"


class Evidence(BaseModel):

    model_config = ConfigDict(
        extra="forbid",
        str_strip_whitespace=True,
        frozen=True,
    )

    evidence_id: str = Field(
        min_length=1,
        max_length=128,
    )

    asset_id: str = Field(
        min_length=1,
        max_length=128,
    )

    evidence_type: EvidenceType

    source: str = Field(
        min_length=1,
        max_length=512,
    )

    observed_at: datetime

    collector: str = Field(
        min_length=1,
        max_length=128,
    )

    summary: str = Field(
        min_length=1,
        max_length=2000,
    )

    artifact_ref: str | None = Field(
        default=None,
        min_length=1,
        max_length=2048,
    )

    sha256: str | None = Field(
        default=None,
        pattern=r"^[a-fA-F0-9]{64}$",
    )

    @field_validator("observed_at")
    @classmethod
    def validate_timezone(cls, value: datetime) -> datetime:
        if value.tzinfo is None or value.utcoffset() is None:
            raise ValueError(
                "observed_at must include timezone information"
            )

        return value

    @field_validator("sha256")
    @classmethod
    def normalise_sha256(cls, value: str | None) -> str | None:
        if value is not None:
            return value.lower()

        return value
