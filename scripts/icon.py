"""Render the app icon (128x128) and logo (250x100) from the usb-bridge logo
path, with a transparent background.   python icon.py OUTDIR"""
import sys

from playwright.sync_api import sync_playwright

PATH = ("M12 2l3 4h-2v7.2l3-1.7V10h-1V7h4v3h-1v2.6l-5 2.9V18a2.5 2.5 0 11-2 0v-2.1l-5-2.9V10H5V7h4v3H8v1.6l3 1.7V6H9l3-4z")
ICON = f"""<html><body style="margin:0;background:transparent">
<div style="width:128px;height:128px;border-radius:28px;background:#1d4ed8;display:flex;align-items:center;justify-content:center">
<svg viewBox="0 0 24 24" width="92" height="92"><path fill="#ffffff" d="{PATH}"/></svg></div></body></html>"""
LOGO = f"""<html><body style="margin:0;background:transparent">
<div style="width:250px;height:100px;display:flex;align-items:center;gap:10px;font:600 34px system-ui,sans-serif;color:#1d4ed8">
<svg viewBox="0 0 24 24" width="72" height="72"><path fill="#1d4ed8" d="{PATH}"/></svg>usb-bridge</div></body></html>"""

out = sys.argv[1]
with sync_playwright() as p:
    b = p.chromium.launch()
    for html, name, w, h in [(ICON, "icon.png", 128, 128), (LOGO, "logo.png", 250, 100)]:
        page = b.new_page(viewport={"width": w, "height": h})
        page.set_content(html)
        page.screenshot(path=f"{out}/{name}", omit_background=True)
    b.close()
print("ok")
