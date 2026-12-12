import unittest

from src.security_audit import audit_network, create_audit


class TestSecurityAudit(unittest.TestCase):

    def test_weak_signal(self):
        result = audit_network({"rssi": -85})
        self.assertTrue(
            any(f["finding"] == "Weak Wi-Fi signal"
                for f in result["findings"])
        )

    def test_unknown_encryption(self):
        result = audit_network({"rssi": -60})
        self.assertEqual(result["security_status"], "UNKNOWN")

    def test_unavailable_signal(self):
        result = audit_network({"rssi": -127})
        self.assertTrue(
            any(f["finding"] == "Signal information unavailable"
                for f in result["findings"])
        )

    def test_strong_signal(self):
        result = audit_network({"rssi": -45, "security": "WPA2"})
        self.assertFalse(
            any(f["severity"] == "WARNING"
                for f in result["findings"])
        )

    def test_audit_report(self):
        result = create_audit([{"ssid": "Test", "rssi": -85}])
        self.assertEqual(result["network_count"], 1)
        self.assertEqual(len(result["results"]), 1)


if __name__ == "__main__":
    unittest.main()
