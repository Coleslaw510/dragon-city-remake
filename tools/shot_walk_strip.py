import asyncio, sys
from playwright.async_api import async_playwright
BASE = sys.argv[1] if len(sys.argv) > 1 else "https://coleslaw510.github.io/dragon-city-remake/"
OUT = sys.argv[2] if len(sys.argv) > 2 else "/home/ubuntu/walk_strip.png"

async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path="/usr/bin/chromium", args=["--no-sandbox"])
        pg = await b.new_page(viewport={"width": 844, "height": 390}, device_scale_factor=2)
        await pg.goto(BASE, wait_until="load")
        await pg.wait_for_timeout(1200)
        box = None
        for _ in range(60):
            r = await pg.evaluate("""() => {
              const g = document.querySelector('.drag[data-roam]');
              if (!g) return null; const r = g.getBoundingClientRect();
              return {x: r.x, y: r.y, w: r.width, h: r.height};
            }""")
            if r:
                box = r; break
            await pg.wait_for_timeout(300)
        assert box, "no dragon strolled"
        clip = {"x": max(0, box["x"] - 110), "y": max(0, box["y"] - 40),
                "width": box["w"] + 220, "height": box["h"] + 90}
        shots = []
        for i in range(5):
            await pg.screenshot(path=f"/home/ubuntu/walkframe_{i}.png", clip=clip)
            shots.append(i)
            await pg.wait_for_timeout(420)
        print("frames", shots, "clip", {k: round(v) for k, v in clip.items()})
        await b.close()

asyncio.run(main())
