
from argparse import ArgumentParser
from platform import python_version

from aegisloop.config import AppConfig
from aegisloop.logging_config import configure_logging


VERSION = "0.1.0"


def main() -> None:
    parser = ArgumentParser(
        prog="aegisloop",
        description="Local-first AI security tooling.",
    )

    parser.add_argument(
        "--version",
        action="version",
        version=f"%(prog)s {VERSION}",
    )

    parser.parse_args()

    # Load application configuration.
    try:
        config = AppConfig.from_env()
    except ValueError as error:
        parser.error(str(error))

    # Initialize central logging.
    logger = configure_logging(config)

    # Record application startup.
    logger.info("Application startup initialized")

    print(
        f"AEGISLOOP foundation ready (Python {python_version()})."
    )


if __name__ == "__main__":
    main()
