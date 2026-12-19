"""Verify the decoded layout's edit/delete hit boxes, independent of APK version."""
from pathlib import Path
import unittest
import xml.etree.ElementTree as ET


class FavoriteTargets(unittest.TestCase):
    def test_touch_areas_preserve_icon_size_and_names(self):
        android = "{http://schemas.android.com/apk/res/android}"
        layout = ET.parse(Path(__file__).resolve().parents[1] / "res/layout/item_site.xml")
        for name, label in (("siteEdit", "edit_site"), ("siteDelete", "delete_site")):
            with self.subTest(name=name):
                button = next(e for e in layout.iter("ImageButton") if e.get(android + "id") == "@id/" + name)
                def dp(key):
                    return float(button.attrib[android + key].removesuffix("dp"))
                self.assertGreaterEqual(dp("layout_width"), 48)
                self.assertGreaterEqual(dp("layout_height"), 48)
                self.assertEqual(dp("layout_width") - 2 * dp("padding"), 20)
                self.assertEqual(button.get(android + "contentDescription"), "@string/" + label)


if __name__ == "__main__":
    unittest.main()
