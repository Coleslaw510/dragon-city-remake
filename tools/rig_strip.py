import asyncio
from playwright.async_api import async_playwright
from PIL import Image
async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path="/usr/bin/chromium", args=["--no-sandbox"])
        pg = await b.new_page(viewport={"width":560,"height":420}, device_scale_factor=2)
        await pg.goto("http://localhost:8081/rig.html", wait_until="load")
        await pg.wait_for_timeout(1200)
        # isolate the comparison box for the strip
        box = pg.locator("#cmpB")
        await box.screenshot(path="/tmp/f0.png")
        await pg.evaluate("document.querySelectorAll('.rig').forEach(r=>{r.dataset.clip='cheer'})")
        await pg.wait_for_timeout(120)
        for i in range(1,4):
            await box.screenshot(path=f"/tmp/f{i}.png")
            await pg.wait_for_timeout(180)
        # confirm the head band transform changes
        m1 = await pg.evaluate("getComputedStyle(document.querySelector('#cmpB .b-head')).transform")
        await pg.wait_for_timeout(200)
        m2 = await pg.evaluate("getComputedStyle(document.querySelector('#cmpB .b-head')).transform")
        print("head transform t0:", m1)
        print("head transform t1:", m2)
        await b.close()
    ims=[Image.open(f"/tmp/f{i}.png") for i in range(4)]
    w,h=ims[0].size
    strip=Image.new("RGB",(w*4,h),(240,240,240))
    for i,im in enumerate(ims): strip.paste(im.convert("RGB"),(i*w,0))
    strip.save("/home/ubuntu/rig_strip.png")
    print("strip", strip.size)
asyncio.run(main())
