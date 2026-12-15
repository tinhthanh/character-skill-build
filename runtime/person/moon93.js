// runtime/person/moon93.js — đợt 93: the Mid-Autumn festival (Trung thu) — `carryLantern({ secs })`: a red STAR LANTERN (đèn ông sao) on a
// bamboo stick held up high in one hand, a candle glowing inside it (flickering), the lantern swaying from side to side; the eyes look up
// at it, a happy smile. `eatMooncake({ bites })`: a round golden MOONCAKE (bánh trung thu) held up in one hand, brought to the mouth — a
// bite (a round notch in the cake), chewing, a happy face — 1…3 bites; then put away.
// Methods of `RigSVG`, installed by runtime/rig-svg.js: `this` is the rig, `RigSVG` its class.
//
// Kênh: `lantern93` (0…1 — đang giơ đèn), `glow93` (pha lửa nến lập loè), `mooncake93` (0…1 — đang cầm bánh), `bitten93` (số miếng đã cắn).
// Đèn ông sao là dụng cụ 104, bánh trung thu là dụng cụ 105 trong ngăn `gadgetL/R` (hệ cổ tay: lòng bàn tay ở (0, 10), +y theo cẳng tay —
// dụng cụ xoay `gadgetTurn`: cán đèn chĩa lên, bánh đứng thẳng). Cả hai ≥ 101: máy quay lấy trọn chúng (đợt 88) — đèn KHÔNG vẽ quầng sáng
// lớn (quầng ấy sẽ kéo rộng khung), chỉ lòng đèn sáng lên.

import { HONG, mix } from './shared.js';

const LANTERN_K93 = 1.8;                           // đèn vẽ to bấy nhiêu lần (quanh lòng bàn tay)
const STICK93 = 58;                                // cán tre: từ lòng bàn tay tới đáy ngôi sao (đơn vị dụng cụ)
const STAR_R93 = 28, STAR_IN93 = 12.5;                // ngôi sao năm cánh: bán kính ngoài / trong
const STAR_C93 = 10 + STICK93 + STAR_R93 * 0.8;    // tâm ngôi sao trên trục cán (+y: chĩa theo cán — lên trời khi giơ)
const CAKE_K93 = 1.7;                             // bánh trung thu
const CAKE_R93 = 15, CAKE_C93 = -12;               // bán kính bánh, tâm bánh (đứng thẳng: −y lên trên — trên lòng bàn tay)
const BITE_R93 = 6.5;                              // vết cắn: hình tròn khuyết ở mép trên
const BITES93 = [[4, CAKE_C93 - CAKE_R93 - 1.5], [-5, CAKE_C93 - CAKE_R93 - 0.5], [11, CAKE_C93 - CAKE_R93 + 3.5]];

// Ngôi sao: một cánh chĩa theo +y (lên trời khi cán chĩa lên); hệ dụng cụ đã xoay — vẽ trong hệ ấy.
const star = (r, rIn) => Array.from({ length: 10 }, (_, i) => { const a = Math.PI / 2 + i * Math.PI / 5, q = i % 2 ? rIn : r; return `${(q * Math.cos(a)).toFixed(2)} ${(STAR_C93 + q * Math.sin(a)).toFixed(2)}`; });
// Mép bánh sau `n` miếng cắn: 72 điểm trên vòng tròn, điểm nào nằm trong một vết cắn thì đẩy ra mép vết cắn (khuyết vào).
const cakePath93 = (n) => 'M ' + Array.from({ length: 72 }, (_, i) => {
  const a = i * Math.PI / 36;
  let x = CAKE_R93 * Math.cos(a), y = CAKE_C93 + CAKE_R93 * Math.sin(a);
  for (const [bx, by] of BITES93.slice(0, n)) {
    const d = Math.hypot(x - bx, y - by);
    if (d < BITE_R93) { const k = BITE_R93 / Math.max(d, 0.01), cx = 0, cy = CAKE_C93, tx = bx + (x - bx) * k, ty = by + (y - by) * k; x = Math.hypot(tx - cx, ty - cy) < CAKE_R93 ? tx : x; y = Math.hypot(tx - cx, ty - cy) < CAKE_R93 ? ty : y; }
  }
  return `${x.toFixed(2)} ${y.toFixed(2)}`;
}).join(' L ') + ' Z';
const CAKE_PATHS93 = [0, 1, 2, 3].map(cakePath93);

const LANTERN93 = `<g data-gadget="104" data-lantern93="1"><g transform="translate(0 10) scale(${LANTERN_K93}) translate(0 -10)">
    <path d="M 0 6 L 0 ${10 + STICK93 + 2}" stroke="#a5793d" stroke-width="2.6" stroke-linecap="round"/>
    <path d="M 0 6 L 0 ${10 + STICK93 + 2}" stroke="#d9b26a" stroke-width="1" stroke-linecap="round"/>
    <polygon points="${star(STAR_R93 + 1.6, STAR_IN93 + 0.8).join(' ')}" fill="#ffd23f" stroke="#8c1f1f" stroke-width="1.2" stroke-linejoin="round"/>
    <polygon points="${star(STAR_R93, STAR_IN93).join(' ')}" fill="#e2342f" stroke="#ffd23f" stroke-width="1" stroke-linejoin="round"/>
    <circle data-glow93="1" cx="0" cy="${STAR_C93}" r="7" fill="#fff3a0"/>
    <circle cx="0" cy="${STAR_C93}" r="2.6" fill="#ffffff"/>
    ${[234, 306].map((deg) => { const a = deg * Math.PI / 180, x = STAR_R93 * Math.cos(a), y = STAR_C93 + STAR_R93 * Math.sin(a); return `<path d="M ${x.toFixed(2)} ${y.toFixed(2)} l 0 -9" stroke="#ffd23f" stroke-width="1.6" stroke-linecap="round"/><circle cx="${x.toFixed(2)}" cy="${(y - 10).toFixed(2)}" r="1.8" fill="#e2342f"/>`; }).join('')}
  </g></g>`;
const MOONCAKE93 = `<g data-gadget="105" data-mooncake93="1"><g transform="translate(0 10) scale(${CAKE_K93}) translate(0 -10)">
    <path data-cake93="1" d="${CAKE_PATHS93[0]}" fill="#d9952f" stroke="#7a4a14" stroke-width="1.3" stroke-linejoin="round"/>
    <circle cx="0" cy="${CAKE_C93}" r="${CAKE_R93 * 0.62}" fill="none" stroke="#a8661c" stroke-width="1.2"/>
    ${[0, 1, 2, 3, 4, 5, 6, 7].map((i) => { const a = i * Math.PI / 4, r = CAKE_R93 * 0.62; return `<path d="M ${(r * 0.45 * Math.cos(a)).toFixed(2)} ${(CAKE_C93 + r * 0.45 * Math.sin(a)).toFixed(2)} L ${(r * 0.85 * Math.cos(a)).toFixed(2)} ${(CAKE_C93 + r * 0.85 * Math.sin(a)).toFixed(2)}" stroke="#a8661c" stroke-width="1"/>`; }).join('')}
    <circle cx="0" cy="${CAKE_C93}" r="2.2" fill="#a8661c"/>
  </g></g>`;

export default (RigSVG) => mix(RigSVG, class {
  /**
   * RƯỚC ĐÈN ÔNG SAO: một tay giơ cao chiếc đèn ông sao đỏ trên cán tre (cán chĩa lên, chếch ra ngoài), nến trong lòng đèn sáng lập loè; đèn
   * đung đưa qua lại theo nhịp tay suốt `secs` giây (1,5…6); mắt ngước nhìn đèn, cười. Rồi hạ đèn xuống. Đứng; đồ đang cầm cất đi rồi lấy lại.
   * `side` ('left' | 'right', đợt 94): giơ đèn ở bên ấy của người (bên trái / phải màn hình) — tay ở bên ấy cầm; không nói thì tay phải.
   */
  carryLantern({ secs = 3, side = null } = {}) {
    if (!(typeof secs === 'number' && secs >= 1.5 && secs <= 6)) throw new Error(`[character] carryLantern({ secs }): secs is 1.5 to 6 seconds — got ${JSON.stringify(secs)}`);
    if (side !== null && side !== 'left' && side !== 'right') throw new Error(`[character] carryLantern({ side }): side is "left" or "right" — got ${JSON.stringify(side)}`);
    this._stand57('carryLantern');
    const t = this.tl(), s = this.s, N = this.NGHI, c = this.nv.coThan || 1, keep = this._free68(t), was = s.huong;
    const geo = this._poseGeo({ huong: 0 }), sy = this._shoulderY();
    const k = side ? ((geo.R.x > geo.L.x) === (side === 'right') ? 'R' : 'L') : 'R', m = geo[k].x < geo[k === 'R' ? 'L' : 'R'].x ? -1 : 1;      // m: phía ngoài của tay cầm
    // Lòng bàn tay cao hơn vai, chìa ra ngoài (tay chibi ngắn — không với quá đầu); cán dài chĩa lên, chếch ra ngoài 28°: ngôi sao lên ngang đỉnh đầu,
    // bên cạnh đầu (không che mặt).
    const palm = { x: geo[k].x + m * 46 * c, y: sy - 28 * c }, a = this._tipTo57(k, palm, geo, 10), th = -90 + m * 28;
    const spin = (k === 'L' ? -1 : 1) * (((th - a.dir + 540) % 360) - 180);
    this._stage(t, [k]);
    if (Math.abs(s.huong) > 0.02) t.to(s, { huong: 0, duration: 0.25, ease: 'sine.inOut' }, 0);
    // Đèn hiện ra khi tay đã giơ gần xong (đang giơ thì cán quét một vòng rộng ra tận mép khung), cất ngay lúc bắt đầu hạ tay.
    t.set(s, { ['tay' + k]: 'nam' }, 0.05);
    t.to(s, { ['carry' + k]: 0, ['bat' + k]: a.bat, ['cang' + k]: a.cang, cuoi: 1, nhinX: m * 0.6, nhinY: -1.6, duration: 0.45, ease: 'power2.out' }, 0);
    t.set(s, { ['gadget' + k]: 104, ['gadgetTurn' + k]: spin, lantern93: 1 }, 0.42);
    const S0 = 0.6, SWING = 0.6, n = Math.max(2, Math.round(secs / SWING));
    t.fromTo(s, { glow93: 0 }, { glow93: (S0 + n * SWING) * 6, duration: S0 + n * SWING, ease: 'none', immediateRender: false }, 0);
    // ĐUNG ĐƯA: cán đèn lắc qua lại quanh bàn tay (± 9°), thân nghiêng theo một chút.
    for (let i = 0; i < n; i++) {
      const side = i % 2 ? -1 : 1;
      t.to(s, { ['gadgetTurn' + k]: spin + side * 9 * (k === 'L' ? -1 : 1), than: N.than + side * 2, duration: SWING, ease: 'sine.inOut' }, S0 + i * SWING);
    }
    const E = S0 + n * SWING;
    t.set(s, { ['gadget' + k]: 0, ['gadgetTurn' + k]: 0, lantern93: 0 }, E);
    t.to(s, { ['bat' + k]: N['bat' + k], ['cang' + k]: N['cang' + k], aimL: 0, aimR: 0, than: N.than, nhinX: 0, nhinY: 0, duration: 0.35, ease: 'power2.inOut' }, E);
    t.set(s, { ['tay' + k]: 'mo' }, E + 0.35);
    for (const side of Object.keys(keep)) t.to(s, { [side]: 1, duration: 0.15 }, E + 0.4);
    this._khep(t, 0.35, E + 0.4, { ...keep, huong: was });
    return t;
  }

  /**
   * ĂN BÁNH TRUNG THU: một tay cầm chiếc bánh nướng tròn trước ngực, nhìn bánh, cười; đưa lên miệng, há miệng CẮN — mép bánh khuyết một miếng —
   * hạ bánh xuống, NHAI (miệng nhóp nhép), cười híp mắt; `bites` miếng (1…3). Rồi cất bánh. Đứng nhìn ra người xem.
   */
  eatMooncake({ bites = 2 } = {}) {
    if (!(Number.isInteger(bites) && bites >= 1 && bites <= 3)) throw new Error(`[character] eatMooncake({ bites }): bites is a whole number from 1 to 3 — got ${JSON.stringify(bites)}`);
    this._stand57('eatMooncake');
    const t = this.tl(), s = this.s, N = this.NGHI, c = this.nv.coThan || 1, keep = this._free68(t), was = s.huong;
    const geo = this._poseGeo({ huong: 0 }), k = 'R', sy = this._shoulderY();
    // Bánh đứng thẳng trên lòng bàn tay: mép trên bánh cách lòng bàn tay (10 − (CAKE_C − R)) đơn vị dụng cụ (× 1,3 — bàn tay vẽ to hơn tỉ lệ đo).
    const u = this._handUnit57(k), lift = (10 - (CAKE_C93 - CAKE_R93)) * CAKE_K93 * u * 1.3;
    const upright = (p) => { const a = this._tipTo57(k, p, geo, 10); return { bat: a.bat, cang: a.cang, spin: (k === 'L' ? -1 : 1) * (((90 - a.dir + 540) % 360) - 180) }; };
    const chest = upright({ x: HONG.x + (geo.R.x < geo.L.x ? -1 : 1) * 10 * c, y: Math.max(sy + 34 * c, geo.mouth.y + lift + 26 * c) });
    const mouth = upright({ x: geo.mouth.x, y: geo.mouth.y + lift - 4 * c });
    this._stage(t, [k]);
    if (Math.abs(s.huong) > 0.02) t.to(s, { huong: 0, duration: 0.25, ease: 'sine.inOut' }, 0);
    t.set(s, { ['gadget' + k]: 105, ['tay' + k]: 'mo', bitten93: 0 }, 0.05);
    t.to(s, { mooncake93: 1, ['carry' + k]: 0, ['bat' + k]: chest.bat, ['cang' + k]: chest.cang, ['gadgetTurn' + k]: chest.spin, cuoi: 1, nhinX: 0, nhinY: 1.2, duration: 0.4, ease: 'power2.out' }, 0);
    const B0 = 0.6, BITE = 1.7;
    for (let i = 0; i < bites; i++) {
      const b = B0 + i * BITE;
      // Đưa lên miệng, há miệng; CẮN: miệng khép, bánh khuyết thêm một miếng; hạ xuống, nhai.
      t.to(s, { ['bat' + k]: mouth.bat, ['cang' + k]: mouth.cang, ['gadgetTurn' + k]: mouth.spin, mieng: 0.55, nhinY: 0.6, duration: 0.3, ease: 'power2.out' }, b);
      t.to(s, { mieng: 0, duration: 0.08, ease: 'power2.in' }, b + 0.38);
      t.set(s, { bitten93: i + 1 }, b + 0.42);
      t.to(s, { ['bat' + k]: chest.bat, ['cang' + k]: chest.cang, ['gadgetTurn' + k]: chest.spin, nhinY: 0, duration: 0.3, ease: 'power2.inOut' }, b + 0.5);
      for (let j = 0; j < 3; j++) t.to(s, { mieng: 0.22, duration: 0.12, ease: 'sine.out' }, b + 0.6 + j * 0.3).to(s, { mieng: 0.02, duration: 0.12, ease: 'sine.in' }, b + 0.75 + j * 0.3);
      t.to(s, { matY: 0.6, cuoi: 1, duration: 0.15 }, b + 0.6).to(s, { matY: 0, duration: 0.2 }, b + 1.45);       // ngon — cười híp mắt
    }
    const E = B0 + bites * BITE;
    t.to(s, { ['bat' + k]: N['bat' + k], ['cang' + k]: N['cang' + k], ['gadgetTurn' + k]: 0, aimL: 0, aimR: 0, nhinY: 0, mieng: 0, mooncake93: 0, duration: 0.35, ease: 'power2.inOut' }, E);
    t.set(s, { ['gadget' + k]: 0, bitten93: 0 }, E + 0.35);
    for (const side of Object.keys(keep)) t.to(s, { [side]: 1, duration: 0.15 }, E + 0.4);
    this._khep(t, 0.35, E + 0.4, { ...keep, huong: was });
    return t;
  }

  // ── VẼ (gọi trong apDung, cạnh `_drawParty87`): đèn ông sao (nến lập loè), bánh trung thu (các vết cắn).
  _drawMoon93() {
    const e = this.el, s = this.s;
    for (const side of ['L', 'R']) {
      const box = e['gadget' + side], kind = Math.round(s['gadget' + side]);
      if (!box || (kind !== 104 && kind !== 105)) continue;
      let tool = box.querySelector(kind === 104 ? '[data-lantern93]' : '[data-mooncake93]');
      if (!tool) { box.insertAdjacentHTML('beforeend', kind === 104 ? LANTERN93 : MOONCAKE93); tool = box.lastElementChild; }
      tool.style.display = '';
      if (kind === 104) {
        const fl = +s.glow93 || 0, glow = tool.querySelector('[data-glow93]');
        glow.setAttribute('opacity', (0.75 + 0.25 * Math.sin(fl * 7.3) * Math.sin(fl * 3.1 + 1)).toFixed(2));
        glow.setAttribute('r', (6.5 + 1.2 * Math.sin(fl * 5.7)).toFixed(2));
      } else {
        const n = Math.max(0, Math.min(3, Math.round(+s.bitten93 || 0)));
        tool.querySelector('[data-cake93]').setAttribute('d', CAKE_PATHS93[n]);
      }
    }
  }

  /** Số đo (đợt 93 — tools/acting_check.py qua `set.careProbe()` → `c93`): đèn, tâm ngôi sao, lòng đèn sáng; bánh, mép trên bánh, số vết cắn; miệng, đầu, mắt. */
  moon93Probe() {
    const e = this.el, s = this.s, r3 = (x) => +(+x || 0).toFixed(3), on = (el) => (el && el.style.display !== 'none' ? el : null);
    const find = (kind, sel) => { for (const side of ['L', 'R']) if (Math.round(s['gadget' + side]) === kind && e['gadget' + side]) return e['gadget' + side].querySelector(sel); return null; };
    const lantern = on(find(104, '[data-lantern93]')), cake = on(find(105, '[data-mooncake93]'));
    const at = (el, x, y) => { const m = el && el.getScreenCTM && el.getScreenCTM(); if (!m) return null; const q = new DOMPoint(x, y).matrixTransform(m); return { x: q.x, y: q.y, px: true }; };
    const glow = lantern ? lantern.querySelector('[data-glow93]') : null;
    return { lantern, star: lantern ? at(lantern, 0, 10 + (STAR_C93 - 10) * LANTERN_K93) : null, glow: glow ? r3(glow.getAttribute('opacity')) : 0,
             cake, cakeTop: cake ? at(cake, 0, 10 + (CAKE_C93 - CAKE_R93 - 10) * CAKE_K93) : null, bites: cake ? Math.round(+s.bitten93 || 0) : 0,
             palmR: at(e.coTayR, 0, 10), palmL: at(e.coTayL, 0, 10), mouth: e.mieng || null, face: e.dau || null, open: r3(s.mieng), look: r3(s.nhinY), squint: r3(s.matY) };
  }
}, {
  lists: { DONG_TAC: ['carryLantern', 'eatMooncake'] },      // đợt 93 — Trung thu
});
