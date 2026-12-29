// runtime/person/spa56.js — đợt 56: the spa finish and the accessories — tie a ribbon bow on a pet's head (`tieBow`), spray it with pet perfume
// (`sprayPerfume`), tie a bandana round its neck (`putOnBandana`), put a harness on (`putOnHarness`), dress it in a little shirt (`dressPet`).
// Methods of `RigSVG`, installed by runtime/rig-svg.js: `this` is the rig, `RigSVG` its class.
//
// ĐỢT 56 — SPA & PHỤ KIỆN. Như đợt 55: quay nghiêng về con vật (`_care38`), tay xa giữ (gáy / lưng / chân), tay gần cầm MÓN ĐỒ chỉ hiện trong lúc
// làm — 66 cái nơ, 67 chai xịt thơm, 68 khăn tam giác gấp, 69 yếm, 70 cái áo. Các hình ấy KHÔNG có sẵn trong markup: `_drawSpa56` dựng chúng vào
// ngăn `gadgetL/R` lần đầu dùng. Món đồ chuyển sang con vật ĐÚNG chỗ tay đặt nó (kênh `petBow56`, `petBandana56`, `petHarness56`, `petShirt56`
// 0…1, màu ở `pet…C56` — số thứ tự trong `SPA_COLORS56`) và CÒN LẠI trên con vật; con vật đọc lại khi vẽ (runtime/pet/spa56.js). Xịt thơm: sương
// ở đầu vòi (`mist56L/R`), con vật nheo mắt, hắt hơi lắc đầu, lông lấp lánh một lúc (`petFresh56`).

import { clamp, chuanHoaGoc, mix } from './shared.js';
import { SPA_COLORS56, SPA_COLOR_NAMES56, SPA_DEFAULT56 } from '../pet/spa56.js';

const BOW_AT56 = 22;              // tâm cái nơ cách cổ tay chừng ấy theo bàn tay (gadget 66)
const SPRAY_TIP56 = 30;           // vòi chai xịt (gadget 67)
const MIST_LEN56 = 24;            // sương bay xa chừng ấy từ vòi
const BANDANA_AT56 = 15;          // mép trên khăn (chỗ ôm vòng cổ) — gadget 68
const HARNESS_AT56 = 22;          // tâm vòng yếm — gadget 69
const SHIRT_AT56 = 22;            // cổ áo — gadget 70
const TOOL_AT56 = { 66: BOW_AT56, 67: SPRAY_TIP56, 68: BANDANA_AT56, 69: HARNESS_AT56, 70: SHIRT_AT56 };
const STEADY158 = 12;             // đợt 158: tay giữ đặt ở ngực con vật, dưới giữa vòng cổ chừng ấy
const TINT56 = { 66: 'petBowC56', 68: 'petBandanaC56', 69: 'petHarnessC56', 70: 'petShirtC56' };
const KIND56 = { 66: 'bow', 68: 'bandana', 69: 'harness', 70: 'shirt' };

// Hình năm món (hệ cổ tay: lòng bàn tay ở (0, 10), món đồ chĩa theo +y). `data-tint` tô màu món, `data-dark` viền sẫm của màu ấy.
const TOOL56 = {
  66: `<g data-gadget="66"><g transform="translate(0 ${BOW_AT56})"><path data-tint d="M -1.5 1.5 L -5 10 L -2.5 9 L -1.5 12 Z M 1.5 1.5 L 5 10 L 2.5 9 L 1.5 12 Z" stroke-width=".8"/>
        <path data-tint d="M 0 0 C -5 -8 -13 -6 -12 0 C -13 6 -5 8 0 0 Z M 0 0 C 5 -8 13 -6 12 0 C 13 6 5 8 0 0 Z" stroke-width="1"/><ellipse data-tint rx="3" ry="3.6" stroke-width=".9"/></g>
        <rect x="-1.6" y="7" width="3.2" height="${BOW_AT56 - 10}" rx="1.4" fill="#f1c3a0" opacity="0"/></g>`,
  67: `<g data-gadget="67"><rect x="-6" y="2" width="12" height="17" rx="3" fill="#f8bbd0" fill-opacity=".85" stroke="#8a4a63" stroke-width="1"/>
        <rect x="-4.6" y="10" width="9.2" height="7.5" rx="2" fill="#f06292" fill-opacity=".55"/><rect x="-3.4" y="5" width="6.8" height="3.4" rx="1" fill="#ffffff" opacity=".8"/>
        <rect x="-2.4" y="19" width="4.8" height="4" fill="#cfd8dc" stroke="#4a5562" stroke-width=".8"/><rect x="-3.6" y="23" width="7.2" height="${SPRAY_TIP56 - 23}" rx="1.6" fill="#eceff1" stroke="#4a5562" stroke-width=".9"/>
        <g data-mist56="1" style="display:none">${Array.from({ length: 11 }, () => '<circle fill="#ffffff" stroke="#b3e5fc" stroke-width=".8"/>').join('')}</g></g>`,
  68: `<g data-gadget="68"><path data-tint d="M -11 ${BANDANA_AT56 - 3} L 11 ${BANDANA_AT56 - 3} Q 5 ${BANDANA_AT56 + 8} 0 ${BANDANA_AT56 + 15} Q -5 ${BANDANA_AT56 + 8} -11 ${BANDANA_AT56 - 3} Z" stroke-width="1.2" stroke-linejoin="round"/>
        <g fill="#ffffff" opacity=".9"><circle cx="-4" cy="${BANDANA_AT56 + 1}" r="1.4"/><circle cx="4" cy="${BANDANA_AT56 + 1}" r="1.4"/><circle cx="0" cy="${BANDANA_AT56 + 7}" r="1.4"/></g>
        <path data-dark d="M -11 ${BANDANA_AT56 - 3} L 11 ${BANDANA_AT56 - 3}" stroke-width="3" stroke-linecap="round"/></g>`,
  69: `<g data-gadget="69"><ellipse data-strap cx="0" cy="${HARNESS_AT56}" rx="9" ry="12" fill="none" stroke-width="4.4"/>
        <path data-strap d="M -9 ${HARNESS_AT56 + 2} Q -15 ${HARNESS_AT56 + 14} -6 ${HARNESS_AT56 + 20}" fill="none" stroke-width="4" stroke-linecap="round"/>
        <circle cx="0" cy="${HARNESS_AT56 - 12}" r="3" fill="none" stroke="#9aa3ad" stroke-width="1.6"/><rect x="-4" y="${HARNESS_AT56 + 9}" width="8" height="5" rx="1.4" fill="#37474f"/></g>`,
  70: `<g data-gadget="70"><path data-tint d="M -7 ${SHIRT_AT56 - 4} L -15 ${SHIRT_AT56 + 1} L -12 ${SHIRT_AT56 + 7} L -8 ${SHIRT_AT56 + 5} L -8 ${SHIRT_AT56 + 20} L 8 ${SHIRT_AT56 + 20} L 8 ${SHIRT_AT56 + 5} L 12 ${SHIRT_AT56 + 7} L 15 ${SHIRT_AT56 + 1} L 7 ${SHIRT_AT56 - 4} Q 0 ${SHIRT_AT56 + 1} -7 ${SHIRT_AT56 - 4} Z" stroke-width="1.2" stroke-linejoin="round"/>
        <path d="M -8 ${SHIRT_AT56 + 10} H 8 M -8 ${SHIRT_AT56 + 15} H 8" stroke="#ffffff" stroke-width="2" opacity=".75"/></g>`,
};

/** Tên màu đợt 56 → số trong kênh (1 = phần tử đầu); sai thì báo lỗi. */
function colorIndex56(name, kind, color) {
  const c = color === null || color === undefined ? SPA_DEFAULT56[kind] : color;
  const n = SPA_COLOR_NAMES56.indexOf(c);
  if (n < 0) throw new Error(`[character] ${name}: color must be one of ${SPA_COLOR_NAMES56.map((x) => `'${x}'`).join(', ')}, got ${JSON.stringify(color)}`);
  return n + 1;
}

export default (RigSVG) => mix(RigSVG, class {
  // ── VẼ (gọi trong `_drawHeldItems`): dựng hình 66–70 lần đầu dùng; tô màu món theo kênh màu; sương ở vòi chai xịt.
  _drawSpa56() {
    const e = this.el, s = this.s, f = (v) => v.toFixed(2);
    for (const side of ['L', 'R']) {
      const box = e['gadget' + side], kind = Math.round(s['gadget' + side]);
      if (!box || kind < 66 || kind > 70) continue;
      let tool = [...box.children].find((child) => +child.getAttribute('data-gadget') === kind);
      if (!tool) { box.insertAdjacentHTML('beforeend', TOOL56[kind]); tool = box.lastElementChild; }
      tool.style.display = '';
      if (TINT56[kind]) {
        const n = Math.round(+s[TINT56[kind]] || 0), col = SPA_COLORS56[SPA_COLOR_NAMES56[n - 1] || SPA_DEFAULT56[KIND56[kind]]], dark = '#3a2a2a';
        tool.querySelectorAll('[data-tint]').forEach((el) => { el.setAttribute('fill', col); el.setAttribute('stroke', dark); });
        tool.querySelectorAll('[data-dark], [data-strap]').forEach((el) => el.setAttribute('stroke', col));
      }
      if (kind === 67) {
        const v = clamp(+s['mist56' + side] || 0, 0, 1), mist = tool.querySelector('[data-mist56]');
        mist.style.display = v > 0.02 ? '' : 'none';
        if (v > 0.02) [...mist.children].forEach((dot, i) => {
          const u = (i + 1) / mist.children.length, d = MIST_LEN56 * u, shown = d <= MIST_LEN56 * Math.min(1, v * 1.6) + 0.5;
          dot.style.display = shown ? '' : 'none';
          if (shown) { dot.setAttribute('cx', f(((i * 5) % 7 - 3) * u * 2.4)); dot.setAttribute('cy', f(SPRAY_TIP56 + 1.5 + d)); dot.setAttribute('r', f(1 + 2.2 * u)); dot.setAttribute('opacity', f(clamp(1.2 - u * 0.6, 0, 1) * clamp(v * 2, 0, 1))); }
        });
      }
    }
    // Con vật đang được làm (kênh `pet…56`): vẽ lại theo người.
    for (const pet of this.held38 || []) if (pet.el && !(this.caring && this.caring.has(pet))) pet.apDung();
  }

  /** Số đo (đợt 56 — tools/check.html, tools/acting_check.py qua `set.careProbe()` → `c56`): món 66–70 trong tay, điểm đặt (px), sương, màu. */
  spa56Probe() {
    const e = this.el, s = this.s, side = ['L', 'R'].find((k) => Math.round(s['gadget' + k]) >= 66 && Math.round(s['gadget' + k]) <= 70) || null;
    const kind = side ? Math.round(s['gadget' + side]) : 0, tool = side ? [...e['gadget' + side].children].find((child) => +child.getAttribute('data-gadget') === kind) || null : null;
    const at = (y) => { if (!tool || !tool.getScreenCTM()) return null; const q = new DOMPoint(0, y).matrixTransform(tool.getScreenCTM()); return { x: q.x, y: q.y, px: true }; };
    const mist = tool && kind === 67 ? tool.querySelector('[data-mist56]') : null;
    return { kind, side, tool, tip: kind ? at(TOOL_AT56[kind]) : null, mist: mist && mist.style.display !== 'none' ? mist : null, mistLevel: side ? +clamp(+s['mist56' + side] || 0, 0, 1).toFixed(3) : 0,
             bow: +clamp(+s.petBow56 || 0, 0, 1).toFixed(3), bandana: +clamp(+s.petBandana56 || 0, 0, 1).toFixed(3), harness: +clamp(+s.petHarness56 || 0, 0, 1).toFixed(3),
             shirt: +clamp(+s.petShirt56 || 0, 0, 1).toFixed(3), fresh: +clamp(+s.petFresh56 || 0, 0, 1).toFixed(3) };
  }

  // Đợt 158: tay XA giữ con vật ở NGỰC (dưới vòng cổ `STEADY158` đơn vị) — với tới gáy thì cả cánh tay vắt ngang mõm nó (con vật quay mặt
  // ra người xem: đầu nằm giữa người và gáy). Không có con vật: giữ ở gáy như cũ (`x`, `y`).
  _steady158(c, o, x, y) {
    if (!c.pet) return c.arm(o, x, y, 14);
    const N = c.spot('neck56');
    return c.arm(o, N.x, N.y + STEADY158, 14);
  }

  // Chốt `hold` (giây) của một động tác đợt 56.
  _hold56(name, hold, lo, hi) {
    if (!(Number.isFinite(hold) && hold >= lo && hold <= hi)) throw new Error(`[character] ${name}: hold must be ${lo}…${hi} seconds, got ${JSON.stringify(hold)}`);
  }

  // Con vật cho một món đợt 56: một người — một con (như `putCone`); thỏ không mặc áo / đeo yếm / đeo khăn.
  _spaFor56(target, name, key, { rabbit = true } = {}) {
    const pet = this._petOf(target);
    if (target && typeof target === 'object' && (target.el || target.rig) && !pet) throw new Error(`[character] ${name}(pet): the target must be a pet rig (createPet(...).rig) or set.target(person, pet)`);
    if (pet && !rabbit && pet.nv && pet.nv.loai === 'rabbit') throw new Error(`[character] ${name}: not for a rabbit (dogs and cats only)`);
    if (pet && key) this._careFor(pet, key, name);
    return pet;
  }

  // Tay gần cầm món chúc xuống (`armDown`) tới một chỗ: dáng + góc xoay món (`gadgetTurn`) — như `spotOn`.
  _goDown56(t, k, p, when, d, spun) {
    const s = this.s;
    spun.v += chuanHoaGoc(p.spin - spun.v);
    t.to(s, { ['bat' + k]: p.bat, ['cang' + k]: p.cang, ['gadgetTurn' + k]: spun.v, duration: d, ease: 'sine.inOut' }, when);
  }

  /**
   * THẮT NƠ: quay nghiêng về con vật `target`; tay xa đỡ ngực nó giữ yên, tay gần cầm CÁI NƠ (`color`, hiện trong tay) đưa lên trên ĐỈNH ĐẦU, đặt
   * xuống giữa hai tai, xoay nhẹ hai nhịp cho chặt — nơ chuyển sang con vật đúng chỗ ấy —, rút tay lên, ngắm, vuốt lưng, cười. Nơ CÒN LẠI (như
   * `wear('bow')`). Chó, mèo, thỏ. `color`: 'pink' (mặc định), 'red', 'blue', 'yellow', 'green', 'purple'.
   */
  tieBow(target = null, { color = null } = {}) {
    const n = colorIndex56('tieBow', 'bow', color);
    const pet = this._spaFor56(target, 'tieBow', 'petBow56');
    const t = this.tl(), s = this.s, c = this._care38(t, target, 'tieBow'), { k, o } = c;
    const Hd = c.spot('crown'), Sc = c.spot('scruff'), B = c.spot('back'), E = c.spot('eye'), fwd = Hd.x >= Sc.x ? 1 : -1, spun = { v: +s['gadgetTurn' + k] || 0 };
    const above = c.armDown(k, Hd.x - fwd * 4, Hd.y - 16, BOW_AT56), on = c.armDown(k, Hd.x, Hd.y + 1, BOW_AT56), away = c.armDown(k, Hd.x - fwd * 16, Hd.y - 22, BOW_AT56);
    const hold = this._steady158(c, o, Sc.x - fwd * 10, Sc.y + 3);
    t.set(s, { petBowC56: n }, 0);
    this._goDown56(t, k, above, 0.05, 0.55, spun);
    t.to(s, { ['bat' + o]: hold.bat, ['cang' + o]: hold.cang, dauY: 8, cuoi: 0.7, chum: 0.1, mayL: 0.4, mayR: 0.4, duration: 0.55, ease: 'power2.out' }, 0.05);
    t.set(s, { ['gadget' + k]: 66, ['tay' + o]: 'xoe' }, 0.3);
    c.look(Hd, 0.05, { d: 0.45 });
    // ĐẶT xuống giữa hai tai, xoay hai nhịp; nơ chuyển sang con vật.
    this._goDown56(t, k, on, 0.7, 0.35, spun);
    for (let i = 0; i < 2; i++) t.to(s, { ['gadgetTurn' + k]: spun.v + (i ? -12 : 12), duration: 0.12, ease: 'sine.inOut', yoyo: true, repeat: 1 }, 1.08 + i * 0.26);
    t.set(s, { petBow56: 1, ['gadget' + k]: 0, ['tay' + k]: 'xoe' }, 1.62);
    // Rút tay lên, ngắm (đầu nghiêng), con vật vẫy tai.
    this._goDown56(t, k, away, 1.62, 0.3, spun);
    t.to(s, { dau: this.NGHI.dau + (k === 'R' ? 4 : -4), cuoi: 1, duration: 0.3, ease: 'sine.out', yoyo: true, repeat: 1, repeatDelay: 0.3 }, 1.75);
    const end = this._finish55(t, c, 2.2, E, { stroke: [c.arm(o, B.x + fwd * 6, B.y - 1, 15), c.arm(o, B.x - fwd * 8, B.y + 1, 15)] });
    this._khep(t, 0.5, end, { ...c.keep, ...(pet ? { petBow56: 1, petBowC56: n } : { petBow56: 0 }) });
    return t;
  }

  /**
   * XỊT THƠM: quay nghiêng về con vật `target`; tay xa đỡ ngực nó, tay gần cầm CHAI XỊT THƠM (hiện trong tay) chúc vòi xuống trên lưng nó, bấm
   * ba lần trong `hold` giây — mỗi lần một làn SƯƠNG trắng từ vòi tới lông —; con vật nheo mắt, xịt xong thì HẮT HƠI, lắc đầu; lông LẤP LÁNH một
   * lúc. Cất chai, vuốt lưng, cười.
   */
  sprayPerfume(target = null, { hold = 1.2 } = {}) {
    this._hold56('sprayPerfume', hold, 0.6, 3);
    this._spaFor56(target, 'sprayPerfume', null);
    const t = this.tl(), s = this.s, c = this._care38(t, target, 'sprayPerfume'), { k, o } = c;
    const B = c.spot('back'), Sc = c.spot('scruff'), E = c.spot('eye'), fwd = c.spot('crown').x >= Sc.x ? 1 : -1;
    // Đợt 158: chai CHÚC TỪ TRÊN xuống lưng (như `tieBow`) — chĩa ngang thì cả cánh tay vắt qua mặt con vật (nó quay mặt ra người xem).
    const spun = { v: +s['gadgetTurn' + k] || 0 }, reach = SPRAY_TIP56 + MIST_LEN56;
    const aim = (u) => c.armDown(k, B.x + fwd * (6 - 10 * u), B.y - 3, reach);
    const ready = c.armDown(k, B.x - fwd * 4, B.y - 14, reach), hold0 = this._steady158(c, o, Sc.x - fwd * 4, Sc.y + 2);
    this._goDown56(t, k, ready, 0.05, 0.5, spun);
    t.to(s, { ['bat' + o]: hold0.bat, ['cang' + o]: hold0.cang, dauY: 6, cuoi: 0.75, chum: 0.1, mayL: 0.4, mayR: 0.4, duration: 0.5, ease: 'power2.out' }, 0.05);
    t.set(s, { ['gadget' + k]: 67, ['mist56' + k]: 0, ['tay' + o]: 'xoe' }, 0.3);
    c.look(B, 0.05, { d: 0.45 });
    // BẤM ba lần: chai dời dọc lưng giữa các lần; sương bay ra rồi tan; lông lấp lánh dần.
    const D0 = 0.75, n = 3, per = Math.max(0.4, hold / n);
    for (let i = 0; i < n; i++) {
      const a = D0 + i * per, p = aim(n > 1 ? i / (n - 1) : 0);
      this._goDown56(t, k, p, a, 0.15, spun);
      t.to(s, { ['mist56' + k]: 1, duration: 0.14, ease: 'power2.out' }, a + 0.12).to(s, { ['mist56' + k]: 0, duration: 0.3, ease: 'sine.in' }, a + 0.28);
    }
    t.fromTo(s, { petFresh56: 0 }, { petFresh56: 1, duration: n * per, ease: 'none', immediateRender: false }, D0 + 0.2);
    if (c.pet) t.to(s, { petBlink: 0.7, duration: 0.15 }, D0 + 0.15).to(s, { petBlink: 0, duration: 0.25 }, D0 + n * per);
    // HẮT HƠI, lắc đầu.
    const E1 = D0 + n * per + 0.15;
    if (c.pet) {
      t.to(s, { petBlink: 1, duration: 0.08 }, E1).to(s, { petBlink: 0, duration: 0.2 }, E1 + 0.2);
      for (let i = 0; i < 4; i++) t.to(s, { petShake: (i % 2 ? -1 : 1) * (0.6 - i / 10), duration: 0.1, ease: 'sine.inOut' }, E1 + 0.25 + i * 0.1);
      t.to(s, { petShake: 0, duration: 0.12 }, E1 + 0.65);
    }
    t.to(s, { petFresh56: 0.98, duration: 1, ease: 'none' }, E1 + 0.3);
    const end = this._finish55(t, c, E1 + 0.3, E, { stroke: [c.arm(o, B.x + fwd * 6, B.y - 1, 15), c.arm(o, B.x - fwd * 8, B.y + 1, 15)] });
    t.to(s, { petFresh56: 0, duration: 0.6, ease: 'sine.in' }, end - 0.2);
    this._khep(t, 0.5, end + 0.4, { ...c.keep, ['mist56' + k]: 0, petFresh56: 0 });
    return t;
  }

  /**
   * ĐEO KHĂN CỔ (khăn tam giác, `color` — mặc định 'red'): quay nghiêng về con vật `target`; tay gần đưa cái khăn gấp (hiện trong tay) tới VÒNG CỔ,
   * áp mép khăn vào cổ — khăn chuyển sang con vật —, tay xa vòng ra SAU GÁY thắt nút (hai nhịp), tay gần vuốt chóp khăn xuống ngực. Khăn CÒN LẠI
   * (như `wear('bandana')`). Chó, mèo.
   */
  putOnBandana(target = null, { color = null } = {}) {
    const n = colorIndex56('putOnBandana', 'bandana', color);
    const pet = this._spaFor56(target, 'putOnBandana', 'petBandana56', { rabbit: false });
    const t = this.tl(), s = this.s, c = this._care38(t, target, 'putOnBandana'), { k, o } = c;
    const N = c.pet ? c.spot('neck56') : c.spot('chin'), Sc = c.spot('scruff'), B = c.spot('back'), E = c.spot('eye'), fwd = c.spot('crown').x >= Sc.x ? 1 : -1, spun = { v: +s['gadgetTurn' + k] || 0 };
    const ready = c.armDown(k, N.x - fwd * 12, N.y - 10, BANDANA_AT56), on = c.armDown(k, N.x, N.y, BANDANA_AT56);
    const tie = [c.arm(o, Sc.x - fwd * 6, Sc.y + 4, 14), c.arm(o, Sc.x - fwd * 2, Sc.y - 2, 14)], smooth = [c.arm(k, N.x + fwd * 2, N.y + 6, 14), c.arm(k, N.x + fwd * 4, N.y + 14, 14)];
    t.set(s, { petBandanaC56: n }, 0);
    this._goDown56(t, k, ready, 0.05, 0.55, spun);
    t.to(s, { ['bat' + o]: tie[0].bat, ['cang' + o]: tie[0].cang, dauY: 8, cuoi: 0.6, chum: 0.15, mayL: 0.35, mayR: 0.35, duration: 0.55, ease: 'power2.out' }, 0.05);
    t.set(s, { ['gadget' + k]: 68, ['tay' + o]: 'xoe' }, 0.3);
    c.look(N, 0.05, { d: 0.45 });
    // Áp khăn vào cổ — khăn chuyển sang con vật, lớn dần cho tới khi thắt xong.
    this._goDown56(t, k, on, 0.7, 0.35, spun);
    t.set(s, { petBandana56: 0.5, ['gadget' + k]: 0, ['tay' + k]: 'xoe', ['gadgetTurn' + k]: 0 }, 1.08);
    // THẮT NÚT sau gáy (tay xa, hai nhịp); tay gần vuốt chóp khăn xuống.
    for (let i = 0; i < 2; i++) t.to(s, { ['bat' + o]: tie[1].bat, ['cang' + o]: tie[1].cang, duration: 0.14, ease: 'sine.inOut', yoyo: true, repeat: 1 }, 1.15 + i * 0.32);
    t.to(s, { petBandana56: 1, duration: 0.5, ease: 'sine.out' }, 1.15);
    t.to(s, { ['bat' + k]: smooth[0].bat, ['cang' + k]: smooth[0].cang, duration: 0.25, ease: 'sine.inOut' }, 1.15).to(s, { ['bat' + k]: smooth[1].bat, ['cang' + k]: smooth[1].cang, duration: 0.3, ease: 'sine.inOut' }, 1.5);
    const end = this._finish55(t, c, 1.95, E, { stroke: [c.arm(o, B.x + fwd * 6, B.y - 1, 15), c.arm(o, B.x - fwd * 8, B.y + 1, 15)] });
    this._khep(t, 0.5, end, { ...c.keep, ...(pet ? { petBandana56: 1, petBandanaC56: n } : { petBandana56: 0 }) });
    return t;
  }

  /**
   * ĐEO YẾM (`color` — mặc định 'blue'): quay nghiêng về con vật `target`; tay gần đưa cái yếm (vòng đai, hiện trong tay) lên trên đầu, LUỒN qua đầu
   * xuống cổ — yếm chuyển sang con vật —, tay xa kéo đai qua lưng, tay gần vòng xuống dưới ngực cài khoá: "tách" (đai siết lại). Con vật lắc mình.
   * Yếm CÒN LẠI (như `wear('harness')`; có khoen trên lưng — đi dạo `walkOnLeash` được). Chó, mèo.
   */
  putOnHarness(target = null, { color = null } = {}) {
    const n = colorIndex56('putOnHarness', 'harness', color);
    const pet = this._spaFor56(target, 'putOnHarness', 'petHarness56', { rabbit: false });
    const t = this.tl(), s = this.s, c = this._care38(t, target, 'putOnHarness'), { k, o } = c;
    const Hd = c.spot('crown'), N = c.pet ? c.spot('neck56') : c.spot('chin'), Sc = c.spot('scruff'), B = c.spot('back'), P = c.spot('paw'), E = c.spot('eye');
    const fwd = Hd.x >= Sc.x ? 1 : -1, spun = { v: +s['gadgetTurn' + k] || 0 }, chest = { x: (N.x + P.x) / 2 - fwd * 6, y: N.y + (P.y - N.y) * 0.42 };
    const over = c.armDown(k, Hd.x, Hd.y - 14, HARNESS_AT56), neck = c.armDown(k, N.x, N.y - 2, HARNESS_AT56);
    const pull = [c.arm(o, Sc.x - fwd * 8, Sc.y + 2, 14), c.arm(o, B.x + fwd * 4, B.y, 14)], clip = c.arm(k, chest.x, chest.y, 12);
    t.set(s, { petHarnessC56: n }, 0);
    this._goDown56(t, k, over, 0.05, 0.6, spun);
    t.to(s, { ['bat' + o]: pull[0].bat, ['cang' + o]: pull[0].cang, dauY: 8, cuoi: 0.6, chum: 0.15, mayL: 0.35, mayR: 0.35, duration: 0.55, ease: 'power2.out' }, 0.05);
    t.set(s, { ['gadget' + k]: 69, ['tay' + o]: 'xoe' }, 0.3);
    c.look(Hd, 0.05, { d: 0.45 });
    // LUỒN qua đầu xuống cổ — yếm chuyển sang con vật (chưa siết).
    this._goDown56(t, k, neck, 0.75, 0.4, spun);
    t.set(s, { petHarness56: 0.55, ['gadget' + k]: 0, ['tay' + k]: 'nam', ['gadgetTurn' + k]: 0 }, 1.17);
    if (c.pet) t.to(s, { petBlink: 0.6, duration: 0.15, yoyo: true, repeat: 1 }, 0.95);
    // Kéo đai qua lưng (tay xa), cài khoá dưới ngực (tay gần): "tách".
    t.to(s, { ['bat' + o]: pull[1].bat, ['cang' + o]: pull[1].cang, duration: 0.35, ease: 'sine.inOut' }, 1.2);
    t.to(s, { ['bat' + k]: clip.bat, ['cang' + k]: clip.cang, duration: 0.35, ease: 'sine.inOut' }, 1.2);
    t.to(s, { petHarness56: 0.8, duration: 0.35 }, 1.2);
    t.to(s, { ['cang' + k]: clip.cang + 5, duration: 0.08, ease: 'sine.inOut', yoyo: true, repeat: 1 }, 1.72);
    t.to(s, { petHarness56: 1, duration: 0.12 }, 1.75);
    if (c.pet) { t.to(s, { petShake: 0.5, duration: 0.12, ease: 'sine.inOut' }, 2.2).to(s, { petShake: -0.35, duration: 0.12 }, 2.32).to(s, { petShake: 0, duration: 0.14 }, 2.44); }
    const end = this._finish55(t, c, 2.1, E, { stroke: [c.arm(o, B.x + fwd * 6, B.y - 1, 15), c.arm(o, B.x - fwd * 8, B.y + 1, 15)] });
    this._khep(t, 0.5, end, { ...c.keep, ...(pet ? { petHarness56: 1, petHarnessC56: n } : { petHarness56: 0 }) });
    return t;
  }

  /**
   * MẶC ÁO (`color` — mặc định 'yellow'): quay nghiêng về con vật `target`; tay gần đưa cái áo nhỏ (hiện trong tay) lên trên đầu, chui qua đầu xuống
   * cổ — áo chuyển sang con vật —, KÉO dọc lưng về phía đuôi (áo trùm dần thân), tay xa nhấc chân trước luồn qua tay áo rồi đặt xuống. Con vật lắc
   * mình. Áo CÒN LẠI (như `wear('shirt')`). Chó, mèo.
   */
  dressPet(target = null, { color = null } = {}) {
    const n = colorIndex56('dressPet', 'shirt', color);
    const pet = this._spaFor56(target, 'dressPet', 'petShirt56', { rabbit: false });
    const t = this.tl(), s = this.s, c = this._care38(t, target, 'dressPet', 0.2), { k, o } = c;
    const Hd = c.spot('crown'), N = c.pet ? c.spot('neck56') : c.spot('chin'), Sc = c.spot('scruff'), B = c.spot('back'), E = c.spot('eye');
    const P0 = c.spot('paw'), P1 = c.spot('paw', 'petPaw', 1), fwd = Hd.x >= Sc.x ? 1 : -1, spun = { v: +s['gadgetTurn' + k] || 0 };
    const over = c.armDown(k, Hd.x, Hd.y - 16, SHIRT_AT56), neck = c.armDown(k, N.x, N.y - 2, SHIRT_AT56);
    const tug = [c.arm(k, Sc.x - fwd * 4, Sc.y - 2, 13), c.arm(k, B.x - fwd * 10, B.y - 1, 13)];
    const paw0 = c.arm(o, P0.x + fwd * 6, P0.y + 9, 15), paw1 = c.arm(o, P1.x + fwd * 6, P1.y + 9, 15), rest = c.arm(o, Sc.x - fwd * 6, Sc.y + 4, 14);
    t.set(s, { petShirtC56: n }, 0);
    this._goDown56(t, k, over, 0.05, 0.6, spun);
    t.to(s, { ['bat' + o]: rest.bat, ['cang' + o]: rest.cang, dauY: 9, cuoi: 0.7, chum: 0.1, mayL: 0.4, mayR: 0.4, duration: 0.55, ease: 'power2.out' }, 0.05);
    t.set(s, { ['gadget' + k]: 70, ['tay' + o]: 'xoe' }, 0.3);
    c.look(Hd, 0.05, { d: 0.45 });
    // Chui qua đầu xuống cổ — áo chuyển sang con vật, rồi KÉO dọc lưng (áo trùm dần thân).
    this._goDown56(t, k, neck, 0.75, 0.4, spun);
    t.set(s, { petShirt56: 0.35, ['gadget' + k]: 0, ['tay' + k]: 'nam', ['gadgetTurn' + k]: 0 }, 1.17);
    t.to(s, { ['bat' + k]: tug[0].bat, ['cang' + k]: tug[0].cang, duration: 0.25, ease: 'sine.inOut' }, 1.2).to(s, { ['bat' + k]: tug[1].bat, ['cang' + k]: tug[1].cang, duration: 0.5, ease: 'sine.inOut' }, 1.45);
    t.to(s, { petShirt56: 1, duration: 0.75, ease: 'sine.inOut' }, 1.2);
    // Tay xa nhấc chân trước luồn qua tay áo, đặt xuống.
    t.to(s, { ['bat' + o]: paw0.bat, ['cang' + o]: paw0.cang, ['tay' + o]: 'nam', duration: 0.3, ease: 'sine.inOut' }, 1.2);
    t.to(s, { petPaw: 1, ['bat' + o]: paw1.bat, ['cang' + o]: paw1.cang, duration: 0.3, ease: 'sine.out' }, 1.55);
    t.to(s, { petPaw: 0, ['bat' + o]: paw0.bat, ['cang' + o]: paw0.cang, duration: 0.3, ease: 'sine.in' }, 2.0);
    if (c.pet) { t.to(s, { petShake: 0.55, duration: 0.12, ease: 'sine.inOut' }, 2.45).to(s, { petShake: -0.4, duration: 0.12 }, 2.57).to(s, { petShake: 0, duration: 0.14 }, 2.69); }
    const end = this._finish55(t, c, 2.35, E, { stroke: [c.arm(o, B.x + fwd * 6, B.y - 1, 15), c.arm(o, B.x - fwd * 8, B.y + 1, 15)] });
    this._khep(t, 0.5, end, { ...c.keep, ...(pet ? { petShirt56: 1, petShirtC56: n } : { petShirt56: 0 }) });
    return t;
  }
}, {
  keep: ['petBow56', 'petBowC56', 'petBandana56', 'petBandanaC56', 'petHarness56', 'petHarnessC56', 'petShirt56', 'petShirtC56'],      // đợt 56: món đồ còn trên con vật
  lists: { DONG_TAC: ['tieBow', 'sprayPerfume', 'putOnBandana', 'putOnHarness', 'dressPet'] },      // đợt 56 — spa và phụ kiện
});

