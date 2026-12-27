import asyncio
from playwright.async_api import async_playwright
BASE="https://coleslaw510.github.io/dragon-city-remake/"
async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path="/usr/bin/chromium", args=["--no-sandbox"])
        pg = await b.new_page(viewport={"width":940,"height":1000}, device_scale_factor=2)
        errs=[]; pg.on("pageerror", lambda e: errs.append(str(e)))
        await pg.goto(BASE+"rig.html", wait_until="load"); await pg.wait_for_timeout(1600)
        await pg.screenshot(path="/home/ubuntu/live_rig.png", full_page=True)
        bands = await pg.evaluate("[...document.querySelectorAll('.rig .band img')].filter(i=>i.naturalWidth>0).length")
        rigs = await pg.evaluate("document.querySelectorAll('.rig').length")
        m1 = await pg.evaluate("getComputedStyle(document.querySelector('#cmpB .b-head')).transform")
        await pg.wait_for_timeout(300)
        m2 = await pg.evaluate("getComputedStyle(document.querySelector('#cmpB .b-head')).transform")
        await pg.click("[data-clip='cheer']"); await pg.wait_for_timeout(300)
        await pg.screenshot(path="/home/ubuntu/live_rig_cheer.png", full_page=True)
        print("errors", errs, "rigs", rigs, "bands loaded", bands)
        print("head t0", m1); print("head t1", m2)
        pg2 = await b.new_page(viewport={"width":844,"height":390}, device_scale_factor=2)
        await pg2.goto(BASE, wait_until="load"); await pg2.wait_for_timeout(1500)
        await pg2.screenshot(path="/home/ubuntu/live_island2.png")
        await b.close()
asyncio.run(main())
