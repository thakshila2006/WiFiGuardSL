import unittest

from src.router_checklist import create_checklist


class TestRouterChecklist(unittest.TestCase):

    def test_application_name(self):
        result = create_checklist()
        self.assertEqual(result["application"], "WiFiGuard SL")

    def test_checklist_has_six_items(self):
        result = create_checklist()
        self.assertEqual(len(result["items"]), 6)

    def test_all_items_initially_unchecked(self):
        result = create_checklist()
        for item in result["items"]:
            self.assertEqual(item["status"], "NOT_CHECKED")

    def test_no_automatic_changes(self):
        result = create_checklist()
        self.assertFalse(result["automatic_changes"])


if __name__ == "__main__":
    unittest.main()
