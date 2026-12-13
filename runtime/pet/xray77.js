// runtime/pet/xray77.js — đợt 77: the pet's side of an X-ray (runtime/person/xray77.js) — it lies on its side with its legs stretched out (front legs
// forward, hind legs back) while it is positioned, and glows with a short blue-white flash when the picture is taken.
// Methods of `RigThu`, installed by runtime/rig-thu.js: `this` is the rig, `RigThu` its class.
//
// Như đợt 50 A / 73: con vật đọc kênh của NGƯỜI đang làm (tập `heldBy38`) mỗi lần vẽ. `petXray77` (0…1): dáng nằm nghiêng (SIDE50A) và chân DUỖI thêm
// (STRETCH77); `petXflash77` (0…1): quầng sáng xanh trắng phủ thân + tia chớp trên lưng — lúc chụp. Hình chớp dựng lần đầu cần.

import { clamp, mix, pha } from './shared.js';

// Duỗi thêm so với dáng nằm nghiêng (đơn vị khung): chân trước ra trước, chân sau ra sau — dáng chụp X-quang nghiêng chuẩn.
const STRETCH77 = { tnX: 18, txX: 16, snX: -18, sxX: -16 };

export default (RigThu) => {
  mix(RigThu, class {
    static STRETCH77 = STRETCH77;

    _xray77Levels() {
      let pose = 0, flash = 0;
      for (const rig of this.heldBy38 || []) {
        const q = rig && rig.s;
        if (!q) continue;
        pose = Math.max(pose, clamp(+q.petXray77 || 0, 0, 1)); flash = Math.max(flash, clamp(+q.petXflash77 || 0, 0, 1));
      }
      return pose || flash ? { pose, flash } : null;
    }

    // Phần cộng vào dáng (`_careView`): nằm nghiêng + chân duỗi theo `pose`; mắt nheo khi chớp.
    _xray77View() {
      const L = this._xray77Levels();
      if (!L) return null;
      const { pose, flash } = L, P = RigThu.SIDE50A, out = {};
      if (pose) {
        for (const key of Object.keys(P)) out[key] = (v) => pha(v, P[key] + (STRETCH77[key] || 0), pose);
        for (const key of Object.keys(STRETCH77)) if (!(key in P)) out[key] = (v) => pha(v, STRETCH77[key], pose);
        out.ngoi = (v) => v * (1 - pose);
        out.sauX = (v) => v * (1 - pose); out.truocX = (v) => v * (1 - pose);
      }
      if (flash) out.matY = (v) => Math.max(v, 0.85 * flash);
      return out;
    }

    _veXray77() {
      const L = this._xray77Levels();
      if (!L && !this._x77) return;
      const e = this.el, f = (v) => v.toFixed(2), flash = L ? L.flash : 0;
      const C = this._x77 || (this._x77 = {});
      if (flash > 0.01 && !C.glow && e.van) {
        e.van.insertAdjacentHTML('afterend', `<g data-xray77="1" style="display:none"><ellipse data-xglow77="1" fill="#bfe9ff" opacity=".7"/>
          <path data-xbolt77="1" d="M 0 -30 L 6 -12 L 18 -14 L 4 4 L 8 -8 L -6 -6 Z" fill="#ffffff" stroke="#7fd3ff" stroke-width="1.5" stroke-linejoin="round"/></g>`);
        C.glow = e.van.nextElementSibling;
      }
      if (!C.glow) return;
      C.glow.style.display = flash > 0.01 ? '' : 'none';
      if (flash <= 0.01) return;
      const ell = e.thanE, rx = +ell.getAttribute('rx') || 40, ry = +ell.getAttribute('ry') || 24;
      C.glow.setAttribute('transform', ell.getAttribute('transform') || '');
      const g = C.glow.firstElementChild;
      g.setAttribute('rx', f(rx * 1.25)); g.setAttribute('ry', f(ry * 1.35));
      C.glow.lastElementChild.setAttribute('transform', `translate(0 ${f(-ry * 1.1)})`);
      C.glow.setAttribute('opacity', f(flash));
    }

    /** Số đo (đợt 77 — tools/check.html, tools/acting_check.py qua `set.careProbe()` → `c77`): quầng chớp, các mức, bàn chân trước / sau, thân. */
    xray77Probe() {
      const C = this._x77 || {}, L = this._xray77Levels() || { pose: 0, flash: 0 }, r3 = (x) => +(+x || 0).toFixed(3), e = this.el;
      return { glow: C.glow && C.glow.style.display !== 'none' ? C.glow.firstElementChild : null, pose: r3(L.pose), flash: r3(L.flash), side: r3(this.s.side50a),
               front: e.tnBan || null, hind: e.snBan || null, body: e.thanE };
    }
  });
};
