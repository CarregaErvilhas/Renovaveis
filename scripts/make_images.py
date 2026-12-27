#!/usr/bin/env python3
"""Regenerates the raster images from the mascot (brand/grupo/renovaveis.svg) and site/static/icon.svg:
site/static/og.png (1200x630, link previews), apple-touch-icon.png (180) and favicon.ico (48). Needs Playwright and Pillow, which the build
does not: run it by hand when the mascot or the icon changes, and commit the PNG/ICO:

    CHROMIUM_PATH="/path/to/chrome" uvx --with playwright --with pillow python scripts/make_images.py"""
import base64, io, os, re
from pathlib import Path
from playwright.sync_api import sync_playwright
from PIL import Image

ROOT = Path(__file__).resolve().parent.parent
STATIC = ROOT / "site" / "static"
mascot = (ROOT / "brand" / "grupo" / "renovaveis.svg").read_text(encoding="utf-8")
icon = (STATIC / "icon.svg").read_text(encoding="utf-8")
_, _, vw, vh = map(float, re.search(r'viewBox="([^"]+)"', icon).group(1).split())
font = "data:font/woff2;base64," + base64.b64encode((ROOT / "brand" / "fonts" / "nunito-latin.woff2").read_bytes()).decode()

OG = f"""<style>@font-face{{font-family:N;src:url({font}) format("woff2");font-weight:400 900}}
body{{margin:0;width:1200px;height:630px;background:#fbfaf5;font-family:N;color:#1b2230;position:relative;overflow:hidden}}
.blob{{position:absolute;right:64px;top:76px;width:480px;height:480px;border-radius:50%;background:radial-gradient(circle at 38% 34%,#fbe8c4,#dcebfa 72%)}}
svg{{position:absolute;right:104px;top:62px;width:400px;height:462px}}
h1{{position:absolute;left:80px;top:176px;margin:0;font-size:104px;line-height:1.02;font-weight:900;letter-spacing:-2px}}
p{{position:absolute;left:80px;top:316px;margin:0;font-size:38px;line-height:1.3;width:560px;color:#5c6270;font-weight:600}}
b{{position:absolute;left:80px;top:470px;font-size:30px;font-weight:800;color:#8a5200}}</style>
<div class="blob"></div>{mascot}
<h1>Renováveis</h1><p>Sol, vento e água em Portugal, sem letra pequena.</p><b>renovaveis.net</b>"""

with sync_playwright() as pw:
    b = pw.chromium.launch(executable_path=os.environ.get("CHROMIUM_PATH") or None)
    pg = b.new_page(viewport={"width": 1200, "height": 630})
    pg.set_content(OG); pg.evaluate("document.fonts.ready.then(() => document.fonts.size)"); pg.wait_for_timeout(300)
    pg.screenshot(path=str(STATIC / "og.png"))
    def render(size):
        p = b.new_page(viewport={"width": size, "height": size})
        p.set_content(f'<body style="margin:0;background:#fbfaf5;display:grid;place-items:center;width:{size}px;height:{size}px">'
                      + icon.replace("<svg ", f'<svg width="{int(size*.86*vw/vh)}" height="{int(size*.86)}" ', 1))
        data = p.screenshot(); p.close(); return Image.open(io.BytesIO(data)).convert("RGB")
    render(180).save(STATIC / "apple-touch-icon.png", optimize=True)
    render(96).resize((48, 48), Image.LANCZOS).save(STATIC / "favicon.ico", sizes=[(48, 48)])
    b.close()
print("og.png, apple-touch-icon.png, favicon.ico written to", STATIC)
