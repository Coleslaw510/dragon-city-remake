import asyncio, json
from playwright.async_api import async_playwright
BASE = "https://coleslaw510.github.io/dragon-city-remake/"

async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path="/usr/bin/chromium", args=["--no-sandbox"])
        pg = await b.new_page(viewport={"width": 844, "height": 390}, device_scale_factor=2)
        errs = []
        pg.on("pageerror", lambda e: errs.append(str(e)))
        await pg.goto(BASE, wait_until="load")
        await pg.wait_for_timeout(1500)

        rigs = await pg.evaluate("document.querySelectorAll('.drag .rig').length")
        bands = await pg.evaluate("document.querySelectorAll('.drag .band img').length")
        loaded = await pg.evaluate(
            "[...document.querySelectorAll('.drag .band img')].filter(i=>i.naturalWidth>0).length")

        track, shots = [], []
        for i in range(40):
            info = await pg.evaluate("""() => {
              const g = document.querySelector('.drag[data-roam]');
              if (!g) return null;
              const r = g.getBoundingClientRect();
              const rig = g.querySelector('.rig');
              return {x: Math.round(r.x), y: Math.round(r.y), clip: rig && rig.dataset.clip};
            }""")
            if info:
                track.append(info)
                if len(shots) < 5 and (len(track) == 1 or len(track) % 6 == 0):
                    await pg.screenshot(path=f"/home/ubuntu/walk_{len(shots)}.png",
                                        clip={"x": 0, "y": 0, "width": 844, "height": 390})
                    shots.append(len(track))
            await pg.wait_for_timeout(300)

        print("errors", errs)
        print("rigs", rigs, "bands", bands, "loaded", loaded)
        print("roam samples", len(track))
        print("positions", json.dumps(track[:14]))
        print("clips", sorted({t["clip"] for t in track}))
        await b.close()

asyncio.run(main())
