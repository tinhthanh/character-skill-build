// runtime/person/party87.js — đợt 87: a birthday party — `blowCandles({ candles, wish })`: a birthday cake held up on a plate in both hands,
// the candles burning (flames flickering); the eyes shut for a wish, then a lean in and a big round-lipped BLOW — puffs of air from the mouth,
// the flames go out one after another, wisps of smoke curl up; a happy grin. `popConfetti()`: a party popper held up and out, the other hand
// pulls its string — POP: a flash at the mouth of the tube and a burst of coloured paper that flies up and flutters down.
// Methods of `RigSVG`, installed by runtime/rig-svg.js: `this` is the rig, `RigSVG` its class.
//
// Kênh: `cake87` (0…1 — đang bưng bánh, số đo), `blown87` (số nến đã tắt, có phần lẻ), `flick87` (pha lửa lập loè), `smoke87` (0…1 khói),
// `puff87` (0…1 hơi thổi), `candles87` (số nến trên bánh), `confetti87` (0…1 pha giấy bay — 0 / 1: không có), `pop87` (0…1 chớp ở miệng ống), `popAim87` (hướng giấy bung, độ trên màn hình).
// Bánh kem là dụng cụ 102, ống pháo giấy là dụng cụ 103 trong ngăn `gadgetL/R` (hệ cổ tay: lòng bàn tay ở (0, 10), +y theo cẳng tay — dụng cụ
// xoay `gadgetTurn` cho đứng thẳng / chĩa lên); hơi thổi và giấy màu ở lớp `data-party87` ở GỐC SVG (máy quay không đo nó) — dựng lần đầu cần.

import { HONG, RAD, clamp, mix } from './shared.js';

const CANDLE_X87 = [-14, 0, 14, -7, 7];          // chỗ cắm nến trên mặt bánh (1…5 cây: lấy theo thứ tự đẹp)
const CANDLE_ORDER87 = { 1: [1], 2: [3, 4], 3: [0, 1, 2], 4: [0, 3, 4, 2], 5: [0, 3, 1, 4, 2] };
const CAKE_TOP87 = -26;
const CAKE_K87 = 1.6;                             // bánh vẽ to bấy nhiêu lần (quanh lòng bàn tay)
const POP_K87 = 1.8;                              // ống pháo giấy                           // mặt bánh (hệ dụng cụ, đã xoay đứng thẳng: −y lên trên)
const TUBE87 = 34;                                // miệng ống pháo giấy cách lòng bàn tay
const PAPER87 = ['#ff5fa2', '#3fa9f5', '#ffbf1f', '#7ed957', '#b57bff', '#ff8a3d'];
const BITS87 = Array.from({ length: 18 }, (_, i) => ({ a: -40 + (i * 47) % 80, v: 0.75 + ((i * 37) % 10) / 20, c: PAPER87[i % 6], r: (i * 53) % 360, w: i % 3 }));

const CAKE87 = `<g data-gadget="102" data-cake87="1"><g transform="translate(0 10) scale(${CAKE_K87}) translate(0 -10)">
    <ellipse cx="0" cy="10" rx="34" ry="6" fill="#f4f6f8" stroke="#8d99a6" stroke-width="1.2"/>
    <path d="M -26 8 L -26 ${CAKE_TOP87} L 26 ${CAKE_TOP87} L 26 8 Z" fill="#ffd8e4" stroke="#b06a83" stroke-width="1.3"/>
    <path d="M -26 -10 H 26" stroke="#ffffff" stroke-width="4"/>
    <path d="M -26 ${CAKE_TOP87} Q -22 ${CAKE_TOP87 + 9} -17 ${CAKE_TOP87 + 3} Q -12 ${CAKE_TOP87 + 10} -6 ${CAKE_TOP87 + 3} Q 0 ${CAKE_TOP87 + 10} 6 ${CAKE_TOP87 + 3} Q 12 ${CAKE_TOP87 + 10} 17 ${CAKE_TOP87 + 3} Q 22 ${CAKE_TOP87 + 9} 26 ${CAKE_TOP87} Z" fill="#ffffff" stroke="#b06a83" stroke-width="1"/>
    <ellipse cx="0" cy="${CAKE_TOP87}" rx="26" ry="5" fill="#fff4f7" stroke="#b06a83" stroke-width="1.1"/>
    ${[-18, -8, 4, 15].map((x, i) => `<circle cx="${x}" cy="${-2 + (i % 2) * 4}" r="2" fill="${PAPER87[i]}"/>`).join('')}
    ${CANDLE_X87.map((x, i) => `<g data-candle87="${i}" style="display:none">
      <rect x="${x - 2.2}" y="${CAKE_TOP87 - 16}" width="4.4" height="16" rx="1" fill="${PAPER87[i]}" stroke="#6a4a5a" stroke-width=".7"/>
      <path d="M ${x - 2.2} ${CAKE_TOP87 - 12} L ${x + 2.2} ${CAKE_TOP87 - 9} M ${x - 2.2} ${CAKE_TOP87 - 6} L ${x + 2.2} ${CAKE_TOP87 - 3}" stroke="#ffffff" stroke-width="1"/>
      <path d="M ${x} ${CAKE_TOP87 - 16} V ${CAKE_TOP87 - 19}" stroke="#333" stroke-width=".8"/>
      <g data-flame87="1" transform="translate(${x} ${CAKE_TOP87 - 19})"><path d="M 0 -11 C 4 -6 4.5 -1 0 1 C -4.5 -1 -4 -6 0 -11 Z" fill="#ffb300" stroke="#e65100" stroke-width=".7"/><path d="M 0 -6 C 1.8 -3 2 -1 0 0 C -2 -1 -1.8 -3 0 -6 Z" fill="#fff59d"/></g>
      <path data-smoke87="1" d="M ${x} ${CAKE_TOP87 - 20} c -3 -4 3 -7 0 -11 c -3 -4 3 -7 0 -11" stroke="#9e9e9e" stroke-width="1.6" fill="none" stroke-linecap="round" style="display:none"/>
    </g>`).join('')}
  </g></g>`;
const POPPER87 = `<g data-gadget="103" data-popper87="1"><g transform="translate(0 10) scale(${POP_K87}) translate(0 -10)">
    <path d="M -5 0 L 5 0 L 9 ${TUBE87} L -9 ${TUBE87} Z" fill="#e2445c" stroke="#8c1f33" stroke-width="1.2" stroke-linejoin="round"/>
    <path d="M -6 8 L 6.6 12 M -7 18 L 7.6 22 M -8 28 L 8.6 32" stroke="#ffd23f" stroke-width="2.2"/>
    <ellipse cx="0" cy="${TUBE87}" rx="9" ry="2.6" fill="#ffd23f" stroke="#8c1f33" stroke-width="1"/>
    <path data-string87="1" d="M 0 0 Q 2 -6 0 -12" stroke="#f5f5f5" stroke-width="1.2" fill="none"/>
    <circle data-tube87="1" cx="0" cy="${TUBE87 + 2}" r="0.6" fill="none"/>
  </g></g>`;

export default (RigSVG) => mix(RigSVG, class {
  /**
   * THỔI NẾN: hai tay bưng chiếc bánh kem có `candles` cây nến đang cháy (1…5) trước ngực; nhắm mắt ƯỚC `wish` giây (0,5…4), mở mắt, cúi tới, chu
   * môi THỔI — hơi thổi phù ra, nến tắt lần lượt, khói bốc lên — rồi cười tươi; hạ bánh xuống. Đứng nhìn ra người xem; đồ đang cầm cất đi rồi lấy lại.
   */
  blowCandles({ candles = 3, wish = 1.2 } = {}) {
    if (!(Number.isInteger(candles) && candles >= 1 && candles <= 5)) throw new Error(`[character] blowCandles({ candles }): candles is a whole number from 1 to 5 — got ${JSON.stringify(candles)}`);
    if (!(typeof wish === 'number' && wish >= 0.5 && wish <= 4)) throw new Error(`[character] blowCandles({ wish }): wish is 0.5 to 4 seconds — got ${JSON.stringify(wish)}`);
    this._stand57('blowCandles');
    const t = this.tl(), s = this.s, N = this.NGHI, c = this.nv.coThan || 1, keep = this._free68(t), was = s.huong;
    const geo = this._poseGeo({ huong: 0 }), k = 'R', o = 'L', m = geo.R.x < geo.L.x ? -1 : 1, sy = this._shoulderY();
    // Lòng bàn tay R đỡ giữa đáy đĩa (bánh đứng thẳng: +y của dụng cụ chĩa xuống), tay L đỡ mép đĩa bên kia.
    // Ngọn lửa cao nhất ở ngay dưới miệng: lòng bàn tay thấp hơn miệng đúng chiều cao bánh + nến (đơn vị bàn tay → khung), không dưới chừng ấy so với vai.
    const u = this._handUnit57(k), tall = (10 - (CAKE_TOP87 - 30)) * CAKE_K87 * u * 1.3;      // × 1,3: bàn tay vẽ to hơn tỉ lệ đo (đo trên hình: lửa vừa dưới miệng)
    const palm = { x: HONG.x, y: Math.max(sy + 40 * c, geo.mouth.y + 10 * c + tall) }, a = this._tipTo57(k, palm, geo, 10);
    const spin = (k === 'L' ? -1 : 1) * (((90 - a.dir + 540) % 360) - 180);
    const other = this._palmTo(o, { x: HONG.x - m * 30 * c, y: palm.y + 2 * c }, geo);
    this._stage(t, [k, o]);
    if (Math.abs(s.huong) > 0.02) t.to(s, { huong: 0, duration: 0.25, ease: 'sine.inOut' }, 0);
    t.set(s, { ['gadget' + k]: 102, ['tay' + k]: 'mo', ['tay' + o]: 'mo', candles87: candles, blown87: 0, smoke87: 0, puff87: 0 }, 0.05);
    t.to(s, { cake87: 1, cuoi: 1, nhinX: 0, nhinY: 1.4, ['carry' + k]: 0, ['carry' + o]: 0, ['bat' + k]: a.bat, ['cang' + k]: a.cang, ['gadgetTurn' + k]: spin,
              ['bat' + o]: other.bat, ['cang' + o]: other.cang, duration: 0.4, ease: 'power2.out' }, 0);
    const W0 = 0.55, B0 = W0 + wish + 0.35, BLOW = 0.35 + 0.22 * candles;
    t.fromTo(s, { flick87: 0 }, { flick87: (B0 + BLOW) * 7, duration: B0 + BLOW, ease: 'none', immediateRender: false }, 0);
    // ƯỚC: mắt nhắm, mỉm cười, đầu hơi nghiêng.
    t.to(s, { matY: 0.9, dau: N.dau + 5, duration: 0.3, ease: 'sine.inOut' }, W0).to(s, { matY: 0, dau: N.dau, duration: 0.25, ease: 'sine.inOut' }, W0 + wish);
    // THỔI: cúi tới, chu môi, phồng hơi; nến tắt lần lượt.
    t.to(s, { dauY: 10, mieng: 0.32, chum: 1, cuoi: 0.2, duration: 0.25, ease: 'power2.out' }, B0 - 0.2);
    t.to(s, { puff87: 1, duration: 0.12, ease: 'power1.out' }, B0).to(s, { puff87: 0, duration: 0.2, ease: 'power1.in' }, B0 + BLOW - 0.1);
    t.fromTo(s, { blown87: 0 }, { blown87: candles, duration: BLOW - 0.15, ease: 'none', immediateRender: false }, B0 + 0.1);
    t.fromTo(s, { smoke87: 0 }, { smoke87: 1, duration: BLOW + 0.9, ease: 'none', immediateRender: false }, B0 + 0.15);      // khói bay tới lúc cất bánh
    const E = B0 + BLOW;
    t.to(s, { dauY: 0, mieng: 0.45, chum: 0, cuoi: 1, nhinY: 0, duration: 0.3, ease: 'back.out(2)' }, E);      // tắt hết: cười toe
    t.to(s, { mieng: 0, duration: 0.3 }, E + 0.8);
    const D = E + 1.35;
    t.to(s, { ['bat' + k]: N['bat' + k], ['cang' + k]: N['cang' + k], ['bat' + o]: N['bat' + o], ['cang' + o]: N['cang' + o], ['gadgetTurn' + k]: 0, aimL: 0, aimR: 0, cake87: 0, duration: 0.35, ease: 'power2.inOut' }, D - 0.3);
    t.set(s, { ['gadget' + k]: 0, smoke87: 0, blown87: 0 }, D + 0.05);
    for (const side of Object.keys(keep)) t.to(s, { [side]: 1, duration: 0.15 }, D + 0.1);
    this._khep(t, 0.35, D + 0.1, { ...keep, huong: was });
    return t;
  }

  /**
   * BẮN PHÁO GIẤY: một tay giơ ỐNG PHÁO GIẤY chếch lên trời phía trước, tay kia nắm dây giật — BỤP: chớp sáng ở miệng ống, giấy màu bung lên rồi
   * rơi lả tả; cười, mắt nhìn theo. Rồi hạ ống xuống.
   */
  popConfetti() {
    this._stand57('popConfetti');
    const t = this.tl(), s = this.s, N = this.NGHI, c = this.nv.coThan || 1, keep = this._free68(t), was = s.huong;
    const geo = this._poseGeo({ huong: 0 }), k = 'R', o = 'L', m = geo.R.x < geo.L.x ? -1 : 1, sy = this._shoulderY();
    const palm = { x: geo[k].x + m * 34 * c, y: sy - 46 * c }, a = this._tipTo57(k, palm, geo, 10), th = -90 + m * 24;     // ống chĩa lên, chếch ra ngoài
    const spin = (k === 'L' ? -1 : 1) * (((th - a.dir + 540) % 360) - 180);
    const pull = this._palmTo(o, { x: palm.x - m * 14 * c, y: palm.y + 26 * c }, geo), yank = this._palmTo(o, { x: palm.x - m * 24 * c, y: palm.y + 60 * c }, geo);
    this._stage(t, [k, o]);
    if (Math.abs(s.huong) > 0.02) t.to(s, { huong: 0, duration: 0.25, ease: 'sine.inOut' }, 0);
    t.set(s, { ['gadget' + k]: 103, ['tay' + k]: 'nam', ['tay' + o]: 'nam', confetti87: 0, pop87: 0, popAim87: -90 + m * 30 }, 0.05);      // giấy bung chếch ra ngoài, không qua mặt
    t.to(s, { ['carry' + k]: 0, ['carry' + o]: 0, ['bat' + k]: a.bat, ['cang' + k]: a.cang, ['gadgetTurn' + k]: spin, ['bat' + o]: pull.bat, ['cang' + o]: pull.cang,
              cuoi: 1, nhinY: -1.2, duration: 0.45, ease: 'power2.out' }, 0);
    t.to(s, { matY: 0.5, duration: 0.15 }, 0.55);                                                  // nheo mắt chờ tiếng nổ
    const P = 0.85, FLY = 1.7;
    t.to(s, { ['bat' + o]: yank.bat, ['cang' + o]: yank.cang, duration: 0.1, ease: 'power3.in' }, P - 0.1);
    t.fromTo(s, { pop87: 1 }, { pop87: 0, duration: 0.3, ease: 'power1.out', immediateRender: false }, P);
    t.fromTo(s, { confetti87: 0.001 }, { confetti87: 1, duration: FLY, ease: 'none', immediateRender: false }, P);
    t.to(s, { matY: 0, mieng: 0.55, cuoi: 1, nhinY: -1.8, duration: 0.2, ease: 'back.out(2)' }, P + 0.05);   // "Yeee!"
    t.to(s, { mieng: 0.2, nhinY: 0.5, duration: 0.6, ease: 'sine.inOut' }, P + 0.8);                    // nhìn giấy rơi xuống
    const E = P + FLY;
    t.set(s, { confetti87: 0 }, E);
    t.to(s, { ['bat' + k]: N['bat' + k], ['cang' + k]: N['cang' + k], ['bat' + o]: N['bat' + o], ['cang' + o]: N['cang' + o], ['gadgetTurn' + k]: 0, aimL: 0, aimR: 0, mieng: 0, nhinY: 0, duration: 0.35, ease: 'power2.inOut' }, E);
    t.set(s, { ['gadget' + k]: 0, ['tay' + k]: 'mo', ['tay' + o]: 'mo' }, E + 0.35);
    for (const side of Object.keys(keep)) t.to(s, { [side]: 1, duration: 0.15 }, E + 0.4);
    this._khep(t, 0.35, E + 0.4, { ...keep, huong: was });
    return t;
  }

  // MŨ SINH NHẬT (`wear('partyHat')`): nón giấy sọc, quả bông trên chóp, đội nghiêng trên đỉnh đầu — trong nhóm mũ (`muG`, đi theo mái tóc),
  // dựng lần đầu đội.
  _hat87(e) {
    const on = this.wearing.has('partyHat');
    if (!on && !e.hat87) return;
    if (!e.hat87 && e.muG) {
      e.muG.insertAdjacentHTML('beforeend', `<g data-partyhat87="1"><g transform="translate(12 -72) rotate(16)">
        <path d="M -20 0 L 0 -58 L 20 0 Q 0 7 -20 0 Z" fill="#3fa9f5" stroke="#1d5f8c" stroke-width="1.8" stroke-linejoin="round"/>
        <path d="M -15 -13 L 14 -18 M -10.5 -27 L 9.5 -31 M -6 -41 L 5 -44" stroke="#ffd23f" stroke-width="4.2" stroke-linecap="round"/>
        <path d="M -20 0 Q 0 7 20 0" stroke="#ff5fa2" stroke-width="4" fill="none" stroke-linecap="round"/>
        <circle cx="0" cy="-60" r="7" fill="#ff5fa2" stroke="#a3245c" stroke-width="1.4"/></g></g>`);
      e.hat87 = e.muG.lastElementChild;
    }
    if (e.hat87) e.hat87.style.display = on ? '' : 'none';
  }

  // ── VẼ (gọi trong apDung, cạnh `_drawMusic86`): bánh kem (nến, lửa, khói), ống pháo giấy; hơi thổi và giấy màu ở lớp gốc.
  _drawParty87() {
    const e = this.el, s = this.s, f = (v) => v.toFixed(2);
    let cake = null, popper = null;
    for (const side of ['L', 'R']) {
      const box = e['gadget' + side], kind = Math.round(s['gadget' + side]);
      if (!box || (kind !== 102 && kind !== 103)) continue;
      const sel = kind === 102 ? '[data-cake87]' : '[data-popper87]';
      let tool = box.querySelector(sel);
      if (!tool) { box.insertAdjacentHTML('beforeend', kind === 102 ? CAKE87 : POPPER87); tool = box.lastElementChild; }
      tool.style.display = '';
      if (kind === 102) cake = tool; else popper = tool;
    }
    if (cake) {
      const n = Math.round(+s.candles87 || 3), order = CANDLE_ORDER87[n] || CANDLE_ORDER87[3], blown = +s.blown87 || 0, smoke = clamp(+s.smoke87 || 0, 0, 1), fl = +s.flick87 || 0;
      cake.querySelectorAll('[data-candle87]').forEach((g) => {
        const i = +g.getAttribute('data-candle87'), at = order.indexOf(i);
        g.style.display = at < 0 ? 'none' : '';
        if (at < 0) return;
        const lit = blown < at + 0.5, flame = g.querySelector('[data-flame87]'), wisp = g.querySelector('[data-smoke87]');
        flame.style.display = lit ? '' : 'none';
        if (lit) { const x = CANDLE_X87[i], w = 1 + 0.12 * Math.sin(fl * 6.3 + i * 2), h = 1 + 0.18 * Math.sin(fl * 9.1 + i); flame.setAttribute('transform', `translate(${x} ${CAKE_TOP87 - 19}) scale(${f(w)} ${f(h)})`); }
        const on = !lit && smoke > 0.01 && smoke < 0.99;
        wisp.style.display = on ? '' : 'none';
        if (on) { wisp.setAttribute('opacity', f(Math.min(1, (1 - smoke) * 1.6))); wisp.setAttribute('transform', `translate(0 ${f(-smoke * 10)})`); }
      });
    }
    if (popper) {
      const str = popper.querySelector('[data-string87]'), pulled = (+s.confetti87 || 0) > 0;
      str.setAttribute('d', pulled ? 'M 0 0 Q 3 -10 1 -22' : 'M 0 0 Q 2 -6 0 -12');
    }
    // Lớp gốc: hơi thổi (từ miệng tới bánh), chớp ở miệng ống, giấy màu.
    const puff = clamp(+s.puff87 || 0, 0, 1), conf = +s.confetti87 || 0, pop = clamp(+s.pop87 || 0, 0, 1);
    if (!(puff > 0.01 || conf > 0) && !this._l87) return;
    if (!this._l87) {
      if (!this.svg) return;
      this.svg.insertAdjacentHTML('beforeend', `<g data-party87="1"><g data-puff87="1">${[0, 1, 2].map(() => '<path stroke="#bfe6ff" stroke-width="2.4" fill="none" stroke-linecap="round"/>').join('')}</g>
        <g data-pop87="1"><path d="M 0 -14 L 3 -4 L 13 -6 L 5 1 L 10 10 L 0 5 L -10 10 L -5 1 L -13 -6 L -3 -4 Z" fill="#fff59d" stroke="#ffb300" stroke-width="1.2"/></g>
        <g data-confetti87="1">${BITS87.map((b) => b.w === 2 ? `<circle r="6" fill="${b.c}"/>` : `<rect x="-8" y="-3.6" width="16" height="7.2" rx="1.2" fill="${b.c}"/>`).join('')}</g></g>`);
      this._l87 = this.svg.lastElementChild;
    }
    const [pg, flash, bits] = this._l87.children;
    const root = (el, x, y) => this._toRoot68(el, x, y), c = this.nv.coThan || 1;
    pg.style.display = puff > 0.01 && cake && e.mieng ? '' : 'none';
    if (pg.style.display === '') {
      const b = e.mieng.getBBox(), from = root(e.mieng, b.x + b.width / 2, b.y + b.height / 2), to = root(cake, 0, 10 + (CAKE_TOP87 - 30) * CAKE_K87);
      if (from && to) [...pg.children].forEach((p, i) => {
        const d = (i - 1) * 7 * c, u = 0.25 + 0.6 * puff, x1 = from.x + (to.x - from.x) * 0.25 + d, y1 = from.y + (to.y - from.y) * 0.25, x2 = from.x + (to.x - from.x) * u + d * 1.6, y2 = from.y + (to.y - from.y) * u;
        p.setAttribute('d', `M ${f(x1)} ${f(y1)} Q ${f((x1 + x2) / 2 + 4 * c)} ${f((y1 + y2) / 2)} ${f(x2)} ${f(y2)}`);
        p.setAttribute('opacity', f(puff * 0.9));
      });
    }
    const tip = popper ? root(popper.querySelector('[data-tube87]'), 0, 0) : null;
    flash.style.display = pop > 0.01 && tip ? '' : 'none';
    if (flash.style.display === '') flash.setAttribute('transform', `translate(${f(tip.x)} ${f(tip.y)}) scale(${f(c * (1.2 + pop * 2))})`), flash.setAttribute('opacity', f(pop));
    bits.style.display = conf > 0 && conf < 1 && tip ? '' : 'none';
    if (bits.style.display === '') {
      const T = conf * 1.7;
      [...bits.children].forEach((p, i) => {
        const b = BITS87[i], r = ((+s.popAim87 || -90) + b.a) * RAD, v = 760 * b.v * c, drag = 1 - Math.exp(-T * 3.2);
        const x = tip.x + Math.cos(r) * v * drag / 3.2 + Math.sin(T * 7 + i) * 14 * c * T, y = tip.y + Math.sin(r) * v * drag / 3.2 + 75 * c * T * T;
        p.setAttribute('transform', `translate(${f(x)} ${f(y)}) rotate(${f(b.r + T * 400 * (i % 2 ? 1 : -1))}) scale(${f(c)})`);
        p.setAttribute('opacity', f(Math.min(1, (1 - conf) * 4)));
      });
    }
  }

  /** Số đo (đợt 87 — tools/acting_check.py qua `set.careProbe()` → `c87`): bánh, nến cháy / tắt, mặt bánh, hai lòng bàn tay, miệng, hơi thổi, ống pháo giấy, giấy màu. */
  party87Probe() {
    const e = this.el, s = this.s, r3 = (x) => +(+x || 0).toFixed(3), on = (el) => (el && el.style.display !== 'none' ? el : null);
    const find = (kind, sel) => { for (const side of ['L', 'R']) if (Math.round(s['gadget' + side]) === kind && e['gadget' + side]) return e['gadget' + side].querySelector(sel); return null; };
    const cake = on(find(102, '[data-cake87]')), popper = on(find(103, '[data-popper87]'));
    const at = (el, x, y) => { const m = el && el.getScreenCTM && el.getScreenCTM(); if (!m) return null; const q = new DOMPoint(x, y).matrixTransform(m); return { x: q.x, y: q.y, px: true }; };
    const candles = cake ? [...cake.querySelectorAll('[data-candle87]')].filter((g) => g.style.display !== 'none') : [];
    const lit = candles.filter((g) => g.querySelector('[data-flame87]').style.display !== 'none').length;
    const L = this._l87, part = (i) => (L && L.children[i] && L.children[i].style.display !== 'none' ? L.children[i] : null);
    const hat = e.hat87 && e.hat87.style.display !== 'none' ? e.hat87 : null;
    return { hat, cake, top: cake ? at(cake, 0, 10 + (CAKE_TOP87 - 10) * CAKE_K87) : null, candles: candles.length, lit, smoke: cake ? cake.querySelectorAll('[data-smoke87]:not([style*="none"])').length : 0,
             palmL: at(e.coTayL, 0, 10), palmR: at(e.coTayR, 0, 10), mouth: e.mieng || null, face: e.dau || null, lips: r3(s.chum), eyes: r3(s.matY), puff: part(0), holding: r3(s.cake87),
             popper, tip: popper ? at(popper.querySelector('[data-tube87]'), 0, 0) : null, flash: part(1), confetti: part(2), paper: part(2) ? part(2).children.length : 0, phase: r3(s.confetti87) };
  }
}, {
  lists: { DONG_TAC: ['blowCandles', 'popConfetti'] },      // đợt 87 — tiệc sinh nhật
});
