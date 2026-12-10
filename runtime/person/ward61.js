// runtime/person/ward61.js — đợt 61: the inpatient ward — hang an IV drip for a pet (`hangDrip`), feed it from a small milk bottle
// (`bottleFeed`), and test the milk on the inside of the wrist first (`testMilk`, alone).
// Methods of `RigSVG`, installed by runtime/rig-svg.js: `this` is the rig, `RigSVG` its class.
//
// ĐỢT 61 — NẰM VIỆN. Như đợt 55 / 60: hai việc trên con vật quay nghiêng về nó (`_care38`). Truyền dịch: cây treo dịch truyền hiện sau vai con
// vật (con vật vẽ — `petDrip61`), tay gần mang TÚI DỊCH (gadget 83, chúc xuống) lên móc ở đỉnh cây, treo; rồi lần theo dây xuống ống chân trước,
// dán băng keo giữ dây — dây truyền nối túi với chân, CÒN LẠI tới hết cảnh. Cho bú bình: tay xa đỡ dưới cằm, tay gần đưa BÌNH SỮA (gadget 84) — núm
// vào miệng, sữa vơi dần; con vật bú, mắt lim dim (`petSuck61`). Thử sữa (một mình): lắc bình, tay kia chìa cổ tay ra trước ngực, dốc bình — một
// GIỌT SỮA trên cổ tay (gadget 85, ở tay kia), nhìn, gật. Các hình ấy dựng lần đầu dùng.

import { HONG, clamp, mix } from './shared.js';

const BAG_TAB61 = 12;              // lỗ treo ở đầu túi dịch (gadget 83, chúc xuống): chỗ mắc vào móc
const TEAT61 = 39;                 // đầu núm bình sữa (gadget 84)
const MILK_LEN61 = 30;             // ruột bình dài chừng ấy (sữa vơi)
const DROP_AT61 = 4;               // giọt sữa trên cổ tay (gadget 85, tay kia): cách cổ tay chừng ấy theo bàn tay
const SUCK_BEAT61 = 0.45;          // con vật mút một nhịp mỗi chừng ấy giây

// Hình (hệ cổ tay: lòng bàn tay ở (0, 10), chĩa theo +y).
const TOOL61 = {
  // TÚI DỊCH TRUYỀN cầm ở tai túi, chúc xuống: túi nhựa trong, dịch trong xanh nhạt, vạch chia, cổng ra ở đáy — không chữ.
  83: `<g data-gadget="83"><circle cx="0" cy="${BAG_TAB61}" r="2" fill="none" stroke="#7d8a96" stroke-width="1.1"/>
        <path d="M -9 ${BAG_TAB61 + 3} Q 0 ${BAG_TAB61} 9 ${BAG_TAB61 + 3} L 9.5 ${BAG_TAB61 + 28} Q 0 ${BAG_TAB61 + 33} -9.5 ${BAG_TAB61 + 28} Z" fill="#eef7fb" fill-opacity=".9" stroke="#5f7f99" stroke-width="1"/>
        <path d="M -8.2 ${BAG_TAB61 + 9} L 8.2 ${BAG_TAB61 + 9} L 8.6 ${BAG_TAB61 + 27.5} Q 0 ${BAG_TAB61 + 31.5} -8.6 ${BAG_TAB61 + 27.5} Z" fill="#cde8f6"/>
        <path d="M 4 ${BAG_TAB61 + 12} h 3.5 M 4 ${BAG_TAB61 + 17} h 3.5 M 4 ${BAG_TAB61 + 22} h 3.5" stroke="#5f7f99" stroke-width=".7"/>
        <rect x="-1.6" y="${BAG_TAB61 + 31}" width="3.2" height="5" rx=".8" fill="#ffffff" stroke="#5f7f99" stroke-width=".8"/></g>`,
  // BÌNH SỮA nhỏ cầm ở thân: bình trong, vạch chia, cổ vặn xanh, núm cao su màu mật; SỮA trắng dồn về phía núm, vơi theo `milk61`; GIỌT ở đầu núm (`data-drip61`).
  84: `<g data-gadget="84"><rect x="-7" y="-4" width="14" height="${MILK_LEN61 + 2}" rx="4.5" fill="#f4fbff" fill-opacity=".85" stroke="#5f7f99" stroke-width="1"/>
        <rect data-milk61="1" x="-6" width="12" rx="3.6" fill="#ffffff" stroke="#d8dde2" stroke-width=".5" style="display:none"/>
        <path d="M -7 6 h 3 M -7 12 h 3 M -7 18 h 3" stroke="#7d8a96" stroke-width=".7"/>
        <rect x="-7.6" y="${MILK_LEN61 - 2}" width="15.2" height="4" rx="1.4" fill="#7ec8e3" stroke="#3d7ea0" stroke-width=".8"/>
        <path d="M -4 ${MILK_LEN61 + 2} Q -4.5 ${TEAT61 - 4} -1.4 ${TEAT61 - 1} Q 0 ${TEAT61 + 0.6} 1.4 ${TEAT61 - 1} Q 4.5 ${TEAT61 - 4} 4 ${MILK_LEN61 + 2} Z" fill="#e8b96a" stroke="#a7772d" stroke-width=".8"/>
        <path data-drip61="1" d="M 0 ${TEAT61 + 0.5} Q 2.2 ${TEAT61 + 3.5} 0 ${TEAT61 + 5.5} Q -2.2 ${TEAT61 + 3.5} 0 ${TEAT61 + 0.5} Z" fill="#ffffff" stroke="#b9c2ca" stroke-width=".7" style="display:none"/></g>`,
  // GIỌT SỮA trên cổ tay trong (tay kia).
  85: `<g data-gadget="85"><ellipse cx="0" cy="${DROP_AT61}" rx="2.6" ry="1.9" fill="#ffffff" stroke="#b9c2ca" stroke-width=".7"/></g>`,
};

export default (RigSVG) => mix(RigSVG, class {
  // ── VẼ (gọi trong `_drawHeldItems`): dựng túi dịch, bình sữa, giọt sữa lần đầu dùng; sữa vơi, giọt ở đầu núm.
  _drawWard61() {
    const e = this.el, s = this.s, f = (v) => v.toFixed(2);
    for (const side of ['L', 'R']) {
      const box = e['gadget' + side], kind = Math.round(s['gadget' + side]);
      if (!box || kind < 83 || kind > 85) continue;
      let tool = [...box.children].find((child) => +child.getAttribute('data-gadget') === kind);
      if (!tool) { box.insertAdjacentHTML('beforeend', TOOL61[kind]); tool = box.lastElementChild; }
      tool.style.display = '';
      if (kind === 84) {
        const v = clamp(+s['milk61' + side] || 0, 0, 1), el = tool.querySelector('[data-milk61]'), h = (MILK_LEN61 - 3) * v;
        el.style.display = v > 0.02 ? '' : 'none';
        if (v > 0.02) { el.setAttribute('y', f(MILK_LEN61 - 3 - h)); el.setAttribute('height', f(h + 1)); }
        const q = clamp(+s['drip61' + side] || 0, 0, 1), drop = tool.querySelector('[data-drip61]');
        drop.style.display = q > 0.05 ? '' : 'none';
        if (q > 0.05) drop.setAttribute('transform', `translate(0 ${f(TEAT61 * (1 - (0.4 + 0.6 * q)))}) scale(1 ${f(0.4 + 0.6 * q)})`);
      }
    }
    for (const pet of this.held38 || []) if (pet.el && !(this.caring && this.caring.has(pet))) pet.apDung();
  }

  /** Số đo (đợt 61 — tools/check.html, tools/acting_check.py qua `set.careProbe()` → `c61`): túi dịch, bình sữa (núm), giọt sữa trên cổ tay. */
  ward61Probe() {
    const e = this.el, s = this.s, kindOf = (k) => Math.round(+s['gadget' + k] || 0);
    const toolOf = (k, kind) => (kindOf(k) === kind ? [...e['gadget' + k].children].find((child) => +child.getAttribute('data-gadget') === kind) || null : null);
    const at = (tool, y) => { if (!tool || !tool.getScreenCTM || !tool.getScreenCTM()) return null; const q = new DOMPoint(0, y).matrixTransform(tool.getScreenCTM()); return { x: q.x, y: q.y, px: true }; };
    const side = (kind) => ['L', 'R'].find((k) => kindOf(k) === kind) || null;
    const bagSide = side(83), bottleSide = side(84), dropSide = side(85);
    const bag = bagSide ? toolOf(bagSide, 83) : null, bottle = bottleSide ? toolOf(bottleSide, 84) : null, drop = dropSide ? toolOf(dropSide, 85) : null;
    const r3 = (v) => +clamp(+v || 0, 0, 1).toFixed(3);
    const otherHand = bottleSide ? e['coTay' + (bottleSide === 'L' ? 'R' : 'L')] : null;
    return { bag, tab: at(bag, BAG_TAB61), bottle, teat: at(bottle, TEAT61), milk: bottleSide ? r3(s['milk61' + bottleSide]) : 0, drop, wrist: at(otherHand, DROP_AT61),
             drip: r3(s.petDrip61), suck: r3(s.petSuck61) };
  }

  _hold61(name, hold, lo, hi) {
    if (!(Number.isFinite(hold) && hold >= lo && hold <= hi)) throw new Error(`[character] ${name}: hold must be ${lo}…${hi} seconds, got ${JSON.stringify(hold)}`);
  }

  /**
   * TRUYỀN DỊCH: quay nghiêng về con vật `target`; CÂY TREO DỊCH hiện sau vai nó; tay gần giơ TÚI DỊCH (chúc xuống — hiện trong tay) lên MÓC ở đỉnh
   * cây, treo vào; lần theo dây truyền xuống ống chân trước phía người, tay xa giữ chân, dán băng keo giữ dây; vuốt lưng, cười. Cây, túi và dây
   * CÒN LẠI trên con vật tới hết cảnh. Không thuốc, không liều — dịch trong, túi không chữ.
   */
  hangDrip(target = null) {
    const t = this.tl(), s = this.s, c = this._care38(t, target, 'hangDrip'), { k, o, dir } = c;
    const Hk = c.pet ? c.spot('drip61') : c.spot('crown'), Lg = c.pet ? c.spot('drip61leg') : c.spot('paw'), B = c.spot('back'), E = c.spot('eye');
    const hook = { x: Hk.x, y: Hk.y };
    const below = c.armDown(k, hook.x, hook.y + 14, BAG_TAB61), on = c.armDown(k, hook.x, hook.y, BAG_TAB61), off = c.arm(k, hook.x + dir * 6, hook.y + 10, 8);
    const mid = c.arm(k, (hook.x + Lg.x) / 2, (hook.y + Lg.y) / 2 + 8, 12), tape = c.arm(k, Lg.x, Lg.y, 12), press = c.arm(k, Lg.x, Lg.y + 2, 12);
    const holdLeg = c.arm(o, Lg.x + dir * 5, Lg.y + 6, 14);
    t.to(s, { petDrip61: 0.3, duration: 0.35, ease: 'sine.out' }, 0);      // cây treo dịch hiện ra sau vai (đứng sẵn ở giường nằm viện)
    t.to(s, { ['bat' + k]: below.bat, ['cang' + k]: below.cang, ['gadgetTurn' + k]: below.spin, dauY: 2, cuoi: 0.45, chum: 0.1, mayL: 0.3, mayR: 0.3, duration: 0.6, ease: 'power2.out' }, 0.05);
    t.set(s, { ['gadget' + k]: 83, ['tay' + k]: 'nam' }, 0.1);
    c.look(hook, 0.05, { d: 0.5 });
    // MẮC lên móc (0,3 s): túi chuyển sang cây (con vật vẽ), tay buông.
    const A = 0.7, H0 = A + 0.35;
    t.to(s, { ['bat' + k]: on.bat, ['cang' + k]: on.cang, ['gadgetTurn' + k]: on.spin, duration: 0.3, ease: 'sine.inOut' }, A);
    t.set(s, { ['gadget' + k]: 0, ['gadgetTurn' + k]: 0, ['tay' + k]: 'chi', petDrip61: 0.5 }, H0);
    t.to(s, { ['bat' + k]: off.bat, ['cang' + k]: off.cang, duration: 0.2, ease: 'power2.out' }, H0);
    // LẦN DÂY xuống chân (dây dài dần theo tay), tay xa giữ chân; dán băng keo (ấn hai cái).
    const D0 = H0 + 0.25, D1 = D0 + 0.8;
    t.to(s, { ['bat' + k]: mid.bat, ['cang' + k]: mid.cang, duration: 0.4, ease: 'sine.inOut' }, D0);
    t.to(s, { ['bat' + k]: tape.bat, ['cang' + k]: tape.cang, duration: 0.4, ease: 'sine.inOut' }, D0 + 0.4);
    t.fromTo(s, { petDrip61: 0.5 }, { petDrip61: 0.95, duration: D1 - D0, ease: 'sine.inOut', immediateRender: false }, D0);
    t.to(s, { ['bat' + o]: holdLeg.bat, ['cang' + o]: holdLeg.cang, duration: 0.4, ease: 'power2.out' }, D0);
    c.look(Lg, D0 + 0.1, { d: 0.4 });
    t.set(s, { ['tay' + k]: 'mo' }, D1);
    for (let i = 0; i < 2; i++) t.to(s, { ['bat' + k]: press.bat, ['cang' + k]: press.cang, duration: 0.12, ease: 'sine.inOut', yoyo: true, repeat: 1 }, D1 + 0.05 + i * 0.3);
    t.set(s, { petDrip61: 1 }, D1 + 0.15);
    // Liếc lên túi (giọt đang rơi), cười; vuốt lưng.
    c.look(hook, D1 + 0.7, { d: 0.35 });
    t.to(s, { cuoi: 0.8, chum: 0, duration: 0.3 }, D1 + 0.75);
    const end = this._finish55(t, c, D1 + 1.1, E, { stroke: [c.arm(o, B.x + dir * 8, B.y - 1, 15), c.arm(o, B.x - dir * 8, B.y + 1, 15)] });
    this._khep(t, 0.5, end, { ...c.keep, ...(c.pet ? { petDrip61: 1 } : { petDrip61: 0 }) });
    return t;
  }

  /**
   * CHO BÚ BÌNH: quay nghiêng về con vật `target`; tay xa đỡ dưới CẰM, tay gần đưa BÌNH SỮA nhỏ (hiện trong tay) — núm vào miệng; con vật bú `hold`
   * giây (mắt lim dim, mõm mút theo nhịp), sữa trong bình VƠI dần; rút bình, vuốt cằm, cười.
   */
  bottleFeed(target = null, { hold = 2 } = {}) {
    this._hold61('bottleFeed', hold, 1, 6);
    const t = this.tl(), s = this.s, c = this._care38(t, target, 'bottleFeed'), { k, o, dir } = c;
    const C0 = c.spot('chin'), C1 = c.spot('chin', 'petChin', 0.4), M = c.pet ? c.spot('mouth42f', 'petChin', 0.4) : { x: C1.x, y: C1.y - 8 }, E = c.spot('eye');
    const hold0 = c.arm(o, C0.x, C0.y + 12, 16), hold1 = c.arm(o, C1.x, C1.y + 12, 16);
    const ready = c.arm(k, M.x - dir * 16, M.y + 10, TEAT61), on = c.arm(k, M.x - dir * 1, M.y + 1, TEAT61);
    t.to(s, { ['bat' + k]: ready.bat, ['cang' + k]: ready.cang, ['bat' + o]: hold0.bat, ['cang' + o]: hold0.cang, dauY: 8, cuoi: 0.6, chum: 0, mayL: 0.35, mayR: 0.35, duration: 0.5, ease: 'power2.out' }, 0.05);
    t.set(s, { ['gadget' + k]: 84, ['tay' + k]: 'nam', ['milk61' + k]: 1, ['drip61' + k]: 0 }, 0.1);
    c.look(M, 0.05, { d: 0.45 });
    // Nâng cằm, núm vào miệng; BÚ: mõm mút theo nhịp, sữa vơi, lim dim.
    const P = 0.85, F0 = P + 0.3, E1 = F0 + hold;
    t.to(s, { petChin: 0.4, ['bat' + o]: hold1.bat, ['cang' + o]: hold1.cang, duration: 0.35, ease: 'sine.inOut' }, 0.5);
    t.to(s, { ['bat' + k]: on.bat, ['cang' + k]: on.cang, duration: 0.3, ease: 'power2.out' }, P);
    t.to(s, { petSuck61: 1, duration: 0.4, ease: 'sine.out' }, F0);
    t.fromTo(s, { ['milk61' + k]: 1 }, { ['milk61' + k]: 0.35, duration: hold, ease: 'none', immediateRender: false }, F0);
    for (let a = F0 + 0.1; a < E1 - 0.2; a += SUCK_BEAT61) t.to(s, { petChin: 0.5, duration: SUCK_BEAT61 / 2, ease: 'sine.inOut', yoyo: true, repeat: 1 }, a);
    t.to(s, { cuoi: 0.85, chum: 0, duration: 0.4 }, F0 + 0.3);
    // Rút bình; con vật mở mắt, liếm mép; vuốt cằm hai cái.
    t.to(s, { ['bat' + k]: ready.bat, ['cang' + k]: ready.cang, petSuck61: 0, duration: 0.3, ease: 'power2.out' }, E1);
    t.to(s, { petChin: 0, ['bat' + o]: hold0.bat, ['cang' + o]: hold0.cang, duration: 0.35, ease: 'sine.inOut' }, E1 + 0.1);
    for (let i = 0; i < 2; i++) {
      t.to(s, { ['bat' + o]: hold0.bat + 3, ['cang' + o]: hold0.cang - 5, duration: 0.18, ease: 'sine.inOut' }, E1 + 0.5 + i * 0.36)
       .to(s, { ['bat' + o]: hold0.bat, ['cang' + o]: hold0.cang, duration: 0.18, ease: 'sine.inOut' }, E1 + 0.68 + i * 0.36);
    }
    const end = this._finish55(t, c, E1 + 0.4, E);
    this._khep(t, 0.5, Math.max(end, E1 + 1.4), { ...c.keep, petSuck61: 0, petChin: 0, ['milk61' + k]: 0, ['drip61' + k]: 0 });
    return t;
  }

  // testMilk: đặt tạm `patch`, vẽ, đo (hệ SVG) giọt trên cổ tay (tay `o`) trừ đầu núm (tay `k`) — rồi trả lại. Chưa vẽ được: null.
  _miss61(patch, k, o, gap) {
    const s = this.s, keys = Object.keys(patch), was = Object.fromEntries(keys.map((key) => [key, s[key]]));
    try {
      Object.assign(s, patch); this.apDung();
      const tool = (side, kind) => this.el['gadget' + side] && [...this.el['gadget' + side].children].find((child) => +child.getAttribute('data-gadget') === kind);
      const drop = tool(o, 85), bottle = tool(k, 84), root = this.svg.getScreenCTM && this.svg.getScreenCTM();
      if (!drop || !bottle || !root || !drop.getScreenCTM() || !bottle.getScreenCTM()) return null;
      const at = (el, y) => new DOMPoint(0, y).matrixTransform(root.inverse().multiply(el.getScreenCTM()));
      const w = at(drop, DROP_AT61), tip = at(bottle, TEAT61 + gap);
      return Number.isFinite(w.x + w.y + tip.x + tip.y) ? { x: w.x - tip.x, y: w.y - tip.y } : null;
    } catch (error) { return null; } finally { Object.assign(s, was); this.apDung(); }
  }

  /**
   * THỬ SỮA (một mình — không cần con vật): lấy BÌNH SỮA, lắc hai cái; tay kia chìa CỔ TAY trong ra trước ngực; dốc ngược bình trên cổ tay, bóp nhẹ — một
   * GIỌT SỮA rơi xuống cổ tay; nhìn `hold` giây (vừa ấm), gật, cười. Cất bình, giọt sữa lau đi. Hai tay phải rảnh (đồ đang cầm được cất tạm rồi lấy lại).
   */
  testMilk({ hold = 1 } = {}) {
    this._hold61('testMilk', hold, 0.5, 4);
    const s = this.s, N = this.NGHI, t = this.tl(), c = this.nv.coThan || 1;
    if (s.om >= 0.5) throw new Error('[character] testMilk: the character is carrying a pet — putDown() first (one hand holds the bottle, the other is held out)');
    const keep = {};
    for (const side of ['L', 'R']) if (this.holds[side] && s['item' + side] > 0.5) { t.to(s, { ['item' + side]: 0, ['carry' + side]: 0, duration: 0.15 }, 0); keep['item' + side] = 1; }
    const k = s.huong < -0.1 ? 'L' : 'R', o = k === 'L' ? 'R' : 'L', m = k === 'L' ? -1 : 1;
    const huong = clamp(s.huong, -0.1, 0.1), geo = this._poseGeo({ huong }), sy = this._shoulderY();
    // Cổ tay chìa ra trước ngực, lệch về phía tay kia (không che mặt); bình chúc xuống trên đó.
    const wrist = { x: HONG.x - m * 4 * c, y: sy + 46 * c }, wp = this._tipTo57(o, wrist, geo, DROP_AT61);
    const shake = [this._palmTo(k, { x: HONG.x + m * 34 * c, y: sy + 22 * c }, geo, true), this._palmTo(k, { x: HONG.x + m * 38 * c, y: sy + 14 * c }, geo, true)];
    const GAP = 7;
    const bottleAt = (x, y) => this._downTo57(k, { x, y }, geo, TEAT61 + GAP);
    const base = { huong, aimL: 1, aimR: 1, carryL: 0, carryR: 0, itemL: 0, itemR: 0, ['bat' + o]: wp.bat, ['cang' + o]: wp.cang, ['gadget' + o]: 85, ['gadget' + k]: 84, ['tay' + o]: 'mo' };
    // ĐO LẠI TRÊN HÌNH (như `fillSyringe`): đầu núm thẳng trên giọt sữa, cách `GAP` — dời đích bù chỗ lệch, độ lợi lấy từ hai lần đo liền nhau.
    let aimX = wrist.x, aimY = wrist.y, pose = bottleAt(aimX, aimY), best = null, prev = null, gain = 2;
    for (let n = 0; n < 5; n++) {
      const miss = this._miss61({ ...base, ['bat' + k]: pose.bat, ['cang' + k]: pose.cang, ['gadgetTurn' + k]: pose.spin }, k, o, GAP);
      if (!miss) break;
      const d = Math.hypot(miss.x, miss.y);
      if (!best || d < best.d) best = { d, pose };
      if (d < 0.5) break;
      if (prev) { const dx = aimX - prev.x, dy = aimY - prev.y, dm = Math.hypot(prev.mx - miss.x, prev.my - miss.y), da = Math.hypot(dx, dy); if (da > 0.2 && dm > 0.2) gain = clamp(dm / da, 0.3, 4); }
      prev = { x: aimX, y: aimY, mx: miss.x, my: miss.y };
      aimX += miss.x / gain; aimY += miss.y / gain; pose = bottleAt(aimX, aimY);
    }
    if (best) pose = best.pose;
    const lift = bottleAt(aimX, aimY - 10 * c);
    this._stage(t, [k, o]);
    t.set(s, { ['tay' + k]: 'nam', ['gadget' + k]: 84, ['gadgetTurn' + k]: 0, ['milk61' + k]: 1, ['drip61' + k]: 0 }, 0.2);
    // 1. Lấy bình, LẮC hai cái (ngang ngực, phía tay cầm).
    t.to(s, { huong, ['carry' + k]: 0, ['carry' + o]: 0, aimL: 1, aimR: 1, ['bat' + k]: shake[0].bat, ['cang' + k]: shake[0].cang, cuoi: 0.4, chum: 0.1, duration: 0.45, ease: 'power2.inOut' }, 0);
    for (let i = 0; i < 2; i++) t.to(s, { ['bat' + k]: shake[1].bat, ['cang' + k]: shake[1].cang, duration: 0.14, ease: 'sine.inOut', yoyo: true, repeat: 1 }, 0.5 + i * 0.3);
    this._lookTo(t, { x: HONG.x + m * 36 * c, y: sy + 10 * c }, 0.3, { d: 0.35, huong });
    // 2. Chìa cổ tay; dốc bình trên cổ tay, bóp: giọt lớn dần ở đầu núm rồi rơi.
    const T0 = 1.15, D = T0 + 0.5;
    t.to(s, { ['bat' + o]: wp.bat, ['cang' + o]: wp.cang, duration: 0.45, ease: 'power2.inOut' }, T0);
    t.set(s, { ['tay' + o]: 'mo' }, T0 + 0.1);
    t.to(s, { ['bat' + k]: lift.bat, ['cang' + k]: lift.cang, ['gadgetTurn' + k]: lift.spin, duration: 0.3, ease: 'power2.inOut' }, T0);
    t.to(s, { ['bat' + k]: pose.bat, ['cang' + k]: pose.cang, ['gadgetTurn' + k]: pose.spin, duration: 0.2, ease: 'sine.out' }, T0 + 0.3);
    this._lookTo(t, wrist, T0 + 0.1, { d: 0.35, huong });
    t.to(s, { ['drip61' + k]: 1, duration: 0.3, ease: 'sine.out' }, D);
    t.set(s, { ['drip61' + k]: 0, ['gadget' + o]: 85 }, D + 0.35);
    // 3. Nhìn giọt sữa `hold` giây (vừa ấm), cất bình; gật, cười.
    const W = D + 0.35, E1 = W + hold;
    t.to(s, { ['bat' + k]: lift.bat, ['cang' + k]: lift.cang, duration: 0.25, ease: 'power2.out' }, W);
    t.to(s, { chum: 0.3, mayL: 0.2, mayR: 0.2, duration: 0.3 }, W);
    t.to(s, { cuoi: 0.9, chum: 0, mayL: 0.55, mayR: 0.55, duration: 0.3 }, E1 - 0.3);
    t.to(s, { dauY: 12, duration: 0.2, ease: 'sine.out', yoyo: true, repeat: 1 }, E1 - 0.2);
    t.to(s, { ['bat' + k]: N['bat' + k], ['cang' + k]: N['cang' + k], ['aim' + k]: 0, ['bat' + o]: N['bat' + o], ['cang' + o]: N['cang' + o], ['aim' + o]: 0, duration: 0.4, ease: 'power2.inOut' }, E1 + 0.2);
    t.set(s, { ['gadget' + k]: 0, ['gadgetTurn' + k]: 0, ['gadget' + o]: 0, ['tay' + k]: 'mo', ['tay' + o]: 'mo', ['milk61' + k]: 0 }, E1 + 0.4);
    const end = E1 + 0.6;
    for (const side of Object.keys(keep)) t.to(s, { [side]: 1, duration: 0.15 }, end);
    this._khep(t, 0.5, end, { ...keep, ['milk61' + k]: 0, ['drip61' + k]: 0 });
    return t;
  }
}, {
  keep: ['petDrip61'],      // đợt 61: cây treo dịch, túi, dây truyền còn trên con vật
  lists: { DONG_TAC: ['hangDrip', 'bottleFeed', 'testMilk'] },      // đợt 61 — nằm viện
});
