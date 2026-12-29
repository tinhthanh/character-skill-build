// runtime/person/clinic55.js — đợt 55: clinic procedures — draw blood from a foreleg (`drawBlood`), give liquid medicine with an oral syringe
// (`oralSyringe`), spot-on flea / tick drops on the scruff (`spotOn`), put a muzzle on and take it off (`putMuzzle`, `removeMuzzle`), and a rapid test
// kit read in hand (`rapidTest`).
// Methods of `RigSVG`, installed by runtime/rig-svg.js: `this` is the rig, `RigSVG` its class.
//
// ĐỢT 55 — THỦ THUẬT THÚ Y. Như đợt 38 A (runtime/person/treatment.js): quay nghiêng về con vật (`_care38`), tay xa giữ (chân / cằm / gáy / đỉnh
// đầu), tay gần cầm DỤNG CỤ chỉ hiện trong lúc làm — 61 ống tiêm lấy máu, 62 xi lanh cho uống, 63 tuýp nhỏ gáy, 64 rọ mõm, 65 ống nhỏ giọt mẫu thử.
// Các hình ấy KHÔNG có sẵn trong markup: `_drawClinic55` dựng chúng vào ngăn `gadgetL/R` lần đầu dùng (người chưa từng làm thì SVG y như trước).
// Việc tay làm lên con vật là kênh của người, con vật đọc lại khi vẽ (runtime/pet/clinic55.js): chân nhấc (`petPaw`), cằm nâng (`petChin`), nhăn
// mặt (`petBlink`) — dùng lại của đợt 38 A —; `petLick55` liếm mép, `petSpot55` vệt thuốc trên gáy, `petMuzzle55` / `petUnmuzzle55` rọ mõm.
// Khay TEST NHANH là MÓN ĐỒ cầm tay (`testKit`, như máy tính bảng đợt 54): đứng thẳng, phóng to cho đọc được; chỉ có chữ "C" và "T" — không có
// chữ kết luận nào trên hình.

import { HONG, DAI, clamp, chuanHoaGoc, mix } from './shared.js';

const FACE159 = 0.9;               // đợt 159: mặt con vật — đĩa tâm giữa đỉnh đầu và cằm, bán kính chừng ấy × nửa khoảng ấy
const CHEST159 = 12;              // đợt 159: vuốt ngực thay lưng — dưới giữa vòng cổ chừng ấy (như STEADY158)
const BLOOD_TIP55 = 46;            // đầu kim ống tiêm lấy máu cách cổ tay chừng ấy theo bàn tay (gadget 61)
const ORAL_TIP55 = 38;             // đầu vòi xi lanh cho uống (gadget 62)
const PIPETTE_TIP55 = 30;          // đầu tuýp nhỏ gáy (gadget 63)
const MUZZLE_AT55 = 27;            // tâm rọ mõm trong tay (gadget 64)
const DROPPER_TIP55 = 30;          // đầu ống nhỏ giọt mẫu thử (gadget 65)
const DROP_GAP55 = 11;             // tuýp nhỏ gáy: đầu vòi ở trên lông chừng ấy đơn vị (giọt rơi quãng ấy)
const BARREL55 = 24;               // ruột ống tiêm / xi lanh dài chừng ấy (máu dâng / thuốc vơi)
const TEST_ZOOM55 = 2.1;           // khay test phóng to lúc cầm xem (vạch C / T đọc được ở góc trung)
export const TEST_RESULTS55 = ['neg', 'pos'];

// Hình năm dụng cụ (hệ cổ tay: lòng bàn tay ở (0, 10), dụng cụ chĩa theo +y).
const TOOL55 = {
  // ỐNG TIÊM LẤY MÁU: pít-tông trong nắm tay, ống trong suốt có vạch, kim mảnh; MÁU (`data-blood55`) dâng từ đầu kim lên theo `blood55`.
  61: `<g data-gadget="61"><rect x="-1.2" y="-6" width="2.4" height="15" fill="#c9d1d9" stroke="#4a5562" stroke-width=".8"/><rect x="-5" y="-7.5" width="10" height="2.4" rx="1" fill="#e3e8ec" stroke="#4a5562" stroke-width=".8"/>
        <rect x="-6.5" y="8.5" width="13" height="2.2" rx="1" fill="#e3e8ec" stroke="#4a5562" stroke-width=".9"/>
        <rect x="-3.8" y="10" width="7.6" height="${BARREL55 + 1}" rx="1.4" fill="#f4fbff" fill-opacity=".85" stroke="#4a5562" stroke-width="1"/>
        <rect data-blood55="1" x="-2.8" width="5.6" fill="#b3122e" style="display:none"/>
        <path d="M -3.8 16 h 2.4 M -3.8 22 h 2.4 M -3.8 28 h 2.4" stroke="#7d8a96" stroke-width=".7"/>
        <path d="M -2 ${BARREL55 + 11} L 2 ${BARREL55 + 11} L 1.1 ${BARREL55 + 14} L -1.1 ${BARREL55 + 14} Z" fill="#2f9e8f" stroke="#1d5f56" stroke-width=".7"/>
        <path d="M 0 ${BARREL55 + 14} V ${BLOOD_TIP55}" stroke="#8a929e" stroke-width="1.1" stroke-linecap="round"/></g>`,
  // XI LANH CHO UỐNG (không kim): ống trắng đục, THUỐC hồng (`data-dose55`) ở phía vòi — vơi dần theo `dose55`, đầu pít-tông (`data-plunger55`) đẩy theo.
  62: `<g data-gadget="62"><rect x="-6.5" y="5.5" width="13" height="2.2" rx="1" fill="#e3e8ec" stroke="#4a5562" stroke-width=".9"/>
        <rect x="-4" y="7" width="8" height="${BARREL55 + 1}" rx="1.6" fill="#ffffff" fill-opacity=".9" stroke="#4a5562" stroke-width="1"/>
        <rect data-dose55="1" x="-3" width="6" fill="#f07aa6" fill-opacity=".9"/>
        <g data-plunger55="1"><rect x="-3.2" y="-1.6" width="6.4" height="3.2" rx="1" fill="#4a5562"/><rect x="-1.1" y="-22" width="2.2" height="21" fill="#e3e8ec" stroke="#4a5562" stroke-width=".7"/><rect x="-4.5" y="-24" width="9" height="2.6" rx="1.2" fill="#e3e8ec" stroke="#4a5562" stroke-width=".8"/></g>
        <path d="M -1.6 ${BARREL55 + 8} L 1.6 ${BARREL55 + 8} L 1 ${ORAL_TIP55} L -1 ${ORAL_TIP55} Z" fill="#ffffff" stroke="#4a5562" stroke-width=".8"/></g>`,
  // TUÝP NHỎ GÁY: nắp vặn xanh ngọc trong nắm tay, thân tuýp trong mờ có thuốc vàng nhạt, vòi thon; GIỌT (`data-drop55`) rơi theo `drop55`.
  63: `<g data-gadget="63"><rect x="-4.6" y="-4" width="9.2" height="11" rx="2.4" fill="#2f9e8f" stroke="#1d5f56" stroke-width="1"/>
        <path d="M -4.4 7 L -3.4 22 Q 0 24 3.4 22 L 4.4 7 Z" fill="#fff6d6" fill-opacity=".9" stroke="#4a5562" stroke-width="1" stroke-linejoin="round"/>
        <path d="M -3.2 15 L -2.8 21.5 Q 0 23 2.8 21.5 L 3.2 15 Z" fill="#f2cf5b" fill-opacity=".85"/>
        <path d="M -1.6 22.5 L -0.8 ${PIPETTE_TIP55} L 0.8 ${PIPETTE_TIP55} L 1.6 22.5 Z" fill="#fff6d6" stroke="#4a5562" stroke-width=".9" stroke-linejoin="round"/>
        <path data-drop55="1" d="M 0 -4.5 Q 4 1.2 0 4 Q -4 1.2 0 -4.5 Z" fill="#f2cf5b" stroke="#a07a12" stroke-width="1.1" style="display:none"/></g>`,
  // RỌ MÕM cầm ở quai: giỏ lưới nâu sẫm (hai thanh dọc, hai thanh ngang), quai da rủ về phía tay.
  64: `<g data-gadget="64"><path d="M -3 4 Q -12 12 -10 ${MUZZLE_AT55 - 8} M 3 4 Q 12 12 10 ${MUZZLE_AT55 - 8}" stroke="#6b4223" stroke-width="2.4" fill="none" stroke-linecap="round"/>
        <rect x="-12" y="${MUZZLE_AT55 - 9}" width="24" height="18" rx="8" fill="#8a5a33" fill-opacity=".18" stroke="#5a3a22" stroke-width="2.2"/>
        <path d="M -4 ${MUZZLE_AT55 - 9} V ${MUZZLE_AT55 + 9} M 4 ${MUZZLE_AT55 - 9} V ${MUZZLE_AT55 + 9} M -12 ${MUZZLE_AT55 - 2} H 12 M -11 ${MUZZLE_AT55 + 4} H 11" stroke="#5a3a22" stroke-width="1.5"/></g>`,
  // ỐNG NHỎ GIỌT MẪU THỬ: bầu bóp trắng trong nắm tay, ống mảnh trong suốt có mẫu hồng nhạt; GIỌT (`data-drop55`) ở đầu ống theo `drop55`.
  65: `<g data-gadget="65"><ellipse cx="0" cy="2" rx="4.4" ry="6" fill="#f4f7fa" stroke="#4a5562" stroke-width="1"/>
        <path d="M -1.8 7.5 L -1.2 ${DROPPER_TIP55} L 1.2 ${DROPPER_TIP55} L 1.8 7.5 Z" fill="#eef6fb" fill-opacity=".9" stroke="#4a5562" stroke-width=".8"/>
        <path d="M -1.1 18 L -0.8 ${DROPPER_TIP55 - 1} L 0.8 ${DROPPER_TIP55 - 1} L 1.1 18 Z" fill="#f2a3b8"/>
        <path data-drop55="1" d="M 0 -3 Q 2.8 0.8 0 2.8 Q -2.8 0.8 0 -3 Z" fill="#f2a3b8" stroke="#a8546c" stroke-width=".9" style="display:none"/></g>`,
};

/**
 * KHAY TEST NHANH cầm ở mép dưới (món đồ `testKit` — createCharacter items: { R: 'testKit' }): khay nhựa trắng, ô nhỏ mẫu (giếng tròn, `data-well55`),
 * cửa sổ đọc với hai vạch "C" và "T" (ẩn — kênh `test55L/R`). Không có chữ kết luận.
 */
export function testKit55(c) {
  const line = c.lineStroke || c.topShadow || '#3a3f4a', skin = c.skin || '#f1c3a0';
  const label = (x, words) => `<text x="${x}" y="-17.6" font-family="Arial, sans-serif" font-size="3.4" font-weight="700" fill="#4a5562" text-anchor="middle" data-layout-ignore="">${words}</text>`;
  return `
        <g data-test55="kit" transform="translate(0 10) rotate(90)">
          <rect x="-18" y="-24" width="36" height="16" rx="3" fill="#fbfcfd" stroke="${line}" stroke-width="1"/>
          <circle cx="-11" cy="-16" r="3.6" fill="#e3e8ec" stroke="#7d8a96" stroke-width=".9"/><circle data-well55="1" cx="-11" cy="-16" r="2.2" fill="#d4dbe2"/>
          <rect x="-3" y="-19.5" width="17" height="7" rx="1.2" fill="#eef1f4" stroke="#7d8a96" stroke-width=".8"/>
          <rect data-flow55="1" x="-3" y="-19.5" width="0" height="7" rx="1.2" fill="#f6d6df" style="display:none"/>
          <rect data-line55="C" x="9" y="-19" width="1.8" height="6" fill="#c2185b" style="display:none"/><rect data-line55="T" x="2.6" y="-19" width="1.8" height="6" fill="#c2185b" style="display:none"/>
          ${label(3.5, 'T')}${label(9.9, 'C')}
          <circle data-spot55="well" cx="-11" cy="-16" r="0.6" fill="none"/>
        </g>
        <g data-grip="1"><rect x="-1.9" y="-2" width="5.8" height="10" rx="2.9" fill="${skin}" stroke="${line}" stroke-width=".9" transform="rotate(-14 1 -2)"/></g>`;
}

export default (RigSVG) => mix(RigSVG, class {
  static BLOOD_TIP55 = BLOOD_TIP55;

  // ── VẼ (gọi trong `_drawHeldItems`): dựng hình dụng cụ 61–65 lần đầu dùng; máu dâng, thuốc vơi, giọt rơi; các vạch của khay test.
  _drawClinic55() {
    const e = this.el, s = this.s, f = (v) => v.toFixed(2);
    for (const side of ['L', 'R']) {
      const box = e['gadget' + side], kind = Math.round(s['gadget' + side]);
      if (box && kind >= 61 && kind <= 65) {
        let tool = [...box.children].find((child) => +child.getAttribute('data-gadget') === kind);
        if (!tool) { box.insertAdjacentHTML('beforeend', TOOL55[kind]); tool = box.lastElementChild; }
        tool.style.display = '';
        if (kind === 61) {
          const v = clamp(+s['blood55' + side] || 0, 0, 1), el = tool.querySelector('[data-blood55]'), h = (BARREL55 - 1) * v;
          el.style.display = v > 0.01 ? '' : 'none';
          if (v > 0.01) { el.setAttribute('y', f(10.5 + BARREL55 - h)); el.setAttribute('height', f(h)); }
        } else if (kind === 62) {
          const v = clamp(s['dose55' + side] === undefined ? 1 : +s['dose55' + side], 0, 1), h = (BARREL55 - 1) * v, top = 7.5 + BARREL55 - h;
          const el = tool.querySelector('[data-dose55]');
          el.style.display = v > 0.01 ? '' : 'none';
          if (v > 0.01) { el.setAttribute('y', f(top)); el.setAttribute('height', f(h)); }
          tool.querySelector('[data-plunger55]').setAttribute('transform', `translate(0 ${f(top - 1.6)})`);
        } else if (kind === 63 || kind === 65) {
          const v = clamp(+s['drop55' + side] || 0, 0, 1), drop = tool.querySelector('[data-drop55]'), tip = kind === 63 ? PIPETTE_TIP55 : DROPPER_TIP55, gap = kind === 63 ? DROP_GAP55 : 5;
          drop.style.display = v > 0.001 && v < 0.995 ? '' : 'none';
          if (v > 0.001) { const fall = clamp((v - 0.1) / 0.9, 0, 1); drop.setAttribute('transform', `translate(0 ${f(tip + 3.5 + fall * (gap - 3.5))}) scale(${(0.7 + 0.5 * Math.min(1, v * 10)).toFixed(3)})`); }
        }
      }
      // Khay test trong tay ấy: mẫu thấm dọc cửa sổ (0,2…0,6), vạch C (từ 0,6), vạch T (từ 0,85, dương tính).
      const kit = this.holds[side] && e['item' + side] && e['item' + side].querySelector('[data-test55]');
      if (kit) {
        const v = clamp(+s['test55' + side] || 0, 0, 1), pos = +s['testPos55' + side] > 0.5;      // kênh, không thuộc tính: hai lần test trên một khay mỗi lần một kết quả
        const flow = kit.querySelector('[data-flow55]'), w = 17 * clamp((v - 0.2) / 0.4, 0, 1), well = kit.querySelector('[data-well55]');
        flow.style.display = w > 0.1 ? '' : 'none'; if (w > 0.1) flow.setAttribute('width', f(w));
        well.setAttribute('fill', v > 0.15 ? '#f2a3b8' : '#d4dbe2');
        const show = (el, k0) => { const a = clamp((v - k0) / 0.12, 0, 1); el.style.display = a > 0.02 ? '' : 'none'; if (a > 0.02) el.setAttribute('opacity', f(a)); };
        show(kit.querySelector('[data-line55="C"]'), 0.6);
        const tl = kit.querySelector('[data-line55="T"]');
        if (pos) show(tl, 0.85); else tl.style.display = 'none';
      }
    }
    // Con vật đang được làm (kênh `pet…55`): vẽ lại theo người.
    for (const pet of this.held38 || []) if (pet.el && !(this.caring && this.caring.has(pet))) pet.apDung();
  }

  /** Số đo (đợt 55 — tools/check.html, tools/acting_check.py qua `set.careProbe()` → `c55`): dụng cụ 61–65, đầu kim / vòi, máu, thuốc, giọt, khay test. */
  clinic55Probe() {
    const e = this.el, s = this.s, side = ['L', 'R'].find((k) => Math.round(s['gadget' + k]) >= 61 && Math.round(s['gadget' + k]) <= 65) || null;
    const kind = side ? Math.round(s['gadget' + side]) : 0, tool = side ? [...e['gadget' + side].children].find((child) => +child.getAttribute('data-gadget') === kind) || null : null;
    const at = (y) => { if (!tool || !tool.getScreenCTM()) return null; const q = new DOMPoint(0, y).matrixTransform(tool.getScreenCTM()); return { x: q.x, y: q.y, px: true }; };
    const tipY = { 61: BLOOD_TIP55, 62: ORAL_TIP55, 63: PIPETTE_TIP55, 64: MUZZLE_AT55, 65: DROPPER_TIP55 }[kind];
    const kitSide = ['L', 'R'].find((k) => this.holds[k] && s['item' + k] > 0.5 && e['item' + k] && e['item' + k].querySelector('[data-test55]')) || null;
    const kit = kitSide ? e['item' + kitSide].querySelector('[data-test55]') : null, on = (el) => (el && el.style.display !== 'none' ? el : null);
    const drop = tool && (kind === 63 || kind === 65) ? on(tool.querySelector('[data-drop55]')) : null;
    return { kind, side, tool, tip: tipY ? at(tipY) : null, drop, blood: side ? +clamp(+s['blood55' + side] || 0, 0, 1).toFixed(3) : 0, dose: side ? +clamp(+s['dose55' + side] || 0, 0, 1).toFixed(3) : 0,
             kit, kitSide, test: kitSide ? +clamp(+s['test55' + kitSide] || 0, 0, 1).toFixed(3) : 0, lineC: kit ? on(kit.querySelector('[data-line55="C"]')) : null, lineT: kit ? on(kit.querySelector('[data-line55="T"]')) : null,
             well: kit ? kit.querySelector('[data-spot55="well"]') : null, muzzle: +clamp(+s.petMuzzle55 || 0, 0, 1).toFixed(3), lick: +clamp(+s.petLick55 || 0, 0, 1).toFixed(3) };
  }

  // Chốt `hold` (giây) của một động tác đợt 55.
  _hold55(name, hold, lo, hi) {
    if (!(Number.isFinite(hold) && hold >= lo && hold <= hi)) throw new Error(`[character] ${name}: hold must be ${lo}…${hi} seconds, got ${JSON.stringify(hold)}`);
  }

  // Tay gần (dụng cụ) cất về hông, tay xa thả — rồi nhìn mặt con vật, cười, gật. Chung cho các thủ thuật trên con vật.
  // Đợt 159: con vật quay mặt về người (đầu nằm giữa người và lưng) — tay xa với tới lưng thì cẳng tay + bàn tay vắt ngang mặt nó.
  // Đoạn khuỷu → đầu ngón (lời giải `c.arm`: cổ tay `wx, wy`, hướng `u`) chạm đĩa mặt (`FACE159`) → vuốt ngực, dưới vòng cổ (`CHEST159`).
  _strokeClear159(c, stroke) {
    if (!c.pet) return stroke;
    const Cr = c.spot('crown'), Ch = c.spot('chin'), hx = (Cr.x + Ch.x) / 2, hy = (Cr.y + Ch.y) / 2, r = Math.hypot(Ch.x - Cr.x, Ch.y - Cr.y) / 2 * FACE159;
    const fore = DAI.cangTay * this.nv.daiCangTay, reach = 15 * (c.hand || 1);
    const crosses = (p) => {
      if (!p || !p.u || !Number.isFinite(p.wx)) return false;
      const ax = p.wx - p.u.x * fore, ay = p.wy - p.u.y * fore, bx = p.wx + p.u.x * reach, by = p.wy + p.u.y * reach;
      const dx = bx - ax, dy = by - ay, l = dx * dx + dy * dy || 1, q = clamp(((hx - ax) * dx + (hy - ay) * dy) / l, 0, 1);
      return Math.hypot(ax + q * dx - hx, ay + q * dy - hy) < r;
    };
    if (!stroke.some(crosses)) return stroke;
    const N = c.spot('neck56');
    return [c.arm(c.o, N.x + c.dir * 4, N.y + CHEST159 - 1, 15), c.arm(c.o, N.x - c.dir * 4, N.y + CHEST159 + 1, 15)];
  }

  _finish55(t, c, at, E, { stroke = null } = {}) {
    const s = this.s, N = this.NGHI, { k, o } = c;
    t.to(s, { ['bat' + k]: N['bat' + k], ['cang' + k]: N['cang' + k], ['aim' + k]: 0, ['gadgetTurn' + k]: 0, duration: 0.4, ease: 'power2.inOut' }, at);
    t.set(s, { ['gadget' + k]: 0, ['tay' + k]: 'mo' }, at + 0.3);
    let end = at + 0.5;
    if (stroke) {
      // Vuốt lưng hai cái dỗ dành (tay xa), như `clipNails`. Đợt 159: cánh tay ấy cắt ngang mặt con vật thì vuốt NGỰC nó.
      const [a, b] = this._strokeClear159(c, stroke);
      t.to(s, { ['bat' + o]: a.bat, ['cang' + o]: a.cang, duration: 0.3, ease: 'power2.out' }, at);
      for (let i = 0; i < 2; i++) {
        t.to(s, { ['bat' + o]: b.bat, ['cang' + o]: b.cang, duration: 0.22, ease: 'sine.inOut' }, at + 0.32 + i * 0.44)
         .to(s, { ['bat' + o]: a.bat, ['cang' + o]: a.cang, duration: 0.22, ease: 'sine.inOut' }, at + 0.54 + i * 0.44);
      }
      end = at + 1.25;
    }
    t.to(s, { ['bat' + o]: N['bat' + o], ['cang' + o]: N['cang' + o], ['aim' + o]: 0, duration: 0.4, ease: 'power2.inOut' }, end - 0.2);
    t.set(s, { ['tay' + o]: 'mo' }, end + 0.15);
    c.look(E, at + 0.1, { d: 0.35 });
    t.to(s, { cuoi: 1, mieng: 0.3, mayL: 0.65, mayR: 0.65, chum: 0, matY: 0, duration: 0.3 }, at + 0.2);
    t.to(s, { dauY: 13, duration: 0.2, ease: 'sine.out', yoyo: true, repeat: 1 }, end - 0.1);
    return end + 0.35;
  }

  /**
   * LẤY MÁU ở chân trước: quay nghiêng về con vật `target`, cúi xuống; tay xa đỡ dưới BÀN CHÂN TRƯỚC phía người xem và nhấc nó ra (như `clipNails`),
   * tay gần đưa ỐNG TIÊM LẤY MÁU (hiện trong tay) tới giữa ống chân — kim vào, con vật nhăn mặt khẽ —, MÁU đỏ dâng dần trong ống suốt `hold` giây
   * (mặt người tập trung). Rút kim, hạ chân xuống, vuốt lưng hai cái, cười, gật. Ống máu cất đi theo dụng cụ.
   */
  drawBlood(target = null, { hold = 1.6 } = {}) {
    this._hold55('drawBlood', hold, 0.8, 5);
    const t = this.tl(), s = this.s, c = this._care38(t, target, 'drawBlood', 0.3), { k, o, dir } = c;
    const P0 = c.spot('paw'), P1 = c.spot('paw', 'petPaw', 1), V = c.pet ? c.spot('leg55', 'petPaw', 1) : { x: P1.x - dir * 2, y: P1.y - 14 }, S = c.spot('back'), E = c.spot('eye');
    // Lòng bàn tay xa ĐỠ DƯỚI bàn chân (như cắt móng); đầu kim ở giữa ống chân, phía người — lúc sẵn sàng lùi ra.
    const hold0 = c.arm(o, P0.x + dir * 6, P0.y + 9, 15), hold1 = c.arm(o, P1.x + dir * 6, P1.y + 9, 15);
    const ready = c.arm(k, V.x - dir * 16, V.y - 12, BLOOD_TIP55), inV = c.arm(k, V.x - dir * 1.5, V.y, BLOOD_TIP55), out = c.arm(k, V.x - dir * 10, V.y - 6, BLOOD_TIP55);
    // 1. Hai tay tới chân, ống tiêm hiện trong tay gần; đầu cúi nhìn chân.
    t.to(s, { ['bat' + k]: ready.bat, ['cang' + k]: ready.cang, ['bat' + o]: hold0.bat, ['cang' + o]: hold0.cang, dauY: 8, cuoi: 0.5, chum: 0.2, mayL: 0.3, mayR: 0.3, duration: 0.5, ease: 'power2.out' }, 0.05);
    t.set(s, { ['gadget' + k]: 61, ['blood55' + k]: 0 }, 0.1);
    c.look(P0, 0.05, { d: 0.45 });
    // 2. NHẤC CHÂN ra (chân con vật lên theo bàn tay đỡ), kim tới gần.
    t.to(s, { petPaw: 1, ['bat' + o]: hold1.bat, ['cang' + o]: hold1.cang, ['bat' + k]: ready.bat, ['cang' + k]: ready.cang, duration: 0.45, ease: 'sine.inOut' }, 0.6);
    c.look(V, 0.6, { d: 0.45 });
    // 3. KIM VÀO (0,2 s), con vật nhăn mặt khẽ; máu dâng trong ống suốt `hold` giây; tay đỡ giữ yên.
    const I = 1.1, F = I + 0.3, E1 = F + hold;
    t.to(s, { ['bat' + k]: inV.bat, ['cang' + k]: inV.cang, chum: 0.4, duration: 0.2, ease: 'power2.out' }, I);
    t.to(s, { petBlink: 0.55, duration: 0.08 }, I + 0.15).to(s, { petBlink: 0, duration: 0.25 }, I + 0.6);
    t.fromTo(s, { ['blood55' + k]: 0 }, { ['blood55' + k]: 1, duration: hold, ease: 'sine.inOut', immediateRender: false }, F);
    t.to(s, { ['cang' + o]: hold1.cang + dir * 2, duration: hold / 2, ease: 'sine.inOut', yoyo: true, repeat: 1 }, F);
    // 4. RÚT KIM, hạ chân xuống; vuốt lưng hai cái, cười, gật.
    t.to(s, { ['bat' + k]: out.bat, ['cang' + k]: out.cang, chum: 0.1, duration: 0.2, ease: 'power2.out' }, E1);
    t.to(s, { petPaw: 0, ['bat' + o]: hold0.bat, ['cang' + o]: hold0.cang, duration: 0.4, ease: 'sine.inOut' }, E1 + 0.15);
    const end = this._finish55(t, c, E1 + 0.35, E, { stroke: [c.arm(o, S.x + dir * 8, S.y - 1, 15), c.arm(o, S.x - dir * 8, S.y + 1, 15)] });
    this._khep(t, 0.5, end, c.keep);
    return t;
  }

  /**
   * CHO UỐNG THUỐC NƯỚC bằng XI LANH: quay nghiêng về con vật `target`; tay xa đỡ dưới CẰM và nâng nhẹ đầu nó, tay gần đưa xi lanh (hiện trong tay,
   * đầy thuốc hồng) vào KHOÉ MIỆNG phía người, đẩy pít-tông chậm suốt `hold` giây — thuốc vơi dần —, rút ra; con vật LIẾM MÉP hai lần. Hạ cằm, vuốt
   * cằm, cười.
   */
  oralSyringe(target = null, { hold = 1.2 } = {}) {
    this._hold55('oralSyringe', hold, 0.6, 4);
    const t = this.tl(), s = this.s, c = this._care38(t, target, 'oralSyringe'), { k, o, dir } = c;
    const C0 = c.spot('chin'), C1 = c.spot('chin', 'petChin', 0.6), M = c.pet ? c.spot('mouth42f', 'petChin', 0.6) : { x: C1.x, y: C1.y - 8 }, E = c.spot('eye');
    // Khoé miệng phía người: mép miệng lệch về phía người (`mouth42f` lệch theo `side` — ở đây phía người đứng).
    const hold0 = c.arm(o, C0.x, C0.y + 8, 16), hold1 = c.arm(o, C1.x, C1.y + 8, 16);
    const ready = c.arm(k, M.x - dir * 18, M.y - 6, ORAL_TIP55), inM = c.arm(k, M.x - dir * 2, M.y, ORAL_TIP55), back = c.arm(k, M.x - dir * 14, M.y - 4, ORAL_TIP55);
    // 1. Tay xa dưới cằm, xi lanh đầy thuốc hiện trong tay gần.
    t.to(s, { ['bat' + k]: ready.bat, ['cang' + k]: ready.cang, ['bat' + o]: hold0.bat, ['cang' + o]: hold0.cang, dauY: 8, cuoi: 0.6, chum: 0.15, mayL: 0.3, mayR: 0.3, duration: 0.5, ease: 'power2.out' }, 0.05);
    t.set(s, { ['gadget' + k]: 62, ['dose55' + k]: 1 }, 0.1);
    c.look(M, 0.05, { d: 0.45 });
    // 2. NÂNG CẰM nhẹ, vòi xi lanh vào khoé miệng.
    t.to(s, { petChin: 0.6, ['bat' + o]: hold1.bat, ['cang' + o]: hold1.cang, duration: 0.4, ease: 'sine.inOut' }, 0.55);
    t.to(s, { ['bat' + k]: inM.bat, ['cang' + k]: inM.cang, duration: 0.35, ease: 'power2.out' }, 0.75);
    // 3. ĐẨY THUỐC: thuốc vơi dần trong `hold` giây.
    const P = 1.15, E1 = P + hold;
    t.fromTo(s, { ['dose55' + k]: 1 }, { ['dose55' + k]: 0, duration: hold, ease: 'none', immediateRender: false }, P);
    t.to(s, { chum: 0.35, duration: 0.2 }, P);
    // 4. Rút ra, hạ cằm; con vật LIẾM MÉP hai lần.
    t.to(s, { ['bat' + k]: back.bat, ['cang' + k]: back.cang, chum: 0, duration: 0.25, ease: 'power2.out' }, E1 + 0.05);
    t.to(s, { petChin: 0, ['bat' + o]: hold0.bat, ['cang' + o]: hold0.cang, duration: 0.35, ease: 'sine.inOut' }, E1 + 0.2);
    for (let i = 0; i < 2; i++) t.to(s, { petLick55: 1, duration: 0.16, ease: 'sine.out' }, E1 + 0.35 + i * 0.45).to(s, { petLick55: 0, duration: 0.2, ease: 'sine.in' }, E1 + 0.55 + i * 0.45);
    const end = this._finish55(t, c, E1 + 0.4, E);
    for (let i = 0; i < 2; i++) {
      t.to(s, { ['bat' + o]: hold0.bat + 3, ['cang' + o]: hold0.cang - 5, duration: 0.18, ease: 'sine.inOut' }, E1 + 0.6 + i * 0.36)
       .to(s, { ['bat' + o]: hold0.bat, ['cang' + o]: hold0.cang, duration: 0.18, ease: 'sine.inOut' }, E1 + 0.78 + i * 0.36);
    }
    this._khep(t, 0.5, Math.max(end, E1 + 1.5), { ...c.keep, ['dose55' + k]: 0 });
    return t;
  }

  /**
   * NHỎ GÁY trị ve rận (spot-on): quay nghiêng về con vật `target`; tay xa RẼ LÔNG ở gáy (hai ngón tách lông ra hai bên), tay gần cầm tuýp thuốc (hiện
   * trong tay) chúc thẳng xuống ngay trên chỗ rẽ, bóp — ba giọt vàng rơi xuống da, tuýp dời dọc gáy giữa các giọt — trong `hold` giây. Một VỆT THUỐC
   * bóng ướt CÒN LẠI trên gáy con vật. Cất tuýp, vuốt lưng, cười.
   */
  spotOn(target = null, { hold = 1.2 } = {}) {
    this._hold55('spotOn', hold, 0.6, 4);
    const t = this.tl(), s = this.s, c = this._care38(t, target, 'spotOn'), { k, o, dir } = c;
    const Sc = c.spot('scruff'), B = c.spot('back'), H = c.spot('crown'), E = c.spot('eye'), fwd = H.x >= Sc.x ? 1 : -1;
    const at = (u) => ({ x: Sc.x - fwd * (18 + 10 * u), y: Sc.y + 3 + 2 * u });      // gáy → giữa hai bả vai: tuýp không qua trước mặt
    // Tay xa: ngón ở ngay sau chỗ nhỏ (phía lưng), rẽ lông qua lại; tuýp chúc xuống trên chỗ rẽ.
    const part = [0, 1].map((n) => c.arm(o, Sc.x - fwd * (30 + n * 3), Sc.y + 4 - n, 14));
    const over = (u, lift = 0) => c.armDown(k, at(u).x, at(u).y - DROP_GAP55 - lift, PIPETTE_TIP55);
    let spun = +s['gadgetTurn' + k] || 0;
    const turnTo = (spin) => (spun += chuanHoaGoc(spin - spun));
    const go = (p, when, d) => t.to(s, { ['bat' + k]: p.bat, ['cang' + k]: p.cang, ['gadgetTurn' + k]: turnTo(p.spin), duration: d, ease: 'sine.inOut' }, when);
    // 1. Tuýp hiện trong tay gần, giơ trên gáy; tay xa tới gáy.
    const ready = over(0, 10);
    go(ready, 0.05, 0.5);
    t.to(s, { ['bat' + o]: part[0].bat, ['cang' + o]: part[0].cang, dauY: 8, cuoi: 0.55, chum: 0.15, mayL: 0.3, mayR: 0.3, duration: 0.5, ease: 'power2.out' }, 0.05);
    t.set(s, { ['gadget' + k]: 63, ['drop55' + k]: 0, ['tay' + o]: 'xoe' }, 0.1);
    c.look(at(0.5), 0.05, { d: 0.45 });
    // 2. RẼ LÔNG: tay xa qua lại hai nhịp.
    for (let i = 0; i < 2; i++) t.to(s, { ['bat' + o]: part[1].bat, ['cang' + o]: part[1].cang, duration: 0.14, ease: 'sine.inOut', yoyo: true, repeat: 1 }, 0.55 + i * 0.3);
    // 3. BÓP TUÝP: ba giọt, tuýp dời dọc gáy giữa các giọt; vệt thuốc hiện dần.
    const D0 = 1.15, n = 3, per = Math.max(0.55, hold / n);
    for (let i = 0; i < n; i++) {
      const a = D0 + i * per, u = n > 1 ? i / (n - 1) : 0;
      go(over(u), a, 0.18);
      t.to(s, { ['drop55' + k]: 0.1, duration: 0.15, ease: 'sine.out' }, a + 0.12);
      t.to(s, { ['drop55' + k]: 1, duration: 0.18, ease: 'power2.in' }, a + 0.3);
      t.set(s, { ['drop55' + k]: 0 }, a + 0.49);
    }
    t.fromTo(s, { petSpot55: 0 }, { petSpot55: 1, duration: n * per - 0.2, ease: 'none', immediateRender: false }, D0 + 0.45);
    const E1 = D0 + n * per;
    go(over(1, 10), E1, 0.22);
    const end = this._finish55(t, c, E1 + 0.25, E, { stroke: [c.arm(o, B.x + dir * 6, B.y - 1, 15), c.arm(o, B.x - dir * 8, B.y + 1, 15)] });
    this._khep(t, 0.5, end, { ...c.keep, ...(c.pet ? { petSpot55: 1 } : { petSpot55: 0 }) });
    return t;
  }

  // Rọ mõm: con vật được đeo / tháo (thỏ không có rọ mõm).
  _muzzleFor55(target, name) {
    const pet = this._petOf(target);
    if (target && typeof target === 'object' && (target.el || target.rig) && !pet) throw new Error(`[character] ${name}(pet): the target must be a pet rig (createPet(...).rig) or set.target(person, pet)`);
    if (pet && pet.nv && pet.nv.loai === 'rabbit') throw new Error(`[character] ${name}: a rabbit does not wear a muzzle (dogs and cats only)`);
    if (pet) this._careFor(pet, 'petMuzzle55', name);
    return pet;
  }

  /**
   * ĐEO RỌ MÕM: quay nghiêng về con vật `target`; giơ cái rọ mõm (giỏ lưới, hiện trong tay gần) ra trước mõm nó, tay xa đặt lên ĐỈNH ĐẦU giữ yên;
   * luồn rọ vào mõm — rọ chuyển sang con vật ĐÚNG chỗ ấy —, tay xa vòng quai ra sau đầu, cài (hai nhịp ấn), thả tay, vuốt đầu, gật. Rọ mõm CÒN LẠI
   * trên con vật (như `wear('muzzle')`) tới `removeMuzzle`. Chó và mèo.
   */
  putMuzzle(target = null) {
    const pet = this._muzzleFor55(target, 'putMuzzle');
    if (pet) pet.muzzleAsked55 = true;
    const t = this.tl(), s = this.s, c = this._care38(t, target, 'putMuzzle'), { k, o, dir } = c;
    const M = c.pet ? c.spot('mouth42f', null, 1) : c.spot('chin'), mouth = { x: c.pet ? M.x : M.x, y: c.pet ? M.y - 2 : M.y - 8 }, Hd = c.spot('crown'), Ear = c.spot('ear'), E = c.spot('eye');
    const fwd = mouth.x >= Hd.x ? 1 : -1;
    const ahead = c.arm(k, mouth.x + fwd * 16, mouth.y + 4, MUZZLE_AT55), on = c.arm(k, mouth.x, mouth.y, MUZZLE_AT55), clear = c.arm(k, mouth.x + fwd * 22, mouth.y + 26, MUZZLE_AT55);      // thả rọ xong: tay xuống, ra khỏi mặt
    const top = c.arm(o, Hd.x, Hd.y - 2, 14), strap = [c.arm(o, Ear.x - fwd * 9, Ear.y + 7, 14), c.arm(o, Hd.x - fwd * 15, Hd.y + 11, 14)]      // sau tai, gáy: không che mặt;
    // 1. Rọ mõm hiện trong tay gần, giơ trước mõm; tay xa lên đỉnh đầu.
    t.to(s, { ['bat' + k]: ahead.bat, ['cang' + k]: ahead.cang, ['bat' + o]: top.bat, ['cang' + o]: top.cang, dauY: 8, cuoi: 0.55, chum: 0.15, mayL: 0.35, mayR: 0.35, duration: 0.55, ease: 'power2.out' }, 0.05);
    t.set(s, { ['gadget' + k]: 64, ['tay' + o]: 'xoe', petUnmuzzle55: 0 }, 0.1);
    c.look(mouth, 0.05, { d: 0.45 });
    // 2. LUỒN vào mõm (0,4 s) — rọ chuyển sang con vật.
    t.to(s, { ['bat' + k]: on.bat, ['cang' + k]: on.cang, duration: 0.4, ease: 'sine.inOut' }, 0.75);
    t.set(s, { petMuzzle55: 1, ['gadget' + k]: 0, ['tay' + k]: 'xoe' }, 1.17);
    // 3. Vòng quai ra sau đầu (tay xa), cài: hai nhịp ấn.
    t.to(s, { ['bat' + o]: strap[0].bat, ['cang' + o]: strap[0].cang, duration: 0.3, ease: 'sine.inOut' }, 1.2);
    t.to(s, { ['bat' + o]: strap[1].bat, ['cang' + o]: strap[1].cang, duration: 0.3, ease: 'sine.inOut' }, 1.5);
    t.to(s, { ['cang' + o]: strap[1].cang + 4, duration: 0.12, ease: 'sine.inOut', yoyo: true, repeat: 3 }, 1.82);
    t.to(s, { ['bat' + k]: clear.bat, ['cang' + k]: clear.cang, duration: 0.22, ease: 'power2.out' }, 1.19);
    if (c.pet) { t.to(s, { petShake: 0.35, duration: 0.12, ease: 'sine.inOut' }, 2.35).to(s, { petShake: -0.25, duration: 0.12 }, 2.47).to(s, { petShake: 0, duration: 0.14 }, 2.59); }
    const end = this._finish55(t, c, 2.35, E);
    this._khep(t, 0.5, end, { ...c.keep, ...(pet ? { petMuzzle55: 1, petUnmuzzle55: 0 } : { petMuzzle55: 0 }) });
    return t;
  }

  /**
   * THÁO RỌ MÕM: tay xa mở khoá quai sau đầu, tay gần nắm rọ ở mõm và kéo nó ra phía trước — rọ rời con vật sang tay —, con vật lắc đầu, liếm mép;
   * cất rọ, cười. Con vật phải đang đeo rọ (`putMuzzle` trước, hay `wear('muzzle')`).
   */
  removeMuzzle(target = null) {
    const pet = this._muzzleFor55(target, 'removeMuzzle');
    if (pet && !(pet.wearing.has('muzzle') || pet.muzzleAsked55 || pet.muzzleLevel55() > 0.5)) throw new Error('[character] removeMuzzle: the pet is not wearing a muzzle — putMuzzle(pet) first, or createPet({ wear: ["muzzle"] })');
    const t = this.tl(), s = this.s, c = this._care38(t, target, 'removeMuzzle'), { k, o, dir } = c;
    const M = c.pet ? c.spot('mouth42f', null, 1) : c.spot('chin'), mouth = { x: M.x, y: c.pet ? M.y - 2 : M.y - 8 }, Hd = c.spot('crown'), E = c.spot('eye');
    const fwd = mouth.x >= Hd.x ? 1 : -1;
    const on = c.arm(k, mouth.x, mouth.y, MUZZLE_AT55), away = c.arm(k, mouth.x + fwd * 22, mouth.y + 26, MUZZLE_AT55), buckle = c.arm(o, Hd.x - fwd * 15, Hd.y + 11, 14), lift = c.arm(o, Hd.x - fwd * 26, Hd.y + 20, 14);
    // 1. Tay xa tới khoá sau đầu, mở (hai nhịp); tay gần tới rọ ở mõm.
    t.to(s, { ['bat' + o]: buckle.bat, ['cang' + o]: buckle.cang, ['bat' + k]: on.bat, ['cang' + k]: on.cang, dauY: 8, cuoi: 0.55, chum: 0.15, mayL: 0.35, mayR: 0.35, duration: 0.55, ease: 'power2.out' }, 0.05);
    t.set(s, { ['tay' + o]: 'xoe', ['tay' + k]: 'nam' }, 0.1);
    c.look(mouth, 0.05, { d: 0.45 });
    t.to(s, { ['cang' + o]: buckle.cang + 4, duration: 0.12, ease: 'sine.inOut', yoyo: true, repeat: 3 }, 0.62);
    t.to(s, { ['bat' + o]: lift.bat, ['cang' + o]: lift.cang, duration: 0.25, ease: 'sine.out' }, 1.1);
    // 2. Rọ rời con vật sang tay gần, kéo ra phía trước.
    t.set(s, { petMuzzle55: 0, petUnmuzzle55: c.pet ? 1 : 0, ['gadget' + k]: 64 }, 1.2);
    t.to(s, { ['bat' + k]: away.bat, ['cang' + k]: away.cang, duration: 0.25, ease: 'power2.out' }, 1.2);
    // 3. Con vật lắc đầu, liếm mép.
    if (c.pet) {
      for (let i = 0; i < 6; i++) t.to(s, { petShake: (i % 2 ? -1 : 1) * (0.8 - i / 10), duration: 0.1, ease: 'sine.inOut' }, 1.7 + i * 0.1);
      t.to(s, { petShake: 0, duration: 0.12 }, 2.3);
      t.to(s, { petLick55: 1, duration: 0.16, ease: 'sine.out' }, 2.45).to(s, { petLick55: 0, duration: 0.2, ease: 'sine.in' }, 2.65);
    }
    const end = this._finish55(t, c, 1.75, E);
    this._khep(t, 0.5, Math.max(end, 2.9), { ...c.keep, petMuzzle55: 0, petUnmuzzle55: c.pet ? 1 : 0 });
    return t;
  }

  /**
   * TEST NHANH (Parvo, Care… — khay test chung chung): lấy KHAY TEST ra (tay chưa có thì rig tự cho một khay — đang cất), đưa lên trước ngực, phóng to;
   * tay kia cầm ỐNG NHỎ GIỌT nhỏ HAI GIỌT mẫu vào ô mẫu; mẫu thấm dọc cửa sổ đọc, CHỜ `hold` giây (nhìn khay, liếc đồng hồ đeo tay không có — chỉ
   * chờ); VẠCH C hiện, và VẠCH T nếu `result: 'pos'`; giơ khay về phía người xem / người nghe `to`, nhìn họ: âm tính — cười, gật; dương tính — mặt
   * lo, mím môi. Cất khay. Không có chữ kết luận trên hình: chỉ hai vạch.
   */
  rapidTest(to = null, { result = 'neg', hold = 2 } = {}) {
    if (!TEST_RESULTS55.includes(result)) throw new Error(`[character] rapidTest: result must be 'neg' (one line, C) or 'pos' (two lines, C and T), got ${JSON.stringify(result)}`);
    this._hold55('rapidTest', hold, 1, 6);
    const s = this.s, N = this.NGHI, cT = this.nv.coThan || 1;
    if (s.om >= 0.5) throw new Error('[character] rapidTest: the character is carrying a pet — putDown() first (one hand holds the test, the other the dropper)');
    if (to && to.live) to = to.live;
    // Tay cầm khay: tay đang có khay, không thì tay rảnh (phải trước) — rig cho nó một khay (đang cất).
    let k = ['R', 'L'].find((h) => this.holds[h] && this.el['item' + h] && this.el['item' + h].querySelector('[data-test55]')) || null;
    if (!k) {
      k = !this.holds.R ? 'R' : !this.holds.L ? 'L' : null;
      if (!k) throw new Error('[character] rapidTest: both hands already hold something — put an item away (hideItem) or give the character items: { R: "testKit" }');
      const s0 = this.s, keepArms = Object.fromEntries(['batL', 'cangL', 'tayL', 'batR', 'cangR', 'tayR', 'itemL', 'itemR'].map((key) => [key, s0[key]]));
      this.setItem(k, (p, colours) => testKit55(colours), { shown: false });
      Object.assign(this.s, keepArms); this.apDung();
    }
    const o = k === 'L' ? 'R' : 'L', m = k === 'L' ? -1 : 1, t = this.tl(), kit = this.el['item' + k].querySelector('[data-test55]');
    if (this.holds[o] && s['item' + o] > 0.5) throw new Error('[character] rapidTest: the other hand holds something — put it away first (hideItem), it holds the dropper');
    const stowed = s['item' + k] <= 0.5, huong = clamp(s.huong, -0.1, 0.1), geo = this._poseGeo({ huong }), sy = this._shoulderY();
    const pk = this._palmTo(k, { x: HONG.x + m * 26 * cT, y: sy + 50 * cT }, geo, true);
    const patch = { huong, ['aim' + k]: 1, ['carry' + k]: 0, ['item' + k]: 1, ['bat' + k]: pk.bat, ['cang' + k]: pk.cang, ['itemZoom' + k]: TEST_ZOOM55, ['itemTilt' + k]: 0 };
    const wellEl = kit.querySelector('[data-spot55="well"]');
    const well = (wellEl && this._deskSpot(patch, wellEl, [+wellEl.getAttribute('cx'), +wellEl.getAttribute('cy')])) || { x: HONG.x + m * 14 * cT, y: sy + 36 * cT };
    // Ống nhỏ giọt chĩa theo cẳng tay: đầu ống ở trên ô mẫu một chút (giọt rơi `5` đơn vị), như ngòi bút của `signForm`.
    const above = { x: well.x, y: well.y - 7 * cT }, dp = this._pointPose54(o, above, geo, DROPPER_TIP55 - 10, patch);
    if (stowed) { t.set(s, { ['tay' + k]: 'nam' }, 0); t.to(s, { ['item' + k]: 1, duration: 0.15 }, 0); }
    this._stage(t, [k, o]);
    t.set(s, { front54: 1, ['test55' + k]: 0, ['testPos55' + k]: result === 'pos' ? 1 : 0 }, 0.05);
    // 1. Khay lên trước ngực, phóng to; ống nhỏ giọt hiện trong tay kia.
    t.to(s, { huong, ['carry' + k]: 0, ['bat' + k]: pk.bat, ['cang' + k]: pk.cang, ['itemZoom' + k]: TEST_ZOOM55, ['itemTilt' + k]: 0, cuoi: 0.4, chum: 0.15, duration: 0.5, ease: 'power2.inOut' }, 0);
    this._lookTo(t, well, 0.1, { d: 0.4, huong });
    t.set(s, { ['gadget' + o]: 65, ['gadgetTurn' + o]: 0, ['tay' + o]: 'nam', ['carry' + o]: 0, ['drop55' + o]: 0 }, 0.3);
    t.to(s, { ['bat' + o]: dp.bat, ['cang' + o]: dp.cang, duration: 0.5, ease: 'power2.out' }, 0.35);
    // 2. HAI GIỌT mẫu vào ô mẫu; mẫu thấm.
    for (let i = 0; i < 2; i++) {
      const a = 1.0 + i * 0.55;
      t.to(s, { ['drop55' + o]: 0.1, duration: 0.15, ease: 'sine.out' }, a);
      t.to(s, { ['drop55' + o]: 1, duration: 0.15, ease: 'power2.in' }, a + 0.25);
      t.set(s, { ['drop55' + o]: 0 }, a + 0.41);
    }
    t.to(s, { ['test55' + k]: 0.2, duration: 0.2 }, 1.3);
    // 3. Cất ống nhỏ giọt (tay kia về hông), CHỜ: mẫu chạy dọc cửa sổ, vạch C, (vạch T); mắt nhìn khay.
    const W = 2.1;
    t.to(s, { ['bat' + o]: N['bat' + o], ['cang' + o]: N['cang' + o], ['aim' + o]: 0, duration: 0.4, ease: 'power2.inOut' }, W);
    t.set(s, { ['gadget' + o]: 0, ['tay' + o]: 'mo' }, W + 0.3);
    t.to(s, { ['test55' + k]: 0.6, duration: hold * 0.55, ease: 'none' }, W);
    t.to(s, { ['test55' + k]: 1, duration: hold * 0.45, ease: 'none' }, W + hold * 0.55);
    t.to(s, { chum: 0.3, mayL: 0.2, mayR: 0.2, duration: 0.3 }, W + 0.3);
    if (hold > 1.5) this._chop(t, W + hold * 0.5);
    // 4. GIƠ KHAY về phía người nghe / người xem, nhìn họ: âm tính — cười, gật; dương tính — lo, mím môi.
    const R = W + hold + 0.1, face = to ? this._lookPoint(to) : null, lift = this._palmTo(k, { x: HONG.x + m * 34 * cT, y: sy + 30 * cT }, geo, true);
    t.to(s, { ['bat' + k]: lift.bat, ['cang' + k]: lift.cang, ['itemZoom' + k]: TEST_ZOOM55 * 1.1, duration: 0.45, ease: 'power2.inOut' }, R);
    if (face) this._lookTo(t, face, R + 0.2, { d: 0.35, huong });
    else t.to(s, { nhinX: 0, nhinY: 0, dau: N.dau, dauY: N.dauY, duration: 0.35 }, R + 0.2);
    if (result === 'neg') {
      t.to(s, { cuoi: 1, mieng: 0.3, mayL: 0.7, mayR: 0.7, chum: 0, duration: 0.3 }, R + 0.3);
      t.to(s, { dauY: 13, duration: 0.2, ease: 'sine.out', yoyo: true, repeat: 1 }, R + 0.75);
    } else {
      t.to(s, { cuoi: -0.4, chum: 0.5, mayL: -0.4, mayR: -0.4, mieng: 0, duration: 0.35 }, R + 0.3);
      t.to(s, { dau: N.dau + m * 3, duration: 0.3, ease: 'sine.inOut', yoyo: true, repeat: 1 }, R + 0.7);
    }
    const end = R + 1.45;
    t.set(s, { front54: 0 }, end + 0.3);
    this._khep(t, 0.5, end, { ['test55' + k]: 1, ['testPos55' + k]: result === 'pos' ? 1 : 0, ...(stowed ? { ['item' + k]: 0 } : {}) });
    return t;
  }
}, {
  keep: ['petSpot55', 'petMuzzle55', 'petUnmuzzle55', 'test55L', 'test55R', 'testPos55L', 'testPos55R'],      // đợt 55: vệt thuốc trên gáy, rọ mõm đeo / đã tháo, vạch trên khay test còn đó
  lists: { DONG_TAC: ['drawBlood', 'oralSyringe', 'spotOn', 'putMuzzle', 'removeMuzzle'], EXCHANGE: ['rapidTest'] },      // đợt 55 — thủ thuật trên con vật; khay test (rig tự cho)
});
