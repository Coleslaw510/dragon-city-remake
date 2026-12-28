# Dragon art spec (for the image AI)

Purpose: drop-in sprites for the Dragon City remake. Everything below is a hard
requirement, because the game places these files by their feet, not their centre.

## One file per state, one row per file

A state is a horizontal strip of N equal cells. The player shows one cell at a
time, so **every cell must be the same size and the dragon must sit at the same
spot in every cell** — no re-centring, no re-cropping between frames.

- Cell size: 512 × 512 px, transparent.
- Strip: `N × 512` wide by 512 tall (walk = 4 cells → 2048 × 512).
- Format: PNG with alpha. No background, no ground shadow, no text, no frame
  border. No JPEG.
- Feet on a shared baseline: bottom of the lowest foot at y = 496 px in every
  cell (16 px margin), so the strip drops straight onto the habitat.
- Dragon faces **right**, three-quarter view, same camera as the original
  Dragon City art. No perspective change between frames.
- Same body size in every cell: do not zoom in or out across a state.

## States

| State | Cells | What it must show |
| --- | --- | --- |
| `idle` | 2 | Neutral stance, then a breath: chest 1–2% larger, head 1–2° lower. Feet do not move. |
| `walk` | 4 | One full stride, contact–pass–contact–pass. Legs alternate, body bobs 2–3%, tail counter-swings. No foot sliding. |
| `eat` | 3 | Head drops to the ground, jaw opens, head lifts back. |
| `sleep` | 2 | Head and body lowered, eyes closed, slow breath. |
| `cheer` | 3 | Two hops: crouch, up, land, up, land. Wings flare. |

Only `idle` and `walk` are needed to start. `eat`, `sleep` and `cheer` can come
later, and any state you skip just falls back to `idle`.

## Naming

`{dragonId}_{state}.png`, e.g. `1000_walk.png`, `1000_idle.png`. One dragon id
per dragon, and the id must match the id in the roster so the game can find it.

## Style

Match the existing Dragon City dragons: clean vector shapes, saturated colour,
dark outline, soft cel shading, no outline glow, no particles. Props only when
they are part of the dragon's design (a surfboard, a crown) — never scenery.

## What we already have, so don't redo it

- Island: 6 variants (`art/isle/island01..06.webp`).
- Habitats: 20 types (`art/hab/0024_habitat_plant_c_1.webp` …), all elements.
- Farm plots, rocks, trees, UI chrome: already in the game.
- 192 dragons as static art, plus their original Flash pose reels.

So the only thing worth generating is **animation strips for dragons**, starting
with the handful we actually put on screen first.
