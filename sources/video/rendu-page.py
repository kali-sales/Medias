# Rend une page animée (render(t)) en MP4 30 i/s, ou en aperçus JPEG.
# python3 rendu.py <page.html> <h|v> <durée> film <sortie.mp4>
# python3 rendu.py <page.html> <h|v> <durée> apercu <t1,t2,...>
import asyncio, sys, subprocess, http.server, threading, functools, os
from playwright.async_api import async_playwright
page, fmt, DUR, mode = sys.argv[1], sys.argv[2], float(sys.argv[3]), sys.argv[4]
W,H = (1920,1080) if fmt=='h' else (1080,1920)
racine = os.path.dirname(os.path.dirname(os.path.abspath(page)))
srv = http.server.ThreadingHTTPServer(('127.0.0.1',0), functools.partial(http.server.SimpleHTTPRequestHandler, directory=racine, ))
srv.RequestHandlerClass.log_message = lambda *a: None
threading.Thread(target=srv.serve_forever, daemon=True).start()
url = f'http://127.0.0.1:{srv.server_address[1]}/{os.path.relpath(os.path.abspath(page), racine)}'
async def main():
  async with async_playwright() as p:
    b = await p.chromium.launch()
    pg = await b.new_page(viewport={'width':W,'height':H})
    errs=[]; pg.on('pageerror', lambda e: errs.append(str(e)))
    await pg.goto(url)
    if fmt=='v': await pg.evaluate("document.body.classList.add('v')")
    await pg.wait_for_function("document.querySelector('#logo svg') && document.fonts.status==='loaded' && !document.querySelector('[data-ia]:empty')")
    await pg.evaluate("document.fonts.ready"); await pg.wait_for_timeout(300)
    if mode=='apercu':
      os.makedirs('apercu', exist_ok=True)
      for t in [float(x) for x in sys.argv[5].split(',')]:
        await pg.evaluate(f"render({t})")
        await pg.screenshot(path=f'apercu/{os.path.basename(page)[:-5]}_{fmt}_{t:05.2f}.jpg', type='jpeg', quality=85)
    else:
      out = sys.argv[5]
      ff = subprocess.Popen(['ffmpeg','-y','-v','error','-f','image2pipe','-framerate','30','-i','-','-c:v','libx264','-crf','18','-preset','veryfast','-pix_fmt','yuv420p','-movflags','+faststart',out], stdin=subprocess.PIPE)
      for i in range(int(round(DUR*30))):
        await pg.evaluate(f"render({i/30})")
        ff.stdin.write(await pg.screenshot(type='jpeg', quality=92))
      ff.stdin.close(); print('ffmpeg', ff.wait())
    print('erreurs', errs)
    await b.close()
asyncio.run(main())
