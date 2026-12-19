#!/usr/bin/env python3
"""Rend des illustrations SVG en PNG 1600x1000 pour les regarder avant publication.
Usage : python3 agent/illustrations/render.py public/illustrations/<slug>.svg [...]
Écrit /tmp/illustrations/<slug>.png et affiche le poids du SVG et les erreurs éventuelles.
Prérequis : pip install playwright && python3 -m playwright install chromium (si absent)."""
import sys, asyncio, pathlib
from playwright.async_api import async_playwright
OUT = pathlib.Path("/tmp/illustrations"); OUT.mkdir(parents=True, exist_ok=True)
async def main(paths):
    async with async_playwright() as p:
        b = await p.chromium.launch()
        for path in paths:
            src = pathlib.Path(path); svg = src.read_text()
            pg = await b.new_page(viewport={"width": 1600, "height": 1000})
            errs = []; pg.on("console", lambda m: errs.append(m.text) if m.type == "error" else None)
            await pg.set_content(f"<html><body style='margin:0;background:#000'><div style='width:1600px;height:1000px'>{svg}</div></body></html>")
            await pg.wait_for_timeout(600)
            out = OUT / (src.stem + ".png"); await pg.screenshot(path=str(out)); await pg.close()
            print(out, f"{src.stat().st_size/1024:.0f} Ko", "erreurs:", errs or "aucune")
        await b.close()
asyncio.run(main(sys.argv[1:]))
