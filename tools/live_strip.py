import asyncio
from playwright.async_api import async_playwright
from PIL import Image
BASE="https://coleslaw510.github.io/dragon-city-remake/"
async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path="/usr/bin/chromium", args=["--no-sandbox"])
        pg = await b.new_page(viewport={"width":940,"height":1000}, device_scale_factor=2)
        await pg.goto(BASE+"rig.html", wait_until="load"); await pg.wait_for_timeout(1400)
        await pg.click("[data-clip='walk']")
        box = pg.locator("#cmpB")
        for i in range(5):
            await box.screenshot(path=f"/tmp/l{i}.png"); await pg.wait_for_timeout(110)
        await b.close()
    ims=[Image.open(f"/tmp/l{i}.png").convert("RGB") for i in range(5)]
    w,h=ims[0].size
    strip=Image.new("RGB",(w*5,h),(245,245,245))
    for i,im in enumerate(ims): strip.paste(im,(i*w,0))
    strip.save("/home/ubuntu/live_walk_strip.png"); print("strip", strip.size)
asyncio.run(main())
