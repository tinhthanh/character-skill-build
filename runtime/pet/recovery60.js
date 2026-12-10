// runtime/pet/recovery60.js — đợt 60: the pet's side of the recovery-ward steps (runtime/person/recovery60.js) — the gums shown when the lip is
// lifted, and the blanket spread over its back (it stays).
// Methods of `RigThu`, installed by runtime/rig-thu.js: `this` is the rig, `RigThu` its class.
//
// Như đợt 55 / 59: con vật đọc kênh của NGƯỜI đang làm (tập `heldBy38`) mỗi lần vẽ. Lợi và chăn KHÔNG có trong markup: `_veRecovery60` dựng chúng lần
// đầu cần. Chăn nằm trong nhóm thân (cùng phép xoay của elip thân — `thanE`), trải từ phía vai về phía hông theo mức; lợi trong nhóm đầu, ở mép miệng
// phía người xem (giữa miệng).

import { clamp, mix } from './shared.js';

export default (RigThu) => mix(RigThu, class {
  _recovery60Levels() {
    let gum = 0, blanket = 0;
    for (const rig of this.heldBy38 || []) {
      const q = rig && rig.s;
      if (!q) continue;
      gum = Math.max(gum, clamp(+q.petGum60 || 0, 0, 1)); blanket = Math.max(blanket, clamp(+q.petBlanket60 || 0, 0, 1));
    }
    if (!gum && !blanket) return null;
    return { gum, blanket };
  }

  // Vẽ phần đợt 60: chăn trên lưng, lợi hồng ở mép miệng.
  _veRecovery60() {
    const L = this._recovery60Levels();
    if (!L && !this._r60) return;
    const e = this.el, nv = this.nv, f = (v) => v.toFixed(2), Z = L || { gum: 0, blanket: 0 };
    if (!this._r60) this._r60 = {};
    const C = this._r60;
    // CHĂN: nỉ xanh, sọc kem, mép gấu dưới — phủ nửa trên thân.
    if (Z.blanket > 0.01 && !C.blanket && e.van) {
      e.van.insertAdjacentHTML('afterend', `<g data-blanket60="1" style="display:none"><path data-blanket60body="1" fill="#7fa7d9" stroke="#3d5f8a" stroke-width="1.2" stroke-linejoin="round"/>
        <path data-blanket60stripe="1" stroke="#f3e6c4" stroke-width="3" fill="none"/></g>`);
      C.blanket = e.van.nextElementSibling;
    }
    if (C.blanket) {
      const v = Z.blanket;
      C.blanket.style.display = v > 0.01 ? '' : 'none';
      if (v > 0.01) {
        const rx = +e.thanE.getAttribute('rx') || nv.dayThan * 2, ry = +e.thanE.getAttribute('ry') || nv.dayThan, a = rx * 0.8;
        const x0 = a, x1 = a - 2 * a * clamp(v, 0, 1), top = -ry * 1.12, hem = ry * 0.42;
        const arcY = (x) => top * Math.sqrt(Math.max(0, 1 - (x / (a * 1.05)) ** 2));
        const pts = Array.from({ length: 9 }, (_, i) => x0 + (x1 - x0) * i / 8);
        const d = `M ${f(x0)} ${f(hem)} ` + pts.map((x) => `L ${f(x)} ${f(arcY(x))}`).join(' ') + ` L ${f(x1)} ${f(hem)} Q ${f((x0 + x1) / 2)} ${f(hem + ry * 0.25)} ${f(x0)} ${f(hem)} Z`;
        C.blanket.setAttribute('transform', e.thanE.getAttribute('transform') || '');
        C.blanket.querySelector('[data-blanket60body]').setAttribute('d', d);
        const sx = [0.3, 0.7].map((u) => x0 + (x1 - x0) * u).filter((x) => Math.abs(x1 - x0) > 4);
        C.blanket.querySelector('[data-blanket60stripe]').setAttribute('d', sx.map((x) => `M ${f(x)} ${f(arcY(x) + 1.5)} L ${f(x)} ${f(hem - 1)}`).join(' '));
      }
    }
    // LỢI: môi vén lên ở mép miệng phía người xem — lợi hồng, hai chiếc răng trắng. Hệ của nhóm đầu: mõm ở (0, mom.y).
    if (Z.gum > 0.01 && !C.gum && e.dau) {
      const k = nv.mom.co, y = nv.mom.y + 3.5 * k, x = 0;      // giữa miệng: đầu soi gương theo hướng con vật, giữa thì phía nào cũng thấy
      e.dau.insertAdjacentHTML('beforeend', `<g data-gum60="1" style="display:none"><ellipse cx="${f(x)}" cy="${f(y)}" rx="${f(7 * k)}" ry="${f(3.4 * k)}" fill="#e7778f" stroke="#a84a5e" stroke-width="${f(0.9 * k)}"/>
        <path d="M ${f(x - 3 * k)} ${f(y + 0.6 * k)} l ${f(1.1 * k)} ${f(2.2 * k)} l ${f(1.1 * k)} ${f(-2.2 * k)} M ${f(x + 0.6 * k)} ${f(y + 0.6 * k)} l ${f(1.1 * k)} ${f(2.2 * k)} l ${f(1.1 * k)} ${f(-2.2 * k)}" fill="#ffffff" stroke="#9aa6b2" stroke-width="${f(0.4 * k)}"/></g>`);
      C.gum = e.dau.lastElementChild;
    }
    if (C.gum) {
      const v = Z.gum;
      C.gum.style.display = v > 0.05 ? '' : 'none';
      if (v > 0.05) C.gum.setAttribute('opacity', f(clamp(v * 1.4, 0, 1)));
    }
  }

  /** Số đo cho tools/acting_check.py (đợt 60, `set.careProbe` → `c60`): chăn, lợi, thân, đầu, mõm. */
  recovery60Probe() {
    const C = this._r60 || {}, L = this._recovery60Levels() || { gum: 0, blanket: 0 }, on = (el) => (el && el.style.display !== 'none' ? el : null), r3 = (x) => +(+x || 0).toFixed(3);
    return { blanket: on(C.blanket), gum: on(C.gum), blanketLevel: r3(L.blanket), gumLevel: r3(L.gum), body: this.el.thanE, head: this.el.dau, lips: this.el.moi };
  }
});
