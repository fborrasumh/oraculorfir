#!/usr/bin/env python3
"""Hace flyer/oraculorfir_flyer.png (1240×1754, A4 a 150 ppp) y flyer/oraculorfir_flyer.pdf con Chromium (Playwright).
Uso: python3 -m http.server 8765 (en la raíz) y luego python3 scripts/flyer_render.py"""
import asyncio, pathlib
from playwright.async_api import async_playwright
R = pathlib.Path(__file__).resolve().parent.parent
async def main():
    async with async_playwright() as pw:
        b = await pw.chromium.launch(); p = await (await b.new_context(viewport={'width': 1000, 'height': 1300}, device_scale_factor=1240 / (210 * 96 / 25.4))).new_page()
        await p.goto('http://localhost:8765/flyer/'); await p.evaluate('document.fonts.ready'); await p.wait_for_timeout(400)
        await p.locator('#hoja').screenshot(path=str(R / 'flyer' / 'oraculorfir_flyer.png'))
        await p.pdf(path=str(R / 'flyer' / 'oraculorfir_flyer.pdf'), format='A4', print_background=True, margin={'top': '0', 'bottom': '0', 'left': '0', 'right': '0'})
        await b.close()
asyncio.run(main())
