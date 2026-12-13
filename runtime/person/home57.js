// runtime/person/home57.js — đợt 57: looking after a pet at home — play with a cat using a feather wand (`playWand`), scoop the litter tray
// (`scoopLitter`), pick up the dog's poop with a bag on a walk (`pickUpPoop`).
// Methods of `RigSVG`, installed by runtime/rig-svg.js: `this` is the rig, `RigSVG` its class.
//
// ĐỢT 57 — Ở NHÀ. Dụng cụ 71 cần câu lông vũ, 72 xẻng xúc cát, 73 túi nhặt phân (bọc bàn tay) — dựng vào ngăn `gadgetL/R` lần đầu dùng
// (`_drawHome57`), như đợt 56. KHAY CÁT (`scoopLitter`) và CỤC PHÂN (`pickUpPoop`) do người này tự vẽ trên sàn trước mặt mình (hệ gốc của SVG, chỗ
// `this.home57`), như máy in tự vẽ của đợt 54 — chỉ trong lúc làm. Cần câu: con vật `target` vờn theo — chân trước vồ lên (`petPaw`), đầu lắc theo lông
// vũ (`petShake`): các kênh ấy của người, con vật đọc lại (RigThu._careView), như đợt 38 A.

import { HONG, DOI_Y, DAI, RAD, clamp, mix } from './shared.js';

const WAND_TIP57 = 50;            // giữa chùm lông vũ cách cổ tay chừng ấy theo bàn tay (gadget 71)
const SCOOP_TIP57 = 26;           // mép xẻng (gadget 72)
const BAG_AT57 = 16;              // đáy túi bọc bàn tay — chỗ nắm cục phân (gadget 73)
const TRAY57 = { gap: 84, w: 92, wall: 19, back: 27 };   // khay cát: tâm cách giữa người `gap` × coThan; rộng, thành trước, thành sau (đơn vị khung × coThan)
const POOP_GAP57 = 80;            // cục phân cách giữa người chừng ấy × coThan
const SCOOP_ROUND57 = 1.5;        // giây một lượt xúc: cắm xuống, kéo, nhấc, sàng, đổ vào túi
const TOOL_AT57 = { 71: WAND_TIP57, 72: SCOOP_TIP57, 73: BAG_AT57 };

// Hình ba dụng cụ (hệ cổ tay: lòng bàn tay ở (0, 10), dụng cụ chĩa theo +y).
const TOOL57 = {
  71: `<g data-gadget="71"><rect x="-1.4" y="2" width="2.8" height="26" rx="1.4" fill="#c58b4a" stroke="#7a5228" stroke-width=".8"/>
        <path d="M 0 28 Q 3 35 0 ${WAND_TIP57 - 7}" stroke="#444" stroke-width="1.2" fill="none"/>
        <g data-feather57="1" transform="translate(0 ${WAND_TIP57 - 7})"><path d="M 0 0 C -7 4 -7 12 0 18 C 7 12 7 4 0 0 Z" fill="#f06292" stroke="#a52a5a" stroke-width=".9"/>
          <path d="M 0 2 C -4 6 -4 11 0 15" stroke="#ab47bc" stroke-width="2.2" fill="none" stroke-linecap="round"/><path d="M 0 1 L 0 17" stroke="#ffffff" stroke-width=".8"/>
          <circle cy="-1" r="2.1" fill="#fdd835" stroke="#9e8a1a" stroke-width=".7"/></g></g>`,
  72: `<g data-gadget="72"><rect x="-2" y="2" width="4" height="14" rx="1.8" fill="#43a047" stroke="#1f5e22" stroke-width=".9"/>
        <path d="M -3 15 L -8 ${SCOOP_TIP57} L 8 ${SCOOP_TIP57} L 3 15 Z" fill="#66bb6a" stroke="#1f5e22" stroke-width="1" stroke-linejoin="round"/>
        <path d="M -4 19 V 24 M 0 18 V 24 M 4 19 V 24" stroke="#1f5e22" stroke-width="1.1" stroke-linecap="round"/>
        <g data-clump57="1" style="display:none"><ellipse cy="${SCOOP_TIP57 - 4}" rx="6" ry="4.2" fill="#9e8d6b" stroke="#5e5139" stroke-width=".9"/><circle cx="-2" cy="${SCOOP_TIP57 - 5}" r="1.2" fill="#d9c690"/></g></g>`,
  73: `<g data-gadget="73"><path data-bag57="1" d="M -10 -2 Q -12 10 -9 ${BAG_AT57 + 2} Q 0 ${BAG_AT57 + 7} 9 ${BAG_AT57 + 2} Q 12 10 10 -2 Z" fill="#7cc47f" fill-opacity=".72" stroke="#2e7d32" stroke-width="1.1" stroke-linejoin="round"/>
        <g data-lump57="1" style="display:none"><ellipse cy="${BAG_AT57 - 1}" rx="6" ry="4" fill="#6d4c2f" opacity=".85"/></g>
        <g data-knot57="1" style="display:none"><path d="M -4 -2 Q 0 -6 4 -2 M -2 -4 L -6 -9 M 2 -4 L 6 -9" stroke="#2e7d32" stroke-width="2" fill="none" stroke-linecap="round"/></g></g>`,
};

export default (RigSVG) => mix(RigSVG, class {
  // ── VẼ (gọi trong `_drawHeldItems`): dụng cụ 71–73 (dựng lần đầu dùng), lông vũ đung đưa, cục cát trên xẻng, phân / nút trong túi; khay cát, cục phân trên sàn.
  _drawHome57() {
    const e = this.el, s = this.s, f = (v) => v.toFixed(2);
    for (const side of ['L', 'R']) {
      const box = e['gadget' + side], kind = Math.round(s['gadget' + side]);
      if (!box || kind < 71 || kind > 73) continue;
      let tool = [...box.children].find((child) => +child.getAttribute('data-gadget') === kind);
      if (!tool) { box.insertAdjacentHTML('beforeend', TOOL57[kind]); tool = box.lastElementChild; }
      tool.style.display = '';
      const show = (sel, on) => { const el = tool.querySelector(sel); if (el && (el.style.display === 'none') === on) el.style.display = on ? '' : 'none'; };
      if (kind === 71) tool.querySelector('[data-feather57]').setAttribute('transform', `translate(0 ${WAND_TIP57 - 7}) rotate(${f(+s.wand57 || 0)})`);
      if (kind === 72) show('[data-clump57]', (+s.scoop57 || 0) > 0.5);
      if (kind === 73) { show('[data-lump57]', (+s.bag57 || 0) > 0.5); show('[data-knot57]', (+s.knot57 || 0) > 0.5); }
    }
    // Khay cát / cục phân trên sàn (hệ gốc, chỗ `this.home57`).
    const p = this.home57, tray = clamp(+s.tray57 || 0, 0, 1), poop = clamp(+s.poop57 || 0, 0, 1);
    let layer = e.home57;
    if (!layer && p && (tray > 0.001 || poop > 0.001) && e.readout && e.readout.parentNode) {
      e.readout.parentNode.insertAdjacentHTML('beforeend', `<g data-home57="1" data-in-frame><g data-traywrap57="1"></g>
        <g data-poop57="1"><ellipse cy="-2.5" rx="8" ry="3.4" fill="#6d4c2f" stroke="#3e2a17" stroke-width="1"/><ellipse cy="-6.5" rx="5.8" ry="2.8" fill="#7a5636" stroke="#3e2a17" stroke-width="1"/>
          <ellipse cy="-10" rx="3.4" ry="2.2" fill="#86603d" stroke="#3e2a17" stroke-width="1"/><path d="M -2 -12 Q 0 -15 2 -12.5" stroke="#3e2a17" stroke-width="1" fill="none"/></g></g>`);
      layer = e.home57 = e.readout.parentNode.lastElementChild;
    }
    if (!layer) return;
    const [wrap, pile] = layer.children, T = p && p.tray, Q = p && p.poop;
    if (!p || (tray <= 0.001 && poop <= 0.001)) { if (layer.style.display !== 'none') layer.style.display = 'none'; return; }
    layer.style.display = '';
    if (T && wrap.getAttribute('data-for') !== `${f(T.x)},${f(T.y)},${f(T.c)}`) {
      // Khay nhìn nghiêng: thành sau, mặt cát (vài cục vón), thành trước che đầu xẻng khi xúc.
      const c = T.c, w = TRAY57.w * c, h = TRAY57.wall * c, b = TRAY57.back * c, x0 = T.x - w / 2, x1 = T.x + w / 2, y = T.y;
      wrap.innerHTML = `<path d="M ${f(x0)} ${f(y - 2)} L ${f(x0 + 5 * c)} ${f(y - b)} L ${f(x1 - 5 * c)} ${f(y - b)} L ${f(x1)} ${f(y - 2)} Z" fill="#2f7fa8" stroke="#1d5674" stroke-width="1.4" stroke-linejoin="round"/>
        <ellipse cx="${f(T.x)}" cy="${f(y - h + 1)}" rx="${f(w / 2 - 5 * c)}" ry="${f(6 * c)}" fill="#e9dcb5" stroke="#c4b27f" stroke-width="1"/>
        <ellipse cx="${f(T.x - 10 * c)}" cy="${f(y - h)}" rx="${f(4 * c)}" ry="${f(2.4 * c)}" fill="#9e8d6b"/><ellipse cx="${f(T.x + 12 * c)}" cy="${f(y - h + 2)}" rx="${f(3.4 * c)}" ry="${f(2 * c)}" fill="#9e8d6b"/>
        <rect x="${f(x0)}" y="${f(y - h)}" width="${f(w)}" height="${f(h + 2)}" rx="${f(3 * c)}" fill="#4fa3c7" stroke="#1d5674" stroke-width="1.4"/>
        <path d="M ${f(x0 + 4 * c)} ${f(y - h + 2.5)} H ${f(x1 - 4 * c)}" stroke="#bfe3f3" stroke-width="2" stroke-linecap="round"/>`;
      wrap.setAttribute('data-for', `${f(T.x)},${f(T.y)},${f(T.c)}`);
    }
    wrap.style.display = T && tray > 0.01 ? '' : 'none';
    if (T) wrap.setAttribute('opacity', f(tray));
    pile.style.display = Q && poop > 0.01 ? '' : 'none';
    if (Q) pile.setAttribute('transform', `translate(${f(Q.x)} ${f(Q.y)}) scale(${f(Q.c)})`);
  }

  /** Số đo (đợt 57 — tools/acting_check.py qua `set.careProbe()` → `c57`): dụng cụ 71–73 trong tay, điểm mút (px), khay / cục phân trên sàn, cục cát, túi. */
  home57Probe() {
    const e = this.el, s = this.s, g = (k) => Math.round(s['gadget' + k]), side = ['L', 'R'].find((k) => g(k) === 71 || g(k) === 72) || ['L', 'R'].find((k) => g(k) === 73) || null;          // xẻng / cần câu trước, túi sau
    const kind = side ? Math.round(s['gadget' + side]) : 0, tool = side ? [...e['gadget' + side].children].find((child) => +child.getAttribute('data-gadget') === kind) || null : null;
    const at = (y) => { if (!tool || !tool.getScreenCTM()) return null; const q = new DOMPoint(0, y).matrixTransform(tool.getScreenCTM()); return { x: q.x, y: q.y, px: true }; };
    const on = (el) => (el && el.style.display !== 'none' && (!el.parentNode || el.parentNode.style.display !== 'none') ? el : null);
    const layer = e.home57 && e.home57.style.display !== 'none' ? e.home57 : null, wrap = layer && layer.children[0], pile = layer && layer.children[1];
    const other = ['L', 'R'].find((k) => k !== side && Math.round(s['gadget' + k]) === 73) || null;
    const bagTool = kind === 73 ? tool : other ? [...e['gadget' + other].children].find((child) => +child.getAttribute('data-gadget') === 73) || null : null;
    return { kind, side, tool, tip: kind ? at(TOOL_AT57[kind]) : null, tray: wrap && wrap.style.display !== 'none' ? wrap.lastElementChild.previousElementSibling : null,
             poop: pile && pile.style.display !== 'none' ? pile : null, clump: tool && kind === 72 ? on(tool.querySelector('[data-clump57]')) : null,
             bag: bagTool ? bagTool.querySelector('[data-bag57]') : null, lump: bagTool ? on(bagTool.querySelector('[data-lump57]')) : null, knot: bagTool ? on(bagTool.querySelector('[data-knot57]')) : null,
             feather: tool && kind === 71 ? tool.querySelector('[data-feather57]') : null, wiggle: +(+s.wand57 || 0).toFixed(2), swipe: +clamp(+s.petPaw || 0, 0, 1).toFixed(3),
             trayLevel: +clamp(+s.tray57 || 0, 0, 1).toFixed(3), bagLevel: +clamp(+s.bag57 || 0, 0, 1).toFixed(3) };
  }

  // Góc tay (bat, cang) đưa ĐIỂM `along` (đơn vị bàn tay, dọc cẳng tay) của dụng cụ tới `p` (khung `_aimOf`), từ vai của dáng `geo` — như `_palmTo`.
  _tipTo57(k, p, geo, along) {
    const m = this.el['coTay' + k] && this.el['coTay' + k].getScreenCTM && this.el['coTay' + k].getScreenCTM(), r = this.svg.getScreenCTM && this.svg.getScreenCTM();
    const ratio = m && r && Math.hypot(r.a, r.b) ? Math.hypot(m.a, m.b) / Math.hypot(r.a, r.b) / (this.s['handZoom' + k] || 1) : this.nv.coThan;
    const sh = geo[k], len = along * (Number.isFinite(ratio) && ratio > 0 ? ratio : this.nv.coThan);
    let a = this._armTo(k, p.x, p.y, sh.x, sh.y);
    for (let n = 0; n < 3; n++) a = this._armTo(k, p.x - Math.cos(a.dir * RAD) * len, p.y - Math.sin(a.dir * RAD) * len, sh.x, sh.y);
    return { bat: a.bat + (k === 'R' ? 1 : -1) * geo.lean, cang: a.cang, dir: a.dir };
  }

  // Tỉ lệ đơn vị bàn tay → đơn vị khung của tay `k` (như `_palmTo`).
  _handUnit57(k) {
    const m = this.el['coTay' + k] && this.el['coTay' + k].getScreenCTM && this.el['coTay' + k].getScreenCTM(), r = this.svg.getScreenCTM && this.svg.getScreenCTM();
    const ratio = m && r && Math.hypot(r.a, r.b) ? Math.hypot(m.a, m.b) / Math.hypot(r.a, r.b) / (this.s['handZoom' + k] || 1) : this.nv.coThan;
    return Number.isFinite(ratio) && ratio > 0 ? ratio : this.nv.coThan;
  }

  // Dụng cụ CHÚC THẲNG XUỐNG (như `armDown` của `_care38`): lòng bàn tay ngay trên `p`, điểm `along` của dụng cụ tới `p`; trả thêm `spin` (gadgetTurn).
  _downTo57(k, p, geo, along) {
    const u = this._handUnit57(k), a = this._tipTo57(k, { x: p.x, y: p.y - (along - 10) * u }, geo, 10);
    return { ...a, spin: (k === "L" ? -1 : 1) * (((90 - a.dir + 540) % 360) - 180) };
  }

  // NGỒI XỔM cạnh một chỗ trên sàn (như `pickUp`): dáng thân, góc đổ lưng tới được mọi điểm `want` ([điểm, độ dài dụng cụ]) bằng tay `k`.
  _squat57(dir, k, want) {
    const s = this.s, nv = this.nv, saved = { huong: s.huong, squat42e: s.squat42e, seat: s.seat, kneel: s.kneel, than: s.than };
    const arm = DAI.canhTay * nv.daiCanhTay + DAI.cangTay * nv.daiCangTay;
    let geo = null, lean = 24;
    try {
      Object.assign(s, { huong: dir, squat42e: 1, seat: 0, kneel: 0 });
      const g = this._floorLegGeo(), back = g[k].ankle.x - g[k].hip.x;
      for (; lean <= 45; lean += 3) {
        geo = this._poseGeo({ huong: dir, lean: dir * lean, step: -back });
        const sh = geo[k];
        if (want.every(([p, along]) => Math.hypot(p.x - sh.x, p.y - (along - 10) * nv.coThan * 0.6 - sh.y) <= arm * 0.97)) break;
      }
      lean = Math.min(lean, 45);
      geo = this._poseGeo({ huong: dir, lean: dir * lean, step: -back });
    } finally { Object.assign(s, saved); }
    return { geo, lean };
  }

  // Đang đứng (không ngồi / nằm / cưỡi / bế con vật) — các việc ở nhà làm từ dáng đứng.
  _stand57(name) {
    const s = this.s;
    if (s.lie42e > 0.5 || s.floor42e > 0.5 || s.seat > 0.5 || s.ride > 0.5) throw new Error(`[character] ${name}: stand up first (standUp / getOff) — it is done from standing`);
    if (s.om >= 0.5) throw new Error(`[character] ${name}: the character is carrying a pet — putDown() first`);
  }

  /**
   * CHƠI CẦN CÂU LÔNG VŨ với con vật `target` (mèo — chó, thỏ cũng được): quay nghiêng về nó, cúi xuống, tay gần cầm CẦN CÂU (hiện trong tay) — chùm
   * lông vũ nhảy múa ngay trước mặt nó, lúc cao lúc thấp, lông vũ đung đưa —; con vật VỒ theo: chân trước vung lên chộp, đầu lắc theo lông vũ.
   * `hold` giây (1…6). Người cười, mắt theo lông vũ. Không có con vật: vẫy cần câu trước mặt.
   */
  playWand(target = null, { hold = 2 } = {}) {
    if (!(Number.isFinite(hold) && hold >= 1 && hold <= 6)) throw new Error(`[character] playWand: hold must be 1…6 seconds, got ${JSON.stringify(hold)}`);
    const t = this.tl(), s = this.s, c = this._care38(t, target, 'playWand'), { k, o } = c;
    const E = c.spot('eye'), Hd = c.spot('crown'), Sc = c.spot('scruff'), fwd = Hd.x >= Sc.x ? 1 : -1;
    // Lông vũ trước mặt con vật: hai bên mõm, cao ngang mắt / thấp ngang cằm (vồ).
    const F = { x: E.x + fwd * 24, y: E.y - 2 }, dance = [[0, -10], [14, 4], [-2, 10], [16, -6], [4, 12], [12, -12]];
    const at = (i) => { const [dx, dy] = dance[i % dance.length]; return c.arm(k, F.x + fwd * dx, F.y + dy, WAND_TIP57); };
    const ready = c.arm(k, F.x + fwd * 6, F.y - 22, WAND_TIP57);
    t.to(s, { ['bat' + k]: ready.bat, ['cang' + k]: ready.cang, dauY: 6, cuoi: 1, mayL: 0.5, mayR: 0.5, duration: 0.5, ease: 'power2.out' }, 0.05);
    t.to(s, { ['bat' + o]: this.NGHI['bat' + o], ['cang' + o]: this.NGHI['cang' + o], ['aim' + o]: 0, duration: 0.45, ease: 'sine.inOut' }, 0.05);
    t.set(s, { ['gadget' + k]: 71, ['tay' + o]: 'mo' }, 0.25);
    c.look(F, 0.05, { d: 0.45 });
    // MÚA lông vũ: mỗi nhịp một chỗ; lông vũ đung đưa suốt; con vật vồ ở nhịp lông vũ xuống thấp, đầu lắc theo.
    const per = 0.4, n = Math.max(3, Math.round(hold / per)), D0 = 0.6;
    for (let i = 0; i < n; i++) {
      const a = D0 + i * per, p = at(i), low = dance[i % dance.length][1] > 0;
      t.to(s, { ['bat' + k]: p.bat, ['cang' + k]: p.cang, duration: per * 0.85, ease: 'sine.inOut' }, a);
      if (c.pet) {
        t.to(s, { petShake: (dance[i % dance.length][0] > 6 ? 0.22 : -0.22), duration: per * 0.8, ease: 'sine.inOut' }, a);
        if (low) t.to(s, { petPaw: 0.9, duration: 0.13, ease: 'power2.out' }, a + per * 0.35).to(s, { petPaw: 0, duration: 0.2, ease: 'sine.in' }, a + per * 0.35 + 0.15);
      }
    }
    t.fromTo(s, { wand57: -24 }, { wand57: 24, duration: 0.2, ease: 'sine.inOut', yoyo: true, repeat: Math.max(1, Math.round(n * per / 0.2) - 1), immediateRender: false }, D0);
    const E1 = D0 + n * per;
    if (c.pet) t.to(s, { petShake: 0, petPaw: 0, duration: 0.2 }, E1);
    t.to(s, { wand57: 0, duration: 0.2 }, E1);
    const end = this._finish55(t, c, E1 + 0.05, E);
    this._khep(t, 0.5, end, { ...c.keep, wand57: 0 });
    return t;
  }

  /**
   * XÚC CÁT MÈO: quay nghiêng, NGỒI XỔM cạnh KHAY CÁT (người này tự vẽ trên sàn trước mặt, chỉ trong lúc làm); tay gần cầm XẺNG XÚC (hiện trong tay)
   * cắm xuống cát, kéo, nhấc lên một CỤC CÁT VÓN, sàng hai cái, đổ vào TÚI tay kia đang giữ mở bên khay — `times` lượt (1…4). Rồi đứng lên.
   */
  scoopLitter({ times = 2 } = {}) {
    if (!(Number.isInteger(times) && times >= 1 && times <= 4)) throw new Error(`[character] scoopLitter: times must be 1…4 scoops, got ${JSON.stringify(times)}`);
    this._stand57('scoopLitter');
    const t = this.tl(), s = this.s, N = this.NGHI, c = this.nv.coThan, was = s.huong, dir = s.huong < -0.05 ? -1 : 1;
    const k = dir > 0 ? 'L' : 'R', o = k === 'L' ? 'R' : 'L';
    for (const side of ['L', 'R']) if (this.holds[side] && s['item' + side] > 0.5) t.to(s, { ['item' + side]: 0, ['carry' + side]: 0, duration: 0.15 }, 0);
    const cx = HONG.x + dir * TRAY57.gap * c, floor = 428, sand = floor - TRAY57.wall * c + 2;
    this.home57 = { ...(this.home57 || {}), tray: { x: cx + (s.x || 0), y: floor + DOI_Y + (s.y || 0), c } };
    const dig = { x: cx + dir * 12 * c, y: sand + 6 * c }, drag = { x: cx - dir * 10 * c, y: sand + 5 * c }, lift = { x: cx - dir * 6 * c, y: sand - 30 * c };
    const mouth = { x: cx - dir * (TRAY57.w / 2 + 14) * c, y: floor - 44 * c }, dump = { x: mouth.x + dir * 4 * c, y: mouth.y - 10 * c };
    const { geo, lean } = this._squat57(dir, k, [[dig, SCOOP_TIP57], [lift, SCOOP_TIP57], [dump, SCOOP_TIP57]]);
    const P = (p) => this._downTo57(k, p, geo, SCOOP_TIP57), bag = this._downTo57(o, mouth, geo, BAG_AT57 - 12);
    const pose = { dig: P(dig), drag: P(drag), lift: P(lift), dump: P(dump) };
    t.to(s, { huong: dir, cuoi: 0.5, nhinX: dir * 2, duration: 0.35, ease: 'power2.inOut' }, 0);
    t.fromTo(s, { tray57: 0 }, { tray57: 1, duration: 0.3, ease: 'power1.out', immediateRender: false }, 0);
    t.to(s, { aimL: 1, aimR: 1, duration: 0.3, ease: 'sine.inOut' }, 0.3);
    t.set(s, { ['gadget' + k]: 72, ['gadget' + o]: 73, ['tay' + k]: 'nam', ['tay' + o]: 'nam', scoop57: 0, bag57: 0 }, 0.32);
    t.to(s, { squat42e: 1, than: N.than + dir * lean, dau: N.dau - dir * lean * 0.45, dauY: 6, nhinY: 2.6, ['bat' + k]: pose.lift.bat, ['cang' + k]: pose.lift.cang,
              ['gadgetTurn' + k]: pose.lift.spin, ['bat' + o]: bag.bat, ['cang' + o]: bag.cang, ['gadgetTurn' + o]: bag.spin, duration: 0.65, ease: 'power2.inOut' }, 0.35);
    const to = (p, a, d, ease = 'sine.inOut', more = {}) => t.to(s, { ['bat' + k]: p.bat, ['cang' + k]: p.cang, ['gadgetTurn' + k]: p.spin, ...more, duration: d, ease }, a);
    const tip = (k === 'L' ? -1 : 1) * dir * 75;          // nghiêng xẻng đổ cục cát vào túi
    for (let i = 0; i < times; i++) {
      const a = 1.0 + i * SCOOP_ROUND57;
      to(pose.dig, a, 0.25, 'power2.in');                  // cắm xuống cát
      to(pose.drag, a + 0.25, 0.3);                        // kéo qua cát
      to(pose.lift, a + 0.55, 0.3, 'power2.out');          // nhấc lên
      t.set(s, { scoop57: 1 }, a + 0.62);
      t.to(s, { ['cang' + k]: pose.lift.cang + 4, duration: 0.07, ease: 'sine.inOut', yoyo: true, repeat: 3 }, a + 0.86);           // sàng
      to(pose.dump, a + 1.05, 0.2);
      t.to(s, { ['gadgetTurn' + k]: pose.dump.spin + tip, duration: 0.12, ease: 'power2.in' }, a + 1.22).to(s, { ['gadgetTurn' + k]: pose.dump.spin, duration: 0.14, ease: 'sine.out' }, a + 1.36);
      t.set(s, { scoop57: 0, bag57: 1 }, a + 1.32);
    }
    const end = 1.0 + times * SCOOP_ROUND57;
    t.to(s, { squat42e: 0, than: N.than, dau: N.dau, dauY: 0, nhinY: 0, duration: 0.6, ease: 'power2.inOut' }, end);
    t.to(s, { aimL: 0, aimR: 0, batL: N.batL, cangL: N.cangL, batR: N.batR, cangR: N.cangR, gadgetTurnL: 0, gadgetTurnR: 0, duration: 0.55, ease: 'power2.inOut' }, end + 0.05);
    t.set(s, { ['gadget' + k]: 0, ['gadget' + o]: 0, ['tay' + k]: 'mo', ['tay' + o]: 'mo' }, end + 0.5);
    this._khep(t, 0.45, end + 0.6, { huong: was });
    return t;
  }

  /**
   * NHẶT PHÂN CHÓ bằng túi: một CỤC PHÂN trên sàn trước mặt (người này tự vẽ, chỉ trong lúc làm); TÚI NILON lồng vào bàn tay gần (hiện trong tay),
   * quay nghiêng, NGỒI XỔM, bàn tay trong túi nắm lấy cục phân — nó vào trong túi —, đứng lên, hai tay buộc NÚT miệng túi trước ngực, rồi cầm túi
   * thõng xuống. Không cần con chó trong cảnh (đi dạo `walkOnLeash` trước đó thì tay kia vẫn có thể cầm dây).
   */
  pickUpPoop() {
    this._stand57('pickUpPoop');
    const t = this.tl(), s = this.s, N = this.NGHI, c = this.nv.coThan, was = s.huong, dir = s.huong < -0.05 ? -1 : 1;
    const k = dir > 0 ? 'L' : 'R', o = k === 'L' ? 'R' : 'L';
    for (const side of ['L', 'R']) if (this.holds[side] && s['item' + side] > 0.5) t.to(s, { ['item' + side]: 0, ['carry' + side]: 0, duration: 0.15 }, 0);
    const px = HONG.x + dir * POOP_GAP57 * c, floor = 428;
    this.home57 = { ...(this.home57 || {}), poop: { x: px + (s.x || 0), y: floor + DOI_Y + (s.y || 0), c } };
    const grab = { x: px, y: floor - 6 * c };
    const { geo, lean } = this._squat57(dir, k, [[grab, BAG_AT57]]);
    const down = this._downTo57(k, grab, geo, BAG_AT57), hang = -dir * (18 + lean);
    const up = this._poseGeo({ huong: dir }), chest = { x: HONG.x + dir * 30 * c, y: 196 };
    const hold = this._downTo57(k, chest, up, BAG_AT57), tie = [this._tipTo57(o, { x: chest.x, y: chest.y - 18 * c }, up, 10), this._tipTo57(o, { x: chest.x + dir * 4 * c, y: chest.y - 24 * c }, up, 10)];
    t.set(s, { poop57: 1, bag57: 0, knot57: 0 }, 0);
    t.to(s, { huong: dir, cuoi: 0.3, nhinX: dir * 2, duration: 0.35, ease: 'power2.inOut' }, 0);
    t.to(s, { ['aim' + k]: 1, ['aim' + o]: 1, duration: 0.3, ease: 'sine.inOut' }, 0.3);
    t.set(s, { ['gadget' + k]: 73, ['tay' + k]: 'nam', ['tay' + o]: 'mo' }, 0.2);
    t.to(s, { squat42e: 1, than: N.than + dir * lean, dau: N.dau - dir * lean * 0.45, dauY: 6, nhinY: 2.6, ['bat' + k]: down.bat, ['cang' + k]: down.cang, ['gadgetTurn' + k]: down.spin,
              ['bat' + o]: o === 'L' ? hang : -hang, ['cang' + o]: o === 'L' ? -12 * dir : 12 * dir, duration: 0.65, ease: 'power2.inOut' }, 0.35);
    // NẮM: cục phân vào trong túi.
    t.set(s, { poop57: 0, bag57: 1 }, 1.08);
    t.to(s, { ['cang' + k]: down.cang + (k === 'R' ? 6 : -6), duration: 0.1, ease: 'sine.inOut', yoyo: true, repeat: 1 }, 1.0);
    // ĐỨNG LÊN, buộc nút trước ngực.
    t.to(s, { squat42e: 0, than: N.than, dau: N.dau, dauY: 4, nhinY: 1.6, duration: 0.6, ease: 'power2.inOut' }, 1.3);
    t.to(s, { ['bat' + k]: hold.bat, ['cang' + k]: hold.cang, ['gadgetTurn' + k]: hold.spin, ['bat' + o]: tie[0].bat, ['cang' + o]: tie[0].cang, duration: 0.55, ease: 'power2.inOut' }, 1.35);
    for (let i = 0; i < 2; i++) t.to(s, { ['bat' + o]: tie[1].bat, ['cang' + o]: tie[1].cang, duration: 0.14, ease: 'sine.inOut', yoyo: true, repeat: 1 }, 1.95 + i * 0.3);
    t.set(s, { knot57: 1 }, 2.3);
    t.to(s, { cuoi: 0.7, dauY: 0, nhinY: 0, duration: 0.3 }, 2.5);
    // Cầm túi thõng xuống.
    t.to(s, { ['bat' + o]: N['bat' + o], ['cang' + o]: N['cang' + o], ['aim' + o]: 0, ['bat' + k]: N['bat' + k], ['cang' + k]: N['cang' + k], ['aim' + k]: 0, ['gadgetTurn' + k]: 0, duration: 0.45, ease: 'power2.inOut' }, 2.6);
    t.set(s, { ['tay' + o]: 'mo' }, 3.05);
    t.set(s, { ['gadget' + k]: 0, ['tay' + k]: 'mo' }, 3.35);
    this._khep(t, 0.45, 3.35, { huong: was });
    return t;
  }
}, {
  lists: { DONG_TAC: ['playWand', 'scoopLitter', 'pickUpPoop'] },      // đợt 57 — chăm thú ở nhà
});
