"""Small service used by the HackShack custom-agent capstone."""

from service import build_report


def main() -> None:
    """Print a human-readable report."""
    print(build_report([{"name": "alpha", "value": 3}, {"name": "beta", "value": 5}]))


if __name__ == "__main__":
    main()
