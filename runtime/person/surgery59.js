// runtime/person/surgery59.js — đợt 59: before an operation — shave a patch on the front leg (`shaveSpot`), swab it with iodine (`disinfect`),
// hold an oxygen mask over the snout (`oxygenMask`), and draw medicine from a vial into a syringe (`fillSyringe`).
// Methods of `RigSVG`, installed by runtime/rig-svg.js: `this` is the rig, `RigSVG` its class.
//
// ĐỢT 59 — TRƯỚC CA MỔ. Như đợt 55 (runtime/person/clinic55.js): ba việc trên con vật quay nghiêng về nó (`_care38`), tay xa giữ (bàn chân nhấc lên /
// đỉnh đầu), tay gần cầm DỤNG CỤ chỉ hiện trong lúc làm — 77 tông đơ nhỏ, 78 kẹp gắp bông gạc i-ốt, 79 lọ thuốc (dốc ngược), 80 xi lanh rút thuốc,
// 81 mặt nạ oxy. Các hình ấy KHÔNG có sẵn trong markup: `_drawSurgery59` dựng chúng lần đầu dùng (người chưa từng làm thì SVG y như trước).
// Con vật đọc kênh của người (runtime/pet/surgery59.js): `petShave59` mảng lông cạo trên ống chân trước, `petIodine59` vệt i-ốt trên ấy (cả hai GIỮ —
// còn lại tới hết cảnh), `petCalm59` thở đều lim dim dưới mặt nạ. `fillSyringe` là việc của một người, không cần con vật.

import { HONG, clamp, chuanHoaGoc, mix } from './shared.js';

const CLIPPER_TIP59 = 33;          // lưỡi tông đơ cách cổ tay chừng ấy theo bàn tay (gadget 77)
const SWAB_AT59 = 36;              // tâm cục bông gạc ở đầu kẹp (gadget 78)
const VIAL_CAP59 = 19;             // nắp cao su của lọ dốc ngược — chỗ kim đâm vào (gadget 79, theo bàn tay chúc xuống)
const SYR_TIP59 = 48;              // đầu kim xi lanh rút thuốc (gadget 80)
const MASK_AT59 = 30;              // tâm miệng mặt nạ oxy — đặt lên mõm (gadget 81)
const SYR_BARREL59 = 26;           // ruột xi lanh dài chừng ấy (thuốc dâng)
const STROKE59 = 0.42;             // mỗi đường tông đơ (giây)

// Hình năm dụng cụ (hệ cổ tay: lòng bàn tay ở (0, 10), dụng cụ chĩa theo +y).
const TOOL59 = {
  // TÔNG ĐƠ NHỎ: thân xám bo tròn trong nắm tay, đầu lưỡi kim loại có răng; khi CHẠY (`buzz59`): hai vạch rung hai bên, nhúm lông rơi dưới lưỡi.
  77: `<g data-gadget="77"><rect x="-5.5" y="-6" width="11" height="${CLIPPER_TIP59 - 8}" rx="5" fill="#5d6b7a" stroke="#2f3a46" stroke-width="1"/>
        <rect x="-3.2" y="0" width="6.4" height="4" rx="1.2" fill="#8fd16a" stroke="#2f3a46" stroke-width=".6"/>
        <path d="M -6 ${CLIPPER_TIP59 - 8} L 6 ${CLIPPER_TIP59 - 8} L 5.4 ${CLIPPER_TIP59} L -5.4 ${CLIPPER_TIP59} Z" fill="#d7dde3" stroke="#4a5562" stroke-width=".9"/>
        <path d="M -4.4 ${CLIPPER_TIP59} V ${CLIPPER_TIP59 - 3} M -2.2 ${CLIPPER_TIP59} V ${CLIPPER_TIP59 - 3} M 0 ${CLIPPER_TIP59} V ${CLIPPER_TIP59 - 3} M 2.2 ${CLIPPER_TIP59} V ${CLIPPER_TIP59 - 3} M 4.4 ${CLIPPER_TIP59} V ${CLIPPER_TIP59 - 3}" stroke="#7d8a96" stroke-width=".7"/>
        <g data-buzz59="1" style="display:none"><path d="M -9 6 q -2 3 0 6 M 9 6 q 2 3 0 6 M -10.5 16 q -2 3 0 6 M 10.5 16 q 2 3 0 6" stroke="#4a5562" stroke-width=".9" fill="none" stroke-linecap="round"/>
          <path d="M -3 ${CLIPPER_TIP59 + 3} q 1.5 -1 3 0 M 1 ${CLIPPER_TIP59 + 6} q 1.5 -1 3 0 M -5 ${CLIPPER_TIP59 + 8} q 1.5 -1 3 0" stroke="#b99f7d" stroke-width="1.3" fill="none" stroke-linecap="round"/></g></g>`,
  // KẸP GẮP + BÔNG GẠC: hai càng kẹp inox mảnh, cục bông ở đầu — trắng, thấm i-ốt nâu cam theo `soak59`.
  78: `<g data-gadget="78"><path d="M -1.6 0 L -1.2 ${SWAB_AT59 - 3} M 1.6 0 L 1.2 ${SWAB_AT59 - 3}" stroke="#9aa6b2" stroke-width="1.5" stroke-linecap="round"/>
        <path d="M -2.4 4 h 4.8" stroke="#6f7b87" stroke-width="1.2"/>
        <circle cx="0" cy="${SWAB_AT59}" r="5" fill="#fbfbf8" stroke="#8a929e" stroke-width=".8"/>
        <circle data-soak59="1" cx="0" cy="${SWAB_AT59}" r="4.6" fill="#a8551c" style="display:none"/></g>`,
  // LỌ THUỐC DỐC NGƯỢC (tay chúc xuống: +y là phía dưới màn hình): đáy lọ ở trên nắm tay, cổ trong nắm tay, nắp nhôm + cao su ở dưới — kim đâm từ dưới lên.
  79: `<g data-gadget="79"><rect x="-6" y="-18" width="12" height="20" rx="2.5" fill="#eef7fb" fill-opacity=".9" stroke="#4a5562" stroke-width="1"/>
        <rect data-vial59="1" x="-5" y="-8" width="10" height="9.5" fill="#cfe9f5"/>
        <rect x="-5.2" y="-14" width="10.4" height="5" fill="#ffffff" stroke="#9aa6b2" stroke-width=".5"/><path d="M -3.8 -11.5 h 7.6" stroke="#2f9e8f" stroke-width="1.2"/>
        <rect x="-3.2" y="2" width="6.4" height="${VIAL_CAP59 - 7}" fill="#eef7fb" stroke="#4a5562" stroke-width=".8"/>
        <rect x="-4.2" y="${VIAL_CAP59 - 5}" width="8.4" height="5" rx="1" fill="#b7c0c8" stroke="#4a5562" stroke-width=".8"/>
        <rect x="-2.4" y="${VIAL_CAP59 - 1}" width="4.8" height="1.4" fill="#c0392b"/></g>`,
  // XI LANH RÚT THUỐC (tay hướng lên: +y là phía trên màn hình): pít-tông trong nắm tay, ống trong có vạch, kim dài; THUỐC trong (`data-fill59`) dâng
  // từ phía kim theo `fill59`; GIỌT đẩy bọt khí (`data-squirt59`) ở đầu kim.
  80: `<g data-gadget="80"><rect x="-1.2" y="-6" width="2.4" height="16" fill="#c9d1d9" stroke="#4a5562" stroke-width=".8"/><rect x="-5" y="-7.5" width="10" height="2.4" rx="1" fill="#e3e8ec" stroke="#4a5562" stroke-width=".8"/>
        <rect x="-6.5" y="9" width="13" height="2.2" rx="1" fill="#e3e8ec" stroke="#4a5562" stroke-width=".9"/>
        <rect x="-3.8" y="10.5" width="7.6" height="${SYR_BARREL59 + 1}" rx="1.4" fill="#f4fbff" fill-opacity=".85" stroke="#4a5562" stroke-width="1"/>
        <rect data-fill59="1" x="-2.8" width="5.6" fill="#7fc8e8" style="display:none"/>
        <path d="M -3.8 17 h 2.4 M -3.8 23 h 2.4 M -3.8 29 h 2.4" stroke="#7d8a96" stroke-width=".7"/>
        <path d="M -2 ${SYR_BARREL59 + 11.5} L 2 ${SYR_BARREL59 + 11.5} L 1.1 ${SYR_BARREL59 + 14} L -1.1 ${SYR_BARREL59 + 14} Z" fill="#f2b632" stroke="#8a6512" stroke-width=".7"/>
        <path d="M 0 ${SYR_BARREL59 + 14} V ${SYR_TIP59}" stroke="#8a929e" stroke-width="1.1" stroke-linecap="round"/>
        <path data-squirt59="1" d="M 0 ${SYR_TIP59 + 1} Q 2.6 ${SYR_TIP59 + 4.5} 0 ${SYR_TIP59 + 7} Q -2.6 ${SYR_TIP59 + 4.5} 0 ${SYR_TIP59 + 1} Z" fill="#7fc8e8" stroke="#3a7fa0" stroke-width=".8" style="display:none"/></g>`,
  // MẶT NẠ OXY: ống xanh lá từ nắm tay, đầu nhỏ của chiếc phễu nhựa trong, miệng phễu rộng ôm mõm; HƠI THỞ mờ (`data-fog59`) trong phễu theo `fog59`.
  81: `<g data-gadget="81"><path d="M 0 16 L 0 4 Q 0 -6 -6 -12" stroke="#4caf50" stroke-width="3" fill="none" stroke-linecap="round"/>
        <path d="M -3 18 L 3 18 L 9 ${MASK_AT59 + 4} L -9 ${MASK_AT59 + 4} Z" fill="#dff3ff" fill-opacity=".3" stroke="#5f9fc0" stroke-width="1.1" stroke-linejoin="round"/>
        <ellipse data-fog59="1" cx="0" cy="${MASK_AT59 + 0.5}" rx="6.2" ry="3.4" fill="#ffffff" style="display:none"/>
        <path d="M -9.5 ${MASK_AT59 + 4} L 9.5 ${MASK_AT59 + 4}" stroke="#3d7ea0" stroke-width="2" stroke-linecap="round"/>
        <circle data-spot59="mask" cx="0" cy="${MASK_AT59}" r="0.6" fill="none"/></g>`,
};

export default (RigSVG) => mix(RigSVG, class {
  // ── VẼ (gọi trong `_drawHeldItems`): dựng hình dụng cụ 77–81 lần đầu dùng; tông đơ rung, bông thấm, thuốc dâng, giọt ở đầu kim, hơi thở trong mặt nạ.
  _drawSurgery59() {
    const e = this.el, s = this.s, f = (v) => v.toFixed(2);
    for (const side of ['L', 'R']) {
      const box = e['gadget' + side], kind = Math.round(s['gadget' + side]);
      if (!box || kind < 77 || kind > 81) continue;
      let tool = [...box.children].find((child) => +child.getAttribute('data-gadget') === kind);
      if (!tool) { box.insertAdjacentHTML('beforeend', TOOL59[kind]); tool = box.lastElementChild; }
      tool.style.display = '';
      if (kind === 77) tool.querySelector('[data-buzz59]').style.display = +s['buzz59' + side] > 0.5 ? '' : 'none';
      else if (kind === 78) {
        const v = clamp(+s['soak59' + side] || 0, 0, 1), el = tool.querySelector('[data-soak59]');
        el.style.display = v > 0.01 ? '' : 'none'; if (v > 0.01) el.setAttribute('opacity', f(0.25 + 0.6 * v));
      } else if (kind === 80) {
        const v = clamp(+s['fill59' + side] || 0, 0, 1), el = tool.querySelector('[data-fill59]'), h = (SYR_BARREL59 - 1) * v;
        el.style.display = v > 0.01 ? '' : 'none';
        if (v > 0.01) { el.setAttribute('y', f(11 + SYR_BARREL59 - h)); el.setAttribute('height', f(h)); }
        const q = clamp(+s['squirt59' + side] || 0, 0, 1), drop = tool.querySelector('[data-squirt59]');
        drop.style.display = q > 0.02 && q < 0.98 ? '' : 'none';
        if (q > 0.02) drop.setAttribute('transform', `translate(0 ${f(SYR_TIP59 * (1 - (0.5 + 0.5 * q)))}) scale(1 ${f(0.5 + 0.5 * q)})`);
      } else if (kind === 81) {
        const v = clamp(+s['fog59' + side] || 0, 0, 1), el = tool.querySelector('[data-fog59]');
        el.style.display = v > 0.02 ? '' : 'none'; if (v > 0.02) el.setAttribute('opacity', f(0.6 * v));
      }
    }
    // Con vật đang được làm (kênh `pet…59`): vẽ lại theo người.
    for (const pet of this.held38 || []) if (pet.el && !(this.caring && this.caring.has(pet))) pet.apDung();
  }

  /** Số đo (đợt 59 — tools/check.html, tools/acting_check.py qua `set.careProbe()` → `c59`): dụng cụ 77–81 hai tay, đầu dụng cụ, thuốc, giọt, hơi thở. */
  surgery59Probe() {
    const e = this.el, s = this.s, kindOf = (k) => Math.round(+s['gadget' + k] || 0), mine = (k) => kindOf(k) >= 77 && kindOf(k) <= 81;
    const toolOf = (k) => (mine(k) ? [...e['gadget' + k].children].find((child) => +child.getAttribute('data-gadget') === kindOf(k)) || null : null);
    const at = (tool, y) => { if (!tool || !tool.getScreenCTM()) return null; const q = new DOMPoint(0, y).matrixTransform(tool.getScreenCTM()); return { x: q.x, y: q.y, px: true }; };
    const tipY = { 77: CLIPPER_TIP59, 78: SWAB_AT59, 79: VIAL_CAP59, 80: SYR_TIP59, 81: MASK_AT59 };
    const side = ['L', 'R'].find((k) => mine(k) && kindOf(k) !== 79) || ['L', 'R'].find(mine) || null, tool = side ? toolOf(side) : null;
    const vialSide = ['L', 'R'].find((k) => kindOf(k) === 79) || null, vial = vialSide ? toolOf(vialSide) : null;
    const on = (el) => (el && el.style.display !== 'none' ? el : null), r3 = (v) => +clamp(+v || 0, 0, 1).toFixed(3);
    return { kind: side ? kindOf(side) : 0, side, tool, tip: tool ? at(tool, tipY[kindOf(side)]) : null, vial, cap: vial ? at(vial, VIAL_CAP59) : null,
             buzz: tool && kindOf(side) === 77 ? on(tool.querySelector('[data-buzz59]')) : null, fill: side ? r3(s['fill59' + side]) : 0, squirt: tool && kindOf(side) === 80 ? on(tool.querySelector('[data-squirt59]')) : null,
             soak: side ? r3(s['soak59' + side]) : 0, fog: side ? r3(s['fog59' + side]) : 0, shave: r3(s.petShave59), iodine: r3(s.petIodine59), calm: r3(s.petCalm59) };
  }

  // Chốt `hold` (giây) của một động tác đợt 59.
  _hold59(name, hold, lo, hi) {
    if (!(Number.isFinite(hold) && hold >= lo && hold <= hi)) throw new Error(`[character] ${name}: hold must be ${lo}…${hi} seconds, got ${JSON.stringify(hold)}`);
  }

  // fillSyringe: đặt tạm `patch`, vẽ, đo (trong hệ SVG) nắp lọ (tay `o`) trừ đầu kim (tay `k`, lùi `into` đơn vị vào trong nắp) — rồi trả lại. Chưa vẽ được: null.
  _miss59(patch, k, o, into) {
    const s = this.s, keys = Object.keys(patch), was = Object.fromEntries(keys.map((key) => [key, s[key]]));
    try {
      Object.assign(s, patch); this.apDung();
      const tool = (side, kind) => this.el['gadget' + side] && [...this.el['gadget' + side].children].find((child) => +child.getAttribute('data-gadget') === kind);
      const vial = tool(o, 79), syringe = tool(k, 80), root = this.svg.getScreenCTM && this.svg.getScreenCTM();
      if (!vial || !syringe || !root || !vial.getScreenCTM() || !syringe.getScreenCTM()) return null;
      const at = (el, y) => new DOMPoint(0, y).matrixTransform(root.inverse().multiply(el.getScreenCTM()));
      const capP = at(vial, VIAL_CAP59), tipP = at(syringe, SYR_TIP59 - into), palmP = at(syringe, 10);
      const tilt = Math.atan2(tipP.x - palmP.x, palmP.y - tipP.y) * 180 / Math.PI;      // 0: kim thẳng lên
      return Number.isFinite(capP.x + tipP.x + capP.y + tipP.y) ? { x: capP.x - tipP.x, y: capP.y - tipP.y, tilt } : null;
    } catch (error) { return null; } finally { Object.assign(s, was); this.apDung(); }
  }

  // Chỗ trên ống chân trước (đã nhấc) và hướng dọc ống chân (đầu gối → bàn chân, vector đơn vị) — cạo và sát trùng cùng một chỗ.
  _leg59(c) {
    const P0 = c.spot('paw'), P1 = c.spot('paw', 'petPaw', 1), V = c.pet ? c.spot('leg55', 'petPaw', 1) : { x: P1.x - c.dir * 2, y: P1.y - 14 };
    const dx = P1.x - V.x, dy = P1.y - V.y, len = Math.hypot(dx, dy) || 1;
    return { P0, P1, V, u: { x: dx / len, y: dy / len } };
  }

  /**
   * CẠO LÔNG một mảng trên ống chân trước (chỗ đặt kim truyền / gây mê): quay nghiêng về con vật `target`, cúi; tay xa đỡ dưới BÀN CHÂN TRƯỚC phía người
   * xem và nhấc nó ra (như `drawBlood`), tay gần cầm TÔNG ĐƠ NHỎ (hiện trong tay) chạy dọc ống chân từ trên xuống — mỗi đường ~0,4 s, tông đơ rung, nhúm
   * lông rơi — suốt `hold` giây; một MẢNG DA hồng nhạt hiện dần và CÒN LẠI trên ống chân. Tắt tông đơ, hạ chân, vuốt lưng, cười.
   */
  shaveSpot(target = null, { hold = 1.4 } = {}) {
    this._hold59('shaveSpot', hold, 0.8, 5);
    const t = this.tl(), s = this.s, c = this._care38(t, target, 'shaveSpot', 0.3), { k, o, dir } = c;
    const { P0, P1, V, u } = this._leg59(c), S = c.spot('back'), E = c.spot('eye');
    const hold0 = c.arm(o, P0.x + dir * 6, P0.y + 9, 15), hold1 = c.arm(o, P1.x + dir * 6, P1.y + 9, 15);
    // Lưỡi tông đơ áp vào phía người của ống chân: đầu đường (trên, gần khuỷu) → cuối đường (dưới).
    const on = (a) => c.arm(k, V.x - dir * 1.5 + u.x * a, V.y + u.y * a, CLIPPER_TIP59);
    const top = on(-9), bottom = on(6), ready = c.arm(k, V.x - dir * 16, V.y - 12, CLIPPER_TIP59);
    t.to(s, { ['bat' + k]: ready.bat, ['cang' + k]: ready.cang, ['bat' + o]: hold0.bat, ['cang' + o]: hold0.cang, dauY: 8, cuoi: 0.5, chum: 0.2, mayL: 0.3, mayR: 0.3, duration: 0.5, ease: 'power2.out' }, 0.05);
    t.set(s, { ['gadget' + k]: 77, ['buzz59' + k]: 0 }, 0.1);
    c.look(P0, 0.05, { d: 0.45 });
    // NHẤC CHÂN, bật tông đơ (rung).
    t.to(s, { petPaw: 1, ['bat' + o]: hold1.bat, ['cang' + o]: hold1.cang, duration: 0.45, ease: 'sine.inOut' }, 0.6);
    c.look(V, 0.6, { d: 0.45 });
    const B = 1.1, n = Math.max(2, Math.round(hold / STROKE59)), per = hold / n, E1 = B + hold;
    t.set(s, { ['buzz59' + k]: 1 }, B - 0.05);
    t.to(s, { ['bat' + k]: top.bat, ['cang' + k]: top.cang, chum: 0.35, duration: 0.2, ease: 'power2.out' }, B - 0.2);
    for (let i = 0; i < n; i++) {
      const a = B + i * per;
      t.to(s, { ['bat' + k]: bottom.bat, ['cang' + k]: bottom.cang, duration: per * 0.7, ease: 'sine.inOut' }, a);
      if (i < n - 1) t.to(s, { ['bat' + k]: top.bat, ['cang' + k]: top.cang, duration: per * 0.3, ease: 'sine.inOut' }, a + per * 0.7);
    }
    t.fromTo(s, { petShave59: 0 }, { petShave59: 1, duration: hold, ease: 'none', immediateRender: false }, B);
    // Tắt tông đơ, lùi ra, hạ chân; vuốt lưng, cười.
    t.set(s, { ['buzz59' + k]: 0 }, E1);
    t.to(s, { ['bat' + k]: ready.bat, ['cang' + k]: ready.cang, chum: 0.1, duration: 0.25, ease: 'power2.out' }, E1);
    t.to(s, { petPaw: 0, ['bat' + o]: hold0.bat, ['cang' + o]: hold0.cang, duration: 0.4, ease: 'sine.inOut' }, E1 + 0.15);
    const end = this._finish55(t, c, E1 + 0.35, E, { stroke: [c.arm(o, S.x + dir * 8, S.y - 1, 15), c.arm(o, S.x - dir * 8, S.y + 1, 15)] });
    this._khep(t, 0.5, end, { ...c.keep, ...(c.pet ? { petShave59: 1 } : { petShave59: 0 }), ['buzz59' + k]: 0 });
    return t;
  }

  /**
   * SÁT TRÙNG: quay nghiêng về con vật `target`, nhấc bàn chân trước như `shaveSpot`; tay gần cầm KẸP GẮP một cục BÔNG thấm i-ốt (nâu cam) chấm ba lần
   * dọc ống chân — chỗ vừa cạo — trong `hold` giây; VỆT I-ỐT nâu cam hiện dần và CÒN LẠI. Cất kẹp, hạ chân, vuốt lưng, cười.
   */
  disinfect(target = null, { hold = 1.2 } = {}) {
    this._hold59('disinfect', hold, 0.6, 4);
    const t = this.tl(), s = this.s, c = this._care38(t, target, 'disinfect', 0.3), { k, o, dir } = c;
    const { P0, P1, V, u } = this._leg59(c), S = c.spot('back'), E = c.spot('eye');
    const hold0 = c.arm(o, P0.x + dir * 6, P0.y + 9, 15), hold1 = c.arm(o, P1.x + dir * 6, P1.y + 9, 15);
    const dab = (a, gap = 0) => c.arm(k, V.x - dir * (2 + gap) + u.x * a, V.y + u.y * a - gap * 0.6, SWAB_AT59);
    const ready = c.arm(k, V.x - dir * 18, V.y - 12, SWAB_AT59);
    t.to(s, { ['bat' + k]: ready.bat, ['cang' + k]: ready.cang, ['bat' + o]: hold0.bat, ['cang' + o]: hold0.cang, dauY: 8, cuoi: 0.5, chum: 0.15, mayL: 0.3, mayR: 0.3, duration: 0.5, ease: 'power2.out' }, 0.05);
    t.set(s, { ['gadget' + k]: 78, ['soak59' + k]: 1 }, 0.1);
    c.look(P0, 0.05, { d: 0.45 });
    t.to(s, { petPaw: 1, ['bat' + o]: hold1.bat, ['cang' + o]: hold1.cang, duration: 0.45, ease: 'sine.inOut' }, 0.6);
    c.look(V, 0.6, { d: 0.45 });
    // BA LẦN CHẤM: bông chạm ống chân (giữ), nhấc ra một chút, dời xuống.
    const D0 = 1.1, n = 3, per = hold / n, E1 = D0 + hold;
    for (let i = 0; i < n; i++) {
      const a = D0 + i * per, along = -7 + 7 * i, p = dab(along), off = dab(along + 3.5, 6);
      t.to(s, { ['bat' + k]: p.bat, ['cang' + k]: p.cang, duration: per * 0.35, ease: 'power2.out' }, a);
      t.to(s, { ['bat' + k]: off.bat, ['cang' + k]: off.cang, duration: per * 0.3, ease: 'sine.inOut' }, a + per * 0.65);
    }
    t.fromTo(s, { petIodine59: 0 }, { petIodine59: 1, duration: hold - per * 0.4, ease: 'none', immediateRender: false }, D0 + per * 0.3);
    t.to(s, { ['soak59' + k]: 0.55, duration: hold, ease: 'none' }, D0);
    t.to(s, { ['bat' + k]: ready.bat, ['cang' + k]: ready.cang, duration: 0.25, ease: 'power2.out' }, E1);
    t.to(s, { petPaw: 0, ['bat' + o]: hold0.bat, ['cang' + o]: hold0.cang, duration: 0.4, ease: 'sine.inOut' }, E1 + 0.15);
    const end = this._finish55(t, c, E1 + 0.35, E, { stroke: [c.arm(o, S.x + dir * 8, S.y - 1, 15), c.arm(o, S.x - dir * 8, S.y + 1, 15)] });
    this._khep(t, 0.5, end, { ...c.keep, ...(c.pet ? { petIodine59: 1 } : { petIodine59: 0 }), ['soak59' + k]: 0 });
    return t;
  }

  /**
   * MẶT NẠ OXY: quay nghiêng về con vật `target`; tay gần đưa mặt nạ (phễu nhựa trong, ống xanh — hiện trong tay) tới
   * và ÚP lên mõm, giữ `hold` giây: hơi thở mờ trong phễu theo từng nhịp (≈ 0,8 s), con vật thở đều, mắt lim dim. Nhấc mặt nạ ra, cười.
   * Mặt nạ không ở lại trên con vật. Chó, mèo, thỏ.
   */
  oxygenMask(target = null, { hold = 2 } = {}) {
    this._hold59('oxygenMask', hold, 1, 8);
    const t = this.tl(), s = this.s, c = this._care38(t, target, 'oxygenMask'), { k, o, dir } = c;
    const M = c.pet ? c.spot('mouth42f', null, 1) : c.spot('chin'), mouth = { x: M.x, y: c.pet ? M.y - 3 : M.y - 8 }, Hd = c.spot('crown'), E = c.spot('eye');
    const fwd = mouth.x >= Hd.x ? 1 : -1;
    const ahead = c.arm(k, mouth.x + fwd * 16, mouth.y + 6, MASK_AT59), on = c.arm(k, mouth.x + fwd * 2, mouth.y, MASK_AT59), off = c.arm(k, mouth.x + fwd * 20, mouth.y + 22, MASK_AT59);
    // Tay xa KHÔNG với lên con vật: con vật quay mặt về người thì cánh tay ấy vắt ngang mặt nó (mặt nạ đã che mõm — đầu còn phải thấy rõ). Nó đặt hờ trước bụng.
    t.to(s, { ['bat' + k]: ahead.bat, ['cang' + k]: ahead.cang, dauY: 8, cuoi: 0.55, chum: 0.1, mayL: 0.35, mayR: 0.35, duration: 0.55, ease: 'power2.out' }, 0.05);
    t.set(s, { ['gadget' + k]: 81, ['fog59' + k]: 0, ['tay' + o]: 'mo' }, 0.1);
    t.to(s, { ['bat' + o]: this.NGHI['bat' + o], ['cang' + o]: this.NGHI['cang' + o], ['aim' + o]: 0, duration: 0.4, ease: 'sine.inOut' }, 0.05);
    c.look(mouth, 0.05, { d: 0.45 });
    // ÚP lên mõm (0,35 s); thở: mỗi nhịp hơi mờ dâng rồi tan, con vật lim dim dần.
    const A = 0.75, B = A + 0.4, E1 = B + hold, beat = 0.8, n = Math.max(1, Math.floor(hold / beat));
    t.to(s, { ['bat' + k]: on.bat, ['cang' + k]: on.cang, duration: 0.35, ease: 'sine.inOut' }, A);
    for (let i = 0; i < n; i++) t.to(s, { ['fog59' + k]: 1, duration: beat * 0.35, ease: 'sine.out' }, B + i * beat).to(s, { ['fog59' + k]: 0.15, duration: beat * 0.55, ease: 'sine.in' }, B + i * beat + beat * 0.4);
    t.to(s, { petCalm59: 1, duration: Math.min(1, hold * 0.5), ease: 'sine.inOut' }, B);
    t.to(s, { cuoi: 0.35, chum: 0.25, duration: 0.3 }, B);
    // Nhấc ra; con vật mở mắt lại.
    t.set(s, { ['fog59' + k]: 0 }, E1);
    t.to(s, { ['bat' + k]: off.bat, ['cang' + k]: off.cang, duration: 0.3, ease: 'power2.out' }, E1);
    t.to(s, { petCalm59: 0, duration: 0.5, ease: 'sine.inOut' }, E1 + 0.1);
    const end = this._finish55(t, c, E1 + 0.9, E);
    this._khep(t, 0.5, end, { ...c.keep, petCalm59: 0, ['fog59' + k]: 0 });
    return t;
  }

  /**
   * RÚT THUỐC VÀO XI LANH (một mình — không cần con vật): tay xa giơ LỌ THUỐC dốc ngược lên ngang vai, tay gần cầm XI LANH chĩa kim lên, đâm qua nắp cao
   * su; thuốc trong DÂNG dần vào ống suốt `hold` giây (mắt nhìn vạch); rút kim, hạ lọ; giơ xi lanh lên ngang mắt, đẩy nhẹ — một GIỌT ở đầu kim (đuổi bọt
   * khí), gật. Cất cả hai. Hai tay phải rảnh (đồ đang cầm được cất tạm rồi lấy lại).
   */
  fillSyringe({ hold = 1.2 } = {}) {
    this._hold59('fillSyringe', hold, 0.6, 4);
    const s = this.s, N = this.NGHI, t = this.tl(), c = this.nv.coThan || 1;
    if (s.om >= 0.5) throw new Error('[character] fillSyringe: the character is carrying a pet — putDown() first (one hand holds the vial, the other the syringe)');
    const keep = {};
    for (const side of ['L', 'R']) if (this.holds[side] && s['item' + side] > 0.5) { t.to(s, { ['item' + side]: 0, ['carry' + side]: 0, duration: 0.15 }, 0); keep['item' + side] = 1; }
    const k = s.huong < -0.1 ? 'L' : 'R', o = k === 'L' ? 'R' : 'L', m = k === 'L' ? -1 : 1;
    const huong = clamp(s.huong, -0.1, 0.1), geo = this._poseGeo({ huong }), sy = this._shoulderY(), uo = this._handUnit57(o), uk = this._handUnit57(k);
    // Lọ trước ngực, lệch về phía tay gần (không che mặt); nắp ở dưới nắm tay; kim xi lanh từ dưới lên vào nắp. Không đặt lòng bàn tay cầm xi lanh
    // ngay dưới vai: ở đó `_palmTo` có hai thế khuỷu, đổi qua lại theo từng đơn vị (bàn tay nhảy ~40 đơn vị).
    const vialPalm = { x: HONG.x + m * 12 * c, y: sy + 20 * c }, vp = this._palmTo(o, vialPalm, geo, true), vialSpin = this._spinDown(o, vp);
    const cap = { x: vialPalm.x, y: vialPalm.y + (VIAL_CAP59 - 10) * uo };
    const syrAt = (x, y) => { const p = this._palmTo(k, { x, y }, geo, true); return { ...p, spin: chuanHoaGoc(this._spinDown(k, p) + 180) }; };
    // ĐO LẠI TRÊN HÌNH (như `_care38`): đặt tạm hai tay, vẽ, đo đầu kim và nắp lọ, dời lòng bàn tay cầm xi lanh bù chỗ lệch — hai lần.
    const base = { huong, aimL: 1, aimR: 1, carryL: 0, carryR: 0, itemL: 0, itemR: 0, ['bat' + o]: vp.bat, ['cang' + o]: vp.cang, ['gadget' + o]: 79, ['gadgetTurn' + o]: vialSpin, ['gadget' + k]: 80 };
    const look = (p, spin) => this._miss59({ ...base, ['bat' + k]: p.bat, ['cang' + k]: p.cang, ['gadgetTurn' + k]: spin }, k, o, 4);
    // Xi lanh THẲNG ĐỨNG: đo độ nghiêng trên hình ở hai góc xoay, nội suy ra góc cho trục thẳng lên (công thức `_spinDown` lệch ở dáng tay này).
    const upright = (p) => {
      let spin = p.spin;
      for (let n = 0; n < 2; n++) {
        const a = look(p, spin), b = look(p, spin + 10);
        if (!a || !b) break;
        const d = (b.tilt - a.tilt) / 10;
        if (Math.abs(d) < 0.3) break;
        spin = chuanHoaGoc(spin - a.tilt / d);
        if (Math.abs(a.tilt) < 0.5) break;
      }
      return { ...p, spin };
    };
    // Đích lòng bàn tay (hệ khung) và chỗ lệch đo được (hệ SVG) không cùng tỉ lệ: lấy "độ lợi" từ hai lần đo liền nhau (cát tuyến), lần đầu nửa bước.
    let aimX = cap.x, aimY = cap.y + (SYR_TIP59 - 10 - 4) * uk, inside = upright(syrAt(aimX, aimY)), best = null, prev = null, gain = 2;
    for (let n = 0; n < 6; n++) {
      const miss = look(inside, inside.spin);
      if (!miss) break;
      const d = Math.hypot(miss.x, miss.y);
      if (!best || d < best.d) best = { d, x: aimX, y: aimY, pose: inside };
      if (d < 0.4) break;
      if (prev) { const dx = aimX - prev.x, dy = aimY - prev.y, dm = Math.hypot(prev.mx - miss.x, prev.my - miss.y), da = Math.hypot(dx, dy); if (da > 0.2 && dm > 0.2) gain = clamp(dm / da, 0.3, 4); }
      prev = { x: aimX, y: aimY, mx: miss.x, my: miss.y };
      aimX += miss.x / gain; aimY += miss.y / gain; inside = upright(syrAt(aimX, aimY));
    }
    if (best) { aimX = best.x; aimY = best.y; inside = best.pose; }
    const below = { ...syrAt(aimX, aimY + 14 * c), spin: inside.spin }, eye = upright(syrAt(HONG.x + m * 50 * c, sy + 16 * c));      // giơ lên ngang mặt, ra ngoài vai, thẳng đứng (không ngay dưới vai — xem trên)
    const tipAt = { x: HONG.x + m * 50 * c, y: sy + 16 * c - (SYR_TIP59 - 10) * uk };
    this._stage(t, [k, o]);
    t.set(s, { ['tay' + k]: 'nam', ['tay' + o]: 'nam', ['gadget' + o]: 79, ['gadgetTurn' + o]: vialSpin, ['gadget' + k]: 80, ['gadgetTurn' + k]: below.spin, ['fill59' + k]: 0, ['squirt59' + k]: 0 }, 0.2);
    // 1. Giơ lọ lên, xi lanh tới dưới nắp.
    t.to(s, { huong, ['carry' + k]: 0, ['carry' + o]: 0, aimL: 1, aimR: 1, ['bat' + o]: vp.bat, ['cang' + o]: vp.cang, ['bat' + k]: below.bat, ['cang' + k]: below.cang, cuoi: 0.35, chum: 0.2, duration: 0.55, ease: 'power2.inOut' }, 0);
    this._lookTo(t, cap, 0.15, { d: 0.4, huong });
    // 2. KIM VÀO NẮP, rút thuốc: thuốc dâng suốt `hold` giây.
    const I = 0.65, F = I + 0.3, E1 = F + hold;
    t.to(s, { ['bat' + k]: inside.bat, ['cang' + k]: inside.cang, ['gadgetTurn' + k]: inside.spin, duration: 0.25, ease: 'power2.out' }, I);
    t.fromTo(s, { ['fill59' + k]: 0 }, { ['fill59' + k]: 1, duration: hold, ease: 'sine.inOut', immediateRender: false }, F);
    t.to(s, { chum: 0.35, mayL: 0.2, mayR: 0.2, duration: 0.3 }, F);
    // 3. Rút kim, lọ về hông (cất).
    t.to(s, { ['bat' + k]: below.bat, ['cang' + k]: below.cang, ['gadgetTurn' + k]: below.spin, duration: 0.22, ease: 'power2.out' }, E1);
    t.to(s, { ['bat' + o]: N['bat' + o], ['cang' + o]: N['cang' + o], ['aim' + o]: 0, duration: 0.4, ease: 'power2.inOut' }, E1 + 0.15);
    t.set(s, { ['gadget' + o]: 0, ['gadgetTurn' + o]: 0, ['tay' + o]: 'mo' }, E1 + 0.45);
    // 4. Xi lanh lên ngang mắt, đẩy nhẹ: một giọt ở đầu kim; gật.
    const Q = E1 + 0.3;
    t.to(s, { ['bat' + k]: eye.bat, ['cang' + k]: eye.cang, ['gadgetTurn' + k]: eye.spin, duration: 0.4, ease: 'power2.inOut' }, Q);
    this._lookTo(t, tipAt, Q + 0.1, { d: 0.35, huong });
    t.to(s, { ['squirt59' + k]: 1, ['fill59' + k]: 0.94, duration: 0.4, ease: 'sine.out' }, Q + 0.55);
    t.set(s, { ['squirt59' + k]: 0 }, Q + 1.0);
    t.to(s, { cuoi: 0.9, chum: 0, mayL: 0.55, mayR: 0.55, duration: 0.3 }, Q + 0.9);
    t.to(s, { dauY: 12, duration: 0.2, ease: 'sine.out', yoyo: true, repeat: 1 }, Q + 1.0);
    const end = Q + 1.5;
    t.to(s, { ['bat' + k]: N['bat' + k], ['cang' + k]: N['cang' + k], ['aim' + k]: 0, duration: 0.4, ease: 'power2.inOut' }, end - 0.1);
    t.set(s, { ['gadget' + k]: 0, ['gadgetTurn' + k]: 0, ['tay' + k]: 'mo', ['fill59' + k]: 0 }, end);
    for (const side of Object.keys(keep)) t.to(s, { [side]: 1, duration: 0.15 }, end + 0.3);
    this._khep(t, 0.5, end + 0.25, { ...keep, ['fill59' + k]: 0, ['squirt59' + k]: 0 });
    return t;
  }
}, {
  keep: ['petShave59', 'petIodine59'],      // đợt 59: mảng lông đã cạo, vệt i-ốt còn trên ống chân trước
  lists: { DONG_TAC: ['shaveSpot', 'disinfect', 'oxygenMask', 'fillSyringe'] },      // đợt 59 — trước ca mổ
});
