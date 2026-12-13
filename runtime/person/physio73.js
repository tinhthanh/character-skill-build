// runtime/person/physio73.js — đợt 73: physiotherapy for a pet — bend and stretch its front leg (`flexLeg`), massage its shoulders in small circles
// (`massagePet`), hold a red therapy laser over its shoulder (`laserTherapy`).
// Methods of `RigSVG`, installed by runtime/rig-svg.js: `this` is the rig, `RigSVG` its class.
//
// ĐỢT 73 — VẬT LÝ TRỊ LIỆU. Như đợt 59 / 71: quay nghiêng về con vật (`_care38`) ở phía đầu nó. Gập duỗi chân: tay xa đỡ dưới BÀN CHÂN TRƯỚC phía người
// xem (như `shaveSpot` — kênh `petPaw` nhấc chân), tay gần đỡ khuỷu; chân đưa ra (petPaw 1) rồi co về (petPaw 0,35) `reps` lần. Xoa bóp: tay gần vẽ
// những vòng tròn nhỏ trên gáy / vai (`scruff`), con vật lim dim (`petBlink`), dấu "dễ chịu" bên đầu nó (`petRelax73`). Laser: tay gần cầm BÚT LASER
// (gadget 97, dựng lần đầu dùng) chĩa vào vai (`flank71:0,2` — RigThu#carePoint), cách da một chút; con vật vẽ đốm đỏ phát sáng (`petLaser73`, nhịp
// `laserT73`). Tay xa buông trong lúc làm (giơ qua thì che mặt con vật — bài học đợt 71), xong vuốt lưng.

import { clamp, mix } from './shared.js';

const LASER_TIP73 = 30;          // đầu bút laser cách cổ tay chừng ấy theo bàn tay
const LASER_GAP73 = 7;           // đầu bút cách đốm sáng trên da chừng ấy (không chạm)
const SHOULDER73 = 0.2;          // chỗ chiếu laser, theo `u` dọc sườn (RigThu#_examPoint50a) — gần vai
const REP73 = 0.8;               // giây một lần gập — duỗi
const CIRCLE73 = 0.5;            // giây một vòng xoa
const BENT73 = 0.35;             // `petPaw` lúc chân co về

const TOOL73 = {
  97: `<g data-gadget="97"><rect x="-2.6" y="2" width="5.2" height="${LASER_TIP73 - 6}" rx="2.4" fill="#37474f" stroke="#1c262b" stroke-width="1"/>
        <rect x="-2.6" y="8" width="5.2" height="3" fill="#90a4ae"/><circle cx="0" cy="${LASER_TIP73 - 3}" r="2.4" fill="#ff1744" stroke="#b71c1c" stroke-width=".8"/>
        <circle data-glow73="1" cx="0" cy="${LASER_TIP73 - 2}" r="5" fill="#ff5252" opacity="0"/></g>`,
};

export default (RigSVG) => mix(RigSVG, class {
  // ── VẼ (gọi trong `_drawHeldItems`): bút laser lần đầu dùng; đầu bút sáng theo `petLaser73`.
  _drawPhysio73() {
    const e = this.el, s = this.s;
    for (const side of ['L', 'R']) {
      const box = e['gadget' + side], kind = Math.round(s['gadget' + side]);
      if (!box || !TOOL73[kind]) continue;
      let tool = [...box.children].find((child) => +child.getAttribute('data-gadget') === kind);
      if (!tool) { box.insertAdjacentHTML('beforeend', TOOL73[kind]); tool = box.lastElementChild; }
      tool.style.display = '';
      tool.querySelector('[data-glow73]').setAttribute('opacity', (0.55 * clamp(+s.petLaser73 || 0, 0, 1)).toFixed(2));
    }
  }

  /** Số đo (đợt 73 — tools/check.html, tools/acting_check.py qua `set.careProbe()` → `c73`): đầu bút laser, hai lòng bàn tay, các mức. */
  physio73Probe() {
    const e = this.el, s = this.s, side = ['L', 'R'].find((k) => Math.round(+s['gadget' + k] || 0) === 97) || null;
    const at = (el, y) => { if (!el || !el.getScreenCTM || !el.getScreenCTM()) return null; const q = new DOMPoint(0, y).matrixTransform(el.getScreenCTM()); return { x: q.x, y: q.y, px: true }; };
    const r3 = (v) => +(+v || 0).toFixed(3);
    return { side, tool: side ? 97 : 0, tip: side ? at(e['coTay' + side], LASER_TIP73) : null, palmL: at(e.coTayL, 10), palmR: at(e.coTayR, 10), face: e.dau || null,
             paw: r3(s.petPaw), laser: r3(s.petLaser73), relax: r3(s.petRelax73), blink: r3(s.petBlink) };
  }

  _num73(name, label, v, lo, hi, int = false) {
    if (!(Number.isFinite(v) && v >= lo && v <= hi && (!int || Number.isInteger(v)))) throw new Error(`[character] ${name}: ${label} must be ${lo}…${hi}${int ? '' : ' seconds'}, got ${JSON.stringify(v)}`);
  }

  /**
   * GẬP DUỖI CHÂN (tập vận động thụ động): quay nghiêng về con vật `target`, cúi; tay xa đỡ dưới BÀN CHÂN TRƯỚC phía người xem và nhấc ra, tay gần đỡ
   * khuỷu; chân DUỖI ra trước rồi CO về — `reps` lần (2…6), mỗi lần ~0,8 s, chậm rãi; hạ chân, vuốt lưng, cười.
   */
  flexLeg(target = null, { reps = 3 } = {}) {
    this._num73('flexLeg', 'reps', reps, 2, 6, true);
    const t = this.tl(), s = this.s, c = this._care38(t, target, 'flexLeg', 0.3), { k, o, dir } = c;
    const P0 = c.spot('paw'), P1 = c.spot('paw', 'petPaw', 1), PB = c.spot('paw', 'petPaw', BENT73), S = c.spot('back'), E = c.spot('eye');
    const V1 = c.pet ? c.spot('leg55', 'petPaw', 1) : { x: P1.x - dir * 2, y: P1.y - 14 }, VB = c.pet ? c.spot('leg55', 'petPaw', BENT73) : { x: PB.x - dir * 2, y: PB.y - 14 };
    const paw = (P) => c.arm(o, P.x + dir * 6, P.y + 9, 15), elbow = (V) => c.arm(k, V.x - dir * 3, V.y + 2, 14);
    const ready = c.arm(k, V1.x - dir * 14, V1.y - 8, 14), p0 = paw(P0), p1 = paw(P1), pB = paw(PB), v1 = elbow(V1), vB = elbow(VB);
    t.to(s, { ['bat' + k]: ready.bat, ['cang' + k]: ready.cang, ['bat' + o]: p0.bat, ['cang' + o]: p0.cang, dauY: 8, cuoi: 0.5, chum: 0.1, mayL: 0.35, mayR: 0.35, duration: 0.5, ease: 'power2.out' }, 0.05);
    t.set(s, { ['tay' + k]: 'mo' }, 0.1);
    c.look(P0, 0.05, { d: 0.45 });
    // Nhấc chân ra (duỗi), tay gần tới khuỷu.
    t.to(s, { petPaw: 1, ['bat' + o]: p1.bat, ['cang' + o]: p1.cang, ['bat' + k]: v1.bat, ['cang' + k]: v1.cang, duration: 0.45, ease: 'sine.inOut' }, 0.6);
    c.look(V1, 0.6, { d: 0.45 });
    const R0 = 1.1;
    for (let i = 0; i < reps; i++) {
      const a = R0 + i * REP73;
      t.to(s, { petPaw: BENT73, ['bat' + o]: pB.bat, ['cang' + o]: pB.cang, ['bat' + k]: vB.bat, ['cang' + k]: vB.cang, duration: REP73 * 0.5, ease: 'sine.inOut' }, a);
      t.to(s, { petPaw: 1, ['bat' + o]: p1.bat, ['cang' + o]: p1.cang, ['bat' + k]: v1.bat, ['cang' + k]: v1.cang, duration: REP73 * 0.5, ease: 'sine.inOut' }, a + REP73 * 0.5);
    }
    const E1 = R0 + reps * REP73;
    t.to(s, { petPaw: 0, ['bat' + o]: p0.bat, ['cang' + o]: p0.cang, ['bat' + k]: ready.bat, ['cang' + k]: ready.cang, duration: 0.4, ease: 'sine.inOut' }, E1);
    const end = this._finish55(t, c, E1 + 0.35, E, { stroke: [c.arm(o, S.x + dir * 8, S.y - 1, 15), c.arm(o, S.x - dir * 8, S.y + 1, 15)] });
    this._khep(t, 0.5, end, { ...c.keep, petPaw: 0 });
    return t;
  }

  /**
   * XOA BÓP: quay nghiêng về con vật `target`; bàn tay gần đặt lên gáy / vai nó và xoa những VÒNG TRÒN nhỏ — `hold` giây (1…6), mỗi vòng ~0,5 s; con
   * vật lim dim, dấu "dễ chịu" bên đầu. Nhấc tay, vuốt lưng, cười.
   */
  massagePet(target = null, { hold = 2 } = {}) {
    this._num73('massagePet', 'hold', hold, 1, 6);
    const t = this.tl(), s = this.s, c = this._care38(t, target, 'massagePet'), { k, o, dir } = c;
    const M = c.spot('scruff'), S = c.spot('back'), E = c.spot('eye');
    const at = (a) => c.arm(k, M.x + dir * 2 + Math.cos(a) * 4, M.y + 3 + Math.sin(a) * 3, 13);
    const ready = c.arm(k, M.x - dir * 10, M.y - 10, 13), on = at(0);
    t.to(s, { ['bat' + k]: ready.bat, ['cang' + k]: ready.cang, dauY: 7, cuoi: 0.6, chum: 0, mayL: 0.45, mayR: 0.45, duration: 0.45, ease: 'power2.out' }, 0.05);
    t.set(s, { ['tay' + k]: 'mo' }, 0.1);
    c.look(M, 0.05, { d: 0.45 });
    t.to(s, { ['bat' + k]: on.bat, ['cang' + k]: on.cang, duration: 0.3, ease: 'sine.out' }, 0.5);
    const M0 = 0.8, n = Math.max(2, Math.round(hold / CIRCLE73)), per = hold / n;
    for (let i = 0; i < n; i++) for (let j = 1; j <= 4; j++) {
      const p = at((j / 4) * Math.PI * 2);
      t.to(s, { ['bat' + k]: p.bat, ['cang' + k]: p.cang, duration: per / 4, ease: 'none' }, M0 + i * per + (j - 1) * per / 4);
    }
    t.to(s, { petBlink: 0.6, petRelax73: 1, duration: 0.4, ease: 'sine.inOut' }, M0 + 0.1);
    const E1 = M0 + hold;
    t.to(s, { petBlink: 0, petRelax73: 0, duration: 0.3 }, E1 + 0.1);
    const end = this._finish55(t, c, E1, E, { stroke: [c.arm(o, S.x + dir * 8, S.y - 1, 15), c.arm(o, S.x - dir * 8, S.y + 1, 15)] });
    this._khep(t, 0.5, end, { ...c.keep, petBlink: 0, petRelax73: 0 });
    return t;
  }

  /**
   * CHIẾU LASER TRỊ LIỆU: quay nghiêng về con vật `target`; tay gần cầm BÚT LASER (hiện trong tay) chĩa vào VAI nó, cách da một chút — một ĐỐM ĐỎ phát
   * sáng trên vai, đầu bút lia những vòng nhỏ chậm — `hold` giây (1…6); con vật nằm yên, lim dim. Tắt, cất bút, vuốt lưng, cười.
   */
  laserTherapy(target = null, { hold = 2 } = {}) {
    this._num73('laserTherapy', 'hold', hold, 1, 6);
    const t = this.tl(), s = this.s, c = this._care38(t, target, 'laserTherapy'), { k, o, dir } = c;
    const L = c.pet ? c.spot('flank71:' + SHOULDER73) : c.spot('back'), S = c.spot('back'), E = c.spot('eye');
    const aim = (a) => c.arm(k, L.x + Math.cos(a) * 2.5, L.y - LASER_GAP73 + Math.sin(a) * 1.5, LASER_TIP73);
    const ready = c.arm(k, L.x - dir * 12, L.y - 18, LASER_TIP73), on = aim(0);
    t.to(s, { ['bat' + k]: ready.bat, ['cang' + k]: ready.cang, dauY: 8, cuoi: 0.35, chum: 0.15, mayL: 0.3, mayR: 0.3, duration: 0.5, ease: 'power2.out' }, 0.05);
    t.set(s, { ['gadget' + k]: 97, ['tay' + k]: 'nam', petLaser73: 0 }, 0.1);
    c.look(L, 0.05, { d: 0.45 });
    t.to(s, { ['bat' + k]: on.bat, ['cang' + k]: on.cang, duration: 0.35, ease: 'sine.out' }, 0.55);
    const B0 = 0.95, E1 = B0 + hold, loops = Math.max(1, Math.round(hold / 0.8));
    t.to(s, { petLaser73: 1, duration: 0.15 }, B0);
    t.fromTo(s, { laserT73: 0 }, { laserT73: Math.max(1, Math.round(hold / 0.6)), duration: hold, ease: 'none', immediateRender: false }, B0);
    for (let i = 0; i < loops; i++) for (let j = 1; j <= 4; j++) {
      const p = aim((j / 4) * Math.PI * 2), per = hold / loops;
      t.to(s, { ['bat' + k]: p.bat, ['cang' + k]: p.cang, duration: per / 4, ease: 'none' }, B0 + i * per + (j - 1) * per / 4);
    }
    t.to(s, { petBlink: 0.45, duration: 0.4 }, B0 + 0.2);
    t.set(s, { petLaser73: 0 }, E1);
    t.to(s, { petBlink: 0, duration: 0.3 }, E1);
    t.to(s, { ['bat' + k]: ready.bat, ['cang' + k]: ready.cang, duration: 0.3, ease: 'power2.out' }, E1);
    const end = this._finish55(t, c, E1 + 0.3, E, { stroke: [c.arm(o, S.x + dir * 8, S.y - 1, 15), c.arm(o, S.x - dir * 8, S.y + 1, 15)] });
    this._khep(t, 0.5, end, { ...c.keep, petLaser73: 0, laserT73: 0, petBlink: 0 });
    return t;
  }
}, {
  lists: { DONG_TAC: ['flexLeg', 'massagePet', 'laserTherapy'] },      // đợt 73 — vật lý trị liệu
});
