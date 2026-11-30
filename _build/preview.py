import asyncio, pathlib
from playwright.async_api import async_playwright
SITE = pathlib.Path('..').resolve()
OUT = pathlib.Path('/workspace/tool-results')
async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch()
        for name, w, h, dsf in [('desk', 1440, 900, 1), ('mob', 390, 844, 2)]:
            ctx = await b.new_context(viewport={'width': w, 'height': h}, device_scale_factor=dsf)
            pg = await ctx.new_page()
            await pg.goto((SITE/'index.html').as_uri(), wait_until='load')
            await pg.evaluate("document.fonts.ready")
            await pg.evaluate("Promise.all(Array.from(document.images).map(i=>i.decode().catch(()=>null)))")
            await pg.evaluate("document.querySelectorAll('.reveal').forEach(e=>e.classList.add('in'))")
            await pg.wait_for_timeout(600)
            H = await pg.evaluate("document.body.scrollHeight")
            print(name, 'height', H)
            await pg.set_viewport_size({'width': w, 'height': min(H, 12000)})
            await pg.wait_for_timeout(400)
            await pg.screenshot(path=str(OUT/f'preview_{name}.png'), clip={'x':0,'y':0,'width':w,'height':min(H,12000)})
            await ctx.close()
        await b.close()
asyncio.run(main())
