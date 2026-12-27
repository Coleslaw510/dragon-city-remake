/* Part rig: a dragon .swf split into its real body parts, each with its own
   pivot, so legs swing from the hip and wings flap from the shoulder instead of
   the whole silhouette rocking as one piece. */

export function buildParts(id, rig, opts = {}) {
  const root = document.createElement('div');
  root.className = 'parts';
  root.dataset.id = id;
  const scale = opts.width ? opts.width / rig.w : 1;
  root.style.width = Math.round(rig.w * scale) + 'px';
  root.style.height = Math.round(rig.h * scale) + 'px';
  root.style.setProperty('--dur', (opts.dur || 3.2) + 's');
  root.style.setProperty('--ph', opts.phase || '0s');

  // classify by where a part sits on the body: big masses carry the breath,
  // the top-right cluster is the head, the big left masses are the wings
  const role = (p) => {
    if (p.w > rig.w * 0.42 || p.h > rig.h * 0.42) return 'body';
    if (p.x + p.w < rig.w * 0.26) return 'tail';
    if (p.y < rig.h * 0.46 && p.x > rig.w * 0.56) return 'head';
    if (p.y < rig.h * 0.58 && p.w > rig.w * 0.16) return 'wing';
    if (p.y + p.h > rig.h * 0.82) return 'leg';
    return 'body';
  };

  let legs = 0;
  rig.parts.forEach((p, i) => {
    // Flash shape matrices can be mirrored, so a rect may arrive negative; flip
    // it back into a positive box and mirror the bitmap instead.
    if (p.w < 0) { p.x += p.w; p.w = -p.w; p.mx = true; }
    if (p.h < 0) { p.y += p.h; p.h = -p.h; p.my = true; }
    const wrap = document.createElement('div');
    const r = role(p);
    wrap.className = 'pt r-' + r + (r === 'leg' ? ' leg' + (legs++ % 2) : '');
    wrap.style.left = (p.x * scale) + 'px';
    wrap.style.top = (p.y * scale) + 'px';
    wrap.style.width = (p.w * scale) + 'px';
    wrap.style.height = (p.h * scale) + 'px';
    wrap.style.transformOrigin = ({
      tail: '100% 50%', wing: '82% 68%', head: '50% 100%',
      leg: '50% 0%', body: '50% 100%',
    })[r];
    wrap.style.zIndex = String(i + 1);
    const img = document.createElement('img');
    img.src = 'art/parts/' + p.file;
    img.alt = '';
    img.draggable = false;
    if (p.mx || p.my) img.style.transform = `scale(${p.mx ? -1 : 1},${p.my ? -1 : 1})`;
    wrap.appendChild(img);
    root.appendChild(wrap);
  });
  playParts(root, opts.clip || 'idle');
  return root;
}

export function playParts(root, clip) {
  root.dataset.clip = clip;
}

export function setPartsSpeed(root, speed) {
  root.style.setProperty('--dur', (3.2 / speed).toFixed(2) + 's');
}
