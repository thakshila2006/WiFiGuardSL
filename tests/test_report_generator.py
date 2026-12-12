import json
import unittest
from pathlib import Path
from unittest.mock import patch

from src.report_generator import generate_report


class TestReportGenerator(unittest.TestCase):

    @patch("src.report_generator.create_report")
    @patch("src.report_generator.create_audit")
    def test_generate_report(self, mock_audit, mock_scan):
        mock_scan.return_value = {
            "networks": [{"ssid": "Test-WiFi", "rssi": -60}],
            "network_count": 1
        }

        mock_audit.return_value = {
            "network_count": 1,
            "results": [{"ssid": "Test-WiFi"}]
        }

        path = generate_report()

        self.assertTrue(path.exists())

        data = json.loads(path.read_text(encoding="utf-8"))

        self.assertEqual(data["application"], "WiFiGuard SL")
        self.assertIn("scan", data)
        self.assertIn("security_audit", data)
        self.assertEqual(data["scan"]["network_count"], 1)

        path.unlink()


if __name__ == "__main__":
    unittest.main()
