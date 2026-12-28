/* Authored pose reel: the dragon's own Flash timeline, one whole composed frame
   at a time. Nothing is split, nothing is re-posed, so nothing can drift apart. */

const TICK = 1000 / 30;   // the SWF timeline runs at 30fps

export function buildReel(id, rig, opts = {}) {
  const root = document.createElement('div');
  root.className = 'reel';
  const scale = opts.height ? opts.height / rig.h : (opts.width ? opts.width / rig.w : 1);
  root.style.width = Math.round(rig.w * scale) + 'px';
  root.style.height = Math.round(rig.h * scale) + 'px';
  root.dataset.id = id;

  const img = document.createElement('img');
  img.alt = '';
  img.draggable = false;
  root.appendChild(img);

  const frames = rig.frames;
  const total = frames.reduce((n, f) => n + f.hold, 0);
  // cumulative tick -> frame index, so a frame can be picked for any instant
  const starts = [];
  let acc = 0;
  for (const f of frames) { starts.push(acc); acc += f.hold; }

  let speed = opts.speed || 1;
  let offset = (opts.phase || 0) * 1000;
  let paused = false;
  let shown = -1;
  const base = 'art/frames/' + id + '/';

  function frameAt(ms) {
    const tick = Math.floor(((ms + offset) * speed) / TICK) % total;
    let i = 0;
    while (i + 1 < starts.length && starts[i + 1] <= tick) i++;
    return i;
  }
  function draw(ms) {
    if (paused) return;
    const i = frameAt(ms);
    if (i !== shown) {
      shown = i;
      img.src = base + frames[i].file;
    }
  }
  let t0 = performance.now();
  let raf = 0;
  function loop(now) {
    draw(now - t0);
    raf = requestAnimationFrame(loop);
  }
  raf = requestAnimationFrame(loop);
  root.addEventListener('reelstop', () => { cancelAnimationFrame(raf); raf = 0; });

  root.reel = {
    frames, total,
    setSpeed(s) { speed = s; },
    setPaused(p) { paused = p; },
    stop() { cancelAnimationFrame(raf); raf = 0; },
    seek(frac) { offset = frac * total * TICK; },
  };
  return root;
}
