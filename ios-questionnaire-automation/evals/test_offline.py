import sys
import unittest
from pathlib import Path
from unittest.mock import patch

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "scripts"))


class Offline(unittest.TestCase):
    def test_host_probe_does_not_need_a_phone(self):
        from diagnose import inventory
        with patch("shutil.which", side_effect=lambda x: "/fake" if x == "xcrun" else None):
            state = inventory()
        self.assertTrue(state["xcrun"])
        self.assertFalse(state["appium"])
        self.assertTrue(all(type(v) is bool for v in state.values()))

    def test_observation(self):
        from observe import inspect_page
        xml = (HERE / "page.xml").read_text()
        button = '<XCUIElementTypeButton visible="true" enabled="true" label="满意"/>'
        for source, stem, expected in [
            (xml, "服务清楚吗？", "candidate"),
            (xml, "服务方便吗？", "reobserve"),
            (xml.replace(button, button * 2), "服务清楚吗？", "reobserve"),
            (xml.replace('enabled="true"', 'enabled="false"'), "服务清楚吗？", "reobserve"),
            (xml.replace('visible="true"', 'visible="false"'), "服务清楚吗？", "reobserve"),
            (xml.replace('visible="true"', ''), "服务清楚吗？", "reobserve"),
        ]:
            with self.subTest(expected=expected, stem=stem):
                self.assertEqual(inspect_page(source, stem, "满意"), expected)

    def test_review_flags(self):
        from observe import flags
        self.assertIn("absolute", flags("我从不遇到任何问题"))
        self.assertIn("instruction", flags("本题请选择中立"))
        self.assertIn("review meaning", flags("The instructions were clear."))

    def test_busy_recovery(self):
        from observe import busy_step
        self.assertEqual(busy_step(0, pending_write=False), "read again")
        self.assertEqual(busy_step(2, pending_write=False), "stop")
        self.assertEqual(busy_step(0, pending_write=True), "verify only")

    def test_labels_in_different_views(self):
        from observe import inspect_page
        xml = (HERE / "page.xml").read_text().replace(
            'label="服务清楚吗？"/>', 'label="服务清楚吗？"/></XCUIElementTypeWebView>'
            '<XCUIElementTypeWebView visible="true">')
        self.assertEqual(inspect_page(xml, "服务清楚吗？", "满意"), "reobserve")
