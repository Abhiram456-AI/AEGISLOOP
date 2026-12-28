from argparse import ArgumentParser
from platform import python_version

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
    print(f"AEGISLOOP foundation ready (Python {python_version()}).")


if __name__ == "__main__":
    main()
