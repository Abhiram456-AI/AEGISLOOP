
from contextlib import redirect_stdout
from io import StringIO
from pathlib import Path
import sys
import tomllib
import unittest
from unittest.mock import patch, Mock

from main import main


PROJECT_ROOT = Path(__file__).resolve().parents[1]


class MainCliTests(unittest.TestCase):

    def test_version_output_matches_project_metadata(self) -> None:
        project = tomllib.loads(
            (PROJECT_ROOT / "pyproject.toml").read_text(encoding="utf-8")
        )
        output = StringIO()

        with patch.object(sys, "argv", ["aegisloop", "--version"]):
            with patch("main.configure_logging") as mock_logging:
                with patch("main.AppConfig.from_env") as mock_config:
                    with redirect_stdout(output), self.assertRaises(SystemExit) as result:
                        main()

        self.assertEqual(result.exception.code, 0)
        self.assertEqual(
            output.getvalue().strip(),
            f"aegisloop {project['project']['version']}",
        )

        mock_logging.assert_not_called()
        mock_config.assert_not_called()

    def test_normal_startup_initializes_logging(self) -> None:
        logger = Mock()

        with patch.object(sys, "argv", ["aegisloop"]):
            with patch("main.configure_logging", return_value=logger) as mock_logging:
                with redirect_stdout(StringIO()) as output:
                    main()

        mock_logging.assert_called_once()
        logger.info.assert_called_once_with(
            "Application startup initialized"
        )

        self.assertIn(
            "AEGISLOOP foundation ready",
            output.getvalue(),
        )

    def test_invalid_configuration_prevents_startup(self) -> None:
        with patch.object(sys, "argv", ["aegisloop"]):
            with patch(
                "main.AppConfig.from_env",
                side_effect=ValueError("Invalid configuration"),
            ):
                with patch("main.configure_logging") as mock_logging:
                    with redirect_stdout(StringIO()):
                        with self.assertRaises(SystemExit) as result:
                            main()

        self.assertEqual(result.exception.code, 2)
        mock_logging.assert_not_called()

    def test_startup_uses_loaded_configuration(self) -> None:
        logger = Mock()
        config = Mock()

        with patch.object(sys, "argv", ["aegisloop"]):
            with patch(
                "main.AppConfig.from_env",
                return_value=config,
            ) as mock_config:
                with patch(
                    "main.configure_logging",
                    return_value=logger,
                ) as mock_logging:
                    with redirect_stdout(StringIO()):
                        main()

        mock_config.assert_called_once_with()
        mock_logging.assert_called_once_with(config)


if __name__ == "__main__":
    unittest.main()
