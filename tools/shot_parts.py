import asyncio, sys
from playwright.async_api import async_playwright
BASE = sys.argv[1] if len(sys.argv) > 1 else "http://localhost:8081/parts.html"

async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path="/usr/bin/chromium", args=["--no-sandbox"])
        pg = await b.new_page(viewport={"width": 1000, "height": 900}, device_scale_factor=2)
        errs = []
        pg.on("pageerror", lambda e: errs.append(str(e)))
        await pg.goto(BASE, wait_until="load")
        await pg.wait_for_timeout(1500)
        await pg.screenshot(path="/home/ubuntu/parts_page.png")
        stats = await pg.evaluate("""() => {
          const root = document.querySelector('#hero .parts');
          const pts = [...document.querySelectorAll('#hero .pt')];
          return {parts: pts.length,
                  roles: pts.map(p => p.className.replace('pt ','')),
                  loaded: pts.filter(p => p.querySelector('img').naturalWidth > 0).length,
                  w: root && root.style.width, h: root && root.style.height};
        }""")
        print("errors", errs, stats)
        await pg.click('#clips [data-clip="walk"]')
        await pg.wait_for_timeout(300)
        box = await pg.evaluate("""() => {
          const r = document.querySelector('#hero').getBoundingClientRect();
          return {x: r.x, y: r.y, width: r.width, height: r.height};
        }""")
        clip = {"x": max(0, box["x"] - 30), "y": max(0, box["y"] - 20),
                "width": box["width"] + 60, "height": box["height"] + 40}
        for i in range(4):
            await pg.screenshot(path=f"/home/ubuntu/parts_walk_{i}.png", clip=clip)
            await pg.wait_for_timeout(260)
        print("clip", {k: round(v) for k, v in clip.items()})
        await b.close()

asyncio.run(main())
