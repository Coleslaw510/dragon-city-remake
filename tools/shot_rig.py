import asyncio
from playwright.async_api import async_playwright
async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path="/usr/bin/chromium", args=["--no-sandbox"])
        pg = await b.new_page(viewport={"width":940,"height":1000}, device_scale_factor=2)
        errs=[]; pg.on("pageerror", lambda e: errs.append(str(e)))
        await pg.goto("http://localhost:8081/rig.html", wait_until="load")
        await pg.wait_for_timeout(1500)
        await pg.screenshot(path="/home/ubuntu/rig_1.png", full_page=True)
        await pg.click("[data-clip='walk']"); await pg.wait_for_timeout(700)
        await pg.screenshot(path="/home/ubuntu/rig_walk.png", full_page=True)
        print("errors", errs)
        await b.close()
asyncio.run(main())
