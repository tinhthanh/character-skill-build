// runtime/person/tet89.js — đợt 89: TẾT — chúc Tết và lì xì.
//   • `bowWish({ times })`: CHẮP TAY VÁI chúc Tết — hai bàn tay úp vào nhau trước ngực (đồ đang cầm cất đi), cúi đầu vái `times` lần (1…3),
//     mắt híp cười; rồi buông tay.
//   • BAO LÌ XÌ: món đồ cầm tay `lixi` (`items: { R: 'lixi' }`, scene "holds": "lixi") — phong bao đỏ viền vàng, chữ "Lộc" cách điệu trên
//     đồng xu vàng. Mang `data-bag` như túi thuốc: `handOverBag` / `takeBag` trao nó bằng HAI TAY (đúng lệ lì xì), không nhảy lúc sang tay;
//     tools/scene.py có bước `["giveLixi", "@bé"]` / `["takeLixi", "@bà"]` (= handOverBag / takeBag với bao lì xì — tools/scenelib/tet89.py).
// Methods of `RigSVG`, installed by runtime/rig-svg.js: `this` is the rig, `RigSVG` its class.
//
// Kênh: `bow89` (0…1 — đang vái: độ cúi), `bows89` (số lần đã vái), `clasp89` (0…1 — hai tay đang chắp).

import { HONG, mix } from './shared.js';

/** BAO LÌ XÌ (đợt 89): hệ cổ tay như túi thuốc (cầm ở mép trên, thân bao treo dưới bàn tay). `data-bag` để handOverBag / takeBag nhận ra. */
export function lixi89(c, { color = '#d7261e', gold = '#f5c542' } = {}) {
  const line = c.lineStroke || c.topShadow || '#3a3f4a';
  return `
        <g data-bag="1" data-lixi89="1" transform="translate(0 10) rotate(90)">
          <rect x="-12" y="0" width="24" height="36" rx="2" fill="${color}" stroke="#7d1410" stroke-width="1.1"/>
          <path d="M -12 0 L 0 9 L 12 0" fill="none" stroke="${gold}" stroke-width="1.6" stroke-linejoin="round"/>
          <rect x="-9.5" y="2.4" width="19" height="31.2" rx="1.2" fill="none" stroke="${gold}" stroke-width=".9"/>
          <circle cx="0" cy="21" r="7.2" fill="${gold}" stroke="#b8860b" stroke-width=".9"/>
          <path d="M -3.6 17.4 h 7.2 M 0 15.6 v 10.8 M -3.4 21.4 l 3.4 2.2 l 3.4 -2.2 M -2.6 26 h 5.2" stroke="${color}" stroke-width="1.3" stroke-linecap="round" fill="none"/>
          <path d="M -9 31 q 2 -2 4 0 t 4 0 t 4 0 t 4 0" stroke="${gold}" stroke-width=".8" fill="none"/>
        </g>
        <g data-grip="1">${[-6.6, -2.2, 2.2, 6.6].map((x, i) => `<rect x="${x - 2.2}" y="-3" width="4.4" height="${10 - (i % 3)}" rx="2.2" fill="${c.skin}" stroke="${line}" stroke-width=".9"/>`).join('')}</g>`;
}

export default (RigSVG) => mix(RigSVG, class {
  /** CHẮP TAY VÁI chúc Tết: hai bàn tay chắp trước ngực, cúi đầu vái `times` lần (1…3), cười híp mắt; rồi buông tay. */
  bowWish({ times = 2 } = {}) {
    if (!(Number.isInteger(times) && times >= 1 && times <= 3)) throw new Error(`[character] bowWish({ times }): times is a whole number from 1 to 3 — got ${JSON.stringify(times)}`);
    this._stand57('bowWish');
    const t = this.tl(), s = this.s, N = this.NGHI, c = this.nv.coThan || 1, keep = this._free68(t), was = s.huong;
    const geo = this._poseGeo({ huong: 0 }), sy = this._shoulderY();
    // Hai lòng bàn tay áp vào nhau giữa ngực (lệch nhau một chút — tay phải úp ngoài tay trái), rồi hạ / nâng theo mỗi lần vái.
    const at = (dy) => ({ L: this._palmTo('L', { x: HONG.x - 3 * c, y: sy + (24 + dy) * c }, geo), R: this._palmTo('R', { x: HONG.x + 3 * c, y: sy + (22 + dy) * c }, geo) });
    const up = at(0), down = at(12);
    this._stage(t, ['L', 'R']);
    if (Math.abs(s.huong) > 0.02) t.to(s, { huong: 0, duration: 0.25, ease: 'sine.inOut' }, 0);
    t.set(s, { tayL: 'mo', tayR: 'mo', bows89: 0 }, 0.05);
    t.to(s, { carryL: 0, carryR: 0, batL: up.L.bat, cangL: up.L.cang, batR: up.R.bat, cangR: up.R.cang, clasp89: 1, cuoi: 1, nhinX: 0, nhinY: 0, duration: 0.45, ease: 'power2.out' }, 0);
    const B0 = 0.55, BOW = 0.9;
    for (let n = 0; n < times; n++) {
      const a = B0 + n * BOW;
      t.to(s, { bow89: 1, dauY: 16, headPitch: 0.9, seat: 0.1, dau: N.dau, matY: 0.75, batL: down.L.bat, cangL: down.L.cang, batR: down.R.bat, cangR: down.R.cang, duration: 0.35, ease: 'power2.inOut' }, a);
      t.set(s, { bows89: n + 1 }, a + 0.35);
      t.to(s, { bow89: 0, dauY: 0, headPitch: 0, seat: 0, matY: 0.3, batL: up.L.bat, cangL: up.L.cang, batR: up.R.bat, cangR: up.R.cang, duration: 0.4, ease: 'power2.inOut' }, a + 0.45);
    }
    const E = B0 + times * BOW;
    t.to(s, { matY: 0, mieng: 0.3, duration: 0.2 }, E - 0.05).to(s, { mieng: 0, duration: 0.25 }, E + 0.4);
    t.to(s, { batL: N.batL, cangL: N.cangL, batR: N.batR, cangR: N.cangR, aimL: 0, aimR: 0, clasp89: 0, duration: 0.35, ease: 'power2.inOut' }, E + 0.15);
    for (const side of Object.keys(keep)) t.to(s, { [side]: 1, duration: 0.15 }, E + 0.5);
    this._khep(t, 0.35, E + 0.5, { ...keep, bows89: 0, huong: was });
    return t;
  }

  /** Số đo (đợt 89 — tools/acting_check.py qua `set.careProbe()` → `c89`): hai lòng bàn tay, đầu, hông (mốc đo độ cúi), độ cúi, số lần vái, bao lì xì đang hiện. */
  tet89Probe() {
    const e = this.el, s = this.s, r3 = (x) => +(+x || 0).toFixed(3);
    const at = (el, x, y) => { const m = el && el.getScreenCTM && el.getScreenCTM(); if (!m) return null; const q = new DOMPoint(x, y).matrixTransform(m); return { x: q.x, y: q.y, px: true }; };
    const lixi = ['R', 'L'].map((k) => (this.holds[k] && s['item' + k] > 0.5 && e['item' + k] ? e['item' + k].querySelector('[data-lixi89]') : null)).find(Boolean) || null;
    return { palmL: at(e.coTayL, 0, 10), palmR: at(e.coTayR, 0, 10), head: e.dau || null, hip: at(this.svg, HONG.x, HONG.y), bow: r3(s.bow89), bows: Math.round(+s.bows89 || 0), clasp: r3(s.clasp89), lixi };
  }
}, {
  lists: { DONG_TAC: ['bowWish'] },      // đợt 89 — chúc Tết
});
