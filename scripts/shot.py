"""Screenshots of the app's page through Home Assistant ingress.

    python shot.py URL SESSION OUTDIR
URL is the ingress URL (http://ha/api/hassio_ingress/TOKEN/), SESSION a
short-lived ingress session from ingress.py session.
"""
import sys
from urllib.parse import urlparse

from playwright.sync_api import sync_playwright

url, session, out = sys.argv[1], sys.argv[2], sys.argv[3]
host = urlparse(url).hostname
with sync_playwright() as p:
    b = p.chromium.launch()
    ctx = b.new_context(viewport={"width": 1200, "height": 720})
    ctx.add_cookies([{"name": "ingress_session", "value": session, "domain": host, "path": "/"}])
    page = ctx.new_page()
    page.goto(url)
    page.wait_for_timeout(2500)
    page.screenshot(path=f"{out}/ha-overview.png")
    for view, name in [("peers", "ha-peers"), ("attach", "ha-attachments"), ("local", "ha-this-machine")]:
        page.click(f'button.nav[data-view="{view}"]')
        page.wait_for_timeout(1200)
        if view == "peers":
            items = page.locator("#peer-list .item")
            if items.count():
                items.first.click()
                page.wait_for_timeout(2000)
        page.screenshot(path=f"{out}/{name}.png")
    b.close()
print("ok")
