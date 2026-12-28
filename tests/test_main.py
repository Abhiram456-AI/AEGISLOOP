from contextlib import redirect_stdout
from io import StringIO
from pathlib import Path
import sys
import tomllib
import unittest
from unittest.mock import patch

from main import main


PROJECT_ROOT = Path(__file__).resolve().parents[1]


class MainCliTests(unittest.TestCase):
    def test_version_output_matches_project_metadata(self) -> None:
        project = tomllib.loads(
            (PROJECT_ROOT / "pyproject.toml").read_text(encoding="utf-8")
        )
        output = StringIO()

        with patch.object(sys, "argv", ["aegisloop", "--version"]):
            with redirect_stdout(output), self.assertRaises(SystemExit) as result:
                main()

        self.assertEqual(result.exception.code, 0)
        self.assertEqual(
            output.getvalue().strip(),
            f"aegisloop {project['project']['version']}",
        )


if __name__ == "__main__":
    unittest.main()
