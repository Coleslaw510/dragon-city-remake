import asyncio
from playwright.async_api import async_playwright
async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path="/usr/bin/chromium", args=["--no-sandbox"])
        pg = await b.new_page(viewport={"width":900,"height":760}, device_scale_factor=2)
        errs=[]; pg.on("pageerror", lambda e: errs.append(str(e)))
        await pg.goto("http://localhost:8081/lab.html", wait_until="load")
        await pg.wait_for_timeout(1200)
        await pg.screenshot(path="/home/ubuntu/lab_1.png")
        await pg.click("#food"); await pg.wait_for_timeout(500)
        await pg.screenshot(path="/home/ubuntu/lab_2.png")
        print("lab errors:", errs)
        pg2 = await b.new_page(viewport={"width":844,"height":390}, device_scale_factor=2)
        e2=[]; pg2.on("pageerror", lambda e: e2.append(str(e)))
        await pg2.goto("http://localhost:8081/", wait_until="load")
        await pg2.wait_for_timeout(1400)
        await pg2.screenshot(path="/home/ubuntu/island_anim.png")
        print("game errors:", e2)
        await b.close()
asyncio.run(main())
