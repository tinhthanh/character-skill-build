// runtime/pet/clinic71.js — đợt 71: the pet's side of the follow-up visit (runtime/person/clinic71.js) — a wound on its side that gets cleaned,
// a healed cut with stitches that are snipped out one by one, and tartar on its teeth that is scraped off.
// Methods of `RigThu`, installed by runtime/rig-thu.js: `this` is the rig, `RigThu` its class.
//
// Như đợt 60: con vật đọc kênh của NGƯỜI đang làm (tập `heldBy38`) mỗi lần vẽ; hình dựng lần đầu cần. Vết thương và đường chỉ trong nhóm thân (cùng
// phép xoay của elip thân — `thanE`), ở giữa sườn (`_examPoint50a('flank50a')`: x = rx·(0,2 − 0,7·u), y = 0,05·ry); mũi chỉ thứ i ở u = 0,35 + (i −
// (n − 1)/2)·0,1 — người cắt đúng chỗ ấy (`carePoint('flank71:u')`). Cao răng: lớp ố vàng trên hai chiếc răng của lợi đợt 60 (nhóm đầu).

import { clamp, mix } from './shared.js';

const GAP71 = 0.1, MID71 = 0.35;          // runtime/person/clinic71.js STITCH_GAP71, MID71

export default (RigThu) => mix(RigThu, class {
  _clinic71Levels() {
    let wound = 0, dirt = 0, stitch = 0, total = 0, tartar = 0;
    for (const rig of this.heldBy38 || []) {
      const q = rig && rig.s;
      if (!q) continue;
      wound = Math.max(wound, clamp(+q.petWound71 || 0, 0, 1)); dirt = Math.max(dirt, clamp(+q.petDirt71 || 0, 0, 1));
      stitch = Math.max(stitch, +q.petStitch71 || 0); total = Math.max(total, Math.round(+q.petStitchN71 || 0)); tartar = Math.max(tartar, clamp(+q.petTartar71 || 0, 0, 1));
    }
    if (!wound && !total && !tartar) return null;
    return { wound, dirt, stitch, total, tartar };
  }

  _flankX71(u) { const rx = +this.el.thanE.getAttribute('rx') || this.nv.dayThan * 2; return rx * (0.2 - 0.7 * u); }

  _veClinic71() {
    const L = this._clinic71Levels();
    if (!L && !this._c71) return;
    const e = this.el, nv = this.nv, f = (v) => v.toFixed(2), Z = L || { wound: 0, dirt: 0, stitch: 0, total: 0, tartar: 0 };
    const C = this._c71 || (this._c71 = {});
    if ((Z.wound > 0.01 || Z.total) && !C.body && e.van) {
      e.van.insertAdjacentHTML('afterend', `<g data-clinic71="body" style="display:none">
          <g data-wound71="1"><ellipse rx="11" ry="5.2" fill="#ef9a9a" stroke="#b23b3b" stroke-width="1.2"/><ellipse rx="6" ry="2.4" fill="#c62828"/>
            <g data-dirt71="1">${[[-7, -3, 2.8], [5, 2.4, 3.2], [7.5, -2, 2.4], [-3, 3.2, 2.2], [1, -3.6, 2]].map(([x, y, r]) => `<circle cx="${x}" cy="${y}" r="${r}" fill="#5d4027"/>`).join('')}</g></g>
          <g data-cut71="1"><path data-line71="1" stroke="#e8a0a0" stroke-width="2.2" stroke-linecap="round" fill="none"/><g data-stitches71="1"></g></g></g>`);
      C.body = e.van.nextElementSibling; C.wound = C.body.querySelector('[data-wound71]'); C.dirt = C.body.querySelector('[data-dirt71]');
      C.cut = C.body.querySelector('[data-cut71]'); C.line = C.body.querySelector('[data-line71]'); C.stitches = C.body.querySelector('[data-stitches71]');
    }
    if (C.body) {
      const on = Z.wound > 0.01 || Z.total > 0;
      C.body.style.display = on ? '' : 'none';
      if (on) {
        const ry = +e.thanE.getAttribute('ry') || nv.dayThan, y = ry * 0.05;
        C.body.setAttribute('transform', e.thanE.getAttribute('transform') || '');
        C.wound.style.display = Z.wound > 0.01 ? '' : 'none';
        C.wound.setAttribute('transform', `translate(${f(this._flankX71(MID71))} ${f(y)})`);
        C.wound.setAttribute('opacity', f(Z.wound));
        C.dirt.setAttribute('opacity', f(Z.dirt));
        C.cut.style.display = Z.total ? '' : 'none';
        if (Z.total) {
          const n = Z.total, u = (i) => MID71 + (i - (n - 1) / 2) * GAP71, a = this._flankX71(u(0) - GAP71 * 0.6), b = this._flankX71(u(n - 1) + GAP71 * 0.6);
          C.line.setAttribute('d', `M ${f(a)} ${f(y)} L ${f(b)} ${f(y)}`);
          if (+C.stitches.getAttribute('data-n') !== n) {
            C.stitches.innerHTML = Array.from({ length: n }, (_, i) => `<path data-stitch71="${i}" transform="translate(${f(this._flankX71(u(i)))} ${f(y)})" d="M -2.6 -3.4 L 2.6 3.4 M 2.6 -3.4 L -2.6 3.4" stroke="#1f3f8a" stroke-width="1.5" stroke-linecap="round"/>`).join('');
            C.stitches.setAttribute('data-n', n);
          }
          const left = Math.round(Z.stitch);
          for (const el of C.stitches.children) el.style.display = +el.getAttribute('data-stitch71') >= n - left ? '' : 'none';
        }
      }
    }
    // CAO RĂNG: lớp ố trên hai chiếc răng (cùng chỗ với lợi của đợt 60 — giữa miệng). Hiện cùng lợi.
    if (Z.tartar > 0.01 && !C.tartar && e.dau) {
      const k = nv.mom.co, y = nv.mom.y + 3.5 * k;
      e.dau.insertAdjacentHTML('beforeend', `<g data-tartar71="1" style="display:none"><path d="M ${f(-3.2 * k)} ${f(y + 0.4 * k)} l ${f(1.2 * k)} ${f(1.6 * k)} l ${f(1.2 * k)} ${f(-1.6 * k)} Z M ${f(0.4 * k)} ${f(y + 0.4 * k)} l ${f(1.2 * k)} ${f(1.6 * k)} l ${f(1.2 * k)} ${f(-1.6 * k)} Z" fill="#b8892e" stroke="#7a5a18" stroke-width="${f(0.3 * k)}"/></g>`);
      C.tartar = e.dau.lastElementChild;
    }
    if (C.tartar) {
      const gumOn = this._r60 && this._r60.gum && this._r60.gum.style.display !== 'none';
      C.tartar.style.display = Z.tartar > 0.02 && gumOn ? '' : 'none';
      C.tartar.setAttribute('opacity', f(Z.tartar));
    }
  }

  /** Số đo cho tools/acting_check.py (đợt 71, `set.careProbe` → `c71`): vết thương, vết bẩn, mũi chỉ còn, cao răng, đường mổ, lợi (miệng), thân, đầu. */
  clinic71Probe() {
    const C = this._c71 || {}, L = this._clinic71Levels() || { wound: 0, dirt: 0, stitch: 0, total: 0, tartar: 0 }, on = (el) => (el && el.style.display !== 'none' && (!el.parentNode || el.parentNode.style.display !== 'none') ? el : null);
    const shown = C.stitches && C.body && C.body.style.display !== 'none' ? [...C.stitches.children].filter((el) => el.style.display !== 'none').length : 0;
    const r3 = (x) => +(+x || 0).toFixed(3);
    return { wound: C.body && C.body.style.display !== 'none' ? on(C.wound) : null, dirt: r3(L.dirt), stitches: shown, total: L.total, tartar: C.tartar && C.tartar.style.display !== 'none' ? C.tartar : null,
             tartarLevel: r3(L.tartar), cut: C.cut && C.body && C.body.style.display !== 'none' ? on(C.cut) : null, mouth: (this._r60 && on(this._r60.gum)) || null,
             body: this.el.thanE, head: this.el.dau };
  }
});
