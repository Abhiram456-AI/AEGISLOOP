from aegisloop.config import AppConfig
from aegisloop.logging_config import configure_logging


config = AppConfig.from_env()

logger = configure_logging(config)

logger.debug("This is a DEBUG message")
logger.info("AEGISLOOP application started")
logger.warning("This is a WARNING message")
logger.error("This is an ERROR message")
logger.critical("This is a CRITICAL message")