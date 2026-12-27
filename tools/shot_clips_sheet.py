"""Contact sheet: one dragon's part rig in each of the six clips, frozen at that
clip's most extreme pose so the six columns actually differ."""
import asyncio, io, sys
from playwright.async_api import async_playwright
from PIL import Image, ImageDraw, ImageFont

CLIPS = [('idle', 1.60), ('walk', 1.44), ('eat', 0.70), ('sleep', 1.60), ('cheer', 0.50), ('work', 1.10)]
RIGS = sys.argv[1:] or ['1304_3', '1000_3']
BASE = 'http://localhost:8081/parts.html'
OUT = '/home/ubuntu/parts_clips_sheet.png'
CELL = 300

async def grab():
    shots = {}
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path='/usr/bin/chromium', args=['--no-sandbox'])
        pg = await b.new_page(viewport={'width': 1000, 'height': 820}, device_scale_factor=2)
        await pg.goto(BASE, wait_until='load')
        await pg.wait_for_timeout(2000)
        for rid in RIGS:
            await pg.fill('#q', rid)
            await pg.wait_for_timeout(500)
            await pg.evaluate("""() => {
              const card = document.querySelector('#grid .card');
              card.dispatchEvent(new MouseEvent('dblclick', { bubbles: true }));
            }""")
            await pg.wait_for_timeout(700)
            for clip, t in CLIPS:
                await pg.evaluate("""([clip, t]) => {
                  const rig = document.querySelector('#hero .parts');
                  rig.dataset.clip = clip;
                  for (const pt of rig.querySelectorAll('.pt')) {
                    pt.style.animationDelay = (-t) + 's';
                    pt.style.animationPlayState = 'paused';
                  }
                  rig.style.animationPlayState = 'paused';
                }""", [clip, t])
                await pg.wait_for_timeout(150)
                box = await pg.evaluate("""() => {
                  const el = document.querySelector('#hero');
                  const r = el.getBoundingClientRect();
                  return { x: r.left - 14, y: r.top - 14, width: r.width + 28, height: r.height + 28 };
                }""")
                shots[(rid, clip)] = await pg.screenshot(clip=box)
        await b.close()
    return shots

def main():
    shots = asyncio.run(grab())
    cols, rows = len(CLIPS), len(RIGS)
    W, H = CELL * cols, CELL * rows + 32
    sheet = Image.new('RGB', (W, H), (247, 244, 236))
    d = ImageDraw.Draw(sheet)
    try:
        font = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf', 16)
    except OSError:
        font = ImageFont.load_default()
    for i, (clip, _) in enumerate(CLIPS):
        d.text((i * CELL + 16, 8), clip, font=font, fill=(120, 90, 50))
    for r, rid in enumerate(RIGS):
        for c, (clip, _) in enumerate(CLIPS):
            im = Image.open(io.BytesIO(shots[(rid, clip)])).convert('RGB')
            im.thumbnail((CELL - 8, CELL - 8))
            sheet.paste(im, (c * CELL + (CELL - im.width) // 2, 32 + r * CELL + (CELL - im.height) // 2))
    sheet.save(OUT)
    print('wrote', OUT, sheet.size)

if __name__ == '__main__':
    main()
