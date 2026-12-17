# Capture une image fixe kali (1080 × 1350) depuis sa page HTML.
# python3 capture.py <page.html> <logo.svg> <sortie.png>
# {{LOGO}} dans la page se remplace par le contenu du logo (marque/logo-kali/svg/kali-logo.svg du dépôt kali-sales/project).
import asyncio, sys, os, tempfile
from playwright.async_api import async_playwright
page, logo, sortie = sys.argv[1:4]
html = open(page, encoding='utf-8').read().replace('{{LOGO}}', open(logo, encoding='utf-8').read().replace('<svg ', '<svg class="logo" ', 1))
tmp = os.path.join(os.path.dirname(os.path.abspath(page)), '.capture-' + os.path.basename(page))
open(tmp, 'w', encoding='utf-8').write(html)
async def main():
  async with async_playwright() as p:
    b = await p.chromium.launch()
    pg = await b.new_page(viewport={'width': 1080, 'height': 1350})
    errs = []; pg.on('pageerror', lambda e: errs.append(str(e)))
    await pg.goto('file://' + tmp)
    await pg.evaluate('document.fonts.ready')
    await pg.wait_for_timeout(300)
    deborde = await pg.evaluate('document.documentElement.scrollHeight > 1350 || document.documentElement.scrollWidth > 1080')
    await pg.screenshot(path=sortie)
    await b.close()
    print('erreurs', errs, 'deborde', deborde)
try: asyncio.run(main())
finally: os.remove(tmp)
