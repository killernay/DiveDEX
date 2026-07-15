#!/usr/bin/env python3
"""
DiveDex — render a filled species-card HTML to a self-contained PDF.

OPTIONAL CONVENIENCE. The HTML card is the real deliverable — open it in any
browser and print to PDF (Cmd/Ctrl+P) for the same result with nothing installed.
Use this script when you want it automated locally.

- Embeds the local photo as a base64 data URI (no hotlink; PDF works offline).
- Renders with headless Chromium so the exact design (grid, web fonts,
  gradients) is preserved.
- Produces ONE card on a single A4 page.

Setup:
    python -m venv venv && ./venv/bin/pip install playwright
    ./venv/bin/python -m playwright install chromium

Usage:
    python build_pdf.py CARD.html IMAGE.jpg OUT.pdf
Defaults to the bundled Trapania scurra demo when run with no args.
"""
import base64, mimetypes, re, sys, tempfile, os
from pathlib import Path

try:
    from playwright.sync_api import sync_playwright
except ImportError:
    sys.exit(
        "playwright not installed — this script is optional.\n"
        "  Fallback: open the filled card HTML in any browser and print to PDF.\n"
        "  Or install:  python -m venv venv && ./venv/bin/pip install playwright\n"
        "               ./venv/bin/python -m playwright install chromium"
    )

HERE = Path(__file__).parent

def embed_image(html: str, image_path: Path) -> str:
    """Swap the <img src="..."> for a base64 data URI of the local file."""
    data = base64.b64encode(image_path.read_bytes()).decode()
    mime = mimetypes.guess_type(image_path.name)[0] or "image/jpeg"
    uri = f"data:{mime};base64,{data}"
    # Replace the first <img ... src="..."> value inside the media figure.
    return re.sub(r'(<img[^>]*\ssrc=")[^"]*(")', rf'\1{uri}\2', html, count=1)

# A4 printable geometry (96 CSS px per inch)
A4_W_PX = 210 / 25.4 * 96          # 793.7
A4_H_PX = 297 / 25.4 * 96          # 1122.5
MARGIN_PX = 10 / 25.4 * 96         # 10mm margin
CARD_W_PX = A4_W_PX - 2 * MARGIN_PX # card content width

PRINT_CSS = f"""
<style>
  @page {{ size: A4; margin: 0; }}
  html, body {{ margin: 0; padding: 0; }}
  .dd-wrap {{ padding: 0 !important; background: #fff !important;
             width: {A4_W_PX:.0f}px; height: {A4_H_PX:.0f}px;
             display: flex; align-items: stretch; justify-content: center; }}
  .dd-card {{ max-width: none !important; box-shadow: none !important;
             width: {CARD_W_PX:.0f}px; display: flex; flex-direction: column; }}
</style>
"""

def build(card_html: Path, image_path: Path, out_pdf: Path):
    html = card_html.read_text(encoding="utf-8")
    html = embed_image(html, image_path)
    html = html.replace("</style>", "</style>" + PRINT_CSS, 1) if "</style>" in html else html + PRINT_CSS

    with tempfile.NamedTemporaryFile("w", suffix=".html", dir=HERE, delete=False, encoding="utf-8") as f:
        f.write(html); tmp = Path(f.name)

    try:
        with sync_playwright() as p:
            b = p.chromium.launch()
            pg = b.new_page(viewport={"width": int(A4_W_PX), "height": int(A4_H_PX)})
            pg.goto(tmp.as_uri(), wait_until="networkidle")
            pg.wait_for_timeout(700)  # let web fonts settle
            # Un-stretch the card BEFORE measuring: .dd-wrap is a stretch flexbox, so a
            # card measured while stretched reports the page height, not its own.
            pg.evaluate(f"""() => {{
                const w = document.querySelector('.dd-wrap');
                w.style.paddingTop = '{MARGIN_PX:.0f}px';
                w.style.alignItems = 'flex-start';
            }}""")
            pg.wait_for_timeout(60)
            avail = A4_H_PX - 2 * MARGIN_PX
            nat_h = pg.evaluate("document.querySelector('.dd-card').getBoundingClientRect().height")
            # Only shrink to fit; never blow a short card up to fill the page.
            scale = min(1.0, avail / nat_h)
            pg.evaluate(f"""() => {{
                const c = document.querySelector('.dd-card');
                c.style.transformOrigin = 'top center';
                c.style.transform = 'scale({scale})';
            }}""")
            pg.wait_for_timeout(120)
            pg.pdf(path=str(out_pdf), format="A4", print_background=True,
                   margin={"top":"0","bottom":"0","left":"0","right":"0"})
            b.close()
    finally:
        tmp.unlink(missing_ok=True)
    print(f"wrote {out_pdf}  ({out_pdf.stat().st_size//1024} KB, A4, card scale {scale:.2f})")

if __name__ == "__main__":
    args = sys.argv[1:]
    card = Path(args[0]) if len(args) > 0 else HERE / "species-card.html"
    img  = Path(args[1]) if len(args) > 1 else HERE / "trapania_scurra_picton_ccby.jpg"
    out  = Path(args[2]) if len(args) > 2 else HERE / "divedex-card.pdf"
    build(card, img, out)
