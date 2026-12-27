import asyncio
from playwright.async_api import async_playwright
async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path="/usr/bin/chromium", args=["--no-sandbox"])
        for w,h,tag in [(844,390,"land"),(390,844,"port")]:
            for q,name in [("","island"),("?open=roster","roster"),("?open=hab","hab"),("?open=farm","farm")]:
                pg = await b.new_page(viewport={"width":w,"height":h}, device_scale_factor=2)
                errs=[]
                pg.on("pageerror", lambda e: errs.append(str(e)))
                await pg.goto("http://localhost:8081/"+q, wait_until="load")
                await pg.wait_for_timeout(1000)
                await pg.screenshot(path=f"/home/ubuntu/shot_{tag}_{name}.png")
                if errs: print(tag,name,"ERRORS",errs)
                await pg.close()
        await b.close()
        print("done")
asyncio.run(main())
