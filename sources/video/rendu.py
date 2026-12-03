import asyncio, sys, subprocess
from playwright.async_api import async_playwright
mode = sys.argv[1]  # apercu | film
fmt = sys.argv[2]   # h | v
W,H = (1920,1080) if fmt=='h' else (1080,1920)
DUR = 23.5
async def main():
  async with async_playwright() as p:
    b = await p.chromium.launch()
    pg = await b.new_page(viewport={'width':W,'height':H})
    errs=[]; pg.on('pageerror', lambda e: errs.append(str(e)))
    await pg.goto('http://localhost:8766/src/anim.html')
    if fmt=='v': await pg.evaluate("document.body.classList.add('v')")
    await pg.wait_for_function("document.querySelector('#logo svg') && document.fonts.status==='loaded'")
    await pg.wait_for_timeout(300)
    if mode=='apercu':
      for t in [float(x) for x in sys.argv[3].split(',')]:
        await pg.evaluate(f"render({t})")
        await pg.screenshot(path=f'apercu/{fmt}_{t:05.2f}.jpg', type='jpeg', quality=85)
    else:
      out = f'kali-nuit-{"paysage" if fmt=="h" else "vertical"}.tmp.mp4'
      ff = subprocess.Popen(['ffmpeg','-y','-v','error','-f','image2pipe','-framerate','30','-i','-','-c:v','libx264','-crf','18','-preset','veryfast','-pix_fmt','yuv420p','-movflags','+faststart',out], stdin=subprocess.PIPE)
      n = int(DUR*30)
      for i in range(n):
        await pg.evaluate(f"render({i/30})")
        ff.stdin.write(await pg.screenshot(type='jpeg', quality=92))
      ff.stdin.close(); rc = ff.wait()
      print('ffmpeg', rc)
    print('erreurs', errs)
    await b.close()
asyncio.run(main())
