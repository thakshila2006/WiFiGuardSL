import unittest
from src.wifi_scanner import classify_signal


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


if __name__ == "__main__":
    unittest.main()
