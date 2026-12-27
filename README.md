# Dragon City — private remake

A check-in style remake of Dragon City's floating island, built to be played in short visits on an
iPhone. Plain DOM and CSS, no engine, no build step, no dependencies: open `index.html` and it runs.

Everything on screen is the game's own art, extracted from a community preservation dump — the painted
island plates, the habitat sprites, the dragon portraits, the cream-and-gold UI kit and the element
ribbons. No art is generated.

## What's playable

- **The island** — one of the six painted isometric island plates, with six habitat slots (four built,
  two buyable clearings) laid out on an isometric grid.
- **Habitats** — tap one to collect accumulated gold, see who lives there, and feed dragons.
  Gold accrues per minute based on how many dragons are in the habitat, and caps at eight hours, so
  the game is worth opening a couple of times a day.
- **Dragons** — 48 of them, including the seven classics (Nature, Terra, Flaming Rock, Ice, Electric,
  Metal, Volcano). They gain levels from food and pay out gold while you are away.
- **Breeding Mountain** — pick two parents, pay gold, wait out the timer, take the egg, incubate it,
  hatch it.
- **Farms** — four plots, three crop lengths, food for feeding.
- **Market** — buy dragons and clear new habitats.
- Save is `localStorage` under `dc.island.v1`.

## Animation

`anim.css` holds the clip system: transform-only keyframes driven by two CSS variables, `--dur` (cycle
length) and `--ph` (phase offset), so a dozen dragons on the island never move in lockstep. Clips are
`idle`, `walk`, `eat`, `sleep`, `cheer`, `work`.

`lab.html` is a playground for it — pick a clip, drag the speed, tap any dragon to cycle its clip, and
use Feed / Night / Level up to fire one-shot clips on the big one.

This is tier A: procedural motion on the real art, which covers every dragon.

`rig.html` is the tier B test. Each painting is cut along its own silhouette into head, torso and legs
bands (`pack/rig_bake.py`), with a complementary ramp across each cut so a band can rotate about its
joint without a seam. `rig.js` stacks the bands and `rig.css` drives them with per-band keyframes,
pivoting the neck at `--j1` and the hips at `--j2` — both derived from the silhouette, so one clip set
works for every dragon. Dragons with a baked rig use it on the island; the rest fall back to tier A.

The dump also contains the game's own puppet data for every dragon (a per-stage `_HD_tweened_dxt5.zip`
with a 96-layer atlas and a custom-compressed `.bin` timeline, plus a Spine 3.8 skeleton for Flaming
Rock), which is tier C — the format is not documented and the payload is not zlib.

## Running it

```sh
python3 -m http.server 8081
```

Then open `http://localhost:8081/`. `?open=roster`, `?open=farm`, `?open=breed` and `?open=shop` jump
straight to a sheet, which is handy for screenshots.

## Layout notes

Design space is 1920x1080 with an isometric grid (`ISO_X 90`, `ISO_Y 56`, origin `900,340`). The island
plate is 2150px wide at `(68,110)`; the camera fits it with
`s = min(vw/2260, vh/1240)` landscape and `min(vw/1440, vh/1850)` portrait.

## Provenance

Art and data come from a Dragon City preservation dump (game assets, `hd_common/ui` kit, habitat
atlases, dragon portraits). This is a private, non-commercial remake for personal use; the assets
remain the property of their owners.
