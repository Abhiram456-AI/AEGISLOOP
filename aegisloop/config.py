
import os
from collections.abc import Mapping
from dataclasses import dataclass
from enum import Enum


class Environment(str, Enum):
    DEVELOPMENT = "development"
    TESTING = "testing"
    PRODUCTION = "production"


class ExecutionMode(str, Enum):
    OBSERVE = "OBSERVE"
    PROPOSE = "PROPOSE"
    VERIFY = "VERIFY"


@dataclass(frozen=True)
class AppConfig:
    environment: Environment
    mode: ExecutionMode
    log_level: str

    @classmethod
    def from_env(
        cls,
        environ: Mapping[str, str] | None = None,
    ) -> "AppConfig":
        env = os.environ if environ is None else environ

        environment_value = env.get(
            "AEGISLOOP_ENVIRONMENT", "development"
        ).strip().lower()

        mode_value = env.get(
            "AEGISLOOP_MODE", "OBSERVE"
        ).strip().upper()

        log_level_value = env.get(
            "AEGISLOOP_LOG_LEVEL", "INFO"
        ).strip().upper()

        try:
            environment = Environment(environment_value)
        except ValueError:
            raise ValueError(
                f"Invalid AEGISLOOP_ENVIRONMENT: {environment_value}"
            ) from None

        try:
            mode = ExecutionMode(mode_value)
        except ValueError:
            raise ValueError(
                f"Invalid AEGISLOOP_MODE: {mode_value}"
            ) from None

        valid_log_levels = {
            "DEBUG", "INFO", "WARNING", "ERROR", "CRITICAL"
        }

        if log_level_value not in valid_log_levels:
            raise ValueError(
                f"Invalid AEGISLOOP_LOG_LEVEL: {log_level_value}"
            )

        return cls(
            environment=environment,
            mode=mode,
            log_level=log_level_value,
        )
