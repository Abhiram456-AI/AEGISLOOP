
from pydantic import BaseModel, ConfigDict, Field, model_validator

from aegisloop.contracts.asset import Asset
from aegisloop.contracts.evidence import Evidence
from aegisloop.contracts.finding import Finding


class FindingContext(BaseModel):
    """Validates the relationships between an asset, evidence and finding."""

    model_config = ConfigDict(extra="forbid")

    asset: Asset
    evidence: tuple[Evidence, ...] = Field(min_length=1)
    finding: Finding

    @model_validator(mode="after")
    def validate_relationships(self):
        # The finding must belong to the supplied asset.
        if self.finding.asset_id != self.asset.asset_id:
            raise ValueError(
                "Finding asset_id does not match the supplied asset"
            )

        # Build an index of evidence records.
        evidence_by_id = {
            item.evidence_id: item for item in self.evidence
        }

        # Evidence records in this context must have unique IDs.
        if len(evidence_by_id) != len(self.evidence):
            raise ValueError(
                "Evidence IDs in the context must be unique"
            )

        # Every evidence reference must resolve to a supplied record.
        for evidence_id in self.finding.evidence_ids:
            if evidence_id not in evidence_by_id:
                raise ValueError(
                    f"Referenced evidence does not exist: {evidence_id}"
                )

            # Supporting evidence must belong to the same asset.
            if evidence_by_id[evidence_id].asset_id != self.asset.asset_id:
                raise ValueError(
                    f"Evidence belongs to a different asset: {evidence_id}"
                )

        return self
