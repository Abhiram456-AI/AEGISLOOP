
from datetime import datetime
from enum import Enum

from pydantic import BaseModel, ConfigDict, Field, field_validator


class FindingSeverity(str, Enum):
    UNASSESSED = "unassessed"
    INFO = "info"
    LOW = "low"
    MEDIUM = "medium"
    HIGH = "high"
    CRITICAL = "critical"


class FindingStatus(str, Enum):
    OBSERVED = "observed"
    UNDER_REVIEW = "under_review"
    CONFIRMED = "confirmed"
    FALSE_POSITIVE = "false_positive"
    RESOLVED = "resolved"


class Finding(BaseModel):

    model_config = ConfigDict(
        extra="forbid",
        str_strip_whitespace=True,
        frozen=True,
    )

    finding_id: str = Field(
        min_length=1,
        max_length=128,
    )

    asset_id: str = Field(
        min_length=1,
        max_length=128,
    )

    title: str = Field(
        min_length=1,
        max_length=200,
    )

    description: str = Field(
        min_length=1,
        max_length=4000,
    )

    severity: FindingSeverity = FindingSeverity.UNASSESSED

    status: FindingStatus = FindingStatus.OBSERVED

    evidence_ids: tuple[str, ...] = Field(min_length=1)

    discovered_at: datetime

    @field_validator("evidence_ids")
    @classmethod
    def validate_evidence_ids(
        cls,
        value: tuple[str, ...],
    ) -> tuple[str, ...]:

        if any(not evidence_id.strip() for evidence_id in value):
            raise ValueError(
                "Evidence IDs cannot be empty"
            )

        if len(value) != len(set(value)):
            raise ValueError(
                "Evidence IDs must be unique"
            )

        return value

    @field_validator("discovered_at")
    @classmethod
    def validate_timezone(cls, value: datetime) -> datetime:

        if value.tzinfo is None or value.utcoffset() is None:
            raise ValueError(
                "discovered_at must include timezone information"
            )

        return value
