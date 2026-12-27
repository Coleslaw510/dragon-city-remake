import asyncio
from playwright.async_api import async_playwright
BASE="https://coleslaw510.github.io/dragon-city-remake/"
async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path="/usr/bin/chromium", args=["--no-sandbox"])
        pg = await b.new_page(viewport={"width":844,"height":390}, device_scale_factor=2)
        errs=[]; pg.on("pageerror", lambda e: errs.append(str(e)))
        await pg.goto(BASE, wait_until="load"); await pg.wait_for_timeout(1800)
        await pg.screenshot(path="/home/ubuntu/live_island.png")
        dragons = await pg.evaluate("document.querySelectorAll('.drag img').length")
        imgs = await pg.evaluate("[...document.querySelectorAll('.drag img')].filter(i=>i.naturalWidth>0).length")
        pg2 = await b.new_page(viewport={"width":900,"height":760}, device_scale_factor=2)
        await pg2.goto(BASE+"lab.html", wait_until="load"); await pg2.wait_for_timeout(1200)
        await pg2.screenshot(path="/home/ubuntu/live_lab.png")
        print("errors", errs, "dragons", dragons, "loaded", imgs)
        await b.close()
asyncio.run(main())
