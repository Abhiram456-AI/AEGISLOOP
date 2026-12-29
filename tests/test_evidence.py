
import unittest
from datetime import datetime

from pydantic import ValidationError

from aegisloop.contracts.evidence import Evidence, EvidenceType


class TestEvidence(unittest.TestCase):

    def test_valid_evidence_creation(self):
        evidence = Evidence(
            evidence_id="evidence-001",
            asset_id="asset-001",
            evidence_type="http_response",
            source="Authorised API test",
            observed_at="2026-12-29T10:30:00+05:30",
            collector="Discovery Agent",
            summary="Successful response from test endpoint.",
        )

        self.assertEqual(evidence.evidence_id, "evidence-001")
        self.assertEqual(
            evidence.evidence_type,
            EvidenceType.HTTP_RESPONSE,
        )

    def test_optional_fields_receive_defaults(self):
        evidence = Evidence(
            evidence_id="evidence-002",
            asset_id="asset-001",
            evidence_type="test_result",
            source="Automated test",
            observed_at="2026-12-29T10:30:00+05:30",
            collector="Verification Agent",
            summary="Test completed.",
        )

        self.assertIsNone(evidence.artifact_ref)
        self.assertIsNone(evidence.sha256)

    def test_invalid_evidence_type_is_rejected(self):
        with self.assertRaises(ValidationError):
            Evidence(
                evidence_id="evidence-003",
                asset_id="asset-001",
                evidence_type="unknown",
                source="Test",
                observed_at="2026-12-29T10:30:00+05:30",
                collector="Test Agent",
                summary="Test observation.",
            )

    def test_timezone_naive_timestamp_is_rejected(self):
        with self.assertRaises(ValidationError):
            Evidence(
                evidence_id="evidence-004",
                asset_id="asset-001",
                evidence_type="http_response",
                source="Test",
                observed_at="2026-12-29T10:30:00",
                collector="Discovery Agent",
                summary="Test observation.",
            )

    def test_invalid_sha256_is_rejected(self):
        with self.assertRaises(ValidationError):
            Evidence(
                evidence_id="evidence-005",
                asset_id="asset-001",
                evidence_type="scan_output",
                source="Scanner",
                observed_at="2026-12-29T10:30:00+05:30",
                collector="Discovery Agent",
                summary="Test observation.",
                sha256="invalid_hash",
            )

    def test_sha256_is_normalised_to_lowercase(self):
        evidence = Evidence(
            evidence_id="evidence-006",
            asset_id="asset-001",
            evidence_type="scan_output",
            source="Scanner",
            observed_at="2026-12-29T10:30:00+05:30",
            collector="Discovery Agent",
            summary="Test observation.",
            sha256="A" * 64,
        )

        self.assertEqual(evidence.sha256, "a" * 64)

    def test_evidence_is_immutable(self):
        evidence = Evidence(
            evidence_id="evidence-007",
            asset_id="asset-001",
            evidence_type="http_response",
            source="Test",
            observed_at="2026-12-29T10:30:00+05:30",
            collector="Discovery Agent",
            summary="Test observation.",
        )

        with self.assertRaises(ValidationError):
            evidence.summary = "Modified observation."

    def test_extra_fields_are_rejected(self):
        with self.assertRaises(ValidationError):
            Evidence(
                evidence_id="evidence-008",
                asset_id="asset-001",
                evidence_type="http_response",
                source="Test",
                observed_at="2026-12-29T10:30:00+05:30",
                collector="Discovery Agent",
                summary="Test observation.",
                confidence=0.95,
            )


if __name__ == "__main__":
    unittest.main()
