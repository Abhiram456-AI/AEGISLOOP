
import unittest

from pydantic import ValidationError

from aegisloop.contracts.finding import (
    Finding,
    FindingSeverity,
    FindingStatus,
)


class TestFinding(unittest.TestCase):

    def create_valid_finding(self):
        return Finding(
            finding_id="finding-001",
            asset_id="asset-001",
            title="Potential unauthenticated API access",
            description="Further investigation is required.",
            evidence_ids=["evidence-001", "evidence-002"],
            discovered_at="2026-12-29T11:00:00+05:30",
        )

    def test_valid_finding_creation(self):
        finding = self.create_valid_finding()

        self.assertEqual(finding.finding_id, "finding-001")
        self.assertEqual(finding.asset_id, "asset-001")
        self.assertEqual(finding.status, FindingStatus.OBSERVED)

    def test_default_severity_and_status(self):
        finding = self.create_valid_finding()

        self.assertEqual(
            finding.severity,
            FindingSeverity.UNASSESSED,
        )
        self.assertEqual(
            finding.status,
            FindingStatus.OBSERVED,
        )

    def test_invalid_severity_is_rejected(self):
        with self.assertRaises(ValidationError):
            Finding(
                finding_id="finding-002",
                asset_id="asset-001",
                title="Test finding",
                description="Test description.",
                severity="extreme",
                evidence_ids=["evidence-001"],
                discovered_at="2026-12-29T11:00:00+05:30",
            )

    def test_duplicate_evidence_ids_are_rejected(self):
        with self.assertRaises(ValidationError):
            Finding(
                finding_id="finding-003",
                asset_id="asset-001",
                title="Test finding",
                description="Test description.",
                evidence_ids=[
                    "evidence-001",
                    "evidence-001",
                ],
                discovered_at="2026-12-29T11:00:00+05:30",
            )

    def test_empty_evidence_ids_are_rejected(self):
        with self.assertRaises(ValidationError):
            Finding(
                finding_id="finding-004",
                asset_id="asset-001",
                title="Test finding",
                description="Test description.",
                evidence_ids=[],
                discovered_at="2026-12-29T11:00:00+05:30",
            )

    def test_timezone_naive_timestamp_is_rejected(self):
        with self.assertRaises(ValidationError):
            Finding(
                finding_id="finding-005",
                asset_id="asset-001",
                title="Test finding",
                description="Test description.",
                evidence_ids=["evidence-001"],
                discovered_at="2026-12-29T11:00:00",
            )

    def test_finding_is_immutable(self):
        finding = self.create_valid_finding()

        with self.assertRaises(ValidationError):
            finding.title = "Modified finding"

    def test_extra_fields_are_rejected(self):
        with self.assertRaises(ValidationError):
            Finding(
                finding_id="finding-006",
                asset_id="asset-001",
                title="Test finding",
                description="Test description.",
                evidence_ids=["evidence-001"],
                discovered_at="2026-12-29T11:00:00+05:30",
                confidence=0.95,
            )


if __name__ == "__main__":
    unittest.main()
