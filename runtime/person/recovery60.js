// runtime/person/recovery60.js — đợt 60: after an operation, in the recovery ward — take the pet's pulse against a wristwatch (`takePulse`),
// lift its lip to look at the gums (`checkGums`), and spread a blanket over it to keep it warm (`coverBlanket`).
// Methods of `RigSVG`, installed by runtime/rig-svg.js: `this` is the rig, `RigSVG` its class.
//
// ĐỢT 60 — HỒI SỨC SAU MỔ. Như đợt 55 / 59: quay nghiêng về con vật (`_care38`), tay gần làm việc trên nó. Bắt mạch: hai ngón tay gần đặt ở sườn
// sau khuỷu chân trước, tay xa giơ ĐỒNG HỒ ĐEO TAY (kênh `watch` của `checkWatch`, dáng `ov` — WATCH_POSE) ngang ngực, mắt liếc đồng hồ ↔ con vật,
// môi nhẩm đếm. Xem lợi: tay xa đỡ dưới cằm nâng nhẹ, ngón cái tay gần vén môi — con vật đọc `petGum60` (lợi hồng lộ ra). Đắp chăn: cái chăn gấp
// (gadget 82, dựng lần đầu dùng) đặt lên gáy rồi kéo trải dọc lưng — chăn chuyển sang con vật (`petBlanket60`, GIỮ), tay xa vỗ vỗ dém chăn.

import { HONG, WATCH_POSE, clamp, mix } from './shared.js';

const PULSE_TIP60 = 17;            // đầu hai ngón tay cách cổ tay chừng ấy theo bàn tay (bắt mạch)
const THUMB_AT60 = 19;             // đầu ngón trỏ vén môi (bàn tay ở dưới, xa mặt con vật — bàn tay xoè che kín mặt nó)
const BLANKET_AT60 = 18;           // tâm cái chăn gấp trong tay (gadget 82)
const COUNT_BEAT60 = 0.5;          // môi nhẩm một nhịp mỗi chừng ấy giây khi đếm mạch

// CÁI CHĂN GẤP cầm ở mép (hệ cổ tay: lòng bàn tay ở (0, 10), chĩa theo +y): xếp ba lớp nỉ xanh, sọc kem.
const TOOL60 = {
  82: `<g data-gadget="82"><rect x="-13" y="${BLANKET_AT60 - 8}" width="26" height="16" rx="4" fill="#7fa7d9" stroke="#3d5f8a" stroke-width="1.1"/>
        <path d="M -13 ${BLANKET_AT60 - 3} H 13 M -13 ${BLANKET_AT60 + 2} H 13" stroke="#3d5f8a" stroke-width=".8"/>
        <path d="M -8 ${BLANKET_AT60 - 8} V ${BLANKET_AT60 + 8} M 8 ${BLANKET_AT60 - 8} V ${BLANKET_AT60 + 8}" stroke="#f3e6c4" stroke-width="2.2"/></g>`,
};

export default (RigSVG) => mix(RigSVG, class {
  // ── VẼ (gọi trong `_drawHeldItems`): dựng cái chăn gấp lần đầu dùng.
  _drawRecovery60() {
    const e = this.el, s = this.s;
    for (const side of ['L', 'R']) {
      const box = e['gadget' + side], kind = Math.round(s['gadget' + side]);
      if (!box || kind !== 82) continue;
      let tool = [...box.children].find((child) => +child.getAttribute('data-gadget') === kind);
      if (!tool) { box.insertAdjacentHTML('beforeend', TOOL60[kind]); tool = box.lastElementChild; }
      tool.style.display = '';
    }
    for (const pet of this.held38 || []) if (pet.el && !(this.caring && this.caring.has(pet))) pet.apDung();
  }

  /** Số đo (đợt 60 — tools/check.html, tools/acting_check.py qua `set.careProbe()` → `c60`): đầu ngón tay bắt mạch / ngón cái, đồng hồ, chăn gấp. */
  recovery60Probe() {
    const e = this.el, s = this.s, side = ['L', 'R'].find((k) => +s['pulse60' + k] > 0.5 || +s['gum60' + k] > 0.5) || null;
    const tipY = side && +s['pulse60' + side] > 0.5 ? PULSE_TIP60 : THUMB_AT60;
    const at = (el, y) => { if (!el || !el.getScreenCTM || !el.getScreenCTM()) return null; const q = new DOMPoint(0, y).matrixTransform(el.getScreenCTM()); return { x: q.x, y: q.y, px: true }; };
    const fold = ['L', 'R'].find((k) => Math.round(+s['gadget' + k] || 0) === 82) || null;
    const tool = fold ? [...e['gadget' + fold].children].find((child) => +child.getAttribute('data-gadget') === 82) || null : null;
    const r3 = (v) => +clamp(+v || 0, 0, 1).toFixed(3);
    return { side, tip: side ? at(e['coTay' + side], tipY) : null, pulse: side ? r3(s['pulse60' + side]) : 0, watch: Math.max(r3(s.watchL), r3(s.watchR)), fold: tool,
             gum: r3(s.petGum60), blanket: r3(s.petBlanket60) };
  }

  _hold60(name, hold, lo, hi) {
    if (!(Number.isFinite(hold) && hold >= lo && hold <= hi)) throw new Error(`[character] ${name}: hold must be ${lo}…${hi} seconds, got ${JSON.stringify(hold)}`);
  }

  /**
   * BẮT MẠCH: quay nghiêng về con vật `target`; bàn tay gần áp lên SƯỜN sau khuỷu chân trước, tay xa giơ đồng hồ đeo tay ngang ngực; đếm `hold`
   * giây — mắt liếc đồng hồ, lại nhìn con vật, môi nhẩm theo nhịp —, hạ đồng hồ, gật, cười. Không có số nào hiện ra.
   */
  takePulse(target = null, { hold = 2 } = {}) {
    this._hold60('takePulse', hold, 1, 6);
    const t = this.tl(), s = this.s, N = this.NGHI, c = this._care38(t, target, 'takePulse'), { k, o, dir } = c;
    const F = c.pet ? c.spot('flank50a') : c.spot('back'), E = c.spot('eye'), sy = this._shoulderY();
    const on = c.arm(k, F.x, F.y, PULSE_TIP60), ready = c.arm(k, F.x - dir * 14, F.y - 10, PULSE_TIP60);
    const watchAt = { x: HONG.x - dir * 10, y: sy + 30 };
    t.to(s, { ['bat' + k]: ready.bat, ['cang' + k]: ready.cang, dauY: 8, cuoi: 0.4, chum: 0.1, duration: 0.45, ease: 'power2.out' }, 0.05);
    t.set(s, { ['tay' + k]: 'mo' }, 0.1);      // bàn tay áp phẳng (hình 'hai' — hai ngón dựng — đọc ra dấu chữ V)
    c.look(F, 0.05, { d: 0.4 });
    // Ngón tay áp vào sườn; tay xa giơ đồng hồ (dáng `ov` như `checkWatch`).
    const P = 0.55, C0 = P + 0.45, E1 = C0 + hold;
    t.to(s, { ['bat' + k]: on.bat, ['cang' + k]: on.cang, duration: 0.3, ease: 'power2.out' }, P);
    t.set(s, { ['pulse60' + k]: 1 }, P + 0.3);
    t.to(s, { ['ovBat' + o]: WATCH_POSE[0], ['ovCang' + o]: WATCH_POSE[1], ['watch' + o]: 1, duration: 0.02 }, P);
    t.set(s, { ['tay' + o]: 'nam' }, P + 0.02);
    t.to(s, { ['ov' + o]: 1, ['carry' + o]: 0, duration: 0.4, ease: 'power2.out' }, P);
    // ĐẾM: mắt đồng hồ → con vật → đồng hồ; môi nhẩm mỗi nhịp; mày nhíu nhẹ.
    c.look(watchAt, C0 - 0.1, { d: 0.3 });
    if (hold >= 2) { c.look(F, C0 + hold * 0.45, { d: 0.3 }); c.look(watchAt, C0 + hold * 0.7, { d: 0.3 }); }
    for (let a = C0; a < E1 - 0.2; a += COUNT_BEAT60) t.to(s, { mieng: 0.18, duration: 0.1, ease: 'sine.out', yoyo: true, repeat: 1 }, a);
    t.to(s, { chum: 0.3, mayL: 0.15, mayR: 0.15, duration: 0.3 }, C0);
    // Xong: hạ đồng hồ, nhấc ngón tay, gật, cười.
    t.to(s, { ['ov' + o]: 0, duration: 0.35, ease: 'power2.inOut' }, E1);
    t.set(s, { ['watch' + o]: 0, ['tay' + o]: 'mo', ['pulse60' + k]: 0 }, E1 + 0.35);
    t.to(s, { ['bat' + k]: ready.bat, ['cang' + k]: ready.cang, duration: 0.25, ease: 'power2.out' }, E1);
    const end = this._finish55(t, c, E1 + 0.3, E);
    this._khep(t, 0.5, end, { ...c.keep, ['pulse60' + k]: 0, ['watch' + o]: 0, ['ov' + o]: 0 });
    return t;
  }

  /**
   * XEM LỢI: quay nghiêng về con vật `target`; tay xa đỡ dưới CẰM nâng nhẹ đầu nó, đầu ngón trỏ tay gần VÉN MÔI phía người (bàn tay ở dưới, không che mặt nó) — lợi hồng và răng lộ ra — giữ
   * `hold` giây (nhìn kỹ, cúi sát hơn một chút); thả môi, hạ cằm, vuốt cằm, gật. Chó và mèo (thỏ: không).
   */
  checkGums(target = null, { hold = 1.2 } = {}) {
    this._hold60('checkGums', hold, 0.6, 4);
    const pet = this._petOf(target);
    if (pet && pet.nv && pet.nv.loai === 'rabbit') throw new Error('[character] checkGums: a rabbit\'s lips are not lifted for this (dogs and cats only)');
    const t = this.tl(), s = this.s, c = this._care38(t, target, 'checkGums'), { k, o, dir } = c;
    const C0 = c.spot('chin'), C1 = c.spot('chin', 'petChin', 0.5), M = c.pet ? c.spot('mouth42f', 'petChin', 0.5) : { x: C1.x, y: C1.y - 8 }, E = c.spot('eye');
    const hold0 = c.arm(o, C0.x, C0.y + 13, 16), hold1 = c.arm(o, C1.x, C1.y + 13, 16);      // dưới hàm, thấp hơn đỡ cằm thường: lợi lộ ra giữa hai tay
    const ready = c.arm(k, M.x - dir * 14, M.y + 6, THUMB_AT60), lip = c.arm(k, M.x - dir * 7, M.y + 3, THUMB_AT60), up = c.arm(k, M.x - dir * 7, M.y + 1, THUMB_AT60);      // khoé môi phía người, ngang miệng (cao hơn thì ngón tay vắt ngang mắt nó): lợi giữa miệng lộ ra cạnh ngón tay
    t.to(s, { ['bat' + k]: ready.bat, ['cang' + k]: ready.cang, ['bat' + o]: hold0.bat, ['cang' + o]: hold0.cang, dauY: 8, cuoi: 0.5, chum: 0.1, mayL: 0.3, mayR: 0.3, duration: 0.5, ease: 'power2.out' }, 0.05);
    t.set(s, { ['tay' + k]: 'chi' }, 0.1);
    c.look(M, 0.05, { d: 0.45 });
    // Nâng cằm, ngón cái tới mép môi, VÉN lên: lợi lộ ra.
    const L0 = 0.95, E1 = L0 + 0.3 + hold;
    t.to(s, { petChin: 0.5, ['bat' + o]: hold1.bat, ['cang' + o]: hold1.cang, duration: 0.4, ease: 'sine.inOut' }, 0.55);
    t.to(s, { ['bat' + k]: lip.bat, ['cang' + k]: lip.cang, duration: 0.3, ease: 'power2.out' }, 0.65);
    t.set(s, { ['gum60' + k]: 1 }, L0);
    t.to(s, { ['bat' + k]: up.bat, ['cang' + k]: up.cang, petGum60: 1, duration: 0.3, ease: 'sine.out' }, L0);
    t.to(s, { dauY: 11, chum: 0.3, duration: 0.35, ease: 'sine.inOut' }, L0 + 0.2);
    // Thả môi, hạ cằm; vuốt cằm hai cái, gật.
    t.to(s, { ['bat' + k]: ready.bat, ['cang' + k]: ready.cang, petGum60: 0, duration: 0.25, ease: 'power2.out' }, E1);
    t.set(s, { ['gum60' + k]: 0 }, E1);
    t.to(s, { petChin: 0, ['bat' + o]: hold0.bat, ['cang' + o]: hold0.cang, duration: 0.35, ease: 'sine.inOut' }, E1 + 0.15);
    for (let i = 0; i < 2; i++) {
      t.to(s, { ['bat' + o]: hold0.bat + 3, ['cang' + o]: hold0.cang - 5, duration: 0.18, ease: 'sine.inOut' }, E1 + 0.5 + i * 0.36)
       .to(s, { ['bat' + o]: hold0.bat, ['cang' + o]: hold0.cang, duration: 0.18, ease: 'sine.inOut' }, E1 + 0.68 + i * 0.36);
    }
    const end = this._finish55(t, c, E1 + 0.4, E);
    this._khep(t, 0.5, Math.max(end, E1 + 1.4), { ...c.keep, petGum60: 0, ['gum60' + k]: 0 });
    return t;
  }

  /**
   * ĐẮP CHĂN giữ ấm: quay nghiêng về con vật `target`; tay gần mang CÁI CHĂN GẤP (nỉ xanh, sọc kem — hiện trong tay) tới gáy, đặt xuống và kéo trải dọc
   * lưng tới mông — chăn trải ra trên con vật theo tay —; tay xa vỗ vỗ dém chăn hai cái; cười, gật. Chăn CÒN LẠI trên con vật tới hết cảnh.
   */
  coverBlanket(target = null) {
    const t = this.tl(), s = this.s, c = this._care38(t, target, 'coverBlanket'), { k, o, dir } = c;
    const Sc = c.spot('scruff'), B = c.spot('back'), R = c.pet ? c.spot('rump49b') : { x: B.x - (Sc.x - B.x), y: B.y }, E = c.spot('eye');
    const above = c.arm(k, Sc.x, Sc.y - 16, BLANKET_AT60), lay = c.arm(k, Sc.x, Sc.y - 3, BLANKET_AT60);
    const mid = c.arm(k, B.x, B.y - 2, 12), tail = c.arm(k, R.x, R.y - 2, 12);
    const tuck = [c.arm(o, B.x + dir * 4, B.y - 1, 14), c.arm(o, B.x + dir * 4, B.y + 3, 14)];
    t.to(s, { ['bat' + k]: above.bat, ['cang' + k]: above.cang, dauY: 8, cuoi: 0.6, chum: 0, mayL: 0.35, mayR: 0.35, duration: 0.5, ease: 'power2.out' }, 0.05);
    t.set(s, { ['gadget' + k]: 82, ['tay' + k]: 'nam', petBlanket60: 0 }, 0.1);
    c.look(Sc, 0.05, { d: 0.45 });
    // Đặt xuống gáy; chăn chuyển sang con vật và trải theo tay dọc lưng.
    const D = 0.6, S0 = D + 0.35, S1 = S0 + 0.9;
    t.to(s, { ['bat' + k]: lay.bat, ['cang' + k]: lay.cang, duration: 0.3, ease: 'sine.inOut' }, D);
    t.set(s, { ['gadget' + k]: 0, ['tay' + k]: 'xoe' }, S0);
    t.to(s, { ['bat' + k]: mid.bat, ['cang' + k]: mid.cang, duration: 0.45, ease: 'sine.inOut' }, S0);
    t.to(s, { ['bat' + k]: tail.bat, ['cang' + k]: tail.cang, duration: 0.45, ease: 'sine.inOut' }, S0 + 0.45);
    t.fromTo(s, { petBlanket60: 0.15 }, { petBlanket60: 1, duration: S1 - S0, ease: 'sine.inOut', immediateRender: false }, S0);
    c.look(B, S0, { d: 0.4 });
    // Tay xa dém chăn: hai cái vỗ.
    t.to(s, { ['bat' + o]: tuck[0].bat, ['cang' + o]: tuck[0].cang, duration: 0.35, ease: 'power2.out' }, S1 - 0.2);
    for (let i = 0; i < 2; i++) t.to(s, { ['bat' + o]: tuck[1].bat, ['cang' + o]: tuck[1].cang, duration: 0.14, ease: 'sine.inOut', yoyo: true, repeat: 1 }, S1 + 0.2 + i * 0.34);
    const end = this._finish55(t, c, S1 + 0.95, E);
    this._khep(t, 0.5, end, { ...c.keep, ...(c.pet ? { petBlanket60: 1 } : { petBlanket60: 0 }) });
    return t;
  }
}, {
  keep: ['petBlanket60'],      // đợt 60: chăn còn trên con vật
  lists: { DONG_TAC: ['takePulse', 'checkGums', 'coverBlanket'] },      // đợt 60 — hồi sức sau mổ
});
