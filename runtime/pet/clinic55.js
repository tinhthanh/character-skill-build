// runtime/pet/clinic55.js — đợt 55: the pet's side of the clinic procedures (runtime/person/clinic55.js) — licking its lips after an oral syringe,
// the wet spot-on mark on the scruff, and the muzzle (put on, worn, taken off — also `wear('muzzle')`).
// Methods of `RigThu`, installed by runtime/rig-thu.js: `this` is the rig, `RigThu` its class.
//
// Như đợt 38 A: con vật đọc kênh của NGƯỜI đang làm (tập `heldBy38`, và `careBy` — người đeo rọ) mỗi lần vẽ. Rọ mõm và vệt thuốc KHÔNG có trong
// markup: `_veClinic55` dựng chúng lần đầu cần (con vật chưa từng được làm thì SVG y như trước đợt này).

import { clamp, chinhSang, mix } from './shared.js';

export default (RigThu) => mix(RigThu, class {
  // Mức các kênh đợt 55 gộp từ những người đang làm / đã đeo: liếm mép, vệt thuốc, rọ mõm (đeo × (1 − đã tháo)). Không có gì: null.
  _clinic55Levels() {
    const people = new Set([...(this.heldBy38 || []), ...(this.careBy || [])]);
    let lick = 0, spot = 0, on = this.wearing && this.wearing.has('muzzle') ? 1 : 0, off = 0;
    for (const rig of people) {
      const q = rig && rig.s;
      if (!q) continue;
      lick = Math.max(lick, clamp(+q.petLick55 || 0, 0, 1)); spot = Math.max(spot, clamp(+q.petSpot55 || 0, 0, 1));
      on = Math.max(on, clamp(+q.petMuzzle55 || 0, 0, 1)); off = Math.max(off, clamp(+q.petUnmuzzle55 || 0, 0, 1));
    }
    const muzzle = on * (1 - off);
    if (!lick && !spot && !muzzle) return null;
    return { lick, spot, muzzle };
  }

  /** Rọ mõm đang trên con vật (0…1): đeo sẵn (`wear('muzzle')`) hay người đeo cho nó, trừ khi đã có người tháo. */
  muzzleLevel55() { const L = this._clinic55Levels(); return L ? L.muzzle : 0; }

  // Phần cộng vào nét mặt (`_careView`): LIẾM MÉP — lưỡi thè ra, miệng hé. Không có gì thì null.
  _clinic55View() {
    const L = this._clinic55Levels();
    if (!L || !L.lick) return null;
    const { lick } = L;
    return { luoi: (v) => Math.max(v, 0.6 * lick), mieng: (v) => Math.max(v, 0.22 * lick), matY: (v) => Math.max(v, 0.35 * lick) };
  }

  // Vẽ phần đợt 55 (sau `_veExam50a`): rọ mõm quanh mõm (trong nhóm đầu, trên mặt), vệt thuốc bóng ướt trên gáy (cạnh vòng ngực). `S`: vai.
  _veClinic55(s, H, S) {
    const L = this._clinic55Levels();
    if (!L && !this._c55) return;
    const e = this.el, nv = this.nv, f = (v) => v.toFixed(2), Z = L || { lick: 0, spot: 0, muzzle: 0 };
    if (!this._c55) this._c55 = {};
    const C = this._c55;
    // RỌ MÕM: giỏ lưới nâu sẫm ôm quanh mõm (từ dưới mũi tới dưới cằm), hai quai da chạy lên hai bên má ra sau tai. Hệ của nhóm đầu: mõm ở (0, mom.y).
    if (Z.muzzle > 0.01 && !C.muzzle && e.dau) {
      const k = nv.mom.co, y0 = nv.mom.y, w = 9.5 * k * 1.35, top = y0 - 9 * k, bot = y0 + 9.5 * k, r = nv.dau.r, [tx, ty] = nv.taiTam;
      e.dau.insertAdjacentHTML('beforeend', `<g data-muzzle55="1" style="display:none">
        <path d="M ${f(-w)} ${f(top + 3 * k)} Q ${f(-r * 0.85)} ${f((top + ty) / 2)} ${f(-tx * 0.9)} ${f(ty + 4)} M ${f(w)} ${f(top + 3 * k)} Q ${f(r * 0.85)} ${f((top + ty) / 2)} ${f(tx * 0.9)} ${f(ty + 4)}" stroke="#6b4223" stroke-width="${f(2.6 * k)}" fill="none" stroke-linecap="round"/>
        <rect x="${f(-w)}" y="${f(top)}" width="${f(2 * w)}" height="${f(bot - top)}" rx="${f(5.5 * k)}" fill="#8a5a33" fill-opacity=".16" stroke="#5a3a22" stroke-width="${f(2 * k)}"/>
        <path d="M ${f(-w / 3)} ${f(top)} V ${f(bot)} M ${f(w / 3)} ${f(top)} V ${f(bot)} M ${f(-w)} ${f((top + bot) / 2)} H ${f(w)}" stroke="#5a3a22" stroke-width="${f(1.4 * k)}"/></g>`);
      C.muzzle = e.dau.lastElementChild;
    }
    if (C.muzzle) {
      const v = Z.muzzle;
      C.muzzle.style.display = v > 0.01 ? '' : 'none';
      if (v > 0.01 && v < 1) C.muzzle.setAttribute('opacity', f(clamp(v * 1.5, 0, 1))); else C.muzzle.removeAttribute('opacity');
    }
    // VỆT THUỐC NHỎ GÁY: một vệt bóng ướt (lông sẫm lại, một chấm sáng) ở gáy, cùng chỗ `carePoint('scruff')` — hệ của vòng ngực (dời tới vai).
    if (Z.spot > 0.01 && !C.spot && e.nguc) {
      const d = nv.dayThan, fur = (this.mau && this.mau.long) || '#c08a50';
      e.nguc.insertAdjacentHTML('afterend', `<g data-spot55="1" style="display:none"><ellipse cx="${f(-d * 0.45)}" cy="${f(-d * 0.88)}" rx="${f(d * 0.6)}" ry="${f(d * 0.26)}" fill="${chinhSang(fur, -0.45)}" opacity=".8"/>
        <ellipse cx="${f(-d * 0.6)}" cy="${f(-d * 0.95)}" rx="${f(d * 0.2)}" ry="${f(d * 0.08)}" fill="#fff6d6" opacity=".9"/><circle cx="${f(-d * 0.2)}" cy="${f(-d * 0.84)}" r="${f(d * 0.07)}" fill="#fff6d6" opacity=".8"/></g>`);
      C.spot = e.nguc.nextElementSibling;
    }
    if (C.spot) {
      C.spot.style.display = Z.spot > 0.01 ? '' : 'none';
      if (Z.spot > 0.01) { C.spot.setAttribute('transform', `translate(${f(S.x)} ${f(S.y)})`); C.spot.setAttribute('opacity', f(clamp(Z.spot, 0, 1))); }
    }
  }

  /** Số đo cho tools/acting_check.py (đợt 55, `set.careProbe` → `c55`): rọ mõm, vệt thuốc, mức liếm mép, đầu, mõm. */
  clinic55Probe() {
    const C = this._c55 || {}, L = this._clinic55Levels() || { lick: 0, spot: 0, muzzle: 0 }, on = (el) => (el && el.style.display !== 'none' ? el : null), r3 = (x) => +(+x || 0).toFixed(3);
    return { muzzle: on(C.muzzle), spot: on(C.spot), lick: r3(L.lick), muzzleLevel: r3(L.muzzle), spotLevel: r3(L.spot), head: this.el.dau, lips: this.el.moi, leg: this.el.tn };
  }
});
