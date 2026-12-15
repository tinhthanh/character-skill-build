// runtime/person/desk58.js — đợt 58: reception and software (after wave 54) — check a customer in by scanning the QR code on their phone
// (`scanCustomerQR`; the customer's part is `showQR`), answer the desk phone (`answerDeskPhone`), take a queue ticket from a kiosk (`takeQueueNumber`),
// stick a label on a medicine bag (`labelMedicine`).
// Methods of `RigSVG`, installed by runtime/rig-svg.js: `this` is the rig, `RigSVG` its class.
//
// ĐỢT 58 — LỄ TÂN & PHẦN MỀM (tiếp đợt 54).
// • MÃ QR TRÊN ĐIỆN THOẠI (`showQR`): màn hình điện thoại đang cầm hiện một mã QR (kênh `qr58L/R` — hình dựng vào mặt trước điện thoại lần đầu dùng),
//   tay cầm đưa ra về phía người quét ở ĐIỂM GẶP giữa hai người (`_meetAngles`, như bắt tay / đưa túi thuốc).
// • QUÉT MÃ CHECK-IN (`scanCustomerQR`): máy quét cầm tay của đợt 50 B (dụng cụ 50: tia đỏ `beam50b`, "bíp" `beep50b`) chĩa vào điện thoại khách đưa ra
//   ở cùng điểm gặp ấy (`_meetAngles(…, out)`), rồi thẻ "✓ Check-in" bật lên phía kia người (thẻ số đo — `readout`).
// • ĐIỆN THOẠI BÀN (`answerDeskPhone`): người này tự vẽ một máy điện thoại bàn trên quầy cạnh mình (hệ gốc, chỗ `this.desk58.phone` — như máy in tự vẽ
//   của đợt 54), chỉ trong lúc nghe: chuông reo (`ring58` — máy rung, các cung âm thanh), ỐNG NGHE (dụng cụ 74) nhấc khỏi giá (`lift58`) lên má, nói /
//   nghe, đặt lại.
// • MÁY LẤY SỐ (`takeQueueNumber`): một cây lấy số thứ tự đứng trên sàn trước mặt (người này tự vẽ, chỗ `this.desk58.kiosk`), ngón trỏ bấm nút đỏ, tờ
//   vé trồi ra khỏi khe (`feed58`), xé — vé (dụng cụ 75, số `num58`) đưa lên xem, rồi cất.
// • DÁN NHÃN TÚI THUỐC (`labelMedicine`): túi thuốc (món `bag` — tay chưa có thì rig tự cho) đưa lên trước ngực, tay kia cầm NHÃN (dụng cụ 76) dán
//   lên mặt túi, miết hai cái; nhãn CÒN LẠI trên túi (kênh `label58L/R` — hình nhãn thêm vào túi lần đầu dán), túi giữ trong tay (sẵn cho `handOverBag`).

import { HONG, KHUNG, DOI_Y, CALL_TILT, clamp, chuanHoaGoc, RAD, mix } from './shared.js';
import { bag } from '../parts.js';

const SCANNER_WINDOW58 = 32;        // = SCANNER_WINDOW50B (runtime/person/shop.js): ô kính máy quét cách cổ tay chừng ấy theo bàn tay
const QR_DROP58 = 0.35;             // điểm gặp: hạ khỏi đường nối hai vai chừng ấy × độ dài tay (đưa túi thuốc: 0,5 — điện thoại cao hơn, ngang ngực)
const SCAN_AT58 = 0.7;              // giây tia đỏ bật (điện thoại của khách đã đưa ra từ 0,55)
const QR_FAR58 = [20, 26];         // showQR bằng tay XA: lòng bàn tay trước ngực, chếch về phía người quét / dưới vai chừng ấy (× coThan)
const QR_CROSS58 = 16;             // máy quét nhắm cao hơn lòng bàn tay ấy chừng ấy (mã QR trên màn hình)
const QR_UP58 = 0.55;               // giây điện thoại khách tới điểm gặp
const HANDSET58 = { ear: 34, mouth: -12 };   // ống nghe (dụng cụ 74): tai nghe / ống nói dọc bàn tay (đơn vị bàn tay)
const RING_BEAT58 = 0.5;            // giây một hồi chuông
const KIOSK58 = { gap: 74, w: 46, h: 58, top: 6, button: 34, slot: 52, feed: 24 };   // cây lấy số: tâm cách giữa người `gap`, đầu máy rộng / cao, đỉnh dưới vai `top`, nút, khe (đơn vị × coThan)
const FINGER58 = 27;                // = FINGER54: đầu ngón trỏ duỗi cách lòng bàn tay chừng ấy đơn vị bàn tay
const TICKET_AT58 = 24;             // giữa tờ vé cách cổ tay chừng ấy theo bàn tay (dụng cụ 75 — vé treo dưới nắm tay, dụng cụ xoay chúc xuống)
const STICKER_AT58 = 18;            // giữa tờ nhãn (dụng cụ 76)
const LABEL_SPOT58 = [0, 18];       // chỗ dán trên túi thuốc (hệ `data-bag` của runtime/parts.js `bag`: giữa thân túi)

// Mã QR (hệ màn hình điện thoại — runtime/parts.js `phone`: màn hình x −5,8…5,8, y −16,5…4,5): nền trắng, ba ô định vị, các ô dữ liệu cố định.
const QR_CELLS58 = [[3, 0], [4, 1], [3, 2], [5, 3], [0, 4], [2, 4], [4, 4], [6, 4], [1, 5], [3, 5], [5, 6], [4, 6], [6, 5], [3, 6]];
const QR58 = (() => {
  const x0 = -4.6, y0 = -10.8, u = 9.2 / 7, f = (v) => v.toFixed(2);
  const finder = (cx, cy) => `<rect x="${f(x0 + cx * u)}" y="${f(y0 + cy * u)}" width="${f(u * 2.6)}" height="${f(u * 2.6)}" fill="none" stroke="#111" stroke-width="${f(u * 0.55)}"/><rect x="${f(x0 + (cx + 0.9) * u)}" y="${f(y0 + (cy + 0.9) * u)}" width="${f(u * 0.8)}" height="${f(u * 0.8)}" fill="#111"/>`;
  return `<g data-qr58="1" style="display:none"><rect x="-5.4" y="-11.6" width="10.8" height="10.8" rx=".8" fill="#ffffff"/>${finder(0, 0)}${finder(4.4, 0)}${finder(0, 4.4)}
      ${QR_CELLS58.map(([cx, cy]) => `<rect x="${f(x0 + cx * u)}" y="${f(y0 + cy * u)}" width="${f(u)}" height="${f(u)}" fill="#111"/>`).join('')}
      <rect x="-5" y="0.4" width="10" height="2.6" rx="1" fill="#2fbf71"/></g>`;
})();

// Dụng cụ (hệ cổ tay: lòng bàn tay ở (0, 10), dụng cụ chĩa theo +y).
const TOOL58 = {
  // Ống nghe: thân cong, tai nghe ở đầu +y (lên tai khi áp má), ống nói ở đầu kia.
  74: `<g data-gadget="74"><path d="M -4 ${HANDSET58.mouth} Q -9 11 -4 ${HANDSET58.ear}" stroke="#2b2f36" stroke-width="7" fill="none" stroke-linecap="round"/>
        <ellipse data-ear58="1" cx="-1.5" cy="${HANDSET58.ear + 1}" rx="7" ry="4.6" fill="#2b2f36" stroke="#15181d" stroke-width="1"/>
        <ellipse cx="-1.5" cy="${HANDSET58.mouth - 1}" rx="6.4" ry="4.4" fill="#2b2f36" stroke="#15181d" stroke-width="1"/></g>`,
  // Vé số thứ tự: tờ giấy trắng, dải màu, chữ "SỐ" và con số lớn (`data-num58`).
  75: `<g data-gadget="75"><g transform="translate(0 ${TICKET_AT58})"><rect x="-12" y="-14" width="24" height="28" rx="1.2" fill="#fffdf6" stroke="#5b6470" stroke-width=".8"/>
        <rect x="-12" y="-14" width="24" height="5.4" fill="#1f8a70"/><text x="0" y="-9.8" font-size="3.6" font-family="sans-serif" font-weight="700" fill="#ffffff" text-anchor="middle">SỐ THỨ TỰ</text>
        <text data-num58="1" x="0" y="6" font-size="13" font-family="sans-serif" font-weight="800" fill="#1d2128" text-anchor="middle">1</text>
        <path d="M -8 10 h 16" stroke="#9aa3ad" stroke-width=".8"/></g></g>`,
  // Nhãn dán: tờ nhãn trắng, viền xanh, ba dòng chữ.
  76: `<g data-gadget="76"><g transform="translate(0 ${STICKER_AT58})"><rect x="-7.5" y="-5.5" width="15" height="11" rx="1.2" fill="#ffffff" stroke="#3a6ea5" stroke-width=".9"/>
        <path d="M -5 -2.5 h 10 M -5 0.3 h 7 M -5 3 h 9" stroke="#3a6ea5" stroke-width="1" stroke-linecap="round"/></g></g>`,
};
const TOOL_AT58 = { 74: HANDSET58.ear, 75: TICKET_AT58, 76: STICKER_AT58 };
// Nhãn trên túi thuốc (hệ `data-bag`): che dấu cộng giữa thân túi.
const LABEL58 = `<g data-label58="1" style="display:none"><rect x="-12" y="${LABEL_SPOT58[1] - 8}" width="24" height="16" rx="1.4" fill="#ffffff" stroke="#3a6ea5" stroke-width="1"/>
      <path d="M -9 ${LABEL_SPOT58[1] - 4} h 18 M -9 ${LABEL_SPOT58[1]} h 12 M -9 ${LABEL_SPOT58[1] + 4} h 15" stroke="#3a6ea5" stroke-width="1.3" stroke-linecap="round"/></g>`;

// Máy điện thoại bàn (đáy giữa ở (0, 0), cao chừng 20): thân, bàn phím, giá ống nghe; ống nghe nằm trên giá (`data-cradle58`), các cung chuông.
const DESK_PHONE58 = `<g data-deskphone58="1"><rect x="-26" y="-2" width="52" height="3.4" rx="1.6" fill="#9aa3ad" opacity=".45"/>
      <path d="M -22 0 L -18 -16 Q -17 -19 -13 -19 H 13 Q 17 -19 18 -16 L 22 0 Z" fill="#e9edf2" stroke="#5b6470" stroke-width="1.2" stroke-linejoin="round"/>
      <rect x="-9" y="-15" width="18" height="11" rx="1.4" fill="#cfd6de" stroke="#5b6470" stroke-width=".7"/>
      ${[0, 1, 2].map((r) => [0, 1, 2].map((q) => `<circle cx="${-5 + q * 5}" cy="${-12.6 + r * 3.2}" r="1.1" fill="#5b6470"/>`).join('')).join('')}
      <g data-cradle58="1"><path d="M -19 -21 Q 0 -27 19 -21" stroke="#2b2f36" stroke-width="5.4" fill="none" stroke-linecap="round"/>
        <ellipse cx="-18" cy="-20" rx="4.6" ry="3.6" fill="#2b2f36"/><ellipse cx="18" cy="-20" rx="4.6" ry="3.6" fill="#2b2f36"/></g>
      <g data-bell58="1"><path d="M -27 -26 q -5 6 0 12 M -32 -29 q -7 9 0 18 M 27 -26 q 5 6 0 12 M 32 -29 q 7 9 0 18" stroke="#f2b134" stroke-width="1.8" fill="none" stroke-linecap="round"/></g></g>`;

export default (RigSVG) => mix(RigSVG, class {
  // ── VẼ (gọi trong `_drawHeldItems`): dụng cụ 74–76 (dựng lần đầu dùng), mã QR trên điện thoại, nhãn trên túi thuốc; điện thoại bàn, cây lấy số.
  _drawDesk58() {
    const e = this.el, s = this.s, f = (v) => v.toFixed(2);
    for (const side of ['L', 'R']) {
      const box = e['gadget' + side], kind = Math.round(s['gadget' + side]);
      if (box && kind >= 74 && kind <= 76) {
        let tool = [...box.children].find((child) => +child.getAttribute('data-gadget') === kind);
        if (!tool) { box.insertAdjacentHTML('beforeend', TOOL58[kind]); tool = box.lastElementChild; }
        tool.style.display = '';
        if (kind === 75) { const n = String(clamp(Math.round(+s.num58 || 1), 1, 999)), el = tool.querySelector('[data-num58]'); if (el.textContent !== n) el.textContent = n; }
      }
      const item = this.holds[side] && e['item' + side];
      if (!item) continue;
      // Mã QR: dựng vào mặt trước của điện thoại lần đầu cần.
      const qr = clamp(+s['qr58' + side] || 0, 0, 1);
      let code = item.querySelector('[data-qr58]');
      if (!code && qr > 0.001) {
        const screen = item.querySelector('[data-front] rect');
        if (screen) { screen.parentNode.insertAdjacentHTML('beforeend', QR58); code = screen.parentNode.querySelector('[data-qr58]'); }
      }
      if (code && (code.style.display === 'none') === qr > 0.5) code.style.display = qr > 0.5 ? '' : 'none';
      // Nhãn trên túi thuốc.
      const label = clamp(+s['label58' + side] || 0, 0, 1), bagEl = item.querySelector('[data-bag]');
      let tag = bagEl && bagEl.querySelector('[data-label58]');
      if (bagEl && !tag && label > 0.001) { bagEl.insertAdjacentHTML('beforeend', LABEL58); tag = bagEl.querySelector('[data-label58]'); }
      if (tag && (tag.style.display === 'none') === label > 0.5) tag.style.display = label > 0.5 ? '' : 'none';
    }
    // ĐIỆN THOẠI BÀN và CÂY LẤY SỐ (hệ gốc của SVG, chỗ `this.desk58`).
    const p = this.desk58, base = clamp(+s.phone58 || 0, 0, 1), kiosk = clamp(+s.kiosk58 || 0, 0, 1);
    let layer = e.desk58;
    if (!layer && p && (base > 0.001 || kiosk > 0.001) && e.readout && e.readout.parentNode) {
      e.readout.parentNode.insertAdjacentHTML('beforeend', `<g data-desk58="1" data-in-frame><g data-phonewrap58="1">${DESK_PHONE58}</g><g data-kioskwrap58="1"></g></g>`);
      layer = e.desk58 = e.readout.parentNode.lastElementChild;
    }
    if (!layer) return;
    if (!p || (base <= 0.001 && kiosk <= 0.001)) { if (layer.style.display !== 'none') layer.style.display = 'none'; return; }
    layer.style.display = '';
    const [phoneWrap, kioskWrap] = layer.children, P = p.phone, K = p.kiosk;
    phoneWrap.style.display = P && base > 0.01 ? '' : 'none';
    if (P && base > 0.01) {
      const ring = clamp(+s.ring58 || 0, 0, 1);
      phoneWrap.setAttribute('transform', `translate(${f(P.x)} ${f(P.y)}) scale(${f(P.c)}) rotate(${f(ring * 4 * Math.sin((+s.ring58t || 0) * 40))})`);
      phoneWrap.setAttribute('opacity', f(Math.min(1, base * 1.5)));
      const cradle = phoneWrap.querySelector('[data-cradle58]'), bell = phoneWrap.querySelector('[data-bell58]');
      const lifted = (+s.lift58 || 0) >= 0.5, ringing = ring > 0.3;
      if ((cradle.style.display === 'none') !== lifted) cradle.style.display = lifted ? 'none' : '';
      if ((bell.style.display === 'none') === ringing) bell.style.display = ringing ? '' : 'none';
    }
    kioskWrap.style.display = K && kiosk > 0.01 ? '' : 'none';
    if (K && kiosk > 0.01) {
      const c = K.c, w = KIOSK58.w * c, h = KIOSK58.h * c, x0 = K.x - w / 2, top = K.top, foot = K.floor;
      if (kioskWrap.getAttribute('data-for') !== `${f(K.x)},${f(top)},${f(foot)},${f(c)},${K.dir}`) {
        const bx = K.x - K.dir * KIOSK58.w * 0.22 * c, by = top + KIOSK58.button * c;
        kioskWrap.innerHTML = `<rect x="${f(K.x - 3.4 * c)}" y="${f(top + h)}" width="${f(6.8 * c)}" height="${f(foot - top - h)}" fill="#8a96a3" stroke="#4f5a66" stroke-width="1"/>
          <ellipse cx="${f(K.x)}" cy="${f(foot)}" rx="${f(16 * c)}" ry="${f(3.6 * c)}" fill="#6b7682" stroke="#4f5a66" stroke-width="1"/>
          <rect x="${f(x0)}" y="${f(top)}" width="${f(w)}" height="${f(h)}" rx="${f(5 * c)}" fill="#1f8a70" stroke="#145a49" stroke-width="1.3"/>
          <rect x="${f(x0 + 5 * c)}" y="${f(top + 5 * c)}" width="${f(w - 10 * c)}" height="${f(17 * c)}" rx="${f(2 * c)}" fill="#e8f6f1" stroke="#145a49" stroke-width=".8"/>
          <text x="${f(K.x)}" y="${f(top + 11.5 * c)}" font-size="${f(5 * c)}" font-family="sans-serif" font-weight="700" fill="#145a49" text-anchor="middle">LẤY SỐ</text>
          <text x="${f(K.x)}" y="${f(top + 18.5 * c)}" font-size="${f(4.2 * c)}" font-family="sans-serif" fill="#145a49" text-anchor="middle">THỨ TỰ</text>
          <circle data-button58="1" cx="${f(bx)}" cy="${f(by)}" r="${f(5.4 * c)}" fill="#e53935" stroke="#8e1c1a" stroke-width="1.1"/>
          <rect x="${f(K.x - 9 * c)}" y="${f(top + KIOSK58.slot * c - 1.5 * c)}" width="${f(18 * c)}" height="${f(3 * c)}" rx="${f(1.2 * c)}" fill="#0f3b30"/>
          <g data-strip58="1"><rect data-paper58="1" fill="#fffdf6" stroke="#5b6470" stroke-width=".8"/></g>`;
        kioskWrap.setAttribute('data-for', `${f(K.x)},${f(top)},${f(foot)},${f(c)},${K.dir}`);
      }
      kioskWrap.setAttribute('opacity', f(Math.min(1, kiosk * 1.5)));
      const strip = kioskWrap.querySelector('[data-strip58]'), L = KIOSK58.feed * c * clamp(+s.feed58 || 0, 0, 1);
      strip.style.display = L > 0.5 ? '' : 'none';
      if (L > 0.5) {
        const paper = strip.firstElementChild, y = top + KIOSK58.slot * c;
        paper.setAttribute('x', f(K.x - 7.5 * c)); paper.setAttribute('y', f(y)); paper.setAttribute('width', f(15 * c)); paper.setAttribute('height', f(L));
      }
    }
  }

  /** Số đo (đợt 58 — tools/check.html, tools/acting_check.py qua `set.careProbe()` → `c58`). */
  desk58Probe() {
    const e = this.el, s = this.s;
    const at = (el, x, y) => { const m = el && el.getScreenCTM && el.getScreenCTM(); if (!m) return null; const q = new DOMPoint(x, y).matrixTransform(m); return { x: q.x, y: q.y, px: true }; };
    const on = (el) => (el && el.style.display !== 'none' && (!el.parentNode || el.parentNode.style.display !== 'none') ? el : null);
    const tool = (k, kind) => (Math.round(s['gadget' + k]) === kind && e['gadget' + k] ? [...e['gadget' + k].children].find((child) => +child.getAttribute('data-gadget') === kind) || null : null);
    const held = (k) => (this.holds[k] && s['item' + k] > 0.5 ? e['item' + k] : null);
    const qrSide = ['L', 'R'].find((k) => held(k) && on(held(k).querySelector('[data-qr58]'))) || null;
    const scanSide = ['L', 'R'].find((k) => tool(k, 50)) || null, scanner = scanSide ? tool(scanSide, 50) : null, beam = scanSide ? Math.max(0, +s['beam50b' + scanSide] || 0) : 0;
    const handSide = ['L', 'R'].find((k) => tool(k, 74)) || null, ticketSide = ['L', 'R'].find((k) => tool(k, 75)) || null, stickerSide = ['L', 'R'].find((k) => tool(k, 76)) || null;
    const bagSide = ['L', 'R'].find((k) => held(k) && held(k).querySelector('[data-bag]')) || null, bagEl = bagSide ? held(bagSide).querySelector('[data-bag]') : null;
    const layer = e.desk58 && e.desk58.style.display !== 'none' ? e.desk58 : null, phoneWrap = layer && on(layer.children[0]), kioskWrap = layer && on(layer.children[1]);
    return { qr: qrSide ? held(qrSide).querySelector('[data-qr58]') : null, qrSide, phone: qrSide ? held(qrSide).querySelector('[data-front] rect') : null,
             scanner, beamEnd: scanner && beam > 0.5 ? at(scanner, 0, SCANNER_WINDOW58 + 1.4 + beam) : null, beep: +clamp(+s.beep50b || 0, 0, 1).toFixed(3),
             base: phoneWrap ? phoneWrap.querySelector('[data-deskphone58]') : null, cradle: phoneWrap ? on(phoneWrap.querySelector('[data-cradle58]')) : null,
             bell: phoneWrap ? on(phoneWrap.querySelector('[data-bell58]')) : null, handset: handSide ? tool(handSide, 74) : null,
             ear: handSide ? at(tool(handSide, 74), 0, HANDSET58.ear) : null, head: e.dau || null, ring: +clamp(+s.ring58 || 0, 0, 1).toFixed(3), lift: +clamp(+s.lift58 || 0, 0, 1).toFixed(3),
             kiosk: kioskWrap, button: kioskWrap ? kioskWrap.querySelector('[data-button58]') : null, strip: kioskWrap ? on(kioskWrap.querySelector('[data-strip58]')) : null,
             ticket: ticketSide ? tool(ticketSide, 75) : null, number: Math.round(+s.num58 || 0), finger: ['L', 'R'].map((k) => (s['tay' + k] === 'chi' ? at(e['coTay' + k], 0, 10 + FINGER58) : null)).find(Boolean) || null,
             bag: bagEl, label: bagEl ? on(bagEl.querySelector('[data-label58]')) : null, sticker: stickerSide ? tool(stickerSide, 76) : null,
             stickerAt: stickerSide ? at(tool(stickerSide, 76), 0, STICKER_AT58) : null };
  }

  // Lòng bàn tay XA cầm điện thoại (showQR bằng tay xa): trước ngực, chếch về phía người quét `dir` (hệ `_aimOf`).
  _qrPalm58(dir) { const c = this.nv.coThan || 1; return { x: HONG.x + dir * QR_FAR58[0] * c, y: this._shoulderY() + QR_FAR58[1] * c }; }

  // Điểm `p` trong hệ `_aimOf` của người kia (`anchor`: rig / mỏ neo — chỗ đứng lượt này) → hệ của mình (như `_meetAngles`).
  _fromGuest58(anchor, p) {
    const target = anchor.live || anchor, sv = this.svg.getBoundingClientRect(), unit = Math.min(sv.width / KHUNG.w, sv.height / KHUNG.h) || 1;
    const ts = target.svg.getBoundingClientRect(), tu = Math.min(ts.width / KHUNG.w, ts.height / KHUNG.h) || unit;
    const ox = sv.left + (sv.width - KHUNG.w * unit) / 2, oy = sv.top + (sv.height - KHUNG.h * unit) / 2, toy = ts.top + (ts.height - KHUNG.h * tu) / 2;
    const X = anchor.centerX() + (p.x - KHUNG.w / 2) * tu, Y = toy + (p.y + (target.s.y || 0) + DOI_Y) * tu;
    return { x: (X - ox) / unit - (this.s.x || 0), y: (Y - oy) / unit - (this.s.y || 0) - DOI_Y };
  }

  // Điện thoại đang cầm (hiện hay cất) — tay `side`, hay tay có điện thoại.
  _phone58(side = 'auto') {
    const has = (k) => this.holds[k] && this.el['item' + k] && this.el['item' + k].querySelector('[data-front] rect') && this.el['item' + k].querySelector('[data-back]');
    if (side === 'L' || side === 'R') return has(side) ? side : null;
    return ['R', 'L'].find((k) => has(k) && this.s['item' + k] > 0.5) || ['R', 'L'].find((k) => has(k)) || null;
  }

  // Người kia (rig hay mỏ neo của conversation), hay null.
  _person58(target, name, what) {
    if (target === null || target === undefined) return null;
    const live = target.live || target;
    if (!(live instanceof RigSVG) || live === this) throw new Error(`[character] ${name}(${what}): ${what} must be another person (a rig) — or leave it out`);
    return target;
  }

  /**
   * CHO XEM MÃ QR trên điện thoại để quét (phần của khách trong `scanCustomerQR`): màn hình điện thoại đang cầm hiện một mã QR, tay cầm đưa ra về
   * phía người quét `to` (rig — hay bỏ trống: giơ ra trước) ở điểm gặp giữa hai người, giữ `hold` giây (0,6…6), mắt nhìn người ấy, rồi rút về. Đang
   * cất điện thoại (`itemsHidden`) thì lấy ra rồi cất lại.
   */
  showQR(to = null, { hold = 1.6, side = 'auto' } = {}) {
    if (!(Number.isFinite(hold) && hold >= 0.6 && hold <= 6)) throw new Error(`[character] showQR: hold must be 0.6…6 seconds, got ${JSON.stringify(hold)}`);
    if (side !== 'auto' && side !== 'L' && side !== 'R') throw new Error(`[character] showQR: side must be 'auto', 'L' or 'R' (the hand with the phone), got ${JSON.stringify(side)}`);
    const s = this.s, N = this.NGHI;
    if (s.om >= 0.5) throw new Error('[character] showQR: the character is carrying a pet — putDown() first');
    const other = this._person58(to, 'showQR', 'to'), k = this._phone58(side);
    if (!k) throw new Error('[character] showQR: the character is not holding a phone' + (side === 'auto' ? '' : ` in hand ${side}`) + ' — give it one: createCharacter(host, { id, items: { R: "phone" } }) (itemsHidden: true keeps it put away until then)');
    const t = this.tl(), stowed = s['item' + k] <= 0.5, dir = this._towards(other, k), m = k === 'L' ? -1 : 1, own = (k === 'R') === (dir > 0);
    // Tay XA người quét (tay gần đang giữ món khác — túi thuốc cất sẵn để nhận sau): điện thoại trước ngực, chếch về phía người quét (`_qrPalm58`).
    const pose = own ? (other && this._meetAngles(other, k, QR_DROP58)) || { bat: 62, cang: 40 } : this._palmTo(k, this._qrPalm58(dir), this._poseGeo(), true);
    if (stowed) { t.set(s, { ['tay' + k]: 'nam' }, 0); t.to(s, { ['item' + k]: 1, duration: 0.15 }, 0); }
    this._stage(t, [k]);
    t.to(s, { ['carry' + k]: 0, ['bat' + k]: pose.bat, ['cang' + k]: pose.cang, ['itemZoom' + k]: 1.6, ['itemTilt' + k]: 0, than: N.than - dir * 3, cuoi: 0.7, mayL: 0.4, mayR: 0.4,
              duration: 0.5, ease: 'power2.out' }, 0.05);
    t.set(s, { ['qr58' + k]: 1 }, 0.2);
    const face = other ? this._lookPoint(other.live || other) : null;
    if (face) this._lookTo(t, face, 0.1, { d: 0.35 });
    // Giữ yên cho máy quét; một cái nhích nhẹ "đây ạ" lúc vừa đưa ra.
    t.to(s, { ['itemTilt' + k]: m * 5, duration: 0.15, ease: 'sine.inOut', yoyo: true, repeat: 1 }, QR_UP58);
    const end = QR_UP58 + hold;
    t.to(s, { ['bat' + k]: N['bat' + k], ['cang' + k]: N['cang' + k], ['itemZoom' + k]: 1, than: N.than, duration: 0.4, ease: 'power2.inOut' }, end);
    t.set(s, { ['qr58' + k]: 0 }, end + 0.3);
    this._khep(t, 0.4, end + 0.2, { ['qr58' + k]: 0, ...(stowed ? { ['item' + k]: 0 } : {}) });
    return t;
  }

  /**
   * QUÉT MÃ QR CHECK-IN: lễ tân cầm máy quét (hiện trong tay phía khách) chĩa vào điện thoại khách `customer` đang đưa ra (họ làm `showQR(this)` cùng
   * lúc — tools/scene.py tự thêm), tia đỏ rà `hold` giây (0,4…4), "BÍP", thẻ "✓ Check-in" bật lên phía kia người; lễ tân cười, gật, cất máy quét.
   * Bỏ trống `customer`: quét một điện thoại đưa ra trước mặt.
   */
  scanCustomerQR(customer = null, { hold = 1, side = 'auto' } = {}) {
    if (!(Number.isFinite(hold) && hold >= 0.4 && hold <= 4)) throw new Error(`[character] scanCustomerQR: hold must be 0.4…4 seconds, got ${JSON.stringify(hold)}`);
    if (side !== 'auto' && side !== 'L' && side !== 'R') throw new Error(`[character] scanCustomerQR: side must be 'auto', 'L' or 'R' (the hand with the scanner), got ${JSON.stringify(side)}`);
    const s = this.s, N = this.NGHI, c = this.nv.coThan || 1;
    if (s.om >= 0.5) throw new Error('[character] scanCustomerQR: the character is carrying a pet — putDown() first');
    const other = this._person58(customer, 'scanCustomerQR', 'customer'), dir = this._towards(other, 'R'), o = side !== 'auto' ? side : dir > 0 ? 'R' : 'L';
    const t = this.tl(), was = s.huong, stash = this.holds[o] && s['item' + o] > 0.5;
    const front = clamp(dir * 0.12, -0.12, 0.12), geo = this._poseGeo({ huong: front }), sy = this._shoulderY(), hs = this._handScale50b(o);
    // Điện thoại của khách: ở điểm gặp (như phần `showQR` của họ), màn hình trên lòng bàn tay một chút.
    const meet = {};
    // Tay khách cầm điện thoại (`_phone58` của họ): tay xa thì điện thoại ở trước ngực họ (`_qrPalm58`) — đổi sang hệ của mình.
    const guest = other && (other.live || other), phoneHand = guest && typeof guest._phone58 === 'function' ? guest._phone58() : null;
    const far = phoneHand && ((phoneHand === 'R') !== (dir < 0));
    if (far) Object.assign(meet, this._fromGuest58(other, guest._qrPalm58(-dir)), { cross: true });
    else if (!(other && this._meetAngles(other, o, QR_DROP58, meet))) Object.assign(meet, { x: HONG.x + dir * 78 * c, y: sy + 34 * c });
    // Tay khách KHÔNG tới điểm gặp (đứng xa): cổ tay họ dừng ở cuối tầm tay, trên đường từ vai họ tới điểm gặp — nhắm vào đó.
    if (meet.theirs && !meet.cross) {
      const dx = meet.x - meet.theirs.x, dy = meet.y - meet.theirs.y, d = Math.hypot(dx, dy), most = meet.reach * 0.97;
      if (d > most) Object.assign(meet, { x: meet.theirs.x + dx * most / d, y: meet.theirs.y + dy * most / d });
    }
    const target = { x: meet.x, y: meet.y - (meet.cross ? QR_CROSS58 : 30) * c };
    const palm = { x: target.x - dir * 38 * c, y: target.y - 16 * c }, pose = this._palmTo(o, palm, geo, true);
    const arm = this._armTo(o, palm.x, palm.y, geo[o].x, geo[o].y), aimDeg = Math.atan2(target.y - palm.y, target.x - palm.x) / RAD;
    const spin = chuanHoaGoc(aimDeg - arm.dir), beam = Math.max(4, Math.hypot(target.x - palm.x, target.y - palm.y) / hs - (SCANNER_WINDOW58 + 1.4 - 10));
    if (stash) t.to(s, { ['item' + o]: 0, ['carry' + o]: 0, duration: 0.15 }, 0);
    this._stage(t, [o]);
    t.to(s, { huong: front, ['carry' + o]: 0, ['bat' + o]: pose.bat, ['cang' + o]: pose.cang, ['gadgetTurn' + o]: spin, cuoi: 0.6, duration: 0.55, ease: 'power2.inOut' }, 0.1);
    t.set(s, { ['gadget' + o]: 50, ['tay' + o]: 'nam' }, 0.15);
    this._lookTo(t, target, 0.15, { d: 0.45, huong: front });
    // RÀ: tia đỏ trên màn hình điện thoại; "BÍP"; thẻ "✓ Check-in".
    const S0 = SCAN_AT58, beep = S0 + Math.min(RigSVG.SCAN_BEEP50B, hold * 0.6), off = S0 + hold;
    t.to(s, { ['beam50b' + o]: beam, duration: 0.08 }, S0);
    t.fromTo(s, { scanT50b: 0 }, { scanT50b: hold + 0.6, duration: hold + 0.6, ease: 'none' }, S0);
    for (let a = S0 + 0.1; a + 0.24 <= off; a += 0.24) t.to(s, { ['gadgetTurn' + o]: spin + (Math.round((a - S0) / 0.24) % 2 ? -2 : 2), duration: 0.12, ease: 'sine.inOut', yoyo: true, repeat: 1 }, a);
    t.to(s, { beep50b: 1, duration: 0.06 }, beep);
    t.to(s, { beep50b: 0, duration: 0.08 }, beep + 0.6);
    const text = '✓ Check-in', card = { x: HONG.x - dir * 86 * c, y: sy + 4 * c };
    t.to(s, { readoutN: this._reading({ text, x: card.x + (s.x || 0), y: card.y + (s.y || 0) + DOI_Y, w: 128 }), duration: 0.02 }, beep - 0.04);
    t.to(s, { readout: 1, duration: 0.3, ease: 'back.out(1.8)' }, beep);
    t.to(s, { cuoi: 1, mayL: 0.55, mayR: 0.55, duration: 0.25 }, beep + 0.1);
    t.to(s, { ['beam50b' + o]: 0, duration: 0.06 }, off);
    t.to(s, { readout: 0, duration: 0.25, ease: 'power2.in' }, Math.max(off, beep + 1.1));
    const face = other ? this._lookPoint(other.live || other) : null;
    if (face) this._lookTo(t, face, off + 0.05, { d: 0.35, huong: front });
    t.to(s, { headPitch: s.headPitch + 0.3, duration: 0.2, ease: 'sine.inOut', yoyo: true, repeat: 1 }, off + 0.3);
    // Cất máy quét.
    const P = off + 0.12;
    t.to(s, { ['bat' + o]: N['bat' + o], ['cang' + o]: N['cang' + o], ['aim' + o]: 0, duration: 0.4, ease: 'power2.inOut' }, P);
    t.set(s, { ['gadget' + o]: 0, ['gadgetTurn' + o]: 0, ['tay' + o]: stash ? 'nam' : 'mo' }, P + 0.2);
    this._khep(t, 0.5, P + 0.75, { huong: was, ...(stash ? { ['item' + o]: 1 } : {}) });
    return t;
  }

  /**
   * NGHE ĐIỆN THOẠI BÀN: một máy điện thoại bàn trên quầy cạnh người (người này tự vẽ, chỉ trong lúc nghe — `top`: mặt quầy, như `printReceipt`)
   * REO `rings` hồi (1…4: máy rung, các cung chuông); người quay đầu sang, nhấc ỐNG NGHE lên má, nói `text` (bỏ trống: đang nghe — gật "ừ, ừ") trong
   * `dur` giây (0,8…8), rồi đặt ống nghe lại lên giá.
   *   rig.answerDeskPhone('Phòng khám VetGo xin nghe ạ.', { dur: 2.2 })      rig.answerDeskPhone(null, { dur: 2, rings: 1 })
   */
  answerDeskPhone(text = null, { dur = 2.4, rings = 2, top = null, side = 'auto', mood = null } = {}) {
    if (text !== null && typeof text !== 'string') throw new Error(`[character] answerDeskPhone(text): text must be what the person says into the phone (a string) or null (listening), got ${JSON.stringify(text)}`);
    if (!(Number.isFinite(dur) && dur >= 0.8 && dur <= 8)) throw new Error(`[character] answerDeskPhone: dur must be 0.8…8 seconds, got ${JSON.stringify(dur)}`);
    if (!(Number.isInteger(rings) && rings >= 1 && rings <= 4)) throw new Error(`[character] answerDeskPhone: rings must be a whole number 1…4, got ${JSON.stringify(rings)}`);
    if (side !== 'auto' && side !== 'L' && side !== 'R') throw new Error(`[character] answerDeskPhone: side must be 'auto', 'L' or 'R' (the hand that lifts the handset), got ${JSON.stringify(side)}`);
    const s = this.s, N = this.NGHI, c = this.nv.coThan || 1;
    if (s.om >= 0.5) throw new Error('[character] answerDeskPhone: the character is carrying a pet — putDown() first');
    if (s.lie42e > 0.5 || s.floor42e > 0.5) throw new Error('[character] answerDeskPhone: get up first (standUp) — the desk phone is on the counter');
    const k = side !== 'auto' ? side : s.huong < -0.1 ? 'L' : s.huong > 0.1 ? 'R' : (this.holds.R && s.itemR > 0.5 && !(this.holds.L && s.itemL > 0.5) ? 'L' : 'R'), m = k === 'L' ? -1 : 1;
    const t = this.tl(), stash = this.holds[k] && s['item' + k] > 0.5, was = s.huong;
    const counter = top ? this._lookPoint(top) : null, slot = { x: HONG.x + m * 60 * c, y: counter ? counter.y : HONG.y + 4 * c };
    this.desk58 = { ...(this.desk58 || {}), phone: { x: slot.x + (s.x || 0), y: slot.y + (s.y || 0) + DOI_Y, c } };
    const geo = this._poseGeo(), cradle = { x: slot.x, y: slot.y - 24 * c }, reach = this._palmTo(k, { x: cradle.x - m * 4 * c, y: cradle.y - 6 * c }, geo, true);
    if (stash) t.to(s, { ['item' + k]: 0, ['carry' + k]: 0, duration: 0.15 }, 0);
    // 1. Máy hiện ra trên quầy, REO: rung, các cung chuông; người giật mình nhẹ, quay đầu sang.
    t.fromTo(s, { phone58: 0 }, { phone58: 1, duration: 0.2, immediateRender: false }, 0);
    const R0 = 0.2, R1 = R0 + rings * RING_BEAT58;
    for (let i = 0; i < rings; i++) {
      const a = R0 + i * RING_BEAT58;
      t.to(s, { ring58: 1, duration: 0.04 }, a).to(s, { ring58: 0, duration: 0.04 }, a + RING_BEAT58 * 0.62);
    }
    t.fromTo(s, { ring58t: 0 }, { ring58t: R1 - R0, duration: R1 - R0, ease: 'none', immediateRender: false }, R0);
    this._lookTo(t, { x: slot.x, y: slot.y - 12 * c }, R0 + 0.05, { d: 0.35 });
    t.to(s, { mayL: 0.5, mayR: 0.5, duration: 0.2 }, R0 + 0.05);
    // 2. Với tay nhấc ống nghe, áp lên má (như `call`), đầu nghiêng về phía máy.
    this._stage(t, [k], Math.max(0, R1 - 0.45));
    t.to(s, { ['carry' + k]: 0, ['bat' + k]: reach.bat, ['cang' + k]: reach.cang, duration: 0.4, ease: 'power2.out' }, R1 - 0.4);
    t.set(s, { ['tay' + k]: 'nam', ['gadget' + k]: 74, ['gadgetTurn' + k]: 0, lift58: 1 }, R1);
    const up = R1 + 0.05;
    // Tai nghe (đầu +y của ống nghe, dọc cẳng tay) tới cạnh mặt phía tay ấy, ngang mắt: đầu chibi to — nắm tay ở dáng `call` chỉ tới vai.
    const fc = this._faceCentre(0), ear = { x: fc.x + m * fc.r * 0.97, y: fc.y + fc.r * 0.3 }, toEar = this._tipTo57(k, ear, this._poseGeo({ huong: 0 }), HANDSET58.ear);
    t.to(s, { huong: 0, ['bat' + k]: toEar.bat, ['cang' + k]: toEar.cang, ['gadgetTurn' + k]: 0, dau: N.dau + m * CALL_TILT, dauX: m * CALL_TILT * 0.4, headTurn: 0, headPitch: 0,
              nhinX: -m * 0.6, nhinY: 0.4, mayL: 0, mayR: 0, cuoi: 0.5, duration: 0.5, ease: 'power2.inOut' }, up);
    const at = up + 0.55;
    if (text) this._talkInto(t, text, dur, at, mood);
    else {
      const nods = Math.max(1, Math.round(dur / 0.9));
      for (let n = 0; n < nods; n++) { const a = at + 0.15 + n * dur / nods; t.to(s, { dauY: 3, mieng: 0.12, duration: 0.22, ease: 'sine.out' }, a).to(s, { dauY: 0, mieng: 0, duration: 0.3, ease: 'sine.inOut' }, a + 0.22); }
    }
    if (dur > 1.2 && !(text && this._tone(mood).stare)) this._chop(t, at + dur * 0.5);      // đợt 99: mắt trợn thì không chớp
    // 3. Đặt ống nghe lại lên giá; tay về nghỉ; máy ẩn đi.
    const D = at + dur + 0.05;
    t.to(s, { ['bat' + k]: reach.bat, ['cang' + k]: reach.cang, ['gadgetTurn' + k]: 0, dau: N.dau, dauX: 0, duration: 0.45, ease: 'power2.inOut' }, D);
    t.set(s, { ['gadget' + k]: 0, ['tay' + k]: 'mo', lift58: 0 }, D + 0.45);
    t.to(s, { ['bat' + k]: N['bat' + k], ['cang' + k]: N['cang' + k], ['aim' + k]: 0, duration: 0.4, ease: 'power2.inOut' }, D + 0.5);
    t.to(s, { phone58: 0, duration: 0.25 }, D + 0.85);
    if (stash) t.set(s, { ['tay' + k]: 'nam' }, D + 0.9);
    t.to(s, { huong: was, duration: 0.4, ease: 'sine.inOut' }, D);
    this._khep(t, 0.4, D + 0.9, { huong: was, lift58: 0, ring58: 0, phone58: 0, ...(stash ? { ['item' + k]: 1 } : {}) });
    return t;
  }

  /**
   * LẤY SỐ THỨ TỰ: một CÂY LẤY SỐ đứng trước mặt (người này tự vẽ, chỉ trong lúc lấy); quay nghiêng về nó, ngón trỏ bấm nút đỏ, tờ vé trồi ra khỏi khe,
   * tay nắm lấy và xé — VÉ (số `number`, 1…999) đưa lên trước mặt xem, cười, rồi cất đi.
   */
  takeQueueNumber({ number = 12, side = 'auto' } = {}) {
    if (!(Number.isInteger(number) && number >= 1 && number <= 999)) throw new Error(`[character] takeQueueNumber: number must be a whole number 1…999, got ${JSON.stringify(number)}`);
    if (side !== 'auto' && side !== 'L' && side !== 'R') throw new Error(`[character] takeQueueNumber: side must be 'auto', 'L' or 'R', got ${JSON.stringify(side)}`);
    const s = this.s, N = this.NGHI, c = this.nv.coThan || 1;
    if (s.om >= 0.5) throw new Error('[character] takeQueueNumber: the character is carrying a pet — putDown() first');
    if (s.seat > 0.5 || s.lie42e > 0.5 || s.floor42e > 0.5 || s.ride > 0.5) throw new Error('[character] takeQueueNumber: stand up first (standUp) — the ticket kiosk stands on the floor');
    const dir = s.huong < -0.05 ? -1 : 1, k = side !== 'auto' ? side : dir > 0 ? 'L' : 'R', was = s.huong;
    const t = this.tl(), sy = this._shoulderY(), top = sy + KIOSK58.top * c, kx = HONG.x + dir * KIOSK58.gap * c;
    for (const h of ['L', 'R']) if (this.holds[h] && s['item' + h] > 0.5) t.to(s, { ['item' + h]: 0, ['carry' + h]: 0, duration: 0.15 }, 0);
    this.desk58 = { ...(this.desk58 || {}), kiosk: { x: kx + (s.x || 0), top: top + (s.y || 0) + DOI_Y, floor: 428 + (s.y || 0) + DOI_Y, c, dir } };
    const geo = this._poseGeo({ huong: dir }), button = { x: kx - dir * KIOSK58.w * 0.22 * c, y: top + KIOSK58.button * c };
    const slotY = top + KIOSK58.slot * c, tear = { x: kx, y: slotY + KIOSK58.feed * c - 4 * c };
    const press = this._palmTo(k, { x: button.x - dir * FINGER58 * 0.62 * c, y: button.y + 4 * c }, geo, true), pushed = this._palmTo(k, { x: button.x - dir * FINGER58 * 0.5 * c, y: button.y + 4 * c }, geo, true);
    const grab = this._palmTo(k, tear, geo, true), pull = this._palmTo(k, { x: tear.x - dir * 6 * c, y: tear.y + 8 * c }, geo, true);
    const look = this._poseGeo({ huong: dir * 0.35 }), show = this._palmTo(k, { x: HONG.x + dir * 30 * c, y: sy - 6 * c }, look, true);          // nắm tay ngang vai, vé treo dưới — trước ngực
    t.fromTo(s, { kiosk58: 0 }, { kiosk58: 1, duration: 0.25, immediateRender: false }, 0);
    t.set(s, { num58: number, feed58: 0 }, 0);
    t.to(s, { huong: dir, cuoi: 0.3, duration: 0.35, ease: 'power2.inOut' }, 0);
    this._lookTo(t, button, 0.1, { d: 0.35, huong: dir });
    // 1. BẤM nút đỏ bằng ngón trỏ.
    this._stage(t, [k], 0.25);
    t.set(s, { ['tay' + k]: 'chi', ['carry' + k]: 0 }, 0.3);
    t.to(s, { ['bat' + k]: press.bat, ['cang' + k]: press.cang, duration: 0.4, ease: 'power2.out' }, 0.3);
    t.to(s, { ['bat' + k]: pushed.bat, ['cang' + k]: pushed.cang, duration: 0.1, ease: 'power2.in', yoyo: true, repeat: 1 }, 0.75);
    // 2. Vé trồi ra; tay xuống chờ ở mép dưới rồi nắm lấy, XÉ.
    t.fromTo(s, { feed58: 0 }, { feed58: 1, duration: 0.9, ease: 'none', immediateRender: false }, 0.95);
    this._lookTo(t, tear, 1.0, { d: 0.35, huong: dir });
    t.set(s, { ['tay' + k]: 'mo' }, 1.15);
    t.to(s, { ['bat' + k]: grab.bat, ['cang' + k]: grab.cang, duration: 0.45, ease: 'power2.out' }, 1.4);
    t.set(s, { ['tay' + k]: 'nam' }, 1.9);
    t.to(s, { ['bat' + k]: pull.bat, ['cang' + k]: pull.cang, duration: 0.14, ease: 'power3.out' }, 1.95);
    t.set(s, { feed58: 0, ['gadget' + k]: 75, ['gadgetTurn' + k]: this._spinDown(k, pull) }, 2.0);
    // 3. Đưa vé lên trước mặt, quay nửa về người xem; xem số, cười, gật.
    t.to(s, { huong: dir * 0.35, ['bat' + k]: show.bat, ['cang' + k]: show.cang, ['gadgetTurn' + k]: this._spinDown(k, show), duration: 0.5, ease: 'power2.inOut' }, 2.15);
    this._lookTo(t, { x: HONG.x + dir * 30 * c, y: sy + 14 * c }, 2.2, { d: 0.4, huong: dir * 0.35 });
    t.to(s, { cuoi: 0.9, mayL: 0.5, mayR: 0.5, duration: 0.3 }, 2.5);
    t.to(s, { headPitch: s.headPitch + 0.3, duration: 0.2, ease: 'sine.inOut', yoyo: true, repeat: 1 }, 2.9);
    // 4. Cất vé; cây lấy số ẩn đi.
    const E = 3.45;
    t.to(s, { ['bat' + k]: N['bat' + k], ['cang' + k]: N['cang' + k], ['aim' + k]: 0, duration: 0.4, ease: 'power2.inOut' }, E);
    t.set(s, { ['gadget' + k]: 0, ['gadgetTurn' + k]: 0, ['tay' + k]: 'mo' }, E + 0.4);
    t.to(s, { kiosk58: 0, duration: 0.3 }, E + 0.1);
    this._khep(t, 0.45, E + 0.45, { huong: was, kiosk58: 0, feed58: 0 });
    return t;
  }

  /**
   * DÁN NHÃN TÚI THUỐC: túi thuốc đang cầm (`items: { L: 'bag' }` — chưa có thì rig cho một túi, ở tay rảnh) đưa lên trước ngực; tay kia cầm một tờ
   * NHÃN (hiện trong tay) dán lên mặt túi, ấn rồi miết hai cái; nhìn lại, gật. Nhãn CÒN LẠI trên túi; túi giữ trong tay (sẵn cho `handOverBag`).
   */
  labelMedicine({ side = 'auto' } = {}) {
    if (side !== 'auto' && side !== 'L' && side !== 'R') throw new Error(`[character] labelMedicine: side must be 'auto', 'L' or 'R' (the hand with the bag), got ${JSON.stringify(side)}`);
    const s = this.s, c = this.nv.coThan || 1;
    if (s.om >= 0.5) throw new Error('[character] labelMedicine: the character is carrying a pet — putDown() first');
    const hasBag = (h) => this.holds[h] && this.el['item' + h] && this.el['item' + h].querySelector('[data-bag]');
    let k = side !== 'auto' ? (hasBag(side) ? side : null) : ['L', 'R'].find((h) => hasBag(h) && s['item' + h] > 0.5) || ['L', 'R'].find((h) => hasBag(h)) || null;
    if (!k) {
      k = side !== 'auto' ? side : !this.holds.L ? 'L' : !this.holds.R ? 'R' : null;
      if (!k || this.holds[k]) throw new Error('[character] labelMedicine: both hands already hold something — put an item away, or give the character items: { L: "bag" }');
      this._give54(k, (p, colours) => bag(colours), 'bag');
    }
    const N = this.NGHI;          // sau khi cho túi: dáng nghỉ đổi theo món đồ cầm
    const o = k === 'L' ? 'R' : 'L', m = k === 'L' ? -1 : 1, stowed = s['item' + k] <= 0.5, stash = this.holds[o] && s['item' + o] > 0.5;
    const t = this.tl(), huong = clamp(s.huong, -0.1, 0.1), was = s.huong, geo = this._poseGeo({ huong }), sy = this._shoulderY();
    // Túi trước ngực phía tay cầm (thân túi treo dưới nắm tay), mặt túi về người xem.
    const pk = this._palmTo(k, { x: HONG.x + m * 24 * c, y: sy + 12 * c }, geo, true);
    const patch = { huong, ['aim' + k]: 1, ['carry' + k]: 0, ['item' + k]: 1, ['bat' + k]: pk.bat, ['cang' + k]: pk.cang, ['itemZoom' + k]: 1.3, ['itemTilt' + k]: 0 };
    const bagEl = this.el['item' + k].querySelector('[data-bag]');
    const spot = this._deskSpot(patch, bagEl, LABEL_SPOT58) || { x: HONG.x + m * 24 * c, y: sy + 44 * c };
    const ready = this._tipTo57(o, { x: spot.x - m * 16 * c, y: spot.y - 10 * c }, geo, STICKER_AT58), stick = this._tipTo57(o, spot, geo, STICKER_AT58);
    const rub = [this._tipTo57(o, { x: spot.x + 5 * c, y: spot.y + 1 * c }, geo, STICKER_AT58 - 4), this._tipTo57(o, { x: spot.x - 5 * c, y: spot.y - 1 * c }, geo, STICKER_AT58 - 4)];
    if (stash) t.to(s, { ['item' + o]: 0, ['carry' + o]: 0, duration: 0.15 }, 0);
    if (stowed) { t.set(s, { ['tay' + k]: 'nam' }, 0); t.to(s, { ['item' + k]: 1, duration: 0.15 }, 0); }
    this._stage(t, [k, o]);
    // 1. Túi lên trước ngực; nhãn hiện trong tay kia.
    t.to(s, { huong, ['carry' + k]: 0, ['bat' + k]: pk.bat, ['cang' + k]: pk.cang, ['itemZoom' + k]: 1.3, ['itemTilt' + k]: 0, cuoi: 0.4, duration: 0.5, ease: 'power2.inOut' }, 0);
    this._lookTo(t, spot, 0.1, { d: 0.4, huong });
    t.set(s, { ['gadget' + o]: 76, ['gadgetTurn' + o]: 0, ['tay' + o]: 'nam', ['carry' + o]: 0 }, 0.3);
    t.to(s, { ['bat' + o]: ready.bat, ['cang' + o]: ready.cang, duration: 0.45, ease: 'power2.out' }, 0.3);
    // 2. DÁN: ấn nhãn lên mặt túi — nhãn sang túi; miết hai cái.
    t.to(s, { ['bat' + o]: stick.bat, ['cang' + o]: stick.cang, duration: 0.25, ease: 'power2.in' }, 0.8);
    t.set(s, { ['label58' + k]: 1, ['gadget' + o]: 0, ['tay' + o]: 'mo' }, 1.05);
    for (let i = 0; i < 2; i++) t.to(s, { ['bat' + o]: rub[0].bat, ['cang' + o]: rub[0].cang, duration: 0.14, ease: 'sine.inOut' }, 1.12 + i * 0.3).to(s, { ['bat' + o]: rub[1].bat, ['cang' + o]: rub[1].cang, duration: 0.14, ease: 'sine.inOut' }, 1.26 + i * 0.3);
    // 3. Tay rời túi; nhìn lại nhãn, gật; túi hạ về dáng cầm.
    t.to(s, { ['bat' + o]: N['bat' + o], ['cang' + o]: N['cang' + o], ['aim' + o]: 0, duration: 0.4, ease: 'power2.inOut' }, 1.75);
    t.to(s, { cuoi: 0.8, mayL: 0.45, mayR: 0.45, duration: 0.3 }, 1.8);
    t.to(s, { headPitch: s.headPitch + 0.3, duration: 0.2, ease: 'sine.inOut', yoyo: true, repeat: 1 }, 2.0);
    if (stash) t.set(s, { ['tay' + o]: 'nam' }, 2.4);
    this._khep(t, 0.5, 2.4, { ['label58' + k]: 1, ['item' + k]: 1, huong: was, ...(stash ? { ['item' + o]: 1 } : {}) });
    return t;
  }
}, {
  keep: ['label58L', 'label58R'],      // đợt 58: nhãn đã dán còn trên túi thuốc
  lists: { DONG_TAC: ['scanCustomerQR', 'answerDeskPhone', 'takeQueueNumber'], EXCHANGE: ['labelMedicine'], WITH_ITEM: ['showQR'] },      // đợt 58 — lễ tân & phần mềm
});
