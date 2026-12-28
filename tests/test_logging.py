
import io
import logging
import unittest
from contextlib import redirect_stderr

from aegisloop.config import AppConfig
from aegisloop.logging_config import configure_logging


class TestLogging(unittest.TestCase):

    def setUp(self):
        self.logger = logging.getLogger("aegisloop")

        # Start each test without existing handlers.
        for handler in self.logger.handlers[:]:
            self.logger.removeHandler(handler)
            handler.close()

    def tearDown(self):
        # Clean up handlers after each test.
        for handler in self.logger.handlers[:]:
            self.logger.removeHandler(handler)
            handler.close()

    def test_logger_is_created(self):
        config = AppConfig.from_env({})

        with redirect_stderr(io.StringIO()):
            logger = configure_logging(config)

        self.assertEqual(logger.name, "aegisloop")

    def test_logging_level_is_configured(self):
        config = AppConfig.from_env({
            "AEGISLOOP_LOG_LEVEL": "DEBUG"
        })

        with redirect_stderr(io.StringIO()):
            logger = configure_logging(config)

        self.assertEqual(logger.level, logging.DEBUG)

    def test_messages_below_threshold_are_filtered(self):
        config = AppConfig.from_env({
            "AEGISLOOP_LOG_LEVEL": "WARNING"
        })

        output = io.StringIO()

        with redirect_stderr(output):
            logger = configure_logging(config)

            logger.info("This should not appear")
            logger.warning("This warning should appear")

        log_output = output.getvalue()

        self.assertNotIn("This should not appear", log_output)
        self.assertIn("This warning should appear", log_output)

    def test_log_format_contains_required_fields(self):
        config = AppConfig.from_env({})
        output = io.StringIO()

        with redirect_stderr(output):
            logger = configure_logging(config)
            logger.info("Format verification")

        log_output = output.getvalue()

        self.assertIn("INFO", log_output)
        self.assertIn("aegisloop", log_output)
        self.assertIn("Format verification", log_output)

    def test_reconfiguration_does_not_duplicate_messages(self):
        config = AppConfig.from_env({})
        output = io.StringIO()

        with redirect_stderr(output):
            logger = configure_logging(config)
            configure_logging(config)

            logger.info("Single output expected")

        log_output = output.getvalue()

        self.assertEqual(
            log_output.count("Single output expected"),
            1
        )


if __name__ == "__main__":
    unittest.main()
