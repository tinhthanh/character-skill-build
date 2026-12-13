// runtime/pet/physio73.js — đợt 73: the pet's side of physiotherapy (runtime/person/physio73.js) — a glowing red laser spot on its shoulder, and
// little "relaxed" curls by its head while it is massaged.
// Methods of `RigThu`, installed by runtime/rig-thu.js: `this` is the rig, `RigThu` its class.
//
// Như đợt 71: con vật đọc kênh của NGƯỜI đang làm (tập `heldBy38`) mỗi lần vẽ; hình dựng lần đầu cần. Đốm laser trong nhóm thân (cùng phép xoay của elip
// thân — `thanE`) ở sườn gần vai (u = 0,2 — `_flankX71`, như `carePoint('flank71:0.2')` mà người chĩa bút vào). Dấu dễ chịu: hai nét cong cạnh đầu.

import { clamp, mix } from './shared.js';

const SHOULDER73 = 0.2;          // runtime/person/physio73.js SHOULDER73

export default (RigThu) => mix(RigThu, class {
  _physio73Levels() {
    let laser = 0, beat = 0, relax = 0;
    for (const rig of this.heldBy38 || []) {
      const q = rig && rig.s;
      if (!q) continue;
      if ((+q.petLaser73 || 0) > laser) { laser = clamp(+q.petLaser73 || 0, 0, 1); beat = +q.laserT73 || 0; }
      relax = Math.max(relax, clamp(+q.petRelax73 || 0, 0, 1));
    }
    return laser || relax ? { laser, beat, relax } : null;
  }

  _vePhysio73() {
    const L = this._physio73Levels();
    if (!L && !this._p73) return;
    const e = this.el, nv = this.nv, f = (v) => v.toFixed(2), Z = L || { laser: 0, beat: 0, relax: 0 };
    const C = this._p73 || (this._p73 = {});
    if (Z.laser > 0.01 && !C.spot && e.van) {
      e.van.insertAdjacentHTML('afterend', `<g data-laser73="1" style="display:none"><circle r="9" fill="#ff5252" opacity=".28"/><circle r="5" fill="#ff1744" opacity=".55"/>
        <circle r="2.2" fill="#fff1f1"/></g>`);
      C.spot = e.van.nextElementSibling;
    }
    if (C.spot) {
      C.spot.style.display = Z.laser > 0.01 ? '' : 'none';
      if (Z.laser > 0.01) {
        const ry = +e.thanE.getAttribute('ry') || nv.dayThan, pulse = 1 + 0.18 * Math.sin(Z.beat * Math.PI * 2);
        C.spot.setAttribute('transform', `${e.thanE.getAttribute('transform') || ''} translate(${f(this._flankX71(SHOULDER73))} ${f(ry * 0.05)}) scale(${f(pulse)})`);
        C.spot.setAttribute('opacity', f(Z.laser));
      }
    }
    if (Z.relax > 0.01 && !C.relax && e.dau) {
      const r = nv.dau.r;
      e.dau.insertAdjacentHTML('beforeend', `<g data-relax73="1" style="display:none" fill="none" stroke="#7e57c2" stroke-width="1.8" stroke-linecap="round">
        <path d="M ${f(r * 0.85)} ${f(-r * 0.55)} q 4 -5 8 0 t 8 0"/><path d="M ${f(r * 0.95)} ${f(-r * 0.2)} q 4 -5 8 0 t 8 0"/></g>`);
      C.relax = e.dau.lastElementChild;
    }
    if (C.relax) {
      C.relax.style.display = Z.relax > 0.02 ? '' : 'none';
      C.relax.setAttribute('opacity', f(Z.relax));
    }
  }

  /** Số đo cho tools/acting_check.py (đợt 73, `set.careProbe` → `c73`): đốm laser, dấu dễ chịu, chân trước, thân, đầu, gáy (điểm `scruff` của carePoint, toạ độ màn hình). */
  physio73Probe() {
    const C = this._p73 || {}, L = this._physio73Levels() || { laser: 0, relax: 0 }, r3 = (x) => +(+x || 0).toFixed(3);
    const shown = (el) => (el && el.style.display !== 'none' ? el : null);
    const e = this.el, nv = this.nv, m = e.nguc && e.nguc.getScreenCTM && e.nguc.getScreenCTM();
    const q = m ? new DOMPoint(-nv.dayThan * 0.35, -nv.dayThan * 0.92).matrixTransform(m) : null;
    return { laser: shown(C.spot), relax: shown(C.relax), laserLevel: r3(L.laser), relaxLevel: r3(L.relax), paw: e.tnBan || null, body: e.thanE, head: e.dau,
             scruff: q ? { x: q.x, y: q.y, px: true } : null };
  }
});
