// runtime/person/clinic71.js — đợt 71: a follow-up visit at the clinic — clean a wound on the pet's side with a gauze pad (`cleanWound`), snip out
// the stitches of a healed cut one by one (`removeStitches`), scrape the tartar off its teeth (`dentalScale`).
// Methods of `RigSVG`, installed by runtime/rig-svg.js: `this` is the rig, `RigSVG` its class.
//
// ĐỢT 71 — TÁI KHÁM. Như đợt 55 / 60: quay nghiêng về con vật (`_care38`), tay gần làm việc trên nó, tay xa buông (giơ qua thì che mặt con vật) — xong vuốt lưng. Vết thương và đường chỉ ở GIỮA
// SƯỜN (chỗ `flank50a`; mũi chỉ thứ i ở `flank71:u` — RigThu#carePoint) — con vật đọc kênh của người (`petWound71`, `petDirt71`, `petStitch71`,
// `petStitchN71`, `petTartar71`) và tự vẽ. Dụng cụ trong tay: miếng gạc (gadget 94), kéo (gadget 44 của đợt 49 B — `snip49b`), cây cạo cao răng
// (gadget 96). Dụng cụ dựng lần đầu dùng.

import { clamp, mix } from './shared.js';

const SWAB_TIP71 = 17;             // miếng gạc cách cổ tay chừng ấy theo bàn tay
const SCISSORS_TIP71 = 44;         // mũi kéo (gadget 44 — SCISSORS_TIP49B)
const SCALER_TIP71 = 30;           // đầu cây cạo cao răng
const DAB71 = 0.45;                // giây một lần chấm gạc
const SNIP71 = 0.7;                // giây một mũi chỉ (tới, cắt, gắp)
const MID71 = 0.35;             // giữa vết thương / đường chỉ, theo `u` dọc thân (RigThu#_examPoint50a) — gần vai cho tay với tới
const STITCH_GAP71 = 0.1;          // khoảng giữa hai mũi chỉ, theo `u` dọc thân (RigThu#_examPoint50a)

// Dụng cụ (hệ cổ tay: lòng bàn tay ở (0, 10), chĩa theo +y).
const TOOL71 = {
  94: `<g data-gadget="94"><rect x="-6" y="${SWAB_TIP71 - 6}" width="12" height="11" rx="2" fill="#ffffff" stroke="#9aa6b2" stroke-width="1"/>
        <path d="M -6 ${SWAB_TIP71 - 2} H 6 M -2 ${SWAB_TIP71 - 6} V ${SWAB_TIP71 + 5}" stroke="#dfe5ea" stroke-width=".8"/>
        <circle data-tint71="1" cx="0" cy="${SWAB_TIP71 + 2}" r="3" fill="#c9785a" opacity="0"/></g>`,
  96: `<g data-gadget="96"><rect x="-2.2" y="4" width="4.4" height="18" rx="2" fill="#9aa6b2" stroke="#4a5562" stroke-width="1"/>
        <path d="M 0 22 L 0 ${SCALER_TIP71 - 2} q 0 3 3 2" stroke="#4a5562" stroke-width="1.6" fill="none" stroke-linecap="round"/></g>`,
};

export default (RigSVG) => mix(RigSVG, class {
  // ── VẼ (gọi trong `_drawHeldItems`): dựng dụng cụ lần đầu dùng; gạc ngả màu theo `swab71`.
  _drawClinic71() {
    const e = this.el, s = this.s;
    for (const side of ['L', 'R']) {
      const box = e['gadget' + side], kind = Math.round(s['gadget' + side]);
      if (!box || !TOOL71[kind]) continue;
      let tool = [...box.children].find((child) => +child.getAttribute('data-gadget') === kind);
      if (!tool) { box.insertAdjacentHTML('beforeend', TOOL71[kind]); tool = box.lastElementChild; }
      tool.style.display = '';
      if (kind === 94) tool.querySelector('[data-tint71]').setAttribute('opacity', clamp(+s.swab71 || 0, 0, 1).toFixed(2));
    }
    for (const pet of this.held38 || []) if (pet.el && !(this.caring && this.caring.has(pet))) pet.apDung();
  }

  /** Số đo (đợt 71 — tools/check.html, tools/acting_check.py qua `set.careProbe()` → `c71`): đầu dụng cụ trong tay, dụng cụ, phim, mức trên con vật. */
  clinic71Probe() {
    const e = this.el, s = this.s, side = ['L', 'R'].find((k) => [94, 44, 96].includes(Math.round(+s['gadget' + k] || 0))) || null;
    const kind = side ? Math.round(+s['gadget' + side]) : 0, tipY = { 94: SWAB_TIP71, 44: SCISSORS_TIP71, 96: SCALER_TIP71 }[kind] || 0;
    const at = (el, y) => { if (!el || !el.getScreenCTM || !el.getScreenCTM()) return null; const q = new DOMPoint(0, y).matrixTransform(el.getScreenCTM()); return { x: q.x, y: q.y, px: true }; };
    const r3 = (v) => +(+v || 0).toFixed(3);
    return { side, tool: kind, tip: side ? at(e['coTay' + side], tipY) : null, face: e.dau || null, wound: r3(s.petWound71), dirt: r3(s.petDirt71), stitches: r3(s.petStitch71),
             tartar: r3(s.petTartar71), gum: r3(s.petGum60), snip: side ? r3(s['snip49b' + side]) : 0 };
  }

  _num71(name, label, v, lo, hi, int = false) {
    if (!(Number.isFinite(v) && v >= lo && v <= hi && (!int || Number.isInteger(v)))) throw new Error(`[character] ${name}: ${label} must be ${lo}…${hi}${int ? '' : ' seconds'}, got ${JSON.stringify(v)}`);
  }

  /**
   * RỬA VẾT THƯƠNG: quay nghiêng về con vật `target`; tay gần cầm MIẾNG GẠC (hiện trong tay) chấm nhẹ lên VẾT THƯƠNG đỏ giữa sườn
   * — mỗi lần chấm vết bẩn bớt đi, gạc ngả màu — `hold` giây (0,8…4); vết thương sạch, hồng lại. Cất gạc, vuốt lưng hai cái, cười, gật.
   */
  cleanWound(target = null, { hold = 1.5 } = {}) {
    this._num71('cleanWound', 'hold', hold, 0.8, 4);
    const t = this.tl(), s = this.s, c = this._care38(t, target, 'cleanWound'), { k, o, dir } = c;
    const F = c.pet ? c.spot('flank71:' + MID71) : c.spot('back'), B = c.spot('back'), E = c.spot('eye');      // đúng giữa vết thương
    const ready = c.arm(k, F.x - dir * 10, F.y - 12, SWAB_TIP71), on = (i) => c.arm(k, F.x + dir * (i % 2 ? 2 : -2), F.y + (i % 2 ? 1 : -1), SWAB_TIP71);
    t.to(s, { ['bat' + k]: ready.bat, ['cang' + k]: ready.cang, dauY: 9, cuoi: 0.3, chum: 0.25, mayL: 0.2, mayR: 0.2, duration: 0.5, ease: 'power2.out' }, 0.05);
    t.set(s, { ['gadget' + k]: 94, ['tay' + k]: 'nam', swab71: 0, petWound71: 1, petDirt71: 1 }, 0.1);
    c.look(F, 0.05, { d: 0.45 });
    const D0 = 0.6, n = Math.max(2, Math.round(hold / DAB71)), per = hold / n;
    for (let i = 0; i < n; i++) {
      const a = D0 + i * per, p = on(i);
      t.to(s, { ['bat' + k]: p.bat, ['cang' + k]: p.cang, duration: per * 0.4, ease: 'sine.out' }, a);
      t.to(s, { ['bat' + k]: ready.bat, ['cang' + k]: ready.cang, duration: per * 0.45, ease: 'sine.inOut' }, a + per * 0.5);
      t.to(s, { petDirt71: 1 - (i + 1) / n, swab71: Math.min(1, (i + 1) / n + 0.2), duration: 0.15 }, a + per * 0.35);
    }
    const E1 = D0 + hold;
    const end = this._finish55(t, c, E1 + 0.1, E, { stroke: [c.arm(o, B.x + dir * 8, B.y - 1, 15), c.arm(o, B.x - dir * 8, B.y + 1, 15)] });
    t.to(s, { petWound71: 0, duration: 0.3 }, end - 0.3);
    this._khep(t, 0.5, end, { ...c.keep, petWound71: 0, petDirt71: 0, swab71: 0 });
    return t;
  }

  /**
   * CẮT CHỈ: quay nghiêng về con vật `target`; giữa sườn nó là một đường mổ đã lành với `stitches` mũi chỉ (2…5, chỉ xanh); tay gần
   * cầm KÉO (hiện trong tay) tới từng mũi — kéo khép "tách", mũi chỉ biến mất — lần lượt hết; cất kéo, vuốt lưng hai cái, cười, gật.
   */
  removeStitches(target = null, { stitches = 3 } = {}) {
    this._num71('removeStitches', 'stitches', stitches, 2, 5, true);
    const t = this.tl(), s = this.s, c = this._care38(t, target, 'removeStitches'), { k, o, dir } = c;
    const n = stitches, u = (i) => MID71 + (i - (n - 1) / 2) * STITCH_GAP71;
    const F = c.pet ? c.spot('flank50a') : c.spot('back'), B = c.spot('back'), E = c.spot('eye');
    const P = Array.from({ length: n }, (_, i) => (c.pet ? c.spot('flank71:' + u(i).toFixed(3)) : { x: F.x + dir * (i - (n - 1) / 2) * 8, y: F.y }));
    const ready = c.arm(k, F.x - dir * 12, F.y - 16, SCISSORS_TIP71);
    t.to(s, { ['bat' + k]: ready.bat, ['cang' + k]: ready.cang, dauY: 9, cuoi: 0.3, chum: 0.3, mayL: 0.2, mayR: 0.2, duration: 0.5, ease: 'power2.out' }, 0.05);
    t.set(s, { ['gadget' + k]: 44, ['snip49b' + k]: 0, ['tay' + k]: 'nam', petStitchN71: n, petStitch71: n }, 0.1);
    c.look(F, 0.05, { d: 0.45 });
    const S0 = 0.6;
    // Cắt từ mũi xa người nhất về gần (thứ tự trên con vật không quan trọng — mũi còn lại vẽ theo số).
    for (let i = 0; i < n; i++) {
      const a = S0 + i * SNIP71, p = c.arm(k, P[i].x, P[i].y - 1, SCISSORS_TIP71), q = c.arm(k, P[i].x - dir * 4, P[i].y - 8, SCISSORS_TIP71);
      t.to(s, { ['bat' + k]: p.bat, ['cang' + k]: p.cang, ['snip49b' + k]: 1, duration: 0.22, ease: 'sine.out' }, a);
      t.to(s, { ['snip49b' + k]: 0, duration: 0.1, ease: 'power2.in' }, a + 0.28);                  // "tách"
      t.set(s, { petStitch71: n - i - 1 }, a + 0.38);
      t.to(s, { ['bat' + k]: q.bat, ['cang' + k]: q.cang, duration: 0.25, ease: 'sine.inOut' }, a + 0.4);
      c.look(P[Math.min(n - 1, i + 1)], a + 0.4, { d: 0.25 });
    }
    const E1 = S0 + n * SNIP71;
    t.set(s, { ['snip49b' + k]: 0 }, E1);
    const end = this._finish55(t, c, E1 + 0.05, E, { stroke: [c.arm(o, B.x + dir * 8, B.y - 1, 15), c.arm(o, B.x - dir * 8, B.y + 1, 15)] });
    this._khep(t, 0.5, end, { ...c.keep, petStitch71: 0, petStitchN71: 0, ['snip49b' + k]: 0 });
    return t;
  }

  /**
   * CẠO CAO RĂNG: như `checkGums` — tay xa đỡ dưới cằm nâng nhẹ, nhưng tay gần cầm CÂY CẠO (hiện trong tay): môi vén lên thấy răng ố vàng CAO RĂNG; đầu cây
   * cạo cào `strokes` lần (2…6) dọc chân răng — cao răng sạch dần, răng trắng lại. Thả môi, vuốt cằm, gật. Chó và mèo (thỏ: không).
   */
  dentalScale(target = null, { strokes = 3 } = {}) {
    this._num71('dentalScale', 'strokes', strokes, 2, 6, true);
    const pet = this._petOf(target);
    if (pet && pet.nv && pet.nv.loai === 'rabbit') throw new Error('[character] dentalScale: a rabbit\'s teeth are not scaled like this (dogs and cats only)');
    const t = this.tl(), s = this.s, c = this._care38(t, target, 'dentalScale'), { k, o, dir } = c;
    const C0 = c.spot('chin'), C1 = c.spot('chin', 'petChin', 0.5), M = c.pet ? c.spot('mouth42f', 'petChin', 0.5) : { x: C1.x, y: C1.y - 8 }, E = c.spot('eye');
    const hold0 = c.arm(o, C0.x, C0.y + 13, 16), hold1 = c.arm(o, C1.x, C1.y + 13, 16);
    const ready = c.arm(k, M.x - dir * 16, M.y - 4, SCALER_TIP71), scrape = (i) => c.arm(k, M.x + dir * (i % 2 ? 3 : -3), M.y + 3, SCALER_TIP71);
    t.to(s, { ['bat' + k]: ready.bat, ['cang' + k]: ready.cang, ['bat' + o]: hold0.bat, ['cang' + o]: hold0.cang, dauY: 8, cuoi: 0.3, chum: 0.3, mayL: 0.2, mayR: 0.2, duration: 0.5, ease: 'power2.out' }, 0.05);
    t.set(s, { ['gadget' + k]: 96, ['tay' + k]: 'nam', petTartar71: 1 }, 0.1);
    c.look(M, 0.05, { d: 0.45 });
    // Nâng cằm, vén môi (môi tự vén — như `checkGums`, nhưng tay gần đang cầm cây cạo): răng ố lộ ra.
    t.to(s, { petChin: 0.5, ['bat' + o]: hold1.bat, ['cang' + o]: hold1.cang, petGum60: 1, duration: 0.4, ease: 'sine.inOut' }, 0.55);
    const S0 = 1.0, per = 0.42;
    for (let i = 0; i < strokes; i++) {
      const a = S0 + i * per, p = scrape(i);
      t.to(s, { ['bat' + k]: p.bat, ['cang' + k]: p.cang, duration: per * 0.5, ease: 'sine.inOut' }, a);
      t.to(s, { petTartar71: 1 - (i + 1) / strokes, duration: per * 0.4 }, a + per * 0.3);
    }
    const E1 = S0 + strokes * per;
    t.to(s, { ['bat' + k]: ready.bat, ['cang' + k]: ready.cang, duration: 0.3, ease: 'power2.out' }, E1);
    t.to(s, { petGum60: 0, duration: 0.25 }, E1 + 0.35);
    t.to(s, { petChin: 0, ['bat' + o]: hold0.bat, ['cang' + o]: hold0.cang, duration: 0.35, ease: 'sine.inOut' }, E1 + 0.4);
    const end = this._finish55(t, c, E1 + 0.6, E);
    this._khep(t, 0.5, end, { ...c.keep, petGum60: 0, petTartar71: 0, petChin: 0 });
    return t;
  }
}, {
  lists: { DONG_TAC: ['cleanWound', 'removeStitches', 'dentalScale'] },      // đợt 71 — tái khám
});

