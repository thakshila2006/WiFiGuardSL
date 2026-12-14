import unittest
from types import SimpleNamespace
from unittest.mock import patch

from src.wifi_scanner import (
    classify_signal,
    get_scan_report
)


class TestWiFiScanner(unittest.TestCase):

    def test_excellent_signal(self):
        self.assertEqual(classify_signal(-45), "Excellent")

    def test_good_signal(self):
        self.assertEqual(classify_signal(-55), "Good")

    def test_fair_signal(self):
        self.assertEqual(classify_signal(-65), "Fair")

    def test_weak_signal(self):
        self.assertEqual(classify_signal(-94), "Weak")

    def test_unavailable_signal(self):
        self.assertEqual(classify_signal(-127), "Unknown")

    def test_invalid_signal(self):
        self.assertEqual(classify_signal(None), "Unknown")

    @patch("src.wifi_scanner._is_android", return_value=False)
    def test_api_unavailable(self, mock_android):
        report = get_scan_report()

        self.assertEqual(report["status"], "API_UNAVAILABLE")
        self.assertEqual(report["networks"], [])

    @patch("src.wifi_scanner._is_android", return_value=True)
    @patch("src.wifi_scanner.has_wifi_permission", return_value=False)
    def test_permission_denied(self, mock_permission, mock_android):
        report = get_scan_report()

        self.assertEqual(report["status"], "PERMISSION_DENIED")
        self.assertEqual(report["networks"], [])

    @patch("src.wifi_scanner._is_android", return_value=True)
    @patch("src.wifi_scanner.has_wifi_permission", return_value=True)
    @patch("src.wifi_scanner._get_wifi_manager")
    def test_wifi_disabled(
        self, mock_manager, mock_permission, mock_android
    ):
        manager = SimpleNamespace(
            isWifiEnabled=lambda: False
        )
        mock_manager.return_value = manager

        report = get_scan_report()

        self.assertEqual(report["status"], "WIFI_DISABLED")
        self.assertEqual(report["networks"], [])

    @patch("src.wifi_scanner._is_android", return_value=True)
    @patch("src.wifi_scanner.has_wifi_permission", return_value=True)
    @patch("src.wifi_scanner._get_wifi_manager")
    def test_no_results(
        self, mock_manager, mock_permission, mock_android
    ):
        manager = SimpleNamespace(
            isWifiEnabled=lambda: True,
            getScanResults=lambda: []
        )
        mock_manager.return_value = manager

        report = get_scan_report()

        self.assertEqual(report["status"], "NO_RESULTS")
        self.assertEqual(report["networks"], [])

    @patch("src.wifi_scanner._is_android", return_value=True)
    @patch("src.wifi_scanner.has_wifi_permission", return_value=True)
    @patch("src.wifi_scanner._get_wifi_manager")
    def test_results_found(
        self, mock_manager, mock_permission, mock_android
    ):
        network = SimpleNamespace(
            SSID="TestNetwork",
            BSSID="AA:BB:CC:DD:EE:FF",
            level=-55,
            capabilities="[WPA2-PSK-CCMP][ESS]",
            frequency=2412
        )

        manager = SimpleNamespace(
            isWifiEnabled=lambda: True,
            getScanResults=lambda: [network]
        )
        mock_manager.return_value = manager

        report = get_scan_report()

        self.assertEqual(report["status"], "RESULTS_FOUND")
        self.assertEqual(len(report["networks"]), 1)
        self.assertEqual(report["networks"][0]["ssid"], "TestNetwork")
        self.assertEqual(report["networks"][0]["security"], "WPA2")


if __name__ == "__main__":
    unittest.main()
