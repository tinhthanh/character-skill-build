// props.js — ĐẠO CỤ CẢNH vẽ sẵn: ghế, ghế đẩu, bàn, quầy, chậu cây, máy tính xách tay, màn hình, xe máy…
//
// Đạo cụ vẽ trong CÙNG KHUNG với nhân vật người (400 × 470, sàn ở y = 458, giữa khung x = 200).
// Nhờ vậy muốn ghế nằm đúng dưới người ngồi thì chỉ cần cho host của ghế CÙNG `left`, `bottom`
// và `height` với host của nhân vật, đặt nó TRƯỚC nhân vật trong HTML (để nằm phía sau). Bàn và
// quầy cũng dùng cùng `bottom` + `height`, rồi dời `left` sang chỗ cần.

export const PROP_FRAME = { w: 400, h: 470, floor: 458, centre: 200 };
const SEAT_DEFAULT = 372;                      // cao độ mặt ghế khớp nhân vật có sẵn khi không đưa `for`

const shade = (hex, amount) => {               // tối đi (amount < 0) hoặc sáng lên một màu #rrggbb
  const n = parseInt(hex.slice(1), 16), mix = (v) => Math.max(0, Math.min(255, Math.round(v + (amount < 0 ? v : 255 - v) * amount)));
  return '#' + [n >> 16, (n >> 8) & 255, n & 255].map((v) => mix(v).toString(16).padStart(2, '0')).join('');
};

// Mỗi đạo cụ: (o) => chuỗi SVG. `o.seat` là cao độ mặt ghế (y trong khung), `o.w` bề rộng.
const DRAW = {
  // Ghế đẩu: mặt tròn dẹt, bốn chân hơi choãi, một thanh giằng.
  stool: ({ seat, w = 84, color, dark, line }) => {
    const F = PROP_FRAME.floor, x0 = 200 - w / 2, x1 = 200 + w / 2;
    return `
    <path d="M ${x0 + 12} ${seat + 8} L ${x0 + 2} ${F} M ${x1 - 12} ${seat + 8} L ${x1 - 2} ${F}" stroke="${dark}" stroke-width="7" stroke-linecap="round"/>
    <path d="M ${x0 + 9} ${seat + (F - seat) * 0.6} H ${x1 - 9}" stroke="${dark}" stroke-width="4.500" stroke-linecap="round"/>
    <rect x="${x0}" y="${seat}" width="${w}" height="13" rx="6.500" fill="${color}" stroke="${line}" stroke-width="1.400"/>`;
  },
  // Ghế tựa nhìn từ trước: lưng ghế nhô lên sau lưng người ngồi.
  chair: ({ seat, w = 108, back = 92, color, dark, line }) => {
    const F = PROP_FRAME.floor, x0 = 200 - w / 2, x1 = 200 + w / 2;
    return `
    <rect x="${x0 + 4}" y="${seat - back}" width="${w - 8}" height="${back + 6}" rx="12" fill="${dark}" stroke="${line}" stroke-width="1.400"/>
    <path d="M ${x0 + 9} ${seat + 10} V ${F} M ${x1 - 9} ${seat + 10} V ${F}" stroke="${dark}" stroke-width="8" stroke-linecap="round"/>
    <rect x="${x0}" y="${seat}" width="${w}" height="15" rx="6" fill="${color}" stroke="${line}" stroke-width="1.400"/>`;
  },
  // Bàn: mặt bàn mỏng, hai chân.
  table: ({ w = 230, height = 150, color, dark, line }) => {
    const F = PROP_FRAME.floor, top = F - height, x0 = 200 - w / 2, x1 = 200 + w / 2;
    return `
    <path d="M ${x0 + 18} ${top + 10} V ${F} M ${x1 - 18} ${top + 10} V ${F}" stroke="${dark}" stroke-width="10" stroke-linecap="round"/>
    <rect x="${x0}" y="${top}" width="${w}" height="14" rx="5" fill="${color}" stroke="${line}" stroke-width="1.400"/>`;
  },
  // Quầy: khối đặc tới sàn, mặt quầy nhô ra một chút, hai đường chỉ ván.
  counter: ({ w = 300, height = 150, color, dark, line }) => {
    const F = PROP_FRAME.floor, top = F - height, x0 = 200 - w / 2;
    return `
    <rect x="${x0 + 6}" y="${top + 8}" width="${w - 12}" height="${height - 8}" fill="${dark}" stroke="${line}" stroke-width="1.400"/>
    <path d="M ${x0 + 6 + (w - 12) / 3} ${top + 16} V ${F - 6} M ${x0 + 6 + (w - 12) * 2 / 3} ${top + 16} V ${F - 6}" stroke="${line}" stroke-width="1.200" opacity=".45"/>
    <rect x="${x0}" y="${top}" width="${w}" height="13" rx="4" fill="${color}" stroke="${line}" stroke-width="1.400"/>`;
  },
  // Chậu cây: chậu hình thang, đất, năm lá dài toả ra. Dùng làm vật TIỀN CẢNH của bối cảnh 3D (đứng sát máy quay, trôi
  // qua khung hình nhanh hơn hậu cảnh khi máy lia — thị sai). `color` là màu chậu; lá luôn xanh.
  plant: ({ w = 120, color, dark, line }) => {
    const F = PROP_FRAME.floor, x0 = 200 - w / 2, x1 = 200 + w / 2, rim = F - 92;
    const leaf = (angle, length, tone) => `<path d="M 200 ${rim + 4} q ${Math.sin(angle) * length * 0.55 - 14} ${-Math.cos(angle) * length * 0.5} ${Math.sin(angle) * length} ${-Math.cos(angle) * length} q ${-Math.sin(angle) * length * 0.25 + 16} ${Math.cos(angle) * length * 0.55} ${-Math.sin(angle) * length} ${Math.cos(angle) * length} z" fill="${tone}" stroke="#2f5a3a" stroke-width="1.400" stroke-linejoin="round"/>`;
    return `
    ${leaf(-1.05, 170, '#5f9a68')}${leaf(1.0, 180, '#5f9a68')}${leaf(-0.45, 250, '#4f8a5b')}${leaf(0.5, 240, '#4f8a5b')}${leaf(0.02, 290, '#6aa873')}
    <path d="M ${x0} ${rim} H ${x1} L ${x1 - 14} ${F} H ${x0 + 14} Z" fill="${color}" stroke="${line}" stroke-width="1.400" stroke-linejoin="round"/>
    <rect x="${x0 - 6}" y="${rim - 6}" width="${w + 12}" height="18" rx="6" fill="${dark}" stroke="${line}" stroke-width="1.400"/>`;
  },
  // MÁY TÍNH XÁCH TAY đặt trên mặt bàn / quầy cao `on` (150 = bàn, quầy mặc định). `facing: 'away'` (mặc định) là máy
  // của người đứng SAU bàn: người xem thấy nắp máy (logo), nắp che hai bàn tay đang gõ (`rig.typing()`). `'viewer'`:
  // màn hình quay ra người xem, hiện `image` (giao diện app).
  laptop: ({ w = 96, on = 150, facing = 'away', image, color, dark, line }) => {
    const top = PROP_FRAME.floor - on, x0 = 200 - w / 2, h = w * 0.58;       // nắp thấp vừa đủ che bàn tay, để lộ vai và đầu đang cúi
    const base = `<rect x="${x0 - 6}" y="${top - 5}" width="${w + 12}" height="6" rx="2.500" fill="${dark}" stroke="${line}" stroke-width="1.200"/>`;
    if (facing === 'viewer') return `
    <rect x="${x0}" y="${top - 5 - h}" width="${w}" height="${h}" rx="5" fill="#22262e" stroke="${line}" stroke-width="1.400"/>
    ${screen(x0 + 5, top - h, w - 10, h - 10, image)}${noteCard(x0 + 5, top - h, w - 10, h - 10)}${base}`;
    return `
    <rect x="${x0}" y="${top - 5 - h}" width="${w}" height="${h}" rx="5" fill="${color}" stroke="${line}" stroke-width="1.400"/>
    <circle cx="200" cy="${top - 5 - h / 2}" r="${w * 0.07}" fill="${shade(color, 0.45)}"/>${base}`;
  },
  // MÀN HÌNH MÁY TÍNH để bàn trên mặt bàn / quầy cao `on`, màn hình quay ra người xem, hiện `image`.
  monitor: ({ w = 150, on = 150, image, color, dark, line }) => {
    const top = PROP_FRAME.floor - on, x0 = 200 - w / 2, h = w * 0.62, y0 = top - 26 - h;
    return `
    <path d="M 192 ${top - 28} h 16 l 5 24 h -26 z" fill="${dark}" stroke="${line}" stroke-width="1.200" stroke-linejoin="round"/>
    <rect x="172" y="${top - 6}" width="56" height="6" rx="3" fill="${dark}" stroke="${line}" stroke-width="1.200"/>
    <rect x="${x0}" y="${y0}" width="${w}" height="${h}" rx="6" fill="${color}" stroke="${line}" stroke-width="1.400"/>
    ${screen(x0 + 6, y0 + 6, w - 12, h - 12, image)}${noteCard(x0 + 6, y0 + 6, w - 12, h - 12)}`;
  },
  // BÁT ăn của thú cưng, trên sàn: `fill` 'food' (hạt), 'water' (nước) hoặc 'empty'. Đặt host CÙNG khung với con vật
  // (`bottom`, `height` như host của nó) rồi dời ra trước mõm — `eat` / `drink` cúi đầu xuống đúng cao độ sàn.
  bowl: ({ w = 46, fill = 'food', color, dark, line }) => {
    const F = PROP_FRAME.floor, x0 = 200 - w / 2, x1 = 200 + w / 2, h = w * 0.36;
    const inside = fill === 'water' ? `<ellipse cx="200" cy="${F - h + 2}" rx="${w * 0.4}" ry="${w * 0.09}" fill="#8fd0f0"/>`
      : fill === 'food' ? [-12, -5, 2, 9, -8, 5].map((dx, n) => `<circle cx="${200 + dx * w / 46}" cy="${F - h + (n > 3 ? -1 : 1)}" r="${w * 0.07}" fill="#a0612f" stroke="#6e3e1b" stroke-width=".6"/>`).join('') : '';
    return `
    <path d="M ${x0} ${F - h} L ${x0 + w * 0.12} ${F} H ${x1 - w * 0.12} L ${x1} ${F - h} Z" fill="${color}" stroke="${line}" stroke-width="1.400" stroke-linejoin="round"/>
    <ellipse cx="200" cy="${F - h}" rx="${w / 2}" ry="${w * 0.12}" fill="${dark}" stroke="${line}" stroke-width="1.200"/>${inside}`;
  },
  // CÂN thú y: bệ cân thấp trên sàn, màn hình số ở mép trước hiện `reading` (vd. '4.2 kg'). Con vật đứng LÊN bệ: host của
  // nó cao hơn sàn đúng bề dày bệ (≈ 0,03 × chiều cao host).
  scale: ({ w = 210, reading = '', color, dark, line }) => {
    const F = PROP_FRAME.floor, x0 = 200 - w / 2, top = F - 14;
    const text = String(reading).replace(/[<&"]/g, '');
    return `
    <rect x="${x0}" y="${top}" width="${w}" height="14" rx="5" fill="${color}" stroke="${line}" stroke-width="1.400"/>
    <rect x="${x0 + 8}" y="${top - 3}" width="${w - 16}" height="5" rx="2.500" fill="${dark}" stroke="${line}" stroke-width="1"/>
    <rect x="${200 - 30}" y="${top + 2}" width="60" height="10" rx="2" fill="#18222b"/>
    ${text ? `<text x="200" y="${top + 10.5}" font-family="Arial, sans-serif" font-size="9" font-weight="700" fill="#7dffb0" text-anchor="middle" data-layout-ignore="">${text}</text>` : ''}`;
  },
  // ĐỢT 42 F — CHẬU TẮM thú cưng nhìn ngang (`bathPet`): lòng chậu (miệng elip, nước), thành trước bằng nhựa trắng xanh, vành trước dày (`data-tub-rim42f`).
  // `w` dài, `height` = mép trên VÀNH TRƯỚC (giữa chậu) cao trên sàn khung — đặt con vật cùng đơn vị sau nó và cắt nó dưới vành
  // (`pet.inTub42f(height)`, `pet.tubFit42f()` cho cỡ vừa con vật). `color`: màu sọc trang trí.
  tub: ({ w = 240, height = 40, color, dark, line }) => {
    const F = PROP_FRAME.floor, h = height, ry = Math.max(6, Math.min(12, w * 0.04)), cy = F - h - ry + 3, x0 = 200 - w / 2, x1 = 200 + w / 2;
    const front = `M ${x1} ${cy} A ${w / 2} ${ry} 0 0 1 ${x0} ${cy}`, back = `M ${x0} ${cy} A ${w / 2} ${ry} 0 0 1 ${x1} ${cy}`;
    return `
    <ellipse cx="200" cy="${cy}" rx="${w / 2}" ry="${ry}" fill="#cfe6ee"/>
    <ellipse cx="200" cy="${cy + ry * 0.35}" rx="${w / 2 - 6}" ry="${ry * 0.6}" fill="#8fd0f0" opacity=".75"/>
    <path d="${back}" fill="none" stroke="#6f97a8" stroke-width="7.400" stroke-linecap="round"/><path d="${back}" fill="none" stroke="#ffffff" stroke-width="5" stroke-linecap="round"/>
    <rect x="${x0 + 16}" y="${F - 5}" width="14" height="5" rx="2" fill="${dark}"/><rect x="${x1 - 30}" y="${F - 5}" width="14" height="5" rx="2" fill="${dark}"/>
    <path d="M ${x1} ${cy} L ${x1 - 12} ${F - 9} Q ${x1 - 14} ${F - 3} ${x1 - 22} ${F - 3} L ${x0 + 22} ${F - 3} Q ${x0 + 14} ${F - 3} ${x0 + 12} ${F - 9} L ${x0} ${cy} A ${w / 2} ${ry} 0 0 0 ${x1} ${cy} Z" fill="#eaf6fb" stroke="${line}" stroke-width="1.600" stroke-linejoin="round"/>
    <path d="M ${x0 + 9} ${F - h * 0.42} q ${w / 8} -7 ${w / 4} 0 t ${w / 4} 0 t ${w / 4} 0 t ${w / 4 - 18} 0" fill="none" stroke="${color}" stroke-width="5" stroke-linecap="round" opacity=".8"/>
    <path d="M ${x0 + 14} ${cy + ry + 6} Q ${x0 + 18} ${F - h * 0.3} ${x0 + 22} ${F - 10}" fill="none" stroke="#ffffff" stroke-width="3.400" stroke-linecap="round" opacity=".85"/>
    <path d="${front}" fill="none" stroke="#6f97a8" stroke-width="8.400" stroke-linecap="round"/><path data-tub-rim42f="" d="${front}" fill="none" stroke="#ffffff" stroke-width="6" stroke-linecap="round"/>`;
  },
  // CÂY (ngoài trời: công viên, vỉa hè): thân nâu, tán tròn ba khối. Vẽ trong khung người nhưng cao hơn người — tán vượt
  // lên trên mép khung (tràn ra ngoài là cố ý). `color` là màu tán.
  tree: ({ w = 300, color, dark, line }) => {
    const F = PROP_FRAME.floor, r = w * 0.36;
    return `
    <path d="M ${200 - w * 0.06} ${F} L ${200 - w * 0.045} ${F - 260} L ${200 + w * 0.045} ${F - 260} L ${200 + w * 0.06} ${F} Z" fill="#8a6245" stroke="#5e4130" stroke-width="1.6"/>
    <circle cx="${200 - r * 0.7}" cy="${F - 330}" r="${r}" fill="${dark}" stroke="${line}" stroke-width="1.6"/>
    <circle cx="${200 + r * 0.7}" cy="${F - 340}" r="${r * 0.95}" fill="${dark}" stroke="${line}" stroke-width="1.6"/>
    <circle cx="200" cy="${F - 430}" r="${r * 1.05}" fill="${color}" stroke="${line}" stroke-width="1.6"/>
    <circle cx="${200 - r * 0.35}" cy="${F - 455}" r="${r * 0.3}" fill="#ffffff" opacity=".18"/>`;
  },
  // ĐỢT 78 — SÂN NHÀ QUÊ. CÂY CHUỐI: thân mọng xanh nhạt có vân, năm tàu lá to rủ xuống hai bên (mép lá rách), một buồng chuối xanh và bắp chuối tím
  // treo dưới tàu. Cao hơn người (như `tree`). `color` là màu lá.
  banana: ({ color, dark, line }) => {
    const F = PROP_FRAME.floor, top = F - 330;
    const leaf = (side, lift, length, tone) => {
      const x0 = 200 + side * 6, y0 = top + lift, x1 = 200 + side * length, y1 = y0 + 40 + lift * 0.3;
      return `<path d="M ${x0} ${y0} Q ${200 + side * length * 0.5} ${y0 - 105} ${x1} ${y1} Q ${200 + side * length * 0.62} ${y0 + 22} ${x0} ${y0 + 14} Z" fill="${tone}" stroke="${line}" stroke-width="1.4" stroke-linejoin="round"/>
        <path d="M ${x0} ${y0 + 3} Q ${200 + side * length * 0.55} ${y0 - 44} ${x1} ${y1}" fill="none" stroke="#e6f2c8" stroke-width="1.6" opacity=".7"/>
        <path d="M ${200 + side * length * 0.45} ${y0 - 30} l ${side * 6} 14 M ${200 + side * length * 0.7} ${y0 - 22} l ${side * 6} 14" stroke="${line}" stroke-width="1.2" opacity=".55"/>`;
    };
    return `
    <path d="M 182 ${F} Q 178 ${F - 170} 190 ${top + 10} L 210 ${top + 10} Q 222 ${F - 170} 218 ${F} Z" fill="#b9cf86" stroke="#6f8a45" stroke-width="1.6"/>
    <path d="M 194 ${F - 20} Q 192 ${F - 160} 197 ${top + 30} M 205 ${F - 30} Q 208 ${F - 150} 203 ${top + 40}" fill="none" stroke="#8fa862" stroke-width="2" opacity=".8"/>
    ${leaf(-1, 50, 175, dark)}${leaf(1, 40, 185, dark)}${leaf(-1, -5, 160, color)}${leaf(1, -15, 170, color)}
    <path d="M 196 ${top + 20} Q 190 ${top - 90} 206 ${top - 130} Q 214 ${top - 80} 206 ${top + 20} Z" fill="${color}" stroke="${line}" stroke-width="1.4"/>
    <path d="M 210 ${top + 40} q 22 10 30 50" fill="none" stroke="#6f8a45" stroke-width="4" stroke-linecap="round"/>
    ${[0, 1, 2].map((i) => `<path d="M ${224 + i * 3} ${top + 58 + i * 13} q 14 -4 24 4 q -12 6 -24 -4 z" fill="#9ccf5a" stroke="#5f8a2e" stroke-width="1"/>`).join('')}
    <path d="M 240 ${top + 92} q 10 10 4 30 q -12 -6 -10 -26 z" fill="#8c3a63" stroke="#5a2440" stroke-width="1.2"/>`;
  },
  // CHUM NƯỚC (lu sành): thân phình nâu men bóng, miệng loe, nắp gỗ tròn, một cái gáo dừa trên nắp. Cao chừng hông người.
  jar: ({ w = 120, color, dark, line }) => {
    const F = PROP_FRAME.floor, r = w / 2, h = w * 1.05, mouth = F - h;
    return `
    <path d="M ${200 - r * 0.55} ${mouth + 10} Q ${200 - r * 1.08} ${mouth + h * 0.35} ${200 - r * 0.78} ${F - 8} Q 200 ${F + 2} ${200 + r * 0.78} ${F - 8} Q ${200 + r * 1.08} ${mouth + h * 0.35} ${200 + r * 0.55} ${mouth + 10} Z" fill="${color}" stroke="${line}" stroke-width="1.6"/>
    <path d="M ${200 - r * 0.62} ${mouth + h * 0.42} Q 200 ${mouth + h * 0.5} ${200 + r * 0.62} ${mouth + h * 0.42}" fill="none" stroke="${dark}" stroke-width="2" opacity=".6"/>
    <path d="M ${200 - r * 0.6} ${mouth + h * 0.2} Q ${200 - r * 0.75} ${mouth + h * 0.45} ${200 - r * 0.55} ${mouth + h * 0.7}" fill="none" stroke="#ffffff" stroke-width="4" stroke-linecap="round" opacity=".28"/>
    <ellipse cx="200" cy="${mouth + 8}" rx="${r * 0.62}" ry="7" fill="${dark}" stroke="${line}" stroke-width="1.4"/>
    <ellipse cx="200" cy="${mouth + 2}" rx="${r * 0.66}" ry="7" fill="#b98a55" stroke="#6b4a2a" stroke-width="1.4"/>
    <path d="M ${200 - r * 0.5} ${mouth + 1} H ${200 + r * 0.5}" stroke="#8a6237" stroke-width="1.2" opacity=".7"/>
    <ellipse cx="${200 + r * 0.12}" cy="${mouth - 4}" rx="13" ry="6" fill="#6b4a2a" stroke="#3f2b18" stroke-width="1.2"/>
    <path d="M ${200 + r * 0.12 + 11} ${mouth - 5} l ${r * 0.45} -6" stroke="#8a6237" stroke-width="3" stroke-linecap="round"/>`;
  },
  // ĐỐNG RƠM: một đụn vàng tròn đỉnh quanh cây cọc, sợi rơm lởm chởm ở mép, chân đụn sẫm hơn. `w` bề ngang.
  haystack: ({ w = 260, color, dark, line }) => {
    const F = PROP_FRAME.floor, x0 = 200 - w / 2, x1 = 200 + w / 2, h = w * 0.9;
    const tufts = Array.from({ length: 9 }, (_, i) => { const x = x0 + 14 + (w - 28) * i / 8, y = F - 6 - Math.sin(Math.PI * i / 8) * h * 0.82; return `<path d="M ${x.toFixed(1)} ${y.toFixed(1)} l ${(i % 2 ? 6 : -6)} -9 M ${(x + 4).toFixed(1)} ${(y + 2).toFixed(1)} l ${(i % 2 ? -4 : 5)} -8" stroke="${dark}" stroke-width="1.4" stroke-linecap="round"/>`; }).join('');
    return `
    <path d="M 198 ${F - h - 26} V ${F - h + 10}" stroke="#6b4a2a" stroke-width="5" stroke-linecap="round"/>
    <path d="M ${x0} ${F} Q ${x0 - 4} ${F - h * 0.55} ${200 - w * 0.18} ${F - h * 0.88} Q 200 ${F - h - 8} ${200 + w * 0.18} ${F - h * 0.88} Q ${x1 + 4} ${F - h * 0.55} ${x1} ${F} Z" fill="${color}" stroke="${line}" stroke-width="1.6" stroke-linejoin="round"/>
    <path d="M ${x0 + 4} ${F - 4} Q 200 ${F - h * 0.2} ${x1 - 4} ${F - 4} Z" fill="${dark}" opacity=".45"/>
    <path d="M ${200 - w * 0.25} ${F - h * 0.5} q 10 -20 30 -26 M ${200 + w * 0.05} ${F - h * 0.62} q 14 -12 28 -12 M ${200 - w * 0.05} ${F - h * 0.3} q 18 -10 40 -6" fill="none" stroke="#fff3c0" stroke-width="2.4" stroke-linecap="round" opacity=".7"/>
    ${tufts}`;
  },
  // CỘT ĐÈN đường: cột mảnh, đế loe, chụp đèn ở đỉnh (cao hơn người).
  // ĐÈN CÂY trong nhà: đế tròn, thân mảnh, chụp vải hình nón cụt — bóng đèn trong chụp ở cao 0,82 × khung người.
  floorlamp: ({ color, dark, line }) => {
    const F = PROP_FRAME.floor, top = F - 400;
    return `
    <ellipse cx="200" cy="${F - 6}" rx="34" ry="8" fill="${dark}" stroke="${line}" stroke-width="1.4"/>
    <rect x="197" y="${top + 60}" width="6" height="${400 - 66}" fill="${dark}" stroke="${line}" stroke-width="1"/>
    <path d="M 168 ${top} H 232 L 252 ${top + 66} H 148 Z" fill="${color}" stroke="${line}" stroke-width="1.6" stroke-linejoin="round"/>
    <path d="M 172 ${top + 14} H 228" stroke="${line}" stroke-width="1" opacity=".25"/>
    <ellipse cx="200" cy="${top + 64}" rx="46" ry="6" fill="#fff3c4" opacity=".9"/>`;
  },
  // TV trên KỆ THẤP, màn hình quay ra người xem, đang chiếu (màn hình sáng xanh nhạt). Trong bối cảnh 3D lúc chiều / tối nó
  // là một nguồn sáng nhấp nháy đổi màu (`set.light` lamp `kind: 'screen'`).
  tv: ({ color, dark, line }) => {
    const F = PROP_FRAME.floor, cab = F - 54, y0 = cab - 12 - 96;
    return `
    <rect x="118" y="${cab}" width="164" height="50" rx="4" fill="#a47551" stroke="#6e4a30" stroke-width="1.4"/>
    <path d="M 200 ${cab} V ${cab + 50}" stroke="${line}" stroke-width="1" opacity=".35"/>
    <rect x="124" y="${F - 6}" width="10" height="6" fill="${dark}"/><rect x="266" y="${F - 6}" width="10" height="6" fill="${dark}"/>
    <rect x="186" y="${cab - 12}" width="28" height="12" fill="${dark}" stroke="${line}" stroke-width="1"/>
    <rect x="112" y="${y0}" width="176" height="100" rx="5" fill="${color}" stroke="${line}" stroke-width="1.4"/>
    <defs><linearGradient id="tvglow" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#d8f0ff"/><stop offset=".55" stop-color="#8cc4ee"/><stop offset="1" stop-color="#5a8fc4"/></linearGradient></defs>
    <rect x="118" y="${y0 + 6}" width="164" height="88" rx="2" fill="url(#tvglow)"/>
    <path d="M 118 ${y0 + 70} L 160 ${y0 + 46} L 190 ${y0 + 64} L 226 ${y0 + 36} L 282 ${y0 + 72} V ${y0 + 94} H 118 Z" fill="#ffffff" opacity=".22"/>`;
  },
  lamp: ({ color, dark, line }) => {
    const F = PROP_FRAME.floor;
    return `
    <path d="M 192 ${F} L 196 ${F - 560} L 204 ${F - 560} L 208 ${F} Z" fill="${color}" stroke="${line}" stroke-width="1.4"/>
    <rect x="182" y="${F - 22}" width="36" height="22" rx="4" fill="${dark}" stroke="${line}" stroke-width="1.4"/>
    <path d="M 176 ${F - 560} H 224 L 214 ${F - 600} H 186 Z" fill="${dark}" stroke="${line}" stroke-width="1.4"/>
    <rect x="188" y="${F - 562}" width="24" height="16" rx="3" fill="#fff3b0" stroke="${line}" stroke-width="1"/>`;
  },
  // LỒNG VẬN CHUYỂN thú cưng, nhìn ngang: thân nhựa bo tròn, quai xách, cửa lưới ở phía `door` ('right' mặc định). Đặt
  // host của lồng SAU host con vật trong HTML (lớp trên): con vật đi vào phía sau lồng là "ở trong lồng" — thân lồng che
  // nó, chỉ còn thấy qua cửa lưới. Cỡ theo khung người (400 × 470): `width` 150 vừa một con chó / mèo cỡ mặc định của cảnh.
  carrier: ({ w = 150, door = 'right', color, dark, line }) => {
    const F = PROP_FRAME.floor, h = w * 0.66, x0 = 200 - w / 2, top = F - h, d = door === 'left' ? -1 : 1;
    const dx = d > 0 ? 200 + w / 2 - 6 : x0 + 6, gate = Array.from({ length: 6 }, (_, n) => `M ${dx - d * (n + 1) * 1.6} ${top + 14 + n * 0} L ${dx - d * (n + 1) * 1.6} ${F - 10}`).join(' ');
    const doorX = d > 0 ? 200 + w / 2 - w * 0.34 : x0;
    return `
    <path d="M ${x0 + 10} ${top} H ${x0 + w - 10} Q ${x0 + w} ${top} ${x0 + w} ${top + 10} V ${F - 6} Q ${x0 + w} ${F} ${x0 + w - 6} ${F} H ${x0 + 6} Q ${x0} ${F} ${x0} ${F - 6} V ${top + 10} Q ${x0} ${top} ${x0 + 10} ${top} Z
             M ${doorX + 8} ${top + 12} V ${F - 10} H ${doorX + w * 0.34 - 8} V ${top + 12} Z" fill="${color}" fill-rule="evenodd" stroke="${line}" stroke-width="1.6"/>
    <path d="${Array.from({ length: 5 }, (_, n) => `M ${doorX + 8 + (n + 1) * (w * 0.34 - 16) / 6} ${top + 12} V ${F - 10}`).join(' ')} M ${doorX + 8} ${top + 12 + (h - 22) / 2} H ${doorX + w * 0.34 - 8}" stroke="${dark}" stroke-width="2.2"/>
    <path d="M ${x0 + 6} ${top + h * 0.55} H ${doorX + (d > 0 ? 0 : w * 0.34)}" stroke="${dark}" stroke-width="2" opacity=".6"/>
    <path d="M ${200 - w * 0.22} ${top} Q ${200} ${top - 30} ${200 + w * 0.22} ${top}" fill="none" stroke="${dark}" stroke-width="7" stroke-linecap="round"/>`;
  },
  // XE MÁY (xe tay ga) nhìn ngang, cỡ thật so với người: mặt yên cao `SCOOTER_SEAT` (khung), đầu xe về phía `facing`
  // ('right' mặc định). Vẽ trong hệ toạ độ riêng 360 × 270 (sàn ở 270, giữa yên ở x 150) rồi co về khung bằng một phép
  // biến đổi — lật ngang khi xe quay trái. Mỗi bánh là một nhóm `data-wheel` có nan hoa, xoay quanh tâm của nó bằng
  // `prop.roll()` khi xe chạy. Người lái ngồi đúng giữa yên (x 200 của khung): nâng rig lên `rideLift(rig)` đơn vị khung.
  scooter: ({ facing = 'right', color, dark, line }) => {
    const k = SCOOTER_K, d = facing === 'left' ? -1 : 1, w = (v) => (v / k).toFixed(2), tyre = '#2b2f36', rim = '#c9d1d9';
    const wheel = ([cx, cy]) => `<g data-wheel="1" data-cx="${cx}" data-cy="${cy}" transform="rotate(0 ${cx} ${cy})">
      <circle cx="${cx}" cy="${cy}" r="40" fill="${tyre}" stroke="#16191e" stroke-width="${w(1.6)}"/>
      <circle cx="${cx}" cy="${cy}" r="24.8" fill="${rim}" stroke="#16191e" stroke-width="${w(1.2)}"/>
      <path d="${[0, 72, 144, 216, 288].map((a) => `M ${cx} ${cy} L ${(cx + Math.sin(a * Math.PI / 180) * 24).toFixed(1)} ${(cy - Math.cos(a * Math.PI / 180) * 24).toFixed(1)}`).join(' ')}" stroke="#8a95a3" stroke-width="3.2" stroke-linecap="round"/>
      <circle cx="${cx}" cy="${cy}" r="7" fill="${tyre}"/></g>`;
    return `
    <g transform="translate(200 ${PROP_FRAME.floor}) scale(${(d * k).toFixed(4)} ${k.toFixed(4)}) translate(-150 -270)">
      ${SCOOTER_WHEELS.map(wheel).join('')}
      <path d="M 50 210 Q 40 156 100 152 H 206 L 222 200 L 258 124 L 272 124 L 246 210 Z" fill="${color}" stroke="${line}" stroke-width="${w(1.6)}" stroke-linejoin="round"/>
      <path d="M 52 194 Q 56 204 64 210 H 246 L 251 194 Z" fill="${dark}" opacity=".55"/>
      <path d="M 90 152 Q 96 ${SCOOTER_SEAT_TOP} 130 ${SCOOTER_SEAT_TOP} H 196 Q 214 ${SCOOTER_SEAT_TOP + 2} 210 152 Z" fill="#3b4450" stroke="#1f242b" stroke-width="${w(1.4)}" stroke-linejoin="round"/>
      <rect x="110" y="168" width="60" height="9" rx="4" fill="${rim}" stroke="${line}" stroke-width="${w(1)}"/>
      <path d="M 262 124 L 246 78" stroke="#3b4450" stroke-width="7" stroke-linecap="round"/>
      <path d="M 230 76 H 272" stroke="#2b2f36" stroke-width="7" stroke-linecap="round"/>
      <circle cx="272" cy="106" r="10" fill="#fff3b0" stroke="${line}" stroke-width="${w(1.2)}"/>
    </g>`;
  },
  // ĐỢT 39 A — QUẦY THANH TOÁN trên mặt bàn / quầy cao `on`: một kệ mica có MÃ QR (bên trái) và một máy quẹt thẻ (bên phải). Khách đưa
  // điện thoại tới mã QR (`payByQR(prop.qr)`), chạm thẻ vào màn hình máy (`payByCard(prop.reader)`).
  paystand: ({ on = 150, color, dark, line }) => {
    const top = PROP_FRAME.floor - on, q = PAY_QR(top), cell = 30 / 9;
    const bits = [];
    for (let r = 0; r < 9; r++) for (let c = 0; c < 9; c++) {
      const finder = (r < 3 && c < 3) || (r < 3 && c > 5) || (r > 5 && c < 3);
      if (!finder && ((r * 7 + c * 3 + r * c) % 3 === 0)) bits.push(`<rect x="${(q.x - 15 + c * cell).toFixed(2)}" y="${(q.y - 15 + r * cell).toFixed(2)}" width="${cell.toFixed(2)}" height="${cell.toFixed(2)}"/>`);
    }
    const finder = (x, y) => `<rect x="${x}" y="${y}" width="${cell * 3}" height="${cell * 3}" fill="none" stroke="#16232b" stroke-width="${cell * 0.8}"/><rect x="${x + cell}" y="${y + cell}" width="${cell}" height="${cell}"/>`;
    const r = PAY_READER(top);
    return `
    <rect x="148" y="${top - 6}" width="54" height="6" rx="2" fill="${dark}" stroke="${line}" stroke-width="1.200"/>
    <rect x="152" y="${top - 72}" width="46" height="66" rx="4" fill="#ffffff" stroke="${line}" stroke-width="1.400"/>
    <rect x="152" y="${top - 72}" width="46" height="12" rx="4" fill="${color}"/><path d="M 160 ${top - 66} h 22" stroke="#ffffff" stroke-width="3" stroke-linecap="round"/>
    <g fill="#16232b">${bits.join('')}${finder(q.x - 15, q.y - 15)}${finder(q.x + 15 - cell * 3, q.y - 15)}${finder(q.x - 15, q.y + 15 - cell * 3)}</g>
    <circle data-pay-qr="1" cx="${q.x}" cy="${q.y}" r="0.6" fill="none"/>
    <path d="M ${r.x - 17} ${top} L ${r.x - 15} ${top - 58} Q ${r.x - 15} ${top - 62} ${r.x - 11} ${top - 62} H ${r.x + 11} Q ${r.x + 15} ${top - 62} ${r.x + 15} ${top - 58} L ${r.x + 17} ${top} Z" fill="#2f3440" stroke="#15181e" stroke-width="1.300"/>
    <rect x="${r.x - 11}" y="${top - 57}" width="22" height="20" rx="2" fill="#bfe8d0"/>
    <path d="M ${r.x - 3} ${top - 51} q 3 3 0 7 M ${r.x + 1} ${top - 53} q 5 5 0 11 M ${r.x + 5} ${top - 55} q 7 7 0 15" stroke="#1f7a4d" stroke-width="1.4" fill="none" stroke-linecap="round"/>
    ${[0, 1, 2].map((row) => [-6, 0, 6].map((dx) => `<circle cx="${r.x + dx}" cy="${top - 29 + row * 7}" r="2" fill="#8a929e"/>`).join('')).join('')}
    <circle data-pay-reader="1" cx="${r.x}" cy="${r.y}" r="0.6" fill="none"/>`;
  },
  // ĐÈN ĐỌC PHIM X-QUANG (đợt 35): hộp đèn sáng trên một chân đứng có bánh xe, cao ngang vai người đứng cạnh nó, tấm phim
  // trong hộp — vẽ sẵn bộ xương một con chó nhìn ngang (`image`: ảnh phim của bạn thay vào). `spot` [0…1, 0…1]: chỗ người ta
  // chỉ trên phim (`showXray`) — phim vẽ sẵn có một vết rạn xương ở đó; điểm ấy là phần tử `data-xray-spot`, và `prop.spot`.
  xray: ({ w = XRAY_W, image, spot = XRAY_SPOT, color, dark, line }) => {
    const F = PROP_FRAME.floor, g = xrayFrame(w), { x0, y0, h, fx, fy, fw, fh } = g, px = (u) => (fx + u * fw).toFixed(1), py = (v) => (fy + v * fh).toFixed(1);
    const bone = (d, wide = 3.4) => `<path d="${d}" stroke="#9fb6cc" stroke-width="${(wide * 2.2).toFixed(1)}" fill="none" stroke-linecap="round" opacity=".28"/><path d="${d}" stroke="#e9f2fa" stroke-width="${wide}" fill="none" stroke-linecap="round"/>`;
    const sx = fx + spot[0] * fw, sy = fy + spot[1] * fh;
    // Phim vẽ sẵn: cột sống, sọ, xương sườn, chậu hông, chân trước (vết rạn ở `spot` khi nó nằm trên xương ấy) và chân sau.
    const film = image ? `<clipPath id="vgXray${xrayCount}"><rect x="${fx}" y="${fy}" width="${fw}" height="${fh}"/></clipPath>
      <image href="${String(image).replace(/"/g, '&quot;')}" x="${fx}" y="${fy}" width="${fw}" height="${fh}" preserveAspectRatio="xMidYMid slice" clip-path="url(#vgXray${xrayCount++})"/>` : `
      <rect x="${fx}" y="${fy}" width="${fw}" height="${fh}" fill="#0d1f33"/>
      <ellipse cx="${px(0.45)}" cy="${py(0.5)}" rx="${(fw * 0.46).toFixed(1)}" ry="${(fh * 0.38).toFixed(1)}" fill="#1d3854" opacity=".75"/>
      ${bone(`M ${px(0.1)} ${py(0.34)} Q ${px(0.42)} ${py(0.22)} ${px(0.74)} ${py(0.3)}`, 4)}
      ${[0.16, 0.24, 0.32, 0.4, 0.48, 0.56, 0.64].map((u) => `<rect x="${(fx + u * fw - 3).toFixed(1)}" y="${(fy + (0.27 - 0.06 * Math.sin(u * 4)) * fh - 4).toFixed(1)}" width="6" height="8" rx="2" fill="#f4f8fc"/>`).join('')}
      <ellipse cx="${px(0.85)}" cy="${py(0.3)}" rx="${(fw * 0.1).toFixed(1)}" ry="${(fh * 0.12).toFixed(1)}" fill="none" stroke="#e9f2fa" stroke-width="3"/>
      ${bone(`M ${px(0.79)} ${py(0.4)} L ${px(0.95)} ${py(0.42)}`, 2.6)}
      ${[0.36, 0.42, 0.48, 0.54, 0.6].map((u) => bone(`M ${px(u)} ${py(0.3)} Q ${px(u + 0.05)} ${py(0.48)} ${px(u - 0.01)} ${py(0.62)}`, 2)).join('')}
      <ellipse cx="${px(0.13)}" cy="${py(0.4)}" rx="${(fw * 0.07).toFixed(1)}" ry="${(fh * 0.08).toFixed(1)}" fill="none" stroke="#e9f2fa" stroke-width="3"/>
      ${bone(`M ${px(0.14)} ${py(0.46)} L ${px(0.2)} ${py(0.66)} L ${px(0.14)} ${py(0.9)}`)}
      ${bone(`M ${px(0.66)} ${py(0.38)} L ${px(0.67)} ${py(0.64)}`)}${bone(`M ${px(0.67)} ${py(0.66)} L ${px(0.69)} ${py(0.92)}`)}
      <path d="M ${(sx - 5).toFixed(1)} ${(sy - 2).toFixed(1)} l 3 2.5 l 2.5 -2 l 2.5 2.5 l 2.5 -2" stroke="#0d1f33" stroke-width="1.8" fill="none" stroke-linejoin="round"/>`;
    return `
    <path d="M 200 ${y0 + h} V ${F - 12} M 160 ${F - 10} H 240" stroke="${dark}" stroke-width="7" stroke-linecap="round"/>
    <circle cx="164" cy="${F - 5}" r="5" fill="#3b4450"/><circle cx="236" cy="${F - 5}" r="5" fill="#3b4450"/>
    <rect x="${x0}" y="${y0}" width="${w}" height="${h}" rx="6" fill="${color}" stroke="${line}" stroke-width="1.400"/>
    <rect x="${fx - 3}" y="${fy - 3}" width="${fw + 6}" height="${fh + 6}" rx="2" fill="#f4fbff"/>
    ${film}
    <rect x="${fx}" y="${fy}" width="${fw}" height="${fh}" fill="none" stroke="#f4fbff" stroke-width="1.2" opacity=".6"/>
    <rect x="${fx + 6}" y="${fy - 6}" width="18" height="5" rx="1.5" fill="#aeb6c0"/><rect x="${fx + fw - 24}" y="${fy - 6}" width="18" height="5" rx="1.5" fill="#aeb6c0"/>
    <circle data-xray-spot="1" cx="${sx.toFixed(1)}" cy="${sy.toFixed(1)}" r="0.6" fill="none"/>`;
  },
};

// Đèn đọc phim: bề ngang hộp mặc định, chỗ chỉ mặc định trên phim (vết rạn ở cẳng chân trước), khung hộp & phim trong khung 400 × 470.
const XRAY_W = 176, XRAY_SPOT = [0.675, 0.74];
// Đợt 39 A — quầy thanh toán: tâm mã QR và màn hình máy quẹt thẻ (khung 400 × 470), theo mặt quầy `top`.
const PAY_QR = (top) => ({ x: 175, y: top - 33 }), PAY_READER = (top) => ({ x: 226, y: top - 47 });
let xrayCount = 0;
function xrayFrame(w) {
  const h = Math.round(w * 0.7), x0 = 200 - w / 2, y0 = 118;
  return { x0, y0, h, fx: x0 + 9, fy: y0 + 9, fw: w - 18, fh: h - 18 };
}

// Xe máy: hệ toạ độ vẽ 360 × 270 (sàn 270), tâm hai bánh, mặt yên, và hệ số co về khung (1,22 — cỡ thật so với người
// mặc định: yên cao ≈ một nửa người đứng, như xe tay ga thật).
const SCOOTER_WHEELS = [[76, 228], [276, 228]];
const SCOOTER_SEAT_TOP = 130, SCOOTER_K = 1.22, SCOOTER_WHEEL_R = 40;
const SCOOTER_SEAT = PROP_FRAME.floor - (270 - SCOOTER_SEAT_TOP) * SCOOTER_K;   // y khung của mặt yên

// THẺ THÔNG BÁO trên màn hình (laptop quay ra người xem, màn hình để bàn): ẩn sẵn, `prop.notify()` bật nó lên. Nằm ở nửa
// dưới màn hình, rộng gần bằng màn hình; chữ cỡ theo bề ngang màn hình.
function noteCard(x, y, w, h) {
  const cw = w * 0.9, ch = Math.min(h * 0.46, cw * 0.32), cx = x + (w - cw) / 2, cy = y + h - ch - h * 0.06, f = ch * 0.3, icon = ch * 0.56;
  // Số ký tự vừa một dòng (chữ Arial ≈ 0,52 cỡ chữ mỗi ký tự, đậm ≈ 0,58): `notify` cắt bớt câu dài, thêm "…".
  const room = cw - ch * 0.55 - icon, fitTitle = Math.floor(room / (f * 0.58)), fitText = Math.floor(room / (f * 0.88 * 0.52));
  return `<g data-note="1" style="display:none" data-ox="${(cx + cw / 2).toFixed(1)}" data-oy="${(cy + ch / 2).toFixed(1)}" data-fit="${fitTitle},${fitText}">
      <rect x="${cx}" y="${cy}" width="${cw}" height="${ch}" rx="${(ch * 0.18).toFixed(1)}" fill="#ffffff" stroke="#c8d3da" stroke-width="1"/>
      <rect x="${cx + ch * 0.2}" y="${cy + (ch - icon) / 2}" width="${icon}" height="${icon}" rx="${(icon * 0.25).toFixed(1)}" fill="#2f9e8f"/>
      <circle cx="${cx + ch * 0.2 + icon / 2}" cy="${cy + ch / 2}" r="${(icon * 0.22).toFixed(1)}" fill="none" stroke="#ffffff" stroke-width="${(icon * 0.09).toFixed(2)}"/>
      <text data-note-title="1" x="${cx + ch * 0.35 + icon}" y="${cy + ch * 0.44}" font-family="Arial, sans-serif" font-size="${f.toFixed(1)}" font-weight="700" fill="#16303a" data-layout-ignore=""></text>
      <text data-note-text="1" x="${cx + ch * 0.35 + icon}" y="${cy + ch * 0.8}" font-family="Arial, sans-serif" font-size="${(f * 0.88).toFixed(1)}" fill="#3b5560" data-layout-ignore=""></text>
    </g>`;
}

// Mặt màn hình: nền sáng, hoặc ảnh lấp đầy (cắt theo khung). Mỗi lần vẽ một id cắt riêng.
let screenCount = 0;
function screen(x, y, w, h, image) {
  if (!image) return `<rect x="${x}" y="${y}" width="${w}" height="${h}" rx="2" fill="#8fd3ff"/><path d="M ${x + 8} ${y + 10} h ${w * 0.5} M ${x + 8} ${y + 20} h ${w * 0.35}" stroke="#fff" stroke-width="4" stroke-linecap="round" opacity=".7"/>`;
  const id = 'vgScreen' + (screenCount++);
  return `<clipPath id="${id}"><rect x="${x}" y="${y}" width="${w}" height="${h}" rx="2"/></clipPath><rect x="${x}" y="${y}" width="${w}" height="${h}" rx="2" fill="#fff"/>
    <image href="${String(image).replace(/"/g, '&quot;')}" x="${x}" y="${y}" width="${w}" height="${h}" preserveAspectRatio="xMidYMid slice" clip-path="url(#${id})"/>`;
}

// Màu mặc định theo loại (đồ gỗ nâu; máy tính xám bạc / đen).
const DEFAULT_COLOR = { paystand: '#2f9e8f', xray: '#e9eef1', scooter: '#2f9e8f', laptop: '#b8bfc8', monitor: '#2b2f36', bowl: '#d9534f', scale: '#c9d1d9', carrier: '#4fa3c7', tree: '#6aa873', banana: '#7cb342', jar: '#8a5a3a', haystack: '#e3be5c', lamp: '#3b4450', floorlamp: '#f1dfbd', tv: '#23262d' };
DEFAULT_COLOR.tub = '#5fb8e8';                 // đợt 42 F: sọc xanh nước trên thành chậu tắm

// ĐỢT 49 A — CHUỒNG LƯU TRÚ (gửi thú: `putInCage` / `takeOutOfCage`), nhìn thẳng, đứng trên sàn. HAI ĐẠO CỤ cùng cỡ, cùng chỗ: `cage` là LÒNG chuồng
// (vách sau, hai vách bên một tông tối, tấm nệm) vẽ SAU con vật; `cageFront` là KHUNG TRƯỚC + CỬA SONG (`data-cage-door49a`) vẽ TRƯỚC nó — con vật đứng
// giữa hai lớp là "ở trong chuồng": song cửa đè lên nó, thanh dưới che bàn chân. `width` × `height`: cỡ ngoài (khung người 400 × 470, mặc định 170 × 140);
// `door`: phía BẢN LỀ ('left' mặc định) — người mở cửa đứng phía bên kia (chốt). Cửa do rig người xoay quanh bản lề (`RigSVG._drawCages49a`).
const CAGE49A = { w: 170, h: 140, bar: 10, top: 20, rail: 16, line: '#5e4130', steel: '#eef3f6', wall: '#f6efe2', shade: '#dccfbb', mat: '#f3b6a0' };
// Hình học chung của hai lớp (khung 400 × 470): mép ngoài, ô cửa, bản lề, chốt, sàn trong chuồng.
export function cageShape49a({ w = CAGE49A.w, height = CAGE49A.h, door = 'left' } = {}) {
  const F = PROP_FRAME.floor, x0 = 200 - w / 2, x1 = 200 + w / 2, top = F - height, c = CAGE49A;
  const open = { x0: x0 + c.bar, x1: x1 - c.bar, y0: top + c.top, y1: F - c.rail };
  const hinge = door === 'right' ? open.x1 : open.x0, latch = door === 'right' ? open.x0 + 7 : open.x1 - 7;
  return { x0, x1, top, floor: F, open, door, hinge, latch: { x: latch, y: (open.y0 + open.y1) / 2 }, inside: { x: 200, y: F } };
}
DRAW.cage = ({ w, height, door = 'left', dark }) => {
  const g = cageShape49a({ w, height, door }), c = CAGE49A, d = 14;
  return `
    <rect x="${g.x0}" y="${g.top}" width="${g.x1 - g.x0}" height="${g.floor - g.top}" rx="6" fill="${c.shade}" stroke="${c.line}" stroke-width="1.6"/>
    <path d="M ${g.x0 + d} ${g.top + d} H ${g.x1 - d} V ${g.floor - 8} H ${g.x0 + d} Z" fill="${c.wall}" stroke="${c.line}" stroke-width="1" stroke-opacity=".45"/>
    <path d="M ${g.x0 + 2} ${g.top + 2} L ${g.x0 + d} ${g.top + d} M ${g.x1 - 2} ${g.top + 2} L ${g.x1 - d} ${g.top + d}" stroke="${c.line}" stroke-width="1" stroke-opacity=".45"/>
    <rect x="${g.x0 + d + 6}" y="${g.floor - 22}" width="${g.x1 - g.x0 - 2 * d - 12}" height="14" rx="7" fill="${c.mat}" stroke="${c.line}" stroke-width="1.2"/>
    <rect x="${g.x0}" y="${g.floor - 6}" width="${g.x1 - g.x0}" height="6" rx="2" fill="${dark}"/>`;
};
DRAW.cageFront = ({ w, height, door = 'left', color, dark }) => {
  const g = cageShape49a({ w, height, door }), c = CAGE49A, o = g.open, ow = o.x1 - o.x0, n = Math.max(4, Math.round(ow / 15));
  const bars = Array.from({ length: n - 1 }, (_, i) => o.x0 + ow * (i + 1) / n);
  const side = door === 'right' ? -1 : 1, hx = g.hinge - side * 1;
  return `
    <path d="M ${g.x0 + 6} ${g.top} H ${g.x1 - 6} Q ${g.x1} ${g.top} ${g.x1} ${g.top + 6} V ${g.floor} H ${g.x0} V ${g.top + 6} Q ${g.x0} ${g.top} ${g.x0 + 6} ${g.top} Z
             M ${o.x0} ${o.y0} V ${o.y1} H ${o.x1} V ${o.y0} Z" fill="${color}" fill-rule="evenodd" stroke="${c.line}" stroke-width="1.6" stroke-linejoin="round"/>
    <path d="M ${g.x0 + 3} ${g.floor - 5} H ${g.x1 - 3}" stroke="${dark}" stroke-width="4" stroke-linecap="round"/>
    <rect x="${200 - 22}" y="${g.top + 4}" width="44" height="12" rx="2" fill="#ffffff" stroke="${c.line}" stroke-width="1"/>
    <path d="M ${200 - 16} ${g.top + 8.5} H ${200 + 12} M ${200 - 16} ${g.top + 12} H ${200 + 4}" stroke="#9aa5ad" stroke-width="1.4" stroke-linecap="round"/>
    <g data-cage-door49a="" data-hinge="${g.hinge}" data-door="${door}" data-x0="${o.x0}" data-x1="${o.x1}" data-y0="${o.y0}" data-y1="${o.y1}">
      <rect x="${o.x0 + 1}" y="${o.y0 + 1}" width="${ow - 2}" height="${o.y1 - o.y0 - 2}" rx="2" fill="none" stroke="${c.line}" stroke-width="5.4"/>
      <rect x="${o.x0 + 1}" y="${o.y0 + 1}" width="${ow - 2}" height="${o.y1 - o.y0 - 2}" rx="2" fill="none" stroke="${c.steel}" stroke-width="3"/>
      <path d="${bars.map((x) => `M ${x.toFixed(1)} ${o.y0 + 2} V ${o.y1 - 2}`).join(' ')} M ${o.x0 + 2} ${(o.y0 + o.y1) / 2} H ${o.x1 - 2}" stroke="${c.line}" stroke-width="4.2" stroke-linecap="round"/>
      <path d="${bars.map((x) => `M ${x.toFixed(1)} ${o.y0 + 2} V ${o.y1 - 2}`).join(' ')} M ${o.x0 + 2} ${(o.y0 + o.y1) / 2} H ${o.x1 - 2}" stroke="${c.steel}" stroke-width="2" stroke-linecap="round"/>
      <rect x="${g.latch.x - 4}" y="${g.latch.y - 9}" width="8" height="18" rx="3" fill="${dark}" stroke="${c.line}" stroke-width="1.2"/>
    </g>
    <rect x="${hx - 3}" y="${o.y0 + 8}" width="6" height="12" rx="2" fill="${dark}" stroke="${c.line}" stroke-width="1"/>
    <rect x="${hx - 3}" y="${o.y1 - 20}" width="6" height="12" rx="2" fill="${dark}" stroke="${c.line}" stroke-width="1"/>`;
};
DEFAULT_COLOR.cage = '#6fb6d9'; DEFAULT_COLOR.cageFront = '#6fb6d9';      // khung sơn tĩnh điện xanh trời; song cửa inox sáng

// ĐỢT 50 C — LỒNG VẬN CHUYỂN có cửa mở được (`putInCarrier` / `takeOutOfCarrier` / `pickUpCarrier` / `putDownCarrier`), nhìn ngang. Như chuồng đợt 49 A:
// HAI LỚP cùng cỡ, cùng chỗ — `carrierBack` (lòng lồng tối + nệm, vẽ SAU con vật) và `carrierFront` (vỏ nhựa: nắp trên sáng, khay dưới tối, khe thông
// gió, cửa sổ hông có song, quai xách, CỬA LƯỚI ở đầu `door` — nhóm `data-carrier-door50c`, vẽ TRƯỚC nó). Con vật đứng giữa hai lớp là "ở trong lồng":
// vỏ che nó, chỉ thấy qua cửa lưới và cửa sổ hông. Cửa lưới xoay về phía người xem quanh bản lề ở MÉP TRONG (chốt ở mép ngoài, gần đầu lồng) — người
// đứng phía đầu có cửa. Cùng hình ấy là món đồ cầm tay `carrier` (runtime/parts.js `carrier50c`): xách ở quai, thả thõng bên hông.
// Cỡ `width` × `height` (khung 400 × 470, mặc định 150 × 112 — vừa một con mèo / chó nhỏ cỡ mặc định của cảnh, cùng đơn vị khung người).
const CARRIER50C = { w: 150, h: 112, line: '#4a3a30', steel: '#eef3f6', inside: '#3f4752', mat: '#f3c9a0' };
export function carrierShape50c({ w = CARRIER50C.w, height = CARRIER50C.h, door = 'right' } = {}) {
  const F = PROP_FRAME.floor, x0 = 200 - w / 2, x1 = 200 + w / 2, top = F - height, d = door === 'left' ? -1 : 1;
  // Cửa lưới: phần đầu lồng phía `door` (31 % bề dài), chừa viền vỏ 8 đơn vị; bản lề ở mép trong, chốt ở mép ngoài.
  const dw = Math.round(w * 0.31), ox0 = d > 0 ? x1 - 8 - dw : x0 + 8, open = { x0: ox0, x1: ox0 + dw, y0: top + 13, y1: F - 11 };
  const hinge = d > 0 ? open.x0 : open.x1, latch = d > 0 ? open.x1 - 6 : open.x0 + 6;
  // Cửa sổ hông (có song) ở nửa kia: thấy thân con vật trong lồng.
  const wx0 = d > 0 ? x0 + 12 : x1 - 12 - w * 0.4, side = { x0: wx0, x1: wx0 + w * 0.4, y0: top + 18, y1: top + 18 + height * 0.44 };
  // Lòng lồng (chỗ con vật đứng / nằm): trong vỏ, trừ viền.
  const room = { x0: x0 + 6, x1: x1 - 6, y0: top + 8, y1: F - 6 };
  return { x0, x1, top, floor: F, w, h: height, door, open, hinge, latch, side, room, grip: { x: 200, y: top - 23 }, inside: { x: 200, y: F - 6 } };
}
export function carrierBackSvg50c(g, { dark }) {
  const c = CARRIER50C;
  return `<path d="M ${g.x0 + 3} ${g.top + 12} Q ${g.x0 + 3} ${g.top + 3} ${g.x0 + 12} ${g.top + 3} H ${g.x1 - 12} Q ${g.x1 - 3} ${g.top + 3} ${g.x1 - 3} ${g.top + 12} V ${g.floor - 4} H ${g.x0 + 3} Z" fill="${c.inside}"/>
    <rect x="${g.x0 + 9}" y="${g.floor - 19}" width="${g.w - 18}" height="13" rx="6" fill="${c.mat}" stroke="${c.line}" stroke-width="1"/>
    <rect x="${g.x0 + 3}" y="${g.floor - 5}" width="${g.w - 6}" height="5" rx="2" fill="${dark}"/>`;
}
export function carrierFrontSvg50c(g, { color, dark }) {
  const c = CARRIER50C, o = g.open, sw = g.side, base = g.floor - g.h * 0.36, r = 13;
  const shell = `M ${g.x0 + r} ${g.top} H ${g.x1 - r} Q ${g.x1} ${g.top} ${g.x1} ${g.top + r} V ${g.floor - 5} Q ${g.x1} ${g.floor} ${g.x1 - 5} ${g.floor} H ${g.x0 + 5} Q ${g.x0} ${g.floor} ${g.x0} ${g.floor - 5} V ${g.top + r} Q ${g.x0} ${g.top} ${g.x0 + r} ${g.top} Z`;
  const holes = `M ${o.x0} ${o.y0 + 4} Q ${o.x0} ${o.y0} ${o.x0 + 4} ${o.y0} H ${o.x1 - 4} Q ${o.x1} ${o.y0} ${o.x1} ${o.y0 + 4} V ${o.y1} H ${o.x0} Z
             M ${sw.x0} ${sw.y0 + 6} Q ${sw.x0} ${sw.y0} ${sw.x0 + 6} ${sw.y0} H ${sw.x1 - 6} Q ${sw.x1} ${sw.y0} ${sw.x1} ${sw.y0 + 6} V ${sw.y1 - 6} Q ${sw.x1} ${sw.y1} ${sw.x1 - 6} ${sw.y1} H ${sw.x0 + 6} Q ${sw.x0} ${sw.y1} ${sw.x0} ${sw.y1 - 6} Z`;
  const n = 4, bars = Array.from({ length: n - 1 }, (_, i) => o.x0 + (o.x1 - o.x0) * (i + 1) / n);
  const sideBars = [1, 2].map((i) => sw.x0 + (sw.x1 - sw.x0) * i / 3);      // hai song cửa sổ hông
  const gx = g.grip.x, hw = g.w * 0.17;
  return `
    <path d="M ${gx - hw} ${g.top + 1} V ${g.top - 12} Q ${gx - hw} ${g.top - 24} ${gx - hw + 12} ${g.top - 24} H ${gx + hw - 12} Q ${gx + hw} ${g.top - 24} ${gx + hw} ${g.top - 12} V ${g.top + 1}" fill="none" stroke="${c.line}" stroke-width="9" stroke-linecap="round"/>
    <path d="M ${gx - hw} ${g.top + 1} V ${g.top - 12} Q ${gx - hw} ${g.top - 24} ${gx - hw + 12} ${g.top - 24} H ${gx + hw - 12} Q ${gx + hw} ${g.top - 24} ${gx + hw} ${g.top - 12} V ${g.top + 1}" fill="none" stroke="${dark}" stroke-width="6" stroke-linecap="round"/>
    <path d="${shell} ${holes}" fill="${color}" fill-rule="evenodd" stroke="${c.line}" stroke-width="1.6" stroke-linejoin="round"/>
    <path d="M ${g.x0} ${base} H ${g.x1} V ${g.floor - 5} Q ${g.x1} ${g.floor} ${g.x1 - 5} ${g.floor} H ${g.x0 + 5} Q ${g.x0} ${g.floor} ${g.x0} ${g.floor - 5} Z M ${o.x0} ${base} V ${o.y1} H ${o.x1} V ${base} Z" fill="${dark}" fill-rule="evenodd" stroke="${c.line}" stroke-width="1.4" stroke-linejoin="round"/>
    <path d="M ${g.x0 + 2} ${base} H ${g.x1 - 2}" stroke="${c.line}" stroke-width="1.4"/>
    ${[0.22, 0.78].map((f) => `<rect x="${g.x0 + g.w * f - 4}" y="${base - 4}" width="8" height="9" rx="2" fill="#f4f1ea" stroke="${c.line}" stroke-width="1"/>`).join('')}
    <path d="${sideBars.map((x) => `M ${x.toFixed(1)} ${sw.y0 + 1} V ${sw.y1 - 1}`).join(' ')}" stroke="${c.line}" stroke-width="3.6" stroke-linecap="round"/>
    <path d="${sideBars.map((x) => `M ${x.toFixed(1)} ${sw.y0 + 1} V ${sw.y1 - 1}`).join(' ')}" stroke="${c.steel}" stroke-width="1.8" stroke-linecap="round"/>
    <g data-carrier-door50c="" data-hinge="${g.hinge}" data-door="${g.door}" data-w="${g.w}" data-h="${g.h}" data-color="${color}" data-x0="${o.x0}" data-x1="${o.x1}" data-y0="${o.y0}" data-y1="${o.y1}">
      <rect x="${o.x0 + 1}" y="${o.y0 + 1}" width="${o.x1 - o.x0 - 2}" height="${o.y1 - o.y0 - 2}" rx="3" fill="none" stroke="${c.line}" stroke-width="5"/>
      <rect x="${o.x0 + 1}" y="${o.y0 + 1}" width="${o.x1 - o.x0 - 2}" height="${o.y1 - o.y0 - 2}" rx="3" fill="none" stroke="${c.steel}" stroke-width="2.6"/>
      <path d="${bars.map((x) => `M ${x.toFixed(1)} ${o.y0 + 2} V ${o.y1 - 2}`).join(' ')}" stroke="${c.line}" stroke-width="3.4" stroke-linecap="round"/>
      <path d="${bars.map((x) => `M ${x.toFixed(1)} ${o.y0 + 2} V ${o.y1 - 2}`).join(' ')}" stroke="${c.steel}" stroke-width="1.6" stroke-linecap="round"/>
      <rect x="${g.latch - 3}" y="${o.y0 + 6}" width="6" height="13" rx="2.5" fill="${dark}" stroke="${c.line}" stroke-width="1.1"/>
    </g>`;
}
DRAW.carrierBack = ({ w, height, door = 'right', dark }) => carrierBackSvg50c(carrierShape50c({ w, height, door }), { dark });
DRAW.carrierFront = ({ w, height, door = 'right', color, dark }) => carrierFrontSvg50c(carrierShape50c({ w, height, door }), { color, dark });
DEFAULT_COLOR.carrierBack = '#5bb5a2'; DEFAULT_COLOR.carrierFront = '#5bb5a2';      // nắp nhựa xanh ngọc, khay dưới tối hơn; cửa lưới inox sáng

// ĐỢT 54 — MÁY IN HOÁ ĐƠN nhỏ (in nhiệt) trên mặt bàn / quầy cao `on`: thân trắng xám, nắp tối, KHE RA GIẤY ở mép trên (`PRINTER54_SLOT`), một mẩu giấy
// ló ra và đèn xanh. Tờ hoá đơn trồi lên từ khe do NGƯỜI in vẽ (`printReceipt(prop.slot)` — runtime/person/desk54.js).
export const PRINTER54_SLOT = (top) => ({ x: 200, y: top - 27 });
DRAW.printer = ({ on = 150, color, dark, line }) => {
  const top = PROP_FRAME.floor - on, slot = PRINTER54_SLOT(top);
  return `
    <rect x="172" y="${top - 4}" width="56" height="4" rx="2" fill="${dark}" opacity=".55"/>
    <path d="M 174 ${top - 2} L 176 ${top - 24} Q 176 ${top - 28} 180 ${top - 28} H 220 Q 224 ${top - 28} 224 ${top - 24} L 226 ${top - 2} Z" fill="${color}" stroke="${line}" stroke-width="1.300" stroke-linejoin="round"/>
    <path d="M 178 ${top - 28} H 222 L 220 ${top - 20} H 180 Z" fill="${dark}" stroke="${line}" stroke-width="1" stroke-linejoin="round"/>
    <rect x="${slot.x - 15}" y="${slot.y - 1.2}" width="30" height="2.4" rx="1" fill="#1d2128"/>
    <path d="M ${slot.x - 11} ${slot.y} L ${slot.x - 11} ${slot.y - 4} L ${slot.x + 11} ${slot.y - 4} L ${slot.x + 11} ${slot.y} Z" fill="#fffdf6" stroke="${line}" stroke-width=".7"/>
    <circle cx="216" cy="${top - 11}" r="2" fill="#38c172" stroke="${line}" stroke-width=".6"/>
    <path d="M 182 ${top - 11} h 18" stroke="${dark}" stroke-width="1.6" stroke-linecap="round"/>
    <circle data-printer54-slot="1" cx="${slot.x}" cy="${slot.y}" r="0.6" fill="none"/>`;
};
DEFAULT_COLOR.printer = '#e9edf2';

export const PROP_KINDS = Object.keys(DRAW);

/**
 * Dựng một đạo cụ vào `host`.
 *   kind     'chair' | 'stool' | 'table' | 'counter' | 'plant' | 'laptop' | 'monitor' | 'bowl' | 'scale' | 'carrier' | 'tree' | 'banana' | 'jar' | 'haystack' | 'lamp' | 'floorlamp' | 'tv' | 'scooter' | 'xray' | 'paystand' | 'printer' | 'tub'
 *   options  { for, color, width, height, back, on, image, facing, fill, reading, spot }
 *     spot     đèn đọc phim (`xray`): chỗ chỉ trên phim, [0…1, 0…1] tính từ góc trên trái tấm phim (mặc định [0.675, 0.74])
 *     for      rig NGƯỜI sẽ ngồi lên (ghế, ghế đẩu) — mặt ghế tự khớp chiều cao ngồi của nhân vật ấy
 *     color    màu chính (#rrggbb); màu tối và màu nét tự suy
 *     width    bề rộng, đơn vị khung (ghế 108, ghế đẩu 84, bàn 230, quầy 300, chậu cây 120)
 *     height   chiều cao bàn / quầy tính từ sàn, đơn vị khung (150); chậu tắm (`tub`): mép trên vành trước (40)
 *     back     chiều cao lưng ghế tính từ mặt ghế (92)
 *     on       máy tính: chiều cao mặt bàn / quầy nó đặt lên, tính từ sàn (150 — khớp bàn, quầy mặc định)
 *     image    máy tính: ảnh trên màn hình (đường dẫn / URL); laptop chỉ hiện khi `facing: 'viewer'`
 *     facing   laptop: 'away' (nắp quay ra người xem — máy của người đứng sau bàn) | 'viewer'; xe máy: 'right' (mặc định) | 'left'
 *     fill     bát: 'food' (hạt, mặc định) | 'water' | 'empty'
 *     reading  cân: chữ trên màn hình số, vd. '4.2 kg'
 *     door     lồng vận chuyển: phía có cửa lưới, 'right' (mặc định) | 'left'; chuồng (`cage` / `cageFront`, đợt 49 A): phía BẢN LỀ cửa, 'left' (mặc định) | 'right'
 *     (đợt 50 C) `carrierBack` = lòng lồng vận chuyển (vẽ SAU con vật), `carrierFront` = vỏ + cửa lưới ở đầu `door` ('right' mặc định) — cùng cỡ (150 × 112), cùng host
 *     (đợt 49 A) `cage` = lòng chuồng (vẽ SAU con vật), `cageFront` = khung trước + cửa song (vẽ TRƯỚC nó) — cùng `width` / `height` (cỡ ngoài, 170 × 140), cùng host
 * Trả về { svg, kind, seatY, notify }; xe máy thêm `rideLift(rig)` (nâng người lái bao nhiêu đơn vị khung để ngồi trên yên)
 * và `roll(distance, duration, ease)` (timeline quay bánh khi xe đi `distance` đơn vị khung). Host nên có cùng `bottom` và
 * `height` với host của nhân vật.
 */
export function createProp(host, kind, options = {}) {
  if (!DRAW[kind]) throw new Error(`[character] no prop "${kind}" (available: ${PROP_KINDS.join(', ')})`);
  const { color = DEFAULT_COLOR[kind] || '#8a6245', width, height, back, on, image, facing, fill, reading, door, spot } = options;
  if (spot !== undefined && !(kind === 'xray' && Array.isArray(spot) && spot.length === 2 && spot.every((v) => typeof v === 'number' && v >= 0 && v <= 1)))
    throw new Error(`[character] prop "${kind}": spot is for the "xray" viewer, [x, y] with both between 0 and 1 (a point on the film), got ${JSON.stringify(spot)}`);
  if (door !== undefined && door !== 'left' && door !== 'right') throw new Error(`[character] prop "${kind}": door must be 'left' or 'right', got ${JSON.stringify(door)}`);
  if (fill !== undefined && !['food', 'water', 'empty'].includes(fill)) throw new Error(`[character] prop "${kind}": fill must be 'food', 'water' or 'empty', got ${JSON.stringify(fill)}`);
  if (reading !== undefined && typeof reading !== 'string') throw new Error(`[character] prop "${kind}": reading must be a string such as '4.2 kg'`);
  if (!/^#[0-9a-f]{6}$/i.test(color)) throw new Error(`[character] prop "${kind}": color must be #rrggbb, got ${JSON.stringify(color)}`);
  if (kind === 'scooter') {
    if (facing !== undefined && facing !== 'right' && facing !== 'left') throw new Error(`[character] prop "scooter": facing must be 'right' or 'left', got ${JSON.stringify(facing)}`);
  } else if (facing !== undefined && facing !== 'away' && facing !== 'viewer') throw new Error(`[character] prop "${kind}": facing must be 'away' or 'viewer', got ${JSON.stringify(facing)}`);
  if (image !== undefined && typeof image !== 'string') throw new Error(`[character] prop "${kind}": image must be a path or URL string`);
  if (on !== undefined && !(typeof on === 'number' && on >= 0)) throw new Error(`[character] prop "${kind}": on must be a number ≥ 0 (frame units above the floor), got ${JSON.stringify(on)}`);
  for (const [name, value] of Object.entries({ width, height, back }))
    if (value !== undefined && !(typeof value === 'number' && value > 0)) throw new Error(`[character] prop "${kind}": ${name} must be a positive number (frame units), got ${JSON.stringify(value)}`);
  const sitter = options.for;
  if (sitter !== undefined && typeof (sitter && sitter.seatY) !== 'function') throw new Error(`[character] prop "${kind}": \`for\` must be a person rig (createCharacter(...).rig)`);
  const seat = kind === 'scooter' ? SCOOTER_SEAT : sitter ? sitter.seatY() : SEAT_DEFAULT;
  const o = { seat, color, dark: shade(color, -0.28), line: shade(color, -0.55) };
  if (width !== undefined) o.w = width;
  if (height !== undefined) o.height = height;
  if (back !== undefined) o.back = back;
  if (on !== undefined) o.on = on;
  if (image !== undefined) o.image = image;
  if (facing !== undefined) o.facing = facing;
  if (fill !== undefined) o.fill = fill;
  if (reading !== undefined) o.reading = reading;
  if (door !== undefined) o.door = door;
  if (spot !== undefined) o.spot = spot;
  host.style.aspectRatio = `${PROP_FRAME.w}/${PROP_FRAME.h}`;
  host.innerHTML = `<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 ${PROP_FRAME.w} ${PROP_FRAME.h}" width="100%" height="100%" style="display:block;overflow:visible" data-prop="${kind}">${DRAW[kind](o)}
  </svg>`;
  const svg = host.firstElementChild;
  const prop = { svg, kind, seatY: seat, notify: (message, opts) => notifyOn(svg, kind, message, opts) };
  // ĐỢT 49 A: chuồng — hình học trong khung 400 × 470 (ô cửa, bản lề, chốt, sàn trong chuồng) cho `putInCage` / `takeOutOfCage`.
  if (kind === 'cage' || kind === 'cageFront') prop.cage = cageShape49a({ w: o.w, height: o.height, door: o.door });
  // ĐỢT 50 C: lồng vận chuyển có cửa mở được — hình học trong khung 400 × 470 (cửa lưới, bản lề, chốt, lòng lồng, quai) cho các động tác lồng.
  if (kind === 'carrierBack' || kind === 'carrierFront') prop.carrier = carrierShape50c({ w: o.w, height: o.height, door: o.door });
  if (kind === 'xray') {
    // CHỖ CHỈ trên phim, trong khung 400 × 470 (`showXray` của người đứng cạnh, cùng cỡ host): `rig.showXray(prop.spot)`.
    const g = xrayFrame(o.w || XRAY_W), at = o.spot || XRAY_SPOT;
    prop.spot = { x: +(g.fx + at[0] * g.fw).toFixed(1), y: +(g.fy + at[1] * g.fh).toFixed(1) };
  }
  if (kind === 'printer') prop.slot = PRINTER54_SLOT(PROP_FRAME.floor - (o.on === undefined ? 150 : o.on));      // đợt 54: khe ra giấy — đích của `printReceipt`
  if (kind === 'paystand') {
    // Đợt 39 A: mã QR và màn hình máy quẹt thẻ trong khung 400 × 470 — đích của `payByQR` / `payByCard` cho người cùng cỡ host.
    const top = PROP_FRAME.floor - (o.on === undefined ? 150 : o.on);
    prop.qr = PAY_QR(top); prop.reader = PAY_READER(top);
  }
  if (kind === 'scooter') {
    // Người cầm lái ngồi trên yên: rig ở thế `ride` có hông ở `rideSeatY()` khi chân chạm sàn — nâng nó lên bấy nhiêu đơn vị
    // khung (nhân với chiều cao host / 470 để ra px) thì hông nằm trên mặt yên, chân đặt lên sàn để chân.
    prop.rideLift = (rig) => {
      if (typeof (rig && rig.rideSeatY) !== 'function') throw new Error('[character] prop "scooter": rideLift(rig) needs a person rig');
      return Math.max(0, rig.rideSeatY() - SCOOTER_SEAT);
    };
    // BÁNH XE LĂN: xe đi được `distance` đơn vị khung (dương = về phía đầu xe) trong `duration` giây → mỗi bánh quay
    // distance / bán kính. Trả về một timeline để đặt vào timeline của cảnh (cùng `ease` với chuyển động của xe).
    prop.roll = (distance, duration, ease = 'power2.out') => {
      const turn = distance / (SCOOTER_WHEEL_R * SCOOTER_K) * 180 / Math.PI, t = gsap.timeline();
      svg.querySelectorAll('[data-wheel]').forEach((g) => {
        const c = `${g.dataset.cx} ${g.dataset.cy}`;
        t.fromTo(g, { attr: { transform: `rotate(0 ${c})` } }, { attr: { transform: `rotate(${turn.toFixed(2)} ${c})` }, duration, ease }, 0);
      });
      return t;
    };
  }
  return prop;
}

/**
 * THÔNG BÁO trên màn hình của đạo cụ (`monitor`, hay `laptop` quay ra người xem): trả về một timeline GSAP (paused) — thẻ
 * thông báo bật lên ở nửa dưới màn hình, giữ `hold` giây rồi tắt. `message`: một chuỗi (tiêu đề) hoặc { title, text }.
 *   tl.add(prop.notify({ title: 'Lịch hẹn mới', text: 'Bé Milo — 15:00' }).paused(false), 4);
 * Thẻ vẽ trong SVG của đạo cụ nên đi theo đạo cụ (cả trong bối cảnh 3D). Phát lại qua setter: tua kiểu nào cũng đúng.
 */
function notifyOn(svg, kind, message, { hold = 2.5 } = {}) {
  const card = svg.querySelector('[data-note]');
  if (!card) throw new Error(`[character] notify: the "${kind}" prop has no screen showing — a monitor, or a laptop with facing: 'viewer'`);
  const note = typeof message === 'string' ? { title: message, text: '' } : (message || {});
  const [fitTitle, fitText] = card.getAttribute('data-fit').split(',').map(Number);
  const fit = (text, n) => (text.length <= n ? text : text.slice(0, Math.max(1, n - 1)).trimEnd() + '…');
  card.querySelector('[data-note-title]').textContent = fit(String(note.title || ''), fitTitle);
  card.querySelector('[data-note-text]').textContent = fit(String(note.text || ''), fitText);
  const ox = card.getAttribute('data-ox'), oy = card.getAttribute('data-oy');
  const show = (k) => {
    card.style.display = k > 0.01 ? '' : 'none';
    card.setAttribute('transform', `translate(${ox} ${oy}) scale(${(0.6 + 0.4 * k).toFixed(3)}) translate(${-ox} ${-oy})`);      // k vượt 1 một chút (back.out): thẻ nảy lên
    card.style.opacity = Math.min(1, k).toFixed(3);
  };
  const state = { _k: 0, get k() { return this._k; }, set k(v) { this._k = v; show(v); } };
  const tl = gsap.timeline({ paused: true });
  tl.to(state, { k: 1, duration: 0.35, ease: 'back.out(1.8)' }, 0).to(state, { k: 0, duration: 0.3, ease: 'power2.in' }, 0.35 + hold);
  return tl;
}
