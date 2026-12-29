
import unittest

from pydantic import ValidationError    # pyright: ignore[reportMissingImports]

from aegisloop.contracts.asset import Asset, AssetType


class TestAsset(unittest.TestCase):

    def test_valid_asset_creation(self):
        asset = Asset(
            asset_id="asset-001",
            asset_type="api_endpoint",
            name="Customer API",
            target="https://example.com/api/customers",
        )

        self.assertEqual(asset.asset_id, "asset-001")
        self.assertEqual(asset.asset_type, AssetType.API_ENDPOINT)
        self.assertEqual(asset.name, "Customer API")

    def test_optional_fields_receive_defaults(self):
        asset = Asset(
            asset_id="asset-002",
            asset_type="host",
            name="Test Server",
            target="server.example.com",
        )

        self.assertIsNone(asset.description)
        self.assertEqual(asset.tags, [])

    def test_invalid_asset_type_is_rejected(self):
        with self.assertRaises(ValidationError):
            Asset(
                asset_id="asset-003",
                asset_type="unknown_host",
                name="Unknown Asset",
                target="example.com",
            )

    def test_missing_required_field_is_rejected(self):
        with self.assertRaises(ValidationError):
            Asset(
                asset_id="asset-004",
                asset_type="host",
                name="Test Server",
            )

    def test_extra_fields_are_rejected(self):
        with self.assertRaises(ValidationError):
            Asset(
                asset_id="asset-005",
                asset_type="host",
                name="Test Server",
                target="server.example.com",
                owner="Unknown Owner",
            )

    def test_whitespace_is_stripped(self):
        asset = Asset(
            asset_id=" asset-006 ",
            asset_type="host",
            name=" Test Server ",
            target=" server.example.com ",
        )

        self.assertEqual(asset.asset_id, "asset-006")
        self.assertEqual(asset.name, "Test Server")
        self.assertEqual(asset.target, "server.example.com")

    def test_tags_are_independent_between_instances(self):
        asset_one = Asset(
            asset_id="asset-007",
            asset_type="host",
            name="Server One",
            target="server-one.example.com",
        )

        asset_two = Asset(
            asset_id="asset-008",
            asset_type="host",
            name="Server Two",
            target="server-two.example.com",
        )

        asset_one.tags.append("production")

        self.assertEqual(asset_one.tags, ["production"])
        self.assertEqual(asset_two.tags, [])


if __name__ == "__main__":
    unittest.main()
