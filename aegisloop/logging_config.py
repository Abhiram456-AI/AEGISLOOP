
import logging

from aegisloop.config import AppConfig


def configure_logging(config: AppConfig) -> logging.Logger:
    """
    Configure and return the central AEGISLOOP logger.
    """

    logger = logging.getLogger("aegisloop")

    # Set the logging level from application configuration.
    log_level = getattr(logging, config.log_level)
    logger.setLevel(log_level)

    # Prevent duplicate log messages from propagating
    # to the root logger.
    logger.propagate = False

    # Remove existing handlers to avoid duplicate output
    # if logging is configured more than once.
    for handler in logger.handlers[:]:
        logger.removeHandler(handler)
        handler.close()

    # Create a handler that writes logs to the terminal.
    console_handler = logging.StreamHandler()
    console_handler.setLevel(log_level)

    # Define the structure of each log message.
    formatter = logging.Formatter(
        fmt=(
            "%(asctime)s | %(levelname)-8s | "
            "%(name)s | %(message)s"
        ),
        datefmt="%Y-%m-%d %H:%M:%S",
    )

    console_handler.setFormatter(formatter)

    # Attach the handler to the central logger.
    logger.addHandler(console_handler)

    return logger
