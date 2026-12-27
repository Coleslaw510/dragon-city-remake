/* Cutout rig: a finished dragon painting split into head / torso / legs bands.
   Each band is a full-canvas layer with a feathered edge, so it can rotate about
   its joint without a seam. Clips are transform-only, driven by --dur and --ph. */

export const BANDS = ['head', 'torso', 'legs'];

export function buildRig(id, rig, opts = {}) {
  const root = document.createElement('div');
  root.className = 'rig';
  root.dataset.id = id;
  root.style.setProperty('--w', rig.w + 'px');
  root.style.setProperty('--j1', (rig.cuts[0] / rig.h * 100).toFixed(2) + '%');
  root.style.setProperty('--j2', (rig.cuts[1] / rig.h * 100).toFixed(2) + '%');
  const wpx = opts.width ? opts.width : rig.w;
  root.style.width = wpx + 'px';
  root.style.height = Math.round(wpx * rig.h / rig.w) + 'px';

  const bands = rig.layers.legL ? splitBands : BANDS;
  for (const band of bands) {
    const wrap = document.createElement('div');
    wrap.className = 'band b-' + band;
    wrap.style.setProperty('--ph', opts.phase || '0s');
    const img = document.createElement('img');
    img.src = 'art/rig/' + rig.layers[band];
    img.alt = '';
    img.draggable = false;
    wrap.appendChild(img);
    root.appendChild(wrap);
  }
  playRig(root, opts.clip || 'idle');
  return root;
}

export function playRig(root, clip, dur) {
  root.dataset.clip = clip;
  for (const el of root.querySelectorAll('.band')) {
    el.style.animationDuration = dur || '3.6s';
    el.dataset.anim = clip;
  }
}

export function setSpeed(root, speed) {
  for (const el of root.querySelectorAll('.band'))
    el.style.animationDuration = (3.6 / speed).toFixed(2) + 's';
}
export const BANDS = ['head', 'torso', 'legs'];
const splitBands = ['head', 'torso', 'legL', 'legR'];
