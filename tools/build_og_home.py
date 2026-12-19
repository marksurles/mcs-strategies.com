# /// script
# dependencies = ["playwright==1.65.1", "pillow"]
# ///
"""Render assets/og-home.jpg, the 1200x630 link-preview card for the home page.

Why: the card has to repeat the home page's headline and tile names, and it went stale once when the headline
changed and nobody remembered how it was made. The text lives in CARD below; keep it in step with index.html's
<h1>, lede and tile titles, then rerun. Uses WebKit so the system font matches what Safari and iMessage show.
Usage: uv run tools/build_og_home.py
"""
import asyncio
import io
from pathlib import Path


ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "assets" / "og-home.jpg"

CARD = {
    "kicker": "MCS Strategies, LLC · Mark Surles, Ph.D.",
    "h1": "Your company uses AI.",
    "h1_em": "Your products don't, yet.",
    "sub": "AI strategy for companies with products · 18 years as a software CEO",
    "tiles": [
        ("assets/courses/hero-poster.jpg", "AI production line", "center"),
        ("assets/sculpt/hero-loop-poster.jpg", "Voice and agent control", "center"),
        ("assets/answer-reel/answer-poster.jpg", "Content that answers", "center"),
        ("assets/pillsheet/hero-loop-poster.jpg", "Vision AI, made safe", "top"),
    ],
}


def page_html() -> str:
    tiles = "".join(
        f'<div class="t"><div class="img" style="background-image:url(\'{(ROOT / src).as_uri()}\');'
        f'background-position:center {pos}"></div><b>{label}</b></div>'
        for src, label, pos in CARD["tiles"]
    )
    return f"""<!doctype html><html><head><meta charset="utf-8"><style>
body{{margin:0;width:1200px;height:630px;background:#0E3A58;color:#fff;overflow:hidden;
  font-family:-apple-system,"SF Pro Display","Helvetica Neue",Arial,sans-serif;position:relative}}
.k{{position:absolute;left:56px;top:48px;font-weight:700;font-size:21px;line-height:1;letter-spacing:.12em;text-transform:uppercase;color:#E07A3D}}
h1{{position:absolute;left:56px;top:88px;margin:0;font-weight:800;font-size:62px;line-height:1.04;letter-spacing:-.02em}}
h1 em{{font-style:normal;color:#E07A3D;display:block}}
.s{{position:absolute;left:56px;top:236px;font-size:25px;color:#C9D6E2}}
.row{{position:absolute;left:56px;right:56px;top:300px;display:grid;grid-template-columns:repeat(4,1fr);gap:18px}}
.t{{background:#1C4C6E;border-radius:12px;overflow:hidden;height:270px}}
.img{{height:168px;background-size:cover}}
.t b{{display:block;padding:16px 18px;font-size:25px;line-height:1.2;font-weight:700}}
.bar{{position:absolute;left:0;right:0;bottom:0;height:10px;background:linear-gradient(90deg,#C45C26 0 34%,#14537E 34% 100%)}}
</style></head><body><div class="k">{CARD["kicker"]}</div>
<h1>{CARD["h1"]}<em>{CARD["h1_em"]}</em></h1><div class="s">{CARD["sub"]}</div>
<div class="row">{tiles}</div><div class="bar"></div></body></html>"""


async def main() -> None:
    from playwright.async_api import async_playwright  # noqa: PLC0415  (lazy so tests run without it)

    async with async_playwright() as p:
        browser = await p.webkit.launch()
        page = await browser.new_page(viewport={"width": 1200, "height": 630})
        tmp = ROOT / "tools" / ".og-home.html"
        tmp.write_text(page_html())
        try:
            await page.goto(tmp.as_uri())
            png = await page.screenshot(type="png")
        finally:
            tmp.unlink(missing_ok=True)
            await browser.close()
    from PIL import Image  # noqa: PLC0415  (Pillow is only needed for the JPEG step)

    Image.open(io.BytesIO(png)).convert("RGB").save(OUT, "JPEG", quality=88, optimize=True)
    print(f"wrote {OUT.relative_to(ROOT)}")


if __name__ == "__main__":
    asyncio.run(main())
