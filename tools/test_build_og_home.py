"""The preview card must carry the home page's current headline and only point at images that exist."""
import importlib.util
import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
spec = importlib.util.spec_from_file_location("og", ROOT / "tools" / "build_og_home.py")
og = importlib.util.module_from_spec(spec)
spec.loader.exec_module(og)


class TestOgCard(unittest.TestCase):
    def test_headline_matches_home_page(self):
        h1 = re.search(r"<h1>(.*?)</h1>", (ROOT / "index.html").read_text(), re.S).group(1)
        self.assertIn(og.CARD["h1"], h1)
        self.assertIn(og.CARD["h1_em"], h1)

    def test_tile_images_exist(self):
        for src, _, _ in og.CARD["tiles"]:
            self.assertTrue((ROOT / src).exists(), src)


if __name__ == "__main__":
    unittest.main()
