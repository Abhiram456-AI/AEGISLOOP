
import unittest

from pydantic import ValidationError

from aegisloop.contracts.asset import Asset, AssetType
from aegisloop.contracts.evidence import Evidence, EvidenceType
from aegisloop.contracts.finding import Finding
from aegisloop.contracts.finding_context import FindingContext


class TestFindingContext(unittest.TestCase):

    def setUp(self):
        self.asset = Asset(
            asset_id="asset-001",
            asset_type=AssetType.API_ENDPOINT,
            name="Customer API",
            target="https://example.test/api/customers",
        )

        self.evidence_1 = Evidence(
            evidence_id="evidence-001",
            asset_id="asset-001",
            evidence_type=EvidenceType.HTTP_RESPONSE,
            source="API test",
            observed_at="2026-12-29T10:00:00+05:30",
            collector="test-runner",
            summary="API returned an unexpected response.",
        )

        self.evidence_2 = Evidence(
            evidence_id="evidence-002",
            asset_id="asset-001",
            evidence_type=EvidenceType.TEST_RESULT,
            source="Security test",
            observed_at="2026-12-29T10:05:00+05:30",
            collector="test-runner",
            summary="Security test requires further investigation.",
        )

        self.finding = Finding(
            finding_id="finding-001",
            asset_id="asset-001",
            title="Potential API security issue",
            description="Further investigation is required.",
            evidence_ids=["evidence-001", "evidence-002"],
            discovered_at="2026-12-29T10:10:00+05:30",
        )

    def test_valid_finding_context(self):
        context = FindingContext(
            asset=self.asset,
            evidence=(self.evidence_1, self.evidence_2),
            finding=self.finding,
        )

        self.assertEqual(context.asset.asset_id, "asset-001")
        self.assertEqual(len(context.evidence), 2)

    def test_finding_with_mismatched_asset_is_rejected(self):
        mismatched_finding = self.finding.model_copy(
            update={"asset_id": "asset-999"}
        )

        with self.assertRaises(ValidationError):
            FindingContext(
                asset=self.asset,
                evidence=(self.evidence_1, self.evidence_2),
                finding=mismatched_finding,
            )

    def test_missing_referenced_evidence_is_rejected(self):
        with self.assertRaises(ValidationError):
            FindingContext(
                asset=self.asset,
                evidence=(self.evidence_1,),
                finding=self.finding,
            )

    def test_evidence_from_different_asset_is_rejected(self):
        mismatched_evidence = self.evidence_2.model_copy(
            update={"asset_id": "asset-999"}
        )

        with self.assertRaises(ValidationError):
            FindingContext(
                asset=self.asset,
                evidence=(self.evidence_1, mismatched_evidence),
                finding=self.finding,
            )

    def test_duplicate_evidence_records_are_rejected(self):
        with self.assertRaises(ValidationError):
            FindingContext(
                asset=self.asset,
                evidence=(self.evidence_1, self.evidence_1),
                finding=self.finding,
            )


if __name__ == "__main__":
    unittest.main()
