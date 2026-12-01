// desk54-items.js — ĐỢT 54: món đồ của QUẦY LỄ TÂN cầm trong tay — máy tính bảng (`tablet`: hồ sơ, lịch hẹn, phim X-quang, phiếu ký tên),
// tờ HOÁ ĐƠN vừa in (`receipt`) và SỔ TIÊM PHÒNG (`vaccineCard`: gập / mở, dòng hẹn tiêm nhắc tô vàng). Chữ chung chung, dữ liệu giả, không giao diện
// của sản phẩm thật nào.
//
// Hệ toạ độ như các món đồ khác của parts.js: hệ CỔ TAY, lòng bàn tay ở (0, 10); nhóm món đồ xoay 90° (−y là phía trên khi đứng thẳng).
// `data-desk54` = loại món (rig nhận ra món đồ — runtime/person/desk54.js). Điểm `data-spot54` là chỗ tay kia chỉ vào (`showScreen`, `vaccineCard`);
// nét `data-sign54` là chữ ký (ẩn, rig vẽ dần theo kênh `sign54L/R` — `signForm`). Sổ tiêm có hai mặt: `data-face54="closed"` (bìa) và "open" (hai
// trang mở — kênh `open54L/R`).

const lineOf = (c) => c.lineStroke || c.topShadow || '#3a3f4a';
const text54 = (x, y, size, words, fill = '#16303a', weight = 700, anchor = 'middle') => `<text x="${x}" y="${y}" font-family="Arial, sans-serif" font-size="${size}" font-weight="${weight}" fill="${fill}" text-anchor="${anchor}" data-layout-ignore="">${words}</text>`;
const paw54 = (x, y, r, fill) => `<g fill="${fill}"><ellipse cx="${x}" cy="${y + r * 0.35}" rx="${r * 0.62}" ry="${r * 0.5}"/>${[[-0.62, -0.32], [-0.22, -0.7], [0.22, -0.7], [0.62, -0.32]].map(([dx, dy]) => `<circle cx="${(x + dx * r).toFixed(2)}" cy="${(y + dy * r).toFixed(2)}" r="${(r * 0.24).toFixed(2)}"/>`).join('')}</g>`;
// Ngón cái đè lên mặt trước ở mép dưới (như bìa hồ sơ của parts.js) — không che màn hình / trang.
const thumb54 = (c, { reach = 11, from = -2, x = 1 } = {}) => {
  const line = lineOf(c);
  return `<g data-grip="1"><rect x="${x - 2.9}" y="${from}" width="5.8" height="${reach}" rx="2.9" fill="${c.skin}" stroke="${line}" stroke-width=".9" transform="rotate(-14 ${x} ${from})"/></g>`;
};
// Bốn ngón nắm mép trên tờ hoá đơn (tờ giấy treo dưới nắm tay).
const fingers54 = (c, { reach = 11, from = -8 } = {}) => {
  const line = lineOf(c), band = (x, len) => `<rect x="${x - 2.2}" y="${from}" width="4.4" height="${len}" rx="2.2" fill="${c.skin}" stroke="${line}" stroke-width=".9"/>`;
  return `<g data-grip="1">${band(-6.6, reach - 2)}${band(-2.2, reach)}${band(2.2, reach - 0.5)}${band(6.6, reach - 3)}</g>`;
};

/** NÉT CHỮ KÝ trong một ô (góc trái `x`, đường kẻ `y`, rộng `w`): một nét liền, ẩn — rig vẽ dần (stroke-dashoffset). */
export function signature54(x, y, w) {
  const u = w / 24, p = (dx, dy) => `${(x + dx * u).toFixed(2)} ${(y + dy * u).toFixed(2)}`;
  const d = `M ${p(0, -1)} C ${p(1.5, -7)} ${p(4, -7)} ${p(3.5, -1)} S ${p(6, 1)} ${p(8, -4)} S ${p(10, -6)} ${p(11, -1)} S ${p(14, 0)} ${p(15.5, -3)} S ${p(18, -2)} ${p(19, -1.5)} L ${p(24, -2.5)}`;
  return `<path data-sign54="1" d="${d}" pathLength="100" stroke="#1f3f9a" stroke-width="1.3" fill="none" stroke-linecap="round" stroke-linejoin="round" stroke-dasharray="100" stroke-dashoffset="100" style="display:none"/>`;
}

// Màn hình máy tính bảng (trong khung x −14,5…14,5, y −43…1): giao diện chung chung theo `screen`; điểm chỉ `data-spot54`.
const SCREENS54 = {
  // Hồ sơ thú cưng: ảnh đại diện (dấu chân), vài dòng, một dòng tô vàng (chỗ chỉ).
  record: () => `<rect x="-14.5" y="-43" width="29" height="7" fill="#2a9d8f"/>${text54(0, -38, 4.2, 'HỒ SƠ', '#ffffff')}
          <circle cx="-8" cy="-29" r="4.6" fill="#dff1ee" stroke="#2a9d8f" stroke-width=".8"/>${paw54(-8, -29.6, 2.8, '#2a9d8f')}
          <path d="M -1.5 -31 h 12 M -1.5 -26.5 h 8" stroke="#8a98a6" stroke-width="1.5" stroke-linecap="round"/>
          <path d="M -11 -18 h 22 M -11 -6 h 18 M -11 -1.5 h 20" stroke="#c3ccd5" stroke-width="1.5" stroke-linecap="round"/>
          <rect x="-12.5" y="-14.6" width="25" height="5.4" rx="1.2" fill="#ffe08a"/><path d="M -10.5 -11.9 h 14" stroke="#7a5a12" stroke-width="1.5" stroke-linecap="round"/>
          <circle data-spot54="1" cx="7" cy="-11.9" r="0.6" fill="none"/>`,
  // Lịch hẹn: lưới ngày 5 × 3, một ô tô màu (chỗ chỉ).
  calendar: () => {
    const cells = [];
    for (let r = 0; r < 3; r++) for (let c = 0; c < 5; c++) {
      const x = -12.5 + c * 5.2, y = -30 + r * 7.2, on = r === 1 && c === 3;
      cells.push(`<rect x="${x.toFixed(1)}" y="${y.toFixed(1)}" width="4.4" height="6" rx="1" fill="${on ? '#2a9d8f' : '#e7edf2'}"/>`);
    }
    return `<rect x="-14.5" y="-43" width="29" height="7" fill="#2a9d8f"/>${text54(0, -38, 4.2, 'LỊCH HẸN', '#ffffff')}
          <path d="M -12 -33 h 24" stroke="#8a98a6" stroke-width="1.2" stroke-linecap="round" stroke-dasharray="2 3.2"/>${cells.join('')}
          <path d="M -11 -3 h 14" stroke="#c3ccd5" stroke-width="1.5" stroke-linecap="round"/>
          <circle data-spot54="1" cx="5.3" cy="-19.8" r="0.6" fill="none"/>`;
  },
  // Phim X-quang trên màn hình (nền tối, xương chân nhìn ngang, vòng đỏ quanh chỗ chỉ).
  xray: () => `<rect x="-14.5" y="-43" width="29" height="44" fill="#10202b"/>
          <path d="M -9 -38 Q -6 -24 -7 -10 Q -7.5 -4 -10 0 M 6 -38 Q 4 -26 5 -14 Q 6 -6 9 -1" stroke="#e9f2fa" stroke-width="2.6" fill="none" stroke-linecap="round" opacity=".9"/>
          <path d="M -7 -24 L 5 -22 M -7.2 -16 L 5 -15" stroke="#9fb6cc" stroke-width="1.6" stroke-linecap="round" opacity=".7"/>
          <circle cx="5" cy="-14" r="3.8" fill="none" stroke="#ff5a5a" stroke-width="1.1"/>
          <circle data-spot54="1" cx="5" cy="-14" r="0.6" fill="none"/>`,
  // Phiếu ký tên (giấy đồng ý / phiếu thanh toán): tiêu đề, vài dòng, ô ký có đường kẻ — nét chữ ký `data-sign54`.
  sign: () => `<rect x="-14.5" y="-43" width="29" height="7" fill="#2a9d8f"/>${text54(0, -38, 4.2, 'XÁC NHẬN', '#ffffff')}
          <path d="M -11 -31 h 22 M -11 -26.5 h 18 M -11 -22 h 20" stroke="#c3ccd5" stroke-width="1.5" stroke-linecap="round"/>
          <rect x="-12" y="-16" width="24" height="13" rx="1.4" fill="#f4f8fb" stroke="#9aa9b6" stroke-width=".6" stroke-dasharray="1.6 1.2"/>
          <path d="M -10 -5.5 h 20" stroke="#9aa9b6" stroke-width=".8"/>${signature54(-9.5, -6.5, 19)}
          <circle data-spot54="1" cx="0" cy="-8" r="0.6" fill="none"/>`,
};
export const TABLET_SCREENS54 = Object.keys(SCREENS54);

/**
 * MÁY TÍNH BẢNG cầm dọc ở mép dưới: viền đen, màn hình sáng với giao diện chung chung theo `screen` ('record' hồ sơ · 'calendar' lịch hẹn ·
 * 'xray' phim X-quang · 'sign' phiếu ký tên). `image`: ảnh của bạn thay cho giao diện vẽ sẵn (điểm chỉ ở giữa màn hình). Có sẵn điểm chỉ
 * `data-spot54`; phiếu ký tên có nét chữ ký `data-sign54`.
 */
export function tablet54(c, { screen = 'record', image = null, color = '#2a2f38', grip = true } = {}) {
  if (!SCREENS54[screen]) throw new Error(`[character] tablet: screen must be one of ${TABLET_SCREENS54.map((k) => `'${k}'`).join(', ')}, got ${JSON.stringify(screen)}`);
  const line = lineOf(c), clip = 'vgTablet54Clip' + (tabletClipCount++);
  const shot = image ? `<clipPath id="${clip}"><rect x="-14.5" y="-43" width="29" height="44" rx="1.5"/></clipPath>
          <image href="${String(image).replace(/"/g, '&quot;')}" x="-14.5" y="-43" width="29" height="44" preserveAspectRatio="xMidYMid slice" clip-path="url(#${clip})"/>
          <circle data-spot54="1" cx="0" cy="-21" r="0.6" fill="none"/>` : SCREENS54[screen]();
  return `
        <g data-desk54="tablet" data-screen54="${image ? 'image' : screen}" transform="translate(2 10) rotate(90)">
          <rect x="-17" y="-46" width="34" height="50" rx="4" fill="${color}" stroke="${line}" stroke-width="1.100"/>
          <rect x="-14.5" y="-43" width="29" height="44" rx="1.500" fill="#f6fbff"/>${shot}
          <circle cx="0" cy="2.6" r="0.9" fill="#5b6470"/>
        </g>${grip ? thumb54(c) : ''}`;
}
let tabletClipCount = 0;

/** TỜ HOÁ ĐƠN vừa in (giấy in nhiệt): cầm ở mép trên, tờ giấy treo dưới nắm tay — tiêu đề, vài dòng, dòng tổng `total` (giá giả). */
export function receipt54(c, { total = '350.000đ', grip = true } = {}) {
  // Mép dưới răng cưa (chỗ xé): từ phải sang trái, 8 răng.
  const line = lineOf(c), teeth = Array.from({ length: 8 }, (_, n) => `L ${(9 - (n + 0.5) * 2.25).toFixed(2)} 46 L ${(9 - (n + 1) * 2.25).toFixed(2)} 44`).join(' ');
  return `
        <g data-desk54="receipt" transform="translate(0 10) rotate(90)">
          <path d="M -9 -2 L 9 -2 L 9 44 ${teeth} Z" fill="#fffdf6" stroke="${line}" stroke-width=".9" stroke-linejoin="round"/>
          ${text54(0, 6, 3.6, 'HOÁ ĐƠN')}
          <path d="M -6 10.5 h 12" stroke="#c3ccd5" stroke-width=".7" stroke-dasharray="1.2 1"/>
          <path d="M -6.5 14.5 h 7 M 3 14.5 h 3.5 M -6.5 19 h 8 M 3 19 h 3.5 M -6.5 23.5 h 6 M 3 23.5 h 3.5" stroke="#8a98a6" stroke-width="1.1" stroke-linecap="round"/>
          <path d="M -6 28 h 12" stroke="#c3ccd5" stroke-width=".7" stroke-dasharray="1.2 1"/>
          ${text54(-6.5, 34, 3.1, 'Tổng', '#16303a', 700, 'start')}${text54(6.6, 34, 3.1, total, '#16303a', 700, 'end')}
          <rect x="-5" y="37.5" width="10" height="3.6" fill="#1d2128" opacity=".75"/>
        </g>${grip ? fingers54(c) : ''}`;
}

/**
 * SỔ TIÊM PHÒNG cầm ở mép dưới: BÌA (`data-face54="closed"`: màu `color`, dấu chân, "SỔ TIÊM") và hai TRANG MỞ (`data-face54="open"`, ẩn —
 * kênh `open54L/R`): các mũi đã tiêm có dấu tick, dòng HẸN TIÊM NHẮC `next` tô vàng (điểm chỉ `data-spot54`). Ngày là dữ liệu giả.
 */
export function vaccineCard54(c, { next = '15/12', color = '#2f8fbf', grip = true } = {}) {
  const line = lineOf(c);
  const tick = (x, y) => `<path d="M ${x} ${y} l 1.4 1.5 l 2.6 -3" stroke="#2fbf71" stroke-width="1.1" fill="none" stroke-linecap="round" stroke-linejoin="round"/>`;
  const row = (x, y, w) => `<path d="M ${x} ${y} h ${w}" stroke="#8a98a6" stroke-width="1.1" stroke-linecap="round"/>`;
  return `
        <g data-desk54="card" transform="translate(2 10) rotate(90)">
          <g data-face54="closed"><rect x="-13" y="-38" width="26" height="40" rx="2.4" fill="${color}" stroke="${line}" stroke-width="1.100"/>
            <rect x="-10.5" y="-35" width="21" height="34" rx="1.4" fill="none" stroke="#ffffff" stroke-width=".6" opacity=".6"/>
            ${paw54(0, -21, 6, '#ffffff')}${text54(0, -7, 4.4, 'SỔ TIÊM', '#ffffff')}</g>
          <g data-face54="open" style="display:none">
            <rect x="-27" y="-38" width="54" height="40" rx="2.4" fill="${color}" stroke="${line}" stroke-width="1.100"/>
            <rect x="-25" y="-36" width="24.4" height="36" fill="#fffdf6"/><rect x="0.6" y="-36" width="24.4" height="36" fill="#fffdf6"/>
            <path d="M 0 -36 V 0" stroke="${line}" stroke-width=".7" opacity=".5"/>
            ${text54(-12.8, -30.5, 3.4, 'Mũi đã tiêm')}${tick(-22.5, -24)}${row(-17.5, -24.5, 13)}${tick(-22.5, -18)}${row(-17.5, -18.5, 11)}${tick(-22.5, -12)}${row(-17.5, -12.5, 12)}
            ${text54(12.8, -30.5, 3.4, 'Lịch hẹn')}${row(3.5, -24.5, 18)}
            <rect x="2.4" y="-18.4" width="21" height="7.6" rx="1.2" fill="#ffe08a" stroke="#c99a1e" stroke-width=".5"/>${text54(12.9, -13, 3.6, 'Hẹn ' + next, '#6b4a06')}
            ${row(3.5, -5, 15)}
            <circle data-spot54="1" cx="12.9" cy="-14.6" r="0.6" fill="none"/>
          </g>
        </g>${grip ? thumb54(c, { reach: 10 }) : ''}`;
}

/**
 * BỘ QUẦY (`deskKit`): cả ba món trong MỘT tay — máy tính bảng, sổ tiêm, tờ hoá đơn — mỗi lúc hiện một món theo kênh `kit54L/R` (0 máy tính bảng,
 * 1 sổ tiêm, 2 tờ hoá đơn). Món đồ là markup cố định suốt cảnh, nên người lễ tân dùng cả ba (khoe lịch hẹn, đưa sổ tiêm, in hoá đơn) cầm bộ này;
 * mỗi động tác tự chọn món của nó lúc bắt đầu. Tuỳ chọn như của từng món: `screen`, `image`, `next`, `total`.
 */
export const KIT54 = ['tablet', 'card', 'receipt'];
export function deskKit54(c, { screen = 'record', image = null, next = '15/12', total = '350.000đ', grip = true } = {}) {
  return `<g data-deskkit54="1"><g data-kit54="tablet">${tablet54(c, { screen, image, grip })}</g><g data-kit54="card" style="display:none">${vaccineCard54(c, { next, grip })}</g><g data-kit54="receipt" style="display:none">${receipt54(c, { total, grip })}</g></g>`;
}

export const DESK54_ITEMS = { tablet: tablet54, receipt: receipt54, vaccineCard: vaccineCard54, deskKit: deskKit54 };
