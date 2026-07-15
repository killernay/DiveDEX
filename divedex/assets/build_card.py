#!/usr/bin/env python3
"""
DiveDex — render a filled species-card HTML to a shareable image (or a printable PDF).

- Embeds the local photo as a base64 data URI (no hotlink; the card works offline).
- Renders with headless Chromium so the exact design (grid, web fonts, gradients)
  is preserved.
- Output format follows the file extension you ask for:
      out.png / out.jpg  → retina card image, cropped to the card (default, share it)
      out.pdf            → one card on a single A4 page (print it)

Setup:
    python3 -m venv venv && ./venv/bin/pip install -r requirements.txt
    ./venv/bin/python -m playwright install chromium

Usage:
    python build_card.py CARD.html PHOTO.jpg OUT.png
Defaults to the bundled Trapania scurra demo when run with no args.

No Python or no Chromium? Open the filled card HTML in any browser — screenshot it,
or print to PDF. Same card. This script is a convenience, not a dependency.
"""
import base64, mimetypes, re, sys, tempfile
from pathlib import Path

try:
    from playwright.sync_api import sync_playwright
except ImportError:
    sys.exit(
        "playwright not installed — this script is optional.\n"
        "  Fallback: open the filled card HTML in any browser, then screenshot or print.\n"
        "  Or install:  python3 -m venv venv && ./venv/bin/pip install playwright\n"
        "               ./venv/bin/python -m playwright install chromium"
    )

HERE = Path(__file__).parent


def embed_image(html: str, image_path: Path) -> str:
    """Point every card <img> at a base64 data URI of the local file.

    Both the blurred backdrop and the sharp foreground use the same photo, so this
    patches all of them — the card's only <img> tags are the photo; the X logo in the
    footer is an inline <svg>.
    """
    data = base64.b64encode(image_path.read_bytes()).decode()
    mime = mimetypes.guess_type(image_path.name)[0] or "image/jpeg"
    uri = f"data:{mime};base64,{data}"
    return re.sub(r'(<img[^>]*\ssrc=")[^"]*(")', rf'\1{uri}\2', html)


# A4 printable geometry (96 CSS px per inch) — PDF path only.
A4_W_PX = 210 / 25.4 * 96           # 793.7
A4_H_PX = 297 / 25.4 * 96           # 1122.5
MARGIN_PX = 10 / 25.4 * 96          # 10mm margin
CARD_W_PX = A4_W_PX - 2 * MARGIN_PX

PRINT_CSS = f"""
<style>
  @page {{ size: A4; margin: 0; }}
  html, body {{ margin: 0; padding: 0; }}
  .dd-wrap {{ padding: 0 !important; background: #fff !important;
             width: {A4_W_PX:.0f}px; height: {A4_H_PX:.0f}px;
             display: flex; align-items: flex-start; justify-content: center;
             padding-top: {MARGIN_PX:.0f}px !important; }}
  .dd-card {{ max-width: none !important; box-shadow: none !important;
             width: {CARD_W_PX:.0f}px; }}
</style>
"""


def render_png(pg, out: Path):
    """Screenshot just the card. No page geometry to fight — what you see is the file."""
    pg.locator(".dd-card").screenshot(path=str(out))


def render_pdf(pg, out: Path):
    """One card, one A4 page. Shrink to fit if the card is tall; never blow it up."""
    avail = A4_H_PX - 2 * MARGIN_PX
    nat_h = pg.evaluate("document.querySelector('.dd-card').getBoundingClientRect().height")
    scale = min(1.0, avail / nat_h)
    pg.evaluate(f"""() => {{
        const c = document.querySelector('.dd-card');
        c.style.transformOrigin = 'top center';
        c.style.transform = 'scale({scale})';
    }}""")
    pg.wait_for_timeout(120)
    pg.pdf(path=str(out), format="A4", print_background=True,
           margin={"top": "0", "bottom": "0", "left": "0", "right": "0"})


def build(card_html: Path, image_path: Path, out: Path):
    is_pdf = out.suffix.lower() == ".pdf"
    html = embed_image(card_html.read_text(encoding="utf-8"), image_path)
    if is_pdf:
        html = (html.replace("</style>", "</style>" + PRINT_CSS, 1)
                if "</style>" in html else html + PRINT_CSS)

    with tempfile.NamedTemporaryFile("w", suffix=".html", dir=HERE,
                                     delete=False, encoding="utf-8") as f:
        f.write(html)
        tmp = Path(f.name)

    try:
        with sync_playwright() as p:
            b = p.chromium.launch()
            pg = b.new_page(
                viewport={"width": int(A4_W_PX) if is_pdf else 620,
                          "height": int(A4_H_PX) if is_pdf else 900},
                # retina for the shareable image; PDF carries its own vector scale
                device_scale_factor=1 if is_pdf else 2,
            )
            pg.goto(tmp.as_uri(), wait_until="networkidle")
            pg.wait_for_timeout(700)  # let web fonts settle
            (render_pdf if is_pdf else render_png)(pg, out)
            b.close()
    finally:
        tmp.unlink(missing_ok=True)
    print(f"wrote {out}  ({out.stat().st_size // 1024} KB, {out.suffix.lstrip('.').upper()})")


if __name__ == "__main__":
    args = sys.argv[1:]
    card = Path(args[0]) if len(args) > 0 else HERE / "species-card.html"
    img = Path(args[1]) if len(args) > 1 else HERE / "trapania_scurra_picton_ccby.jpg"
    out = Path(args[2]) if len(args) > 2 else HERE / "divedex-card.png"
    build(card, img, out)
