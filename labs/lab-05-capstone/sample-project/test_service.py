"""Standard-library tests for the capstone sample service."""

import unittest

from service import build_report


class BuildReportTests(unittest.TestCase):
    def test_build_report(self) -> None:
        self.assertEqual(
            build_report([{"name": "alpha", "value": 3}]),
            "Items: alpha\nTotal: 3",
        )


if __name__ == "__main__":
    unittest.main()
