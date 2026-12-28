
import unittest

from aegisloop.config import AppConfig, Environment, ExecutionMode


class TestAppConfig(unittest.TestCase):

    def test_default_configuration(self):
        config = AppConfig.from_env({})

        self.assertEqual(config.environment, Environment.DEVELOPMENT)
        self.assertEqual(config.mode, ExecutionMode.OBSERVE)
        self.assertEqual(config.log_level, "INFO")

    def test_environment_override(self):
        config = AppConfig.from_env({
            "AEGISLOOP_ENVIRONMENT": "testing"
        })

        self.assertEqual(config.environment, Environment.TESTING)

    def test_mode_override(self):
        config = AppConfig.from_env({
            "AEGISLOOP_MODE": "PROPOSE"
        })

        self.assertEqual(config.mode, ExecutionMode.PROPOSE)

    def test_log_level_override(self):
        config = AppConfig.from_env({
            "AEGISLOOP_LOG_LEVEL": "DEBUG"
        })

        self.assertEqual(config.log_level, "DEBUG")

    def test_invalid_environment_raises_error(self):
        with self.assertRaises(ValueError):
            AppConfig.from_env({
                "AEGISLOOP_ENVIRONMENT": "invalid"
            })

    def test_invalid_mode_raises_error(self):
        with self.assertRaises(ValueError):
            AppConfig.from_env({
                "AEGISLOOP_MODE": "AUTONOMOUS"
            })

    def test_invalid_log_level_raises_error(self):
        with self.assertRaises(ValueError):
            AppConfig.from_env({
                "AEGISLOOP_LOG_LEVEL": "INVALID"
            })


if __name__ == "__main__":
    unittest.main()
