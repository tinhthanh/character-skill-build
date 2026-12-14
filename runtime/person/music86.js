// runtime/person/music86.js — đợt 86: a person PLAYS THE GUITAR — `playGuitar({ bars, bpm })`: an acoustic guitar held across the belly, one
// hand on the neck (fingers changing chords every bar), the other hand strumming over the sound hole — down on every beat, up between beats, on
// the same beat times as a dance (runtime/person/motion.js, wave 42 D: beat n at 0.25 + n × 60 / bpm), so a pet dancing or playing the piano in
// the same "together" turn keeps in time; the head nods on the beat, a smile, music notes float up around the head (the notes of wave 85).
// Methods of `RigSVG`, installed by runtime/rig-svg.js: `this` is the rig, `RigSVG` its class.
//
// Kênh: `guitar86` (0…1 — đang đàn, số đo), `strum86` (số nhát gẩy đã xong), nốt nhạc là `notes85` / `notesT85` của đợt 85 (`_drawSing85` vẽ).
// Cây đàn là dụng cụ 101 trong ngăn `gadgetL/R` của tay bấm hợp âm (hệ cổ tay: lòng bàn tay ở (0, 10), cần đàn chĩa theo +y xuống thân đàn) —
// dựng lần đầu dùng (`_drawMusic86`).

import { HONG, RAD, clamp, mix } from './shared.js';

const LEAD86 = 0.25;            // phách đầu ở giây này của bước (= DANCE_LEAD_42D) — đàn cùng người / con vật nhảy thì cùng phách
const HOLE86 = 112;             // lỗ thoát âm cách lòng bàn tay chừng ấy dọc cần đàn (đơn vị bàn tay)
const NECK_ANGLE86 = 32;        // cần đàn chếch lên chừng ấy độ trên phương ngang
const GUITAR86 = `<g data-gadget="101" data-guitar86="1">
    <path d="M -6.5 -62 L 6.5 -62 L 5 -36 L -5 -36 Z" fill="#5d3a1a" stroke="#3b2410" stroke-width="1"/>
    ${[-56, -48, -40].map((y) => `<circle cx="-8" cy="${y}" r="1.7" fill="#d9d9d9"/><circle cx="8" cy="${y}" r="1.7" fill="#d9d9d9"/>`).join('')}
    <rect x="-4.2" y="-37" width="8.4" height="${HOLE86 - 4}" fill="#7a4a22" stroke="#3b2410" stroke-width="1"/>
    ${[-24, -8, 8, 24, 40, 56].map((y) => `<path d="M -4.2 ${y} H 4.2" stroke="#d6c08a" stroke-width="1"/>`).join('')}
    <g transform="translate(0 ${HOLE86}) scale(1.3) translate(0 ${-HOLE86})">
    <path d="M -27 ${HOLE86 - 16} C -30 ${HOLE86 - 34} -10 ${HOLE86 - 34} -6 ${HOLE86 - 30} L 6 ${HOLE86 - 30} C 10 ${HOLE86 - 34} 30 ${HOLE86 - 34} 27 ${HOLE86 - 16}
             C 25 ${HOLE86 - 6} 21 ${HOLE86 - 2} 25 ${HOLE86 + 6} C 40 ${HOLE86 + 30} 26 ${HOLE86 + 50} 0 ${HOLE86 + 50} C -26 ${HOLE86 + 50} -40 ${HOLE86 + 30} -25 ${HOLE86 + 6}
             C -21 ${HOLE86 - 2} -25 ${HOLE86 - 6} -27 ${HOLE86 - 16} Z" fill="#e3a04f" stroke="#7a4a1c" stroke-width="1.4" stroke-linejoin="round"/>
    <path d="M -21 ${HOLE86 - 14} C -20 ${HOLE86 - 26} -9 ${HOLE86 - 26} -6 ${HOLE86 - 24}" stroke="#f6cf8e" stroke-width="2" fill="none" stroke-linecap="round"/>
    <rect x="-4.2" y="${HOLE86 - 32}" width="8.4" height="20" fill="#7a4a22"/>
    <circle cx="0" cy="${HOLE86}" r="9" fill="#3b2410" stroke="#7a4a1c" stroke-width="1.4"/>
    <rect x="-11" y="${HOLE86 + 26}" width="22" height="5" rx="2" fill="#5d3a1a"/>
    <g data-twang86="1" style="display:none"><path d="M -15 ${HOLE86 + 8} Q 0 ${HOLE86 + 15} 15 ${HOLE86 + 8} M -13 ${HOLE86 + 15} Q 0 ${HOLE86 + 22} 13 ${HOLE86 + 15}" stroke="#fff6c8" stroke-width="1.4" fill="none" stroke-linecap="round"/></g>
    </g>
    <path d="M -2.4 -36 V ${HOLE86 + 36} M -0.8 -36 V ${HOLE86 + 36} M 0.8 -36 V ${HOLE86 + 36} M 2.4 -36 V ${HOLE86 + 36}" stroke="#f4f1e6" stroke-width=".5"/>
    <circle data-hole86="1" cx="0" cy="${HOLE86}" r="0.6" fill="none"/><circle data-neck86="1" cx="0" cy="10" r="0.6" fill="none"/>
  </g>`;

export default (RigSVG) => mix(RigSVG, class {
  /**
   * ĐÀN GUITAR: đứng nhìn ra người xem, ôm đàn ngang bụng — tay này giữ cần đàn (đổi thế bấm mỗi ô nhịp), tay kia GẨY trên lỗ thoát âm: xuống đúng
   * phách, lên giữa hai phách; đầu gật theo phách, cười, nốt nhạc bay quanh đầu. `bars` ô nhịp (4 phách mỗi ô, 1…8), `bpm` 60…180 (mặc định 120).
   */
  playGuitar({ bars = 2, bpm = 120 } = {}) {
    if (!(Number.isInteger(bars) && bars >= 1 && bars <= 8)) throw new Error(`[character] playGuitar({ bars }): bars is a whole number from 1 to 8 — got ${JSON.stringify(bars)}`);
    if (!(typeof bpm === 'number' && bpm >= 60 && bpm <= 180)) throw new Error(`[character] playGuitar({ bpm }): bpm is a number from 60 to 180 — got ${JSON.stringify(bpm)}`);
    this._stand57('playGuitar');
    const t = this.tl(), s = this.s, N = this.NGHI, c = this.nv.coThan || 1, keep = this._free68(t), was = s.huong, B = 60 / bpm, total = bars * 4;
    const geo = this._poseGeo({ huong: 0 }), k = 'R', o = 'L', m = geo[k].x < geo[o].x ? -1 : 1;     // tay R giữ cần đàn (cần chĩa về phía vai R), tay L gẩy
    const u = this._handUnit57(k), sy = this._shoulderY();
    // Lỗ thoát âm trước bụng (lệch nhẹ về phía tay gẩy), cần đàn chếch lên về phía vai tay bấm: lòng bàn tay giữ cần ở cách lỗ HOLE86 − 10.
    const hole = { x: HONG.x - m * 8 * c, y: sy + 64 * c }, a = NECK_ANGLE86 * RAD, L = (HOLE86 - 10) * u;
    const palm = { x: hole.x + m * Math.cos(a) * L, y: hole.y - Math.sin(a) * L };
    const grip = this._tipTo57(k, palm, geo, 10), th = Math.atan2(hole.y - palm.y, hole.x - palm.x) / RAD;
    const spin = (k === 'L' ? -1 : 1) * (((th - grip.dir + 540) % 360) - 180);
    const down = this._palmTo(o, { x: hole.x + m * 4 * c, y: hole.y + 16 * c }, geo), up = this._palmTo(o, { x: hole.x - m * 4 * c, y: hole.y - 10 * c }, geo);
    this._stage(t, [k, o]);
    if (Math.abs(s.huong) > 0.02) t.to(s, { huong: 0, duration: 0.25, ease: 'sine.inOut' }, 0);
    t.set(s, { ['gadget' + k]: 101, ['tay' + k]: 'nam', ['tay' + o]: 'nam', strum86: 0 }, 0.05);
    t.to(s, { guitar86: 1, cuoi: 1, nhinX: 0, nhinY: 0.4, ['carry' + k]: 0, ['carry' + o]: 0, ['bat' + k]: grip.bat, ['cang' + k]: grip.cang, ['gadgetTurn' + k]: spin,
              ['bat' + o]: up.bat, ['cang' + o]: up.cang, duration: 0.22, ease: 'power2.out' }, 0);
    t.to(s, { notes85: 1, duration: 0.35, ease: 'power1.out' }, LEAD86);
    t.fromTo(s, { notesT85: 0 }, { notesT85: total / 3, duration: total * B, ease: 'none', immediateRender: false }, LEAD86);
    for (let n = 0; n < total; n++) {
      const at = LEAD86 + n * B, side = n % 2 ? 1 : -1;
      // GẨY XUỐNG đúng phách (nhanh), rồi đưa tay lên giữa phách (gẩy lên, nhẹ).
      t.to(s, { ['bat' + o]: down.bat, ['cang' + o]: down.cang, duration: Math.min(0.12, B * 0.25), ease: 'power2.in' }, at - Math.min(0.12, B * 0.25))
       .to(s, { ['bat' + o]: up.bat, ['cang' + o]: up.cang, duration: B * 0.4, ease: 'sine.inOut' }, at + B * 0.3);
      t.set(s, { strum86: n + 1 }, at);
      t.fromTo(s, { twang86: 1 }, { twang86: 0, duration: Math.min(0.3, B * 0.7), ease: 'power1.out', immediateRender: false }, at);
      // ĐẦU GẬT theo phách, nghiêng qua lại mỗi ô nhịp; thân nhún nhẹ.
      t.to(s, { dauY: 3, duration: B * 0.2, ease: 'power2.out' }, at).to(s, { dauY: 0, duration: B * 0.5, ease: 'sine.inOut' }, at + B * 0.2);
      if (n % 4 === 0) t.to(s, { dau: N.dau + side * 6, than: side * 1.5, duration: B * 1.6, ease: 'sine.inOut' }, at);
      // ĐỔI HỢP ÂM mỗi ô nhịp: tay bấm trượt nhẹ dọc cần đàn.
      if (n % 4 === 0 && n) t.to(s, { ['bat' + k]: grip.bat + (n % 8 ? 3 : 0), duration: 0.12, ease: 'power1.inOut' }, at - 0.1);
    }
    const E = LEAD86 + total * B;
    t.to(s, { notes85: 0, guitar86: 0, dau: N.dau, than: 0, dauY: 0, nhinY: 0, duration: 0.25, ease: 'power1.in' }, E);
    t.to(s, { ['bat' + k]: N['bat' + k], ['cang' + k]: N['cang' + k], ['bat' + o]: N['bat' + o], ['cang' + o]: N['cang' + o], ['gadgetTurn' + k]: 0, aimL: 0, aimR: 0, duration: 0.35, ease: 'power2.inOut' }, E + 0.05);
    t.set(s, { ['gadget' + k]: 0, ['tay' + k]: 'mo', ['tay' + o]: 'mo' }, E + 0.4);
    for (const side of Object.keys(keep)) t.to(s, { [side]: 1, duration: 0.15 }, E + 0.45);
    this._khep(t, 0.35, E + 0.45, { ...keep, huong: was, strum86: 0 });
    return t;
  }

  // ── VẼ (gọi trong apDung, cạnh `_drawYard79`): cây đàn (dụng cụ 101, dựng lần đầu dùng), vệt dây rung sau mỗi nhát gẩy.
  _drawMusic86() {
    const e = this.el, s = this.s;
    for (const side of ['L', 'R']) {
      const box = e['gadget' + side];
      if (!box || Math.round(s['gadget' + side]) !== 101) continue;
      let tool = box.querySelector('[data-guitar86]');
      if (!tool) { box.insertAdjacentHTML('beforeend', GUITAR86); tool = box.lastElementChild; }
      tool.style.display = '';
      const w = tool.querySelector('[data-twang86]'), on = clamp(+s.twang86 || 0, 0, 1) > 0.05;
      if ((w.style.display === 'none') === on) w.style.display = on ? '' : 'none';
      if (on) w.setAttribute('opacity', clamp(+s.twang86, 0, 1).toFixed(2));
    }
  }

  /** Số đo (đợt 86 — tools/acting_check.py qua `set.careProbe()` → `c86`): đang đàn, cây đàn (lỗ thoát âm, cần), lòng bàn tay gẩy / giữ cần (px), nốt nhạc, đầu. */
  music86Probe() {
    const e = this.el, s = this.s, r3 = (x) => +(+x || 0).toFixed(3), g = this._n85;
    const side = ['L', 'R'].find((k) => Math.round(s['gadget' + k]) === 101 && e['gadget' + k]) || null;
    const tool = side ? e['gadget' + side].querySelector('[data-guitar86]') : null, other = side === 'L' ? 'R' : 'L';
    const shown = g && g.style.display !== 'none' ? [...g.children].filter((p) => +p.getAttribute('opacity') > 0.15) : [];
    const at = (el) => { const m = el && el.getScreenCTM && el.getScreenCTM(); if (!m) return null; const q = new DOMPoint(0, 10).matrixTransform(m); return { x: q.x, y: q.y, px: true }; };      // lòng bàn tay
    return { playing: r3(s.guitar86), strums: Math.round(+s.strum86 || 0), hole: tool ? tool.querySelector('[data-hole86]') : null, neck: tool ? tool.querySelector('[data-neck86]') : null,
             guitar: tool, strumHand: side ? at(e['coTay' + other]) : null, fretHand: side ? at(e['coTay' + side]) : null, notes: shown.length, note: shown[0] || null, head: e.dau || null };
  }
}, {
  lists: { DONG_TAC: ['playGuitar'] },      // đợt 86 — đàn guitar
});
