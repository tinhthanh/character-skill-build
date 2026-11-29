// phone-view.js — ĐỢT 51: GÓC NHÌN THỨ NHẤT "CẦM ĐIỆN THOẠI" (POV). Bàn tay của chính nhân vật cầm một chiếc điện thoại ở giữa — dưới
// khung, màn hình quay về người xem với GIAO DIỆN THẬT bằng HTML (chữ nét, sửa được, dịch được): màn hình khoá + thông báo trượt
// vào, chạm mở → khung chat (bong bóng tin từng cái, dấu "đang soạn", câu trả lời, nút trả lời nhanh), màn hình chính biểu tượng chung.
//
// BÀN TAY VẼ PHẲNG theo kiểu nhân vật: viền nâu, màu tươi phẳng, một tông bóng; màu da và tay áo lấy từ người cầm (`holder`). Không 3D.
// Viền liền một khối: mỗi lớp vẽ HAI lần — lần đầu nét viền dày (màu viền) tô kín, lần sau tô màu không nét — các khối chồng nhau
// (ngón cái mọc từ gò bàn tay) ra một đường bao chung, không vạch ngang chỗ nối.
//
// MỌI THỨ LÀ HÀM CỦA THỜI GIAN TIMELINE (HyperFrames dựng bằng cách tua): chỉ có tween GSAP trên một timeline con — không hẹn giờ,
// không ngẫu nhiên. Rung tay nhẹ là một bộ dao động sin đọc thời gian qua một setter (như `set.drive`), tua tới đâu cũng đúng.
//
//   const pov = createPhoneView(element, { width: 1080, height: 1920, holder: rig, from: 'PHÒNG KHÁM THÚ Y MẪU',
//                                          messages: ['Nhắc lịch: …'], chip: 'Xác nhận' });
//   tl.add(pov.play(10), 12.4);          // hiện suốt 10 s từ giây 12,4; luồng màn hình dài `pov.duration` giây
//
// Kích thước theo khung: điện thoại cao `size` × chiều cao khung (dọc 0,5; ngang 0,8), đỉnh ở `top` × chiều cao, giữa ở `x` × bề ngang.

const FONT = "system-ui, -apple-system, 'Segoe UI', Roboto, 'Noto Sans', 'Helvetica Neue', Arial, sans-serif";
const ASPECT = 0.47;                       // bề ngang / chiều cao thân máy
const SCREENS = ['lock', 'home', 'chat'];
const STEP_NAMES = ['wait', 'banner', 'open', 'tap', 'typing', 'message', 'reply', 'chip', 'choose', 'scroll', 'screen'];
const OPTION_KEYS = ['width', 'height', 'holder', 'colors', 'hand', 'size', 'top', 'x', 'dim', 'screen', 'time', 'date', 'app', 'from', 'avatar',
                     'messages', 'reply', 'chip', 'steps', 'hold', 'labels', 'status'];
const LABELS = { now: 'bây giờ', typing: 'đang soạn tin…', input: 'Nhắn tin', online: 'Đang hoạt động', today: 'Hôm nay', app: 'Tin nhắn' };
// Biểu tượng CHUNG của màn hình chính (không logo thật): màu nền + nét trắng (path 24 × 24) + nhãn.
const HOME_ICONS = [
  ['#4cb782', 'M7 4h3l1.5 4-2 1.5a10 10 0 0 0 5 5l1.5-2 4 1.5v3a2 2 0 0 1-2 2A15 15 0 0 1 5 6a2 2 0 0 1 2-2z', 'Điện thoại'],
  ['#3d9bd9', 'M4 6h16v9H9l-4 3v-3H4z', 'Tin nhắn'],
  ['#6c7686', 'M4 8h4l2-2h4l2 2h4v10H4zM12 10a3.2 3.2 0 1 0 0 6.4 3.2 3.2 0 0 0 0-6.4z', 'Máy ảnh'],
  ['#f2f2f2', 'M5 6h14v13H5zM5 10h14M9 4v4M15 4v4', 'Lịch', '#e5534b'],
  ['#f0a43a', 'M4 18l5-6 4 4 3-3 4 5zM16 7a2 2 0 1 0 0.01 0', 'Ảnh'],
  ['#2d3440', 'M12 4a8 8 0 1 0 0 16 8 8 0 0 0 0-16zM12 7v5l3 2', 'Đồng hồ'],
  ['#8a94a3', 'M12 8a4 4 0 1 0 0 8 4 4 0 0 0 0-8zM12 3v3M12 18v3M3 12h3M18 12h3M5.6 5.6l2.1 2.1M16.3 16.3l2.1 2.1M5.6 18.4l2.1-2.1M16.3 7.7l2.1-2.1', 'Cài đặt'],
  ['#4a7fe0', 'M4 7h16v11H4zM4 7l8 6 8-6', 'Thư'],
  ['#e8566b', 'M10 17a2.5 2.5 0 1 1-2.5-2.5c.9 0 1.6.4 2.5 1V5l9-2v11a2.5 2.5 0 1 1-2.5-2.5c.9 0 1.6.4 2.5 1', 'Nhạc'],
  ['#5bbf6a', 'M12 3a6 6 0 0 0-6 6c0 4.5 6 11 6 11s6-6.5 6-11a6 6 0 0 0-6-6zM12 7a2 2 0 1 0 0 4 2 2 0 0 0 0-4z', 'Bản đồ'],
  ['#4fb0e8', 'M9 9a4 4 0 1 1 6 3.5M6 17h11a3 3 0 0 0 0-6 5 5 0 0 0-9.5-1A3.5 3.5 0 0 0 6 17z', 'Thời tiết'],
  ['#f4c84a', 'M6 4h12v16H6zM9 9h6M9 12h6M9 15h4', 'Ghi chú'],
];
const PAW = 'M12 13c-3 0-5.5 3-5.5 5 0 1.4 1.2 2 2.5 2 1.2 0 2-.6 3-.6s1.8.6 3 .6c1.3 0 2.5-.6 2.5-2 0-2-2.5-5-5.5-5zM7 12.2a1.9 2.4 0 1 0 0-.01zM10 9a2 2.6 0 1 0 0-.01zM14 9a2 2.6 0 1 0 0-.01zM17 12.2a1.9 2.4 0 1 0 0-.01z';
const clamp = (v, a, b) => Math.max(a, Math.min(b, v));
const esc = (text) => String(text).replace(/[&<>"]/g, (c) => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]));
const num = (v) => +v.toFixed(2);
// Màu sáng / tối đi (như `chinhSang` của rig — chép ở đây để mô-đun đứng riêng).
const shade = (hex, k) => {
  const m = /^#?([0-9a-f]{6})$/i.exec(String(hex || '').trim());
  if (!m) return hex;
  const n = parseInt(m[1], 16), ch = [n >> 16, (n >> 8) & 255, n & 255].map((c) => Math.round(k < 0 ? c * (1 + k) : c + (255 - c) * k));
  return '#' + ch.map((c) => clamp(c, 0, 255).toString(16).padStart(2, '0')).join('');
};

/** Các bước mặc định của luồng màn hình, từ dữ liệu: thông báo → chạm mở → các tin còn lại (đang soạn…) → nút trả lời / câu trả lời. */
export function phoneSteps51({ screen = 'lock', messages = [], reply = null, chip = null, hold = 1.0 } = {}) {
  const list = (Array.isArray(messages) ? messages : [messages]).filter((m) => m != null && String(m).trim()).map(String);
  const steps = [['wait', 0.5]];
  const read = (text) => num(clamp(0.8 + String(text).length * 0.03, 1.0, 2.8));      // giây đọc một tin
  let rest = list;
  if (screen !== 'chat' && list.length) {
    steps.push(['banner'], ['wait', read(list[0]) * 0.75], ['open'], ['wait', read(list[0]) * 0.6]);
    rest = list.slice(1);
  }
  for (const text of rest) steps.push(['typing', 0.9], ['message', text], ['wait', read(text)]);
  if (chip) steps.push(['chip', chip], ['wait', 0.7], ['choose', reply || chip], ['wait', 1.1]);
  else if (reply) steps.push(['wait', 0.4], ['reply', reply], ['wait', 1.1]);
  steps.push(['wait', hold]);
  return steps;
}

/**
 * GÓC NHÌN CẦM ĐIỆN THOẠI trong `root` (một phần tử phủ cả khung, thường là một `.clip`). Trả về { root, duration, steps, play(total), probe() }.
 *   width / height   cỡ khung (px)            holder   rig người cầm (màu da, tay áo, viền) — hay colors { skin, skinShadow, sleeve, sleeveShadow, outline, longSleeve }
 *   hand             'right' | 'left'          size / top / x   chiều cao máy, đỉnh máy (phần của chiều cao khung), giữa máy (phần của bề ngang)
 *   dim              0…0.7 tối nền cho màn hình nổi lên (mặc định 0,28)
 *   screen           'lock' | 'home' | 'chat' — màn hình lúc đầu
 *   time / date      đồng hồ / ngày trên màn hình khoá — bỏ trống thì không có (không tự bịa giờ)
 *   app / from / avatar   nhãn ứng dụng của thông báo (chung: "Tin nhắn"), người gửi, ảnh đại diện ('paw' | 'initials')
 *   messages         các tin đến (tin đầu là nội dung thông báo); reply — câu trả lời; chip — nút trả lời nhanh ("Xác nhận")
 *   steps            luồng tự viết: ['wait', s] ['banner'] ['open'] ['tap', 'banner' | 'chip' | [fx, fy]] ['typing', s] ['message', text]
 *                    ['reply', text] ['chip', text] ['choose', text?] ['scroll', phần màn hình] ['screen', 'lock' | 'home' | 'chat']
 *   labels           chữ giao diện (now, typing, input, online, today, app) — để dịch
 */
export function createPhoneView(root, options = {}) {
  if (!root || !root.appendChild) throw new Error('[character] phoneView(element, …): element must be an element');
  for (const key of Object.keys(options)) if (!OPTION_KEYS.includes(key)) throw new Error(`[character] phoneView: unknown option "${key}" (${OPTION_KEYS.join(', ')})`);
  const W = +options.width || root.clientWidth || 1920, H = +options.height || root.clientHeight || 1080, portrait = H > W;
  const hand = options.hand || 'right';
  if (!['right', 'left'].includes(hand)) throw new Error(`[character] phoneView: hand must be "right" or "left" — got ${JSON.stringify(hand)}`);
  const screen0 = options.screen || 'lock';
  if (!SCREENS.includes(screen0)) throw new Error(`[character] phoneView: screen must be ${SCREENS.join(', ')} — got ${JSON.stringify(screen0)}`);
  const size = options.size != null ? +options.size : portrait ? 0.52 : 0.86;
  if (!(size >= 0.3 && size <= 0.95)) throw new Error(`[character] phoneView: size is the phone height as a share of the frame height, 0.3–0.95 — got ${options.size}`);
  const dim = options.dim != null ? +options.dim : 0.28;
  if (!(dim >= 0 && dim <= 0.7)) throw new Error(`[character] phoneView: dim must be 0–0.7 — got ${options.dim}`);
  const labels = { ...LABELS, ...(options.labels || {}) };
  const messages = (Array.isArray(options.messages) ? options.messages : options.messages != null ? [options.messages] : []).map(String);
  const steps = options.steps || phoneSteps51({ screen: screen0, messages, reply: options.reply, chip: options.chip, hold: options.hold != null ? +options.hold : 1.0 });
  if (!Array.isArray(steps)) throw new Error('[character] phoneView: steps must be a list such as [["banner"], ["open"], ["message", "…"]]');

  // ── MÀU: từ người cầm (rig.mau — khoá nội bộ), hay `colors` tự cho ──
  const m = (options.holder && options.holder.mau) || {}, c0 = options.colors || {};
  const skin = c0.skin || m.da || '#f1c3a0', skinShadow = c0.skinShadow || m.daToi || shade(skin, -0.12);
  const sleeve = c0.sleeve || m.ao || '#4a8ed6', sleeveShadow = c0.sleeveShadow || m.aoToi || shade(sleeve, -0.21);
  const outline = c0.outline || m.vien || '#3b2a2e';
  const longSleeve = c0.longSleeve != null ? !!c0.longSleeve : !!(options.holder && options.holder.nv && options.holder.nv.tayDai);

  // ── HÌNH HỌC (px của khung) ──
  const Hp = Math.round(H * size), Wp = Math.round(Hp * ASPECT);
  const left = Math.round(W * (options.x != null ? +options.x : 0.5) - Wp / 2);
  const top = Math.round(H * (options.top != null ? +options.top : portrait ? 0.43 - size / 2 : 0.05));      // dọc: giữa máy ở 43 % chiều cao khung
  if (left < 0 || left + Wp > W || top < 0 || top + Hp > H) throw new Error(`[character] phoneView: the phone (${Wp} × ${Hp} px at ${left}, ${top}) does not fit in the ${W} × ${H} frame — lower "size" or move "top" / "x"`);
  const bezel = Math.round(Wp * 0.034), R = Math.round(Wp * 0.15), Ws = Wp - 2 * bezel, Hs = Hp - 2 * bezel;
  const u = Ws / 16.5;                         // đơn vị chữ của giao diện (~ 1/20 bề ngang màn hình) — to hơn điện thoại thật cho khung video đọc được
  const sw = Math.max(2, Wp * 0.011);         // nét viền bàn tay

  root.innerHTML = '';
  root.style.pointerEvents = 'none';
  root.dataset.pov51 = '';
  const el = (tag, css, html = '', parent = null) => { const e = document.createElement(tag); if (css) e.style.cssText = css; if (html) e.innerHTML = html; (parent || root).appendChild(e); return e; };
  // Nền tối dần từ trên (chỗ màn hình nổi lên) — không làm mờ (bộ lọc blur toàn khung tốn thời gian dựng).
  const shadeEl = el('div', `position:absolute;inset:0;background:linear-gradient(rgba(8,10,18,${num(dim * 0.75)}),rgba(8,10,18,${num(dim)}) 55%,rgba(8,10,18,${num(Math.min(0.85, dim * 1.4))}))`);
  shadeEl.dataset.pov51Dim = '';
  // Hai lớp: `sway` (rung tay chậm, theo thời gian) chứa `grip` (rung máy, dời máy khi với xa) chứa tay sau / máy / tay trước.
  const sway = el('div', `position:absolute;left:${left}px;top:${top}px;width:${Wp}px;height:${Hp}px;transform-origin:50% 90%`);
  const grip = el('div', 'position:absolute;inset:0', '', sway);
  const mirror = hand === 'left' ? ` transform="translate(${Wp} 0) scale(-1 1)"` : '';
  const svgOf = (inner, extra = '') => `<svg xmlns="http://www.w3.org/2000/svg" width="${Wp}" height="${Hp}" viewBox="0 0 ${Wp} ${Hp}" style="position:absolute;left:0;top:0;overflow:visible${extra}"><g${mirror}>${inner}</g></svg>`;
  // Hai lần vẽ: viền (nét dày tô kín) rồi màu.
  const twice = (shapes, fill) => `<g fill="${outline}" stroke="${outline}" stroke-width="${num(sw * 2)}" stroke-linejoin="round">${shapes}</g><g fill="${fill}">${shapes}</g>`;
  const X = (f) => num(f * Wp), Y = (f) => num(f * Hp);
  // ── TAY SAU: lòng bàn tay sau máy, cổ tay + cẳng tay (tay áo) xuống mép dưới khung ──
  const below = H - top;                      // tới mép dưới khung (đơn vị px, gốc ở đỉnh máy)
  const palm = `<path d="M ${X(0.28)} ${Y(0.6)} C ${X(0.55)} ${Y(0.52)} ${X(1.02)} ${Y(0.55)} ${X(1.13)} ${Y(0.68)} C ${X(1.2)} ${Y(0.8)} ${X(1.16)} ${Y(0.96)} ${X(1.02)} ${Y(1.06)}
      C ${X(0.86)} ${Y(1.13)} ${X(0.5)} ${Y(1.13)} ${X(0.36)} ${Y(1.05)} C ${X(0.24)} ${Y(0.96)} ${X(0.18)} ${Y(0.7)} ${X(0.28)} ${Y(0.6)} Z"/>`;
  // Khối bàn tay ló ra ở mép trái dưới (chân các ngón, gò út) nối dọc mép dưới máy với lòng bàn tay — các ngón mọc từ đó.
  const heel = `<path d="M ${X(0.02)} ${Y(0.66)} C ${X(-0.11)} ${Y(0.68)} ${X(-0.15)} ${Y(0.84)} ${X(-0.1)} ${Y(0.96)} C ${X(-0.05)} ${Y(1.06)} ${X(0.2)} ${Y(1.1)} ${X(0.45)} ${Y(1.08)} L ${X(0.45)} ${Y(0.9)} Z"/>`;
  const armW = Wp * 0.5, ax = Wp * 0.76, ay = Hp * 1.02, bx = ax + Wp * 0.34, by = below + Wp * 0.3;        // cẳng tay: từ cổ tay chéo xuống phải
  const arm = (w) => { const dx = bx - ax, dy = by - ay, l = Math.hypot(dx, dy), nx = -dy / l * w / 2, ny = dx / l * w / 2;
    return `<path d="M ${num(ax + nx)} ${num(ay + ny)} L ${num(bx + nx)} ${num(by + ny)} L ${num(bx - nx)} ${num(by - ny)} L ${num(ax - nx)} ${num(ay - ny)} Z"/>`; };
  const cuffAt = 0.16;                       // tay áo dài: gấu áo cách cổ tay chừng ấy của quãng cẳng tay
  const cx0 = ax + (bx - ax) * cuffAt, cy0 = ay + (by - ay) * cuffAt;
  const sleevePath = (() => { const dx = bx - ax, dy = by - ay, l = Math.hypot(dx, dy), w = armW * 1.12, nx = -dy / l * w / 2, ny = dx / l * w / 2;
    return `<path d="M ${num(cx0 + nx)} ${num(cy0 + ny)} L ${num(bx + nx)} ${num(by + ny)} L ${num(bx - nx)} ${num(by - ny)} L ${num(cx0 - nx)} ${num(cy0 - ny)} Z"/>`; })();
  const back = svgOf(
    twice(arm(armW) + palm + heel, skin)
    + `<path d="M ${X(0.0)} ${Y(0.7)} L ${X(-0.035)} ${Y(0.72)} L ${X(-0.04)} ${Y(0.97)} L ${X(0.0)} ${Y(1.0)} Z" fill="${skinShadow}"/>`
    // Bóng của máy đổ xuống lòng bàn tay ngay dưới mép dưới máy — tông bóng duy nhất.
    + `<path d="M ${X(0.3)} ${Y(1.0)} L ${X(1.0)} ${Y(1.0)} L ${X(0.98)} ${Y(1.045)} C ${X(0.7)} ${Y(1.06)} ${X(0.45)} ${Y(1.055)} ${X(0.33)} ${Y(1.035)} Z" fill="${skinShadow}"/>`
    + (longSleeve ? twice(sleevePath, sleeve) + `<path d="${(() => { const dx = bx - ax, dy = by - ay, l = Math.hypot(dx, dy), w = armW * 1.12, nx = -dy / l * w / 2, ny = dx / l * w / 2, k = 0.07;
        const ex = cx0 + dx * k, ey = cy0 + dy * k; return `M ${num(cx0 + nx)} ${num(cy0 + ny)} L ${num(ex + nx)} ${num(ey + ny)} L ${num(ex - nx)} ${num(ey - ny)} L ${num(cx0 - nx)} ${num(cy0 - ny)} Z`; })()}" fill="${sleeveShadow}"/>` : ''));
  const backEl = el('div', 'position:absolute;left:0;top:0;z-index:0', back, grip);
  backEl.dataset.pov51Hand = 'back';

  // ── THÂN MÁY: vỏ tối bo tròn, viền mảnh, phím bên, đảo camera ── (z-index: các lớp của màn hình — thông báo, chat — ở trong máy, dưới bàn tay)
  const body = el('div', `position:absolute;left:0;top:0;width:${Wp}px;height:${Hp}px;box-sizing:border-box;border-radius:${R}px;background:#1d1f25;z-index:1;`
    + `box-shadow:0 0 0 ${num(sw)}px ${outline}, inset 0 0 0 ${Math.max(1, Math.round(Wp * 0.006))}px #4a4e58, 0 ${Math.round(Hp * 0.02)}px ${Math.round(Hp * 0.05)}px rgba(0,0,0,.35)`, '', grip);
  body.dataset.pov51Phone = '';
  for (const [side, y0, len] of [['left', 0.2, 0.06], ['left', 0.29, 0.09], ['right', 0.25, 0.12]])
    el('div', `position:absolute;${side}:${-Math.round(Wp * 0.018)}px;top:${Y(y0)}px;width:${Math.round(Wp * 0.022)}px;height:${Y(len)}px;border-radius:3px;background:#2b2e36;box-shadow:0 0 0 ${num(sw * 0.7)}px ${outline}`, '', body);
  const scr = el('div', `position:absolute;left:${bezel}px;top:${bezel}px;width:${Ws}px;height:${Hs}px;border-radius:${R - bezel}px;overflow:hidden;background:#111;`
    + `font-family:${FONT};color:#1b2430;-webkit-font-smoothing:antialiased;line-height:1.25`, '', body);
  scr.dataset.pov51Screen = '';
  const t = (css, text, parent, cls = '') => { const e = el('div', css, '', parent); e.textContent = text; e.className = 't51' + (cls ? ' ' + cls : ''); return e; };

  // Thanh trạng thái (chung cho mọi màn hình): giờ chỉ khi kịch bản cho; vạch sóng, wifi, pin vẽ bằng khối.
  const statusBar = (parent, dark) => {
    const bar = el('div', `position:absolute;left:0;right:0;top:0;height:${num(u * 2.6)}px;z-index:5`, '', parent);
    const ink = dark ? '#1b2430' : '#ffffff';
    if (options.time) t(`position:absolute;left:${num(u * 1.6)}px;top:${num(u * 0.75)}px;font-weight:700;font-size:${num(u * 0.95)}px;color:${ink}`, options.time, bar);
    el('div', `position:absolute;right:${num(u * 1.3)}px;top:${num(u * 0.95)}px;display:flex;gap:${num(u * 0.3)}px;align-items:flex-end`,
      [0.35, 0.5, 0.65, 0.8].map((h) => `<i style="display:block;width:${num(u * 0.22)}px;height:${num(u * h)}px;border-radius:1px;background:${ink}"></i>`).join('')
      + `<i style="display:block;margin-left:${num(u * 0.25)}px;width:${num(u * 1.5)}px;height:${num(u * 0.75)}px;border-radius:${num(u * 0.2)}px;box-sizing:border-box;border:${num(u * 0.09)}px solid ${ink};padding:${num(u * 0.08)}px">`
      + `<b style="display:block;width:70%;height:100%;border-radius:1px;background:${ink}"></b></i>`, bar);
    return bar;
  };
  // Đảo camera (đen) giữa mép trên — trên mọi màn hình.
  const island = el('div', `position:absolute;left:50%;top:${num(u * 0.55)}px;width:${num(Ws * 0.3)}px;height:${num(u * 1.45)}px;margin-left:${num(-Ws * 0.15)}px;border-radius:${num(u)}px;background:#05060a;z-index:20`, '', scr);

  // ── MÀN HÌNH KHOÁ ──
  const lock = el('div', `position:absolute;inset:0;background:radial-gradient(120% 70% at 50% 108%,#f3a96b 0%,#c46a8a 32%,rgba(76,64,140,0) 62%),linear-gradient(#25305e,#4c4f8f 55%,#7d5c94)`, '', scr);
  el('div', `position:absolute;left:-10%;right:-10%;bottom:0;height:34%;background:radial-gradient(60% 100% at 30% 100%,#3a3a6e,rgba(0,0,0,0) 70%),radial-gradient(55% 90% at 80% 100%,#2d2f5c,rgba(0,0,0,0) 70%)`, '', lock);
  statusBar(lock, false);
  // Ổ khoá nhỏ, ngày, giờ lớn (chỉ khi có).
  el('div', `position:absolute;left:50%;top:${num(Hs * 0.085)}px;width:${num(u * 1.2)}px;height:${num(u * 1.5)}px;margin-left:${num(-u * 0.6)}px`,
    `<svg viewBox="0 0 12 15" width="100%" height="100%"><path d="M3 7V4.5a3 3 0 0 1 6 0V7" fill="none" stroke="#fff" stroke-width="1.6"/><rect x="1.2" y="6.6" width="9.6" height="7.6" rx="1.8" fill="#fff"/></svg>`, lock);
  if (options.date) t(`position:absolute;left:0;right:0;top:${num(Hs * 0.135)}px;text-align:center;font-weight:600;font-size:${num(u * 1.05)}px;color:rgba(255,255,255,.92)`, options.date, lock);
  if (options.time) t(`position:absolute;left:0;right:0;top:${num(Hs * 0.165)}px;text-align:center;font-weight:700;font-size:${num(u * 4.6)}px;letter-spacing:-.02em;color:#fff;line-height:1.05`, options.time, lock);
  el('div', `position:absolute;left:50%;bottom:${num(u * 0.6)}px;width:${num(Ws * 0.36)}px;height:${num(u * 0.28)}px;margin-left:${num(-Ws * 0.18)}px;border-radius:9px;background:rgba(255,255,255,.85)`, '', lock);

  // ── MÀN HÌNH CHÍNH: biểu tượng chung ──
  const home = el('div', `position:absolute;inset:0;opacity:0;background:linear-gradient(160deg,#3c6f8f,#6a5a9c 60%,#c07a8a)`, '', scr);
  statusBar(home, false);
  const icon = (fill, d, label, ink, size) => `<div style="display:flex;flex-direction:column;align-items:center;gap:${num(u * 0.3)}px;width:${num(size * 1.25)}px">`
    + `<div style="width:${num(size)}px;height:${num(size)}px;border-radius:${num(size * 0.24)}px;background:${fill};display:flex;align-items:center;justify-content:center;box-shadow:0 2px 6px rgba(0,0,0,.18)">`
    + `<svg viewBox="0 0 24 24" width="62%" height="62%"><path d="${d}" fill="none" stroke="${ink || '#fff'}" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"/></svg></div>`
    + (label ? `<div class="t51" style="font-size:${num(u * 0.68)}px;color:#fff;white-space:nowrap;text-shadow:0 1px 2px rgba(0,0,0,.35)">${esc(label)}</div>` : '') + '</div>';
  const iconSize = Ws * 0.175;
  el('div', `position:absolute;left:${num(Ws * 0.06)}px;right:${num(Ws * 0.06)}px;top:${num(Hs * 0.1)}px;display:grid;grid-template-columns:repeat(4,1fr);row-gap:${num(u * 1.1)}px;justify-items:center`,
    HOME_ICONS.map(([fill, d, label, ink]) => icon(fill, d, label, ink, iconSize)).join(''), home);
  el('div', `position:absolute;left:${num(Ws * 0.05)}px;right:${num(Ws * 0.05)}px;bottom:${num(u * 1.4)}px;height:${num(iconSize * 1.35)}px;border-radius:${num(u * 1.4)}px;background:rgba(255,255,255,.28);display:flex;align-items:center;justify-content:space-around`,
    [HOME_ICONS[0], HOME_ICONS[1], HOME_ICONS[7], HOME_ICONS[8]].map(([fill, d, , ink]) => icon(fill, d, '', ink, iconSize)).join(''), home);

  // ── THÔNG BÁO (phần dưới màn hình — trong tầm ngón cái, như thông báo của màn hình khoá) ──
  const from = options.from != null ? String(options.from) : '';
  const avatarKind = options.avatar || (/THÚ Y|PHÒNG KHÁM|CLINIC|VET/i.test(from) ? 'paw' : 'initials');
  const initials = from.split(/\s+/).filter(Boolean).slice(-2).map((w) => w[0]).join('').toUpperCase() || '?';
  const avatar = (d) => `<div style="flex:none;width:${num(d)}px;height:${num(d)}px;border-radius:50%;background:#2f9e8f;display:flex;align-items:center;justify-content:center;color:#fff;font-weight:700;font-size:${num(d * 0.4)}px">`
    + (avatarKind === 'paw' ? `<svg viewBox="0 0 24 24" width="66%" height="66%"><path d="${PAW}" fill="#fff"/></svg>` : esc(initials)) + '</div>';
  const appIcon = (d) => `<div style="flex:none;width:${num(d)}px;height:${num(d)}px;border-radius:${num(d * 0.26)}px;background:linear-gradient(#ffb661,#f08a3c);display:flex;align-items:center;justify-content:center">`
    + `<svg viewBox="0 0 24 24" width="64%" height="64%"><path d="M4 5h16v11H10l-5 4v-4H4z" fill="#fff"/><circle cx="8.5" cy="10.5" r="1.2" fill="#f08a3c"/><circle cx="12" cy="10.5" r="1.2" fill="#f08a3c"/><circle cx="15.5" cy="10.5" r="1.2" fill="#f08a3c"/></svg></div>`;
  const banner = el('div', `position:absolute;left:${num(Ws * 0.06)}px;right:${num(Ws * 0.04)}px;top:${num(Hs * 0.6)}px;box-sizing:border-box;padding:${num(u * 0.75)}px ${num(u * 0.8)}px ${num(u * 0.75)}px ${num(u * 1.0)}px;border-radius:${num(u * 1.25)}px;`
    + `background:rgba(250,250,252,.93);box-shadow:0 6px 18px rgba(0,0,0,.25);opacity:0;z-index:8`, '', scr);
  banner.dataset.pov51Banner = '';
  const bannerHead = el('div', `display:flex;align-items:center;gap:${num(u * 0.5)}px;margin-bottom:${num(u * 0.35)}px`, appIcon(u * 1.25), banner);
  t(`flex:1;font-size:${num(u * 0.78)}px;font-weight:600;color:#59606b;text-transform:uppercase;letter-spacing:.02em`, labels.app, bannerHead);
  t(`font-size:${num(u * 0.75)}px;color:#7a818c`, labels.now, bannerHead);
  const bannerTitle = t(`font-weight:800;font-size:${num(u * 1.02)}px;color:#11161d;white-space:nowrap;overflow:hidden;text-overflow:ellipsis`, from, banner);
  const bannerText = t(`font-size:${num(u * 0.98)}px;color:#222a33;margin-top:${num(u * 0.15)}px;display:-webkit-box;-webkit-line-clamp:3;-webkit-box-orient:vertical;overflow:hidden`, messages[0] || '', banner);

  // ── KHUNG CHAT ──
  const chat = el('div', `position:absolute;inset:0;background:#e9edf1;opacity:0;z-index:10`, '', scr);
  chat.dataset.pov51Chat = '';
  const headH = u * 5.2, inputH = u * 3.4;
  const head = el('div', `position:absolute;left:0;right:0;top:0;height:${num(headH)}px;background:#ffffff;box-shadow:0 1px 0 rgba(0,0,0,.08);z-index:4`, '', chat);
  statusBar(head, true);
  const headRow = el('div', `position:absolute;left:${num(u * 0.6)}px;right:${num(u * 0.8)}px;top:${num(u * 2.3)}px;height:${num(u * 2.6)}px;display:flex;align-items:center;gap:${num(u * 0.55)}px`, '', head);
  el('div', `flex:none;font-size:${num(u * 1.9)}px;line-height:1;color:#2f9e8f;margin-top:${num(-u * 0.25)}px`, '‹', headRow);
  headRow.insertAdjacentHTML('beforeend', avatar(u * 2.1));
  const names = el('div', 'flex:1;min-width:0', '', headRow);
  t(`font-weight:800;font-size:${num(u * 0.86)}px;line-height:1.1;color:#11161d;display:-webkit-box;-webkit-line-clamp:2;-webkit-box-orient:vertical;overflow:hidden`, from, names);
  t(`font-size:${num(u * 0.72)}px;color:#2f9e8f`, labels.online, names);
  const view = el('div', `position:absolute;left:0;right:0;top:${num(headH)}px;bottom:${num(inputH)}px;overflow:hidden`, '', chat);
  const list = el('div', `position:absolute;left:0;right:0;top:0;padding:${num(u * 0.8)}px ${num(u * 0.75)}px ${num(u * 0.8)}px ${num(u * 1.1)}px;box-sizing:border-box;display:flex;flex-direction:column;gap:${num(u * 0.55)}px`, '', view);
  const today = t(`align-self:center;font-size:${num(u * 0.72)}px;color:#6b7480;background:rgba(255,255,255,.75);padding:${num(u * 0.15)}px ${num(u * 0.7)}px;border-radius:${num(u)}px`, labels.today, list);
  const inputBar = el('div', `position:absolute;left:0;right:0;bottom:0;height:${num(inputH)}px;background:#fff;display:flex;align-items:center;gap:${num(u * 0.5)}px;padding:0 ${num(u * 0.7)}px ${num(u * 0.6)}px;box-sizing:border-box;z-index:4`, '', chat);
  const field = el('div', `flex:1;height:${num(u * 1.9)}px;border-radius:${num(u)}px;background:#eef1f4;display:flex;align-items:center;padding:0 ${num(u * 0.8)}px`, '', inputBar);
  t(`font-size:${num(u * 0.85)}px;color:#8d96a1`, labels.input, field);
  const send = el('div', `flex:none;width:${num(u * 1.9)}px;height:${num(u * 1.9)}px;border-radius:50%;background:#2f9e8f;display:flex;align-items:center;justify-content:center`,
    `<svg viewBox="0 0 24 24" width="55%" height="55%"><path d="M4 12l16-8-6 16-2.5-6.5z" fill="#fff"/></svg>`, inputBar);
  const chipRow = el('div', `position:absolute;left:0;right:0;bottom:${num(inputH + u * 0.6)}px;display:flex;justify-content:flex-end;padding:0 ${num(u * 0.7)}px;z-index:4;opacity:0`, '', chat);

  // Bong bóng: dựng sẵn hết (ẩn), đo chỗ của từng cái một lần — cuộn danh sách theo những cái đã hiện.
  const bubble = (text, mine) => {
    const b = t(`align-self:${mine ? 'flex-end' : 'flex-start'};max-width:84%;box-sizing:border-box;padding:${num(u * 0.55)}px ${num(u * 0.8)}px;font-size:${num(u * 1.02)}px;line-height:1.3;`
      + `border-radius:${num(u * 1.05)}px;${mine ? `border-bottom-right-radius:${num(u * 0.3)}px;background:#2f9e8f;color:#fff` : `border-bottom-left-radius:${num(u * 0.3)}px;background:#fff;color:#16202b;box-shadow:0 1px 1px rgba(0,0,0,.06)`};opacity:0`, text, list);
    b.dataset.pov51Bubble = mine ? 'out' : 'in';
    return b;
  };
  const dots = el('div', `position:absolute;left:${num(u * 1.1)}px;top:0;padding:${num(u * 0.6)}px ${num(u * 0.85)}px;border-radius:${num(u * 1.05)}px;border-bottom-left-radius:${num(u * 0.3)}px;background:#fff;display:flex;gap:${num(u * 0.35)}px;opacity:0`,
    [0, 1, 2].map(() => `<i style="display:block;width:${num(u * 0.5)}px;height:${num(u * 0.5)}px;border-radius:50%;background:#9aa3ad"></i>`).join(''), list);
  dots.dataset.pov51Typing = '';
  // Gợn sóng của cú chạm.
  const ripple = el('div', `position:absolute;left:0;top:0;width:${num(u * 3)}px;height:${num(u * 3)}px;margin:${num(-u * 1.5)}px 0 0 ${num(-u * 1.5)}px;border-radius:50%;background:rgba(255,255,255,.55);box-shadow:0 0 0 ${num(u * 0.15)}px rgba(47,158,143,.55);opacity:0;z-index:30`, '', scr);
  ripple.dataset.pov51Ripple = '';

  // ── TAY TRƯỚC: ba đầu ngón bám mép trái, gò bàn tay ở mép phải, ngón cái (xoay quanh gốc) ──
  // BỐN NGÓN vòng từ SAU máy qua mép trái: mỗi ngón là một nét bo tròn hai đốt — đốt ngoài mép (chếch xuống về phía lòng bàn tay ở dưới), khớp
  // ở ngay mép, đốt đầu ngón úp lên mặt trước (thon hơn, có móng). Ngón dưới nhỏ và ngắn dần; các ngón chồng mép lên nhau, mỗi ngón một đường
  // viền riêng (thấy rõ kẽ ngón). Vẽ bằng nét (stroke) đầu tròn: lần viền dày màu viền, lần màu da mảnh hơn — một khối liền, viền đều.
  const FING = [[0.49, 0.068, 0.05], [0.553, 0.066, 0.046], [0.615, 0.061, 0.04], [0.672, 0.052, 0.03]];      // [giữa ngón (phần chiều cao máy), bề dày, đầu ngón vào trong mép (phần bề ngang)]
  const finger = ([yc, h0, tip]) => {
    const h = Hp * h0, y = Y(yc), base = `M ${X(-0.15)} ${num(y + Hp * 0.03)} L ${X(-0.012)} ${num(y)}`, end = `M ${X(-0.012)} ${num(y)} L ${X(tip)} ${num(y + Hp * 0.003)}`;
    const line = (d, w, c) => `<path d="${d}" fill="none" stroke="${c}" stroke-width="${num(w)}" stroke-linecap="round" stroke-linejoin="round"/>`;
    return `<g data-pov51-finger>${line(base, h + sw * 2, outline)}${line(end, h * 0.9 + sw * 2, outline)}${line(base, h, skin)}${line(end, h * 0.9, skin)}`
      // một tông bóng: mép dưới đốt ngoài, nếp khớp ở mép máy; móng sáng ở đầu ngón
      + line(`M ${X(-0.13)} ${num(y + Hp * 0.03 + h * 0.3)} L ${X(-0.03)} ${num(y + h * 0.3)}`, h * 0.22, skinShadow)
      + `<path d="M ${X(-0.004)} ${num(y - h * 0.3)} q ${num(-h * 0.12)} ${num(h * 0.3)} 0 ${num(h * 0.6)}" fill="none" stroke="${skinShadow}" stroke-width="${num(sw * 0.9)}" stroke-linecap="round"/>`
      + `<rect x="${num(X(tip) - h * 0.42)}" y="${num(y + Hp * 0.003 - h * 0.24)}" width="${num(h * 0.5)}" height="${num(h * 0.48)}" rx="${num(h * 0.2)}" fill="${shade(skin, 0.38)}"/></g>`;
  };
  const fingers = [...FING].reverse().map(finger).join('');          // ngón dưới vẽ trước, ngón trên chồng lên
  // NGÓN CÁI HAI ĐỐT (động học ngược hai khớp): gốc ở gò bàn tay mép phải gần đáy; đốt gần dài L1, đốt xa L2 (có móng). Trạng thái là
  // CHỖ ĐẦU NGÓN (tx, ty — px của máy, hệ tay phải): tween chỗ ấy thì đầu ngón đi thẳng tới đích (vuốt cuộn là một đường thẳng).
  const pivot = { x: Wp * 1.03, y: Hp * 0.87 }, L1 = Wp * 0.37, L2 = Wp * 0.36, tw = Wp * 0.2, PAD = tw * 0.32;      // PAD: bụng ngón (chỗ chạm) cách đầu ngón
  const thenar = `<ellipse cx="${num(Wp * 1.04)}" cy="${num(Hp * 0.88)}" rx="${num(Wp * 0.15)}" ry="${num(Hp * 0.085)}"/>`;
  const capsule = (len, w0, w1) => `<path d="M 0 ${num(-w0 / 2)} L ${num(len - w1 / 2)} ${num(-w1 / 2)} A ${num(w1 / 2)} ${num(w1 / 2)} 0 0 1 ${num(len - w1 / 2)} ${num(w1 / 2)} L 0 ${num(w0 / 2)} A ${num(w0 / 2)} ${num(w0 / 2)} 0 0 1 0 ${num(-w0 / 2)} Z"/>`;
  const prox = capsule(L1, tw, tw * 0.92), dist = capsule(L2, tw * 0.92, tw * 0.84);
  const distDetail = `<ellipse cx="${num(L2 - tw * 0.36)}" cy="0" rx="${num(tw * 0.26)}" ry="${num(tw * 0.22)}" fill="${shade(skin, 0.3)}" stroke="${skinShadow}" stroke-width="${num(sw * 0.6)}"/>`
    + `<path d="M ${num(tw * 0.05)} ${num(-tw * 0.3)} q ${num(-tw * 0.1)} ${num(tw * 0.3)} 0 ${num(tw * 0.6)}" stroke="${skinShadow}" stroke-width="${num(sw * 0.9)}" fill="none" stroke-linecap="round"/>`;
  const proxDetail = `<path d="M ${num(tw * 0.1)} ${num(tw * 0.32)} L ${num(L1 * 0.95)} ${num(tw * 0.3)}" stroke="${skinShadow}" stroke-width="${num(sw * 1.8)}" fill="none" stroke-linecap="round" opacity=".75"/>`;
  const front = svgOf(`<g data-pov51-fingers>${fingers}</g>`
    + `<g data-pov51-thumb><g fill="${outline}" stroke="${outline}" stroke-width="${num(sw * 2)}" stroke-linejoin="round">${thenar}<g data-k="p1">${prox}</g><g data-k="d1">${dist}</g></g>`
    + `<g fill="${skin}">${thenar}<g data-k="p2">${prox}${proxDetail}</g><g data-k="d2">${dist}${distDetail}<circle data-pov51-tip="" cx="${num(L2 - PAD)}" cy="0" r="1" fill="none"/></g></g></g>`);
  const frontEl = el('div', 'position:absolute;left:0;top:0;z-index:2', front, grip);
  frontEl.dataset.pov51Hand = 'front';
  const thumbG = frontEl.querySelector('[data-pov51-thumb]');
  const parts = ['p1', 'd1', 'p2', 'd2'].map((k) => frontEl.querySelector(`[data-k="${k}"]`));

  // ── TRẠNG THÁI SỐNG (mọi tween ghi vào đây, `paint()` vẽ lại) ──
  // tx, ty: đầu ngón cái (px của máy, hệ tay phải); press: ấn xuống 0…1; buzz: rung máy; scroll: danh sách chat đã cuộn (px); sway: giây (rung tay).
  const rest = { tx: Wp * 0.9, ty: Hp * 0.79 };
  const s = { tx: rest.tx, ty: rest.ty, press: 0, buzz: 0, scroll: 0, sway: 0, lift: 0 };
  const thumbPose = () => {
    // Hai khớp: khớp giữa nằm phía TRÊN (và ngoài) — ngón cái cong lên rồi xuống đích như ngón thật, không gập ngược xuống lòng bàn tay.
    let dx = s.tx - pivot.x, dy = s.ty - pivot.y, d = Math.hypot(dx, dy) || 1;
    // Giải cho BỤNG NGÓN (cách đầu ngón PAD) chạm đích — móng ló qua đích một chút, như ngón cái thật ấn xuống.
    const k = clamp(d / ((L1 + L2 - PAD) * 0.985), 1, 1.12);                 // quá tầm: duỗi thêm tối đa 12 % (bụng ngón vẫn có thể hụt)
    const l1 = L1 * k, l2 = (L2 - PAD) * k, dd = clamp(d, Math.abs(l1 - l2) + 1, (l1 + l2) * 0.999);
    const base = Math.atan2(dy, dx), off = Math.acos(clamp((l1 * l1 + dd * dd - l2 * l2) / (2 * l1 * dd), -1, 1));
    const pick = [base + off, base - off].map((a1) => ({ a1, jx: pivot.x + l1 * Math.cos(a1), jy: pivot.y + l1 * Math.sin(a1) }))
      .sort((p, q) => (p.jy - p.jx * 0.3) - (q.jy - q.jx * 0.3))[0];
    const tipX = pivot.x + dx / d * dd, tipY = pivot.y + dy / d * dd, a2 = Math.atan2(tipY - pick.jy, tipX - pick.jx);
    const deg = (r) => num(r * 180 / Math.PI), squash = num(1 - s.press * 0.06);
    const pT = `translate(${num(pivot.x)} ${num(pivot.y)}) rotate(${deg(pick.a1)}) scale(${num(k)} 1)`;
    const dT = `translate(${num(pick.jx)} ${num(pick.jy)}) rotate(${deg(a2)}) scale(${num(k * squash)} ${num(1 + s.press * 0.05)})`;
    return [pT, dT, pT, dT];
  };
  const paint = () => {
    thumbPose().forEach((xf, n) => parts[n].setAttribute('transform', xf));
    // Rung tay chậm (đọc `sway` = giây của luồng): vài dao động sin chu kỳ khác nhau — êm, không giật.
    const tt = s.sway, dx = W * 0.0035 * Math.sin(tt * 1.7 + 0.4) + W * 0.0015 * Math.sin(tt * 3.1), dy = H * 0.003 * Math.sin(tt * 1.3 + 1.1), rot = 0.55 * Math.sin(tt * 1.1 + 0.2);
    sway.style.transform = `translate(${num(dx)}px, ${num(dy + s.lift)}px) rotate(${num(rot)}deg)`;
    grip.style.transform = s.buzz ? `translate(${num(s.buzz * Wp * 0.012)}px, 0) rotate(${num(s.buzz * 0.8)}deg)` : '';
    list.style.transform = `translateY(${num(-s.scroll)}px)`;
  };
  // Một đối tượng có setter: GSAP ghi vào nó ở mọi lần vẽ, kể cả khi tua (tắt callback) — `paint` chạy đúng khung ấy.
  const live = new Proxy(s, { set: (o, k, v) => { o[k] = v; paint(); return true; } });
  paint();
  // Điểm (x, y) của máy → hệ tay phải (tay trái: lật gương quanh giữa máy).
  const handX = (x) => (hand === 'left' ? Wp - x : x);
  const rectIn = (e) => {             // khung của phần tử trong hệ của máy (px, chưa rung)
    let x = 0, y = 0, n = e;
    while (n && n !== body) { x += n.offsetLeft; y += n.offsetTop; n = n.offsetParent; }
    return { x, y, w: e.offsetWidth, h: e.offsetHeight };
  };

  // ── DỰNG LUỒNG: một timeline con, độ dài = luồng màn hình ──
  const tl = gsap.timeline({ paused: true });
  let at = 0, screenNow = screen0, bannerShown = false, chipEl = null, scrollNow = 0;
  const shownBubbles = [], taps = [];
  const layers = { lock, home, chat };
  for (const name of SCREENS) gsap.set(layers[name], { opacity: name === screenNow ? 1 : 0 });
  if (screenNow === 'chat') gsap.set(chat, { opacity: 1 });
  // Cuộn: giữ đáy bong bóng mới nhất trên mép dưới khung nhìn (chừa chỗ hàng nút trả lời nhanh nếu đang hiện).
  const scrollFor = (extra = 0) => {
    const last = shownBubbles[shownBubbles.length - 1];
    if (!last) return 0;
    const bottom = last.offsetTop + last.offsetHeight + u * 0.8 + extra, room = view.offsetHeight - (chipEl ? u * 2.6 : 0);
    return Math.max(0, bottom - room);
  };
  const scrollTo = (value, when, dur = 0.35) => { if (Math.abs(value - scrollNow) < 0.5) return; tl.to(live, { scroll: value, duration: dur, ease: 'power2.out' }, when); scrollNow = value; };
  const thumbTo = (x, y, start, { back = true } = {}) => {
    // Đầu ngón tới đích (hơi nhấc qua — đi vòng lên một chút), ấn, nhả, về chỗ nghỉ.
    const hx = handX(x);
    tl.to(live, { tx: hx + Wp * 0.02, ty: y + Hp * 0.012, duration: 0.3, ease: 'power2.inOut' }, start);
    tl.to(live, { tx: hx, ty: y, duration: 0.1, ease: 'sine.out' }, start + 0.3);
    tl.to(live, { press: 1, duration: 0.07, ease: 'power1.in', yoyo: true, repeat: 1 }, start + 0.38);
    if (back) tl.to(live, { tx: rest.tx, ty: rest.ty, duration: 0.42, ease: 'power2.inOut' }, start + 0.62);
    taps.push({ t: num(start + 0.45), x: num(x), y: num(y) });          // cho tools/acting_check.py: lúc chạm và đích (px của máy)
    return start + 0.45;              // lúc chạm
  };
  const rippleAt = (x, y, when) => {
    tl.set(ripple, { x: x - bezel, y: y - bezel }, when);
    tl.fromTo(ripple, { opacity: 0.9, scale: 0.2 }, { opacity: 0, scale: 1.25, duration: 0.45, ease: 'power1.out', immediateRender: false }, when);
  };
  const tapTarget = (target) => {
    // Chạm vào phía ngón cái với tới (tay phải: nửa phải của thẻ thông báo).
    if (target === 'banner') { const r = rectIn(banner); return [r.x + r.w * (hand === 'left' ? 0.25 : 0.75), r.y + r.h * 0.6]; }
    if (target === 'chip' && chipEl) { const r = rectIn(chipEl); return [r.x + r.w * 0.5, r.y + r.h * 0.5]; }
    if (target === 'send') { const r = rectIn(send); return [r.x + r.w / 2, r.y + r.h / 2]; }
    if (target === 'input') { const r = rectIn(field); return [r.x + r.w * 0.6, r.y + r.h / 2]; }
    if (Array.isArray(target) && target.length === 2 && target.every((v) => typeof v === 'number' && v >= 0 && v <= 1)) return [bezel + target[0] * Ws, bezel + target[1] * Hs];
    throw new Error(`[character] phoneView: tap target must be "banner", "chip", "send", "input" or [x, y] (fractions of the screen) — got ${JSON.stringify(target)}`);
  };
  const toScreen = (name, when, dur = 0.3) => {
    if (!SCREENS.includes(name)) throw new Error(`[character] phoneView: ["screen", name] — name must be ${SCREENS.join(', ')}; got ${JSON.stringify(name)}`);
    for (const other of SCREENS) if (other !== name) tl.to(layers[other], { opacity: 0, duration: dur, ease: 'none' }, when);
    tl.to(layers[name], { opacity: 1, duration: dur, ease: 'none' }, when);
    if (bannerShown) { tl.to(banner, { opacity: 0, duration: dur * 0.6 }, when); bannerShown = false; }
    screenNow = name;
  };
  const showBubble = (b, when) => {
    shownBubbles.push(b);
    tl.fromTo(b, { opacity: 0, y: u * 0.6, scale: 0.94 }, { opacity: 1, y: 0, scale: 1, duration: 0.3, ease: 'back.out(1.6)', immediateRender: false }, when);
    scrollTo(scrollFor(), when);
  };
  const where = (n) => `phoneView steps[${n}]`;
  steps.forEach((step, n) => {
    const [name, a, b2] = Array.isArray(step) ? step : [step];
    if (!STEP_NAMES.includes(name)) throw new Error(`[character] ${where(n)}: unknown step ${JSON.stringify(name)} (${STEP_NAMES.join(', ')})`);
    if (name === 'wait') {
      if (!(typeof a === 'number' && a >= 0 && a <= 20)) throw new Error(`[character] ${where(n)}: ["wait", seconds] — seconds 0–20, got ${JSON.stringify(a)}`);
      at += a; return;
    }
    if (name === 'banner') {
      if (screenNow === 'chat') throw new Error(`[character] ${where(n)}: "banner" shows on the lock or home screen — the chat is open`);
      const data = a && typeof a === 'object' ? a : {};
      if (data.from != null) bannerTitle.textContent = String(data.from);
      if (data.text != null) bannerText.textContent = String(data.text);
      // Rung máy ("bzz") rồi thẻ trượt vào.
      for (let k = 0; k < 6; k++) tl.to(live, { buzz: k % 2 ? -1 : 1, duration: 0.05, ease: 'none' }, at + k * 0.05);
      tl.to(live, { buzz: 0, duration: 0.05 }, at + 0.3);
      tl.fromTo(banner, { opacity: 0, y: u * 2.5, scale: 0.96 }, { opacity: 1, y: 0, scale: 1, duration: 0.45, ease: 'back.out(1.3)', immediateRender: false }, at + 0.1);
      bannerShown = true; at += 0.55; return;
    }
    if (name === 'open') {
      if (!bannerShown) throw new Error(`[character] ${where(n)}: "open" taps the notification — show it first with ["banner"]`);
      const [x, y] = tapTarget('banner'), hit = thumbTo(x, y, at);
      rippleAt(x, y, hit);
      // Thẻ thông báo "nở" ra thành khung chat (clip-path từ khung thẻ ra cả màn hình) — chuyển cảnh mượt, không cắt.
      const r = rectIn(banner), ins = [r.y - bezel, Ws - (r.x - bezel) - r.w, Hs - (r.y - bezel) - r.h, r.x - bezel].map((v) => num(Math.max(0, v)));
      const open = hit + 0.12;
      tl.set(chat, { clipPath: `inset(${ins[0]}px ${ins[1]}px ${ins[2]}px ${ins[3]}px round ${num(u * 1.25)}px)` }, open);
      tl.to(chat, { opacity: 1, duration: 0.12, ease: 'none' }, open);
      tl.to(chat, { clipPath: `inset(0px 0px 0px 0px round ${num(R - bezel)}px)`, duration: 0.45, ease: 'power2.inOut' }, open);
      tl.to(banner, { opacity: 0, duration: 0.2 }, open + 0.1);
      tl.to(layers[screenNow], { scale: 0.94, opacity: 0, duration: 0.45, ease: 'power2.inOut' }, open);
      bannerShown = false; screenNow = 'chat';
      // Tin của thông báo đã có trong khung chat khi mở.
      if (messages[0] != null || bannerText.textContent) {
        const first = bubble(bannerText.textContent, false);
        shownBubbles.push(first);
        tl.set(first, { opacity: 1 }, open);
        const sc = scrollFor(); if (sc > 0.5) { tl.set(live, { scroll: sc }, open); scrollNow = sc; }
      }
      at = open + 0.5; return;
    }
    if (name === 'tap') {
      const [x, y] = tapTarget(a), hit = thumbTo(x, y, at);
      rippleAt(x, y, hit);
      at = hit + 0.55; return;
    }
    if (screenNow !== 'chat' && ['typing', 'message', 'reply', 'chip', 'choose', 'scroll'].includes(name))
      throw new Error(`[character] ${where(n)}: "${name}" happens in the chat — open it first (["open"] after ["banner"], or "screen": "chat")`);
    if (name === 'typing') {
      const dur = a == null ? 0.9 : a;
      if (!(typeof dur === 'number' && dur > 0 && dur <= 10)) throw new Error(`[character] ${where(n)}: ["typing", seconds] — seconds up to 10`);
      // Dấu "đang soạn" ở chỗ bong bóng kế tiếp; ba chấm nhấp nhô lần lượt.
      const last = shownBubbles[shownBubbles.length - 1] || today, y0 = last.offsetTop + last.offsetHeight + u * 0.55;
      tl.set(dots, { top: y0 }, at);
      scrollTo(Math.max(scrollNow, scrollFor(u * 3)), at, 0.3);
      tl.fromTo(dots, { opacity: 0, scale: 0.8 }, { opacity: 1, scale: 1, duration: 0.2, immediateRender: false }, at);
      const beats = Math.max(1, Math.round(dur / 0.45));
      [...dots.children].forEach((dot, k) => tl.fromTo(dot, { y: 0 }, { y: -u * 0.3, duration: 0.18, ease: 'sine.inOut', yoyo: true, repeat: beats * 2 - 1, repeatDelay: 0.09, immediateRender: false }, at + 0.1 + k * 0.12));
      tl.to(dots, { opacity: 0, duration: 0.12 }, at + dur);
      at += dur; return;
    }
    if (name === 'message' || name === 'reply') {
      if (typeof a !== 'string' || !a.trim()) throw new Error(`[character] ${where(n)}: ["${name}", "text"] needs the text`);
      if (name === 'reply') {
        // Câu trả lời: gõ vào ô (chạm ô nhập) rồi gửi — ngón cái chạm nút gửi.
        const [x, y] = tapTarget('input'), hit = thumbTo(x, y, at);
        rippleAt(x, y, hit);
        showBubble(bubble(a, true), hit + 0.05);
        at = hit + 0.5; return;
      }
      showBubble(bubble(a, false), at);
      at += 0.35; return;
    }
    if (name === 'chip') {
      if (typeof a !== 'string' || !a.trim()) throw new Error(`[character] ${where(n)}: ["chip", "Xác nhận"] needs the button text`);
      chipEl = t(`padding:${num(u * 0.5)}px ${num(u * 1.1)}px;border-radius:${num(u * 1.2)}px;border:${num(u * 0.12)}px solid #2f9e8f;background:#fff;color:#2f9e8f;font-weight:700;font-size:${num(u * 0.98)}px;white-space:nowrap`, a, chipRow);
      chipEl.dataset.pov51Chip = '';
      tl.fromTo(chipRow, { opacity: 0, y: u }, { opacity: 1, y: 0, duration: 0.3, ease: 'back.out(1.5)', immediateRender: false }, at);
      tl.to(live, { scroll: scrollFor(), duration: 0.3, ease: 'power2.out' }, at);
      at += 0.35; return;
    }
    if (name === 'choose') {
      if (!chipEl) throw new Error(`[character] ${where(n)}: "choose" taps the quick-reply button — show it first with ["chip", "…"]`);
      const [x, y] = tapTarget('chip'), hit = thumbTo(x, y, at);
      rippleAt(x, y, hit);
      tl.to(chipRow, { opacity: 0, y: u * 0.5, duration: 0.25 }, hit + 0.1);
      const text = typeof a === 'string' && a.trim() ? a : chipEl.textContent;
      chipEl = null;
      showBubble(bubble(text, true), hit + 0.15);
      at = hit + 0.55; return;
    }
    if (name === 'scroll') {
      const share = a == null ? 0.3 : a;
      if (!(typeof share === 'number' && share > 0 && share <= 1)) throw new Error(`[character] ${where(n)}: ["scroll", share] — a share of the screen height, 0–1`);
      // Vuốt lên: ngón cái đặt giữa màn hình dưới, kéo lên; danh sách trôi theo.
      const x = handX(Wp * 0.62), y0 = Hp * 0.74, y1 = y0 - share * Hs * 0.45;
      tl.to(live, { tx: x, ty: y0, duration: 0.3, ease: 'power2.inOut' }, at);
      tl.to(live, { ty: y1, duration: 0.45, ease: 'sine.inOut' }, at + 0.32);
      scrollTo(scrollNow + share * Hs * 0.45, at + 0.35, 0.55);
      tl.to(live, { tx: rest.tx, ty: rest.ty, duration: 0.4, ease: 'power2.inOut' }, at + 0.85);
      at += 1.25; return;
    }
    if (name === 'screen') { toScreen(a, at); at += 0.35; }
  });
  const flow = Math.max(0.5, at);

  const pov = {
    root,
    /** Độ dài luồng màn hình (giây). */
    duration: num(flow),
    steps,
    /** Các cú chạm của ngón cái: { t (giây từ lúc hiện), x, y (px của máy, gốc ở góc trên-trái thân máy) }. */
    taps,
    /**
     * Timeline hiện góc nhìn trong `total` giây (mặc định: cả luồng): hiện ra ở 0 (cắt cảnh — không mờ dần), rung tay suốt, luồng màn
     * hình chạy từ 0 rồi giữ màn hình cuối, ẩn ở `total`. Thêm vào timeline chính: `tl.add(pov.play(8), lúc)`.
     */
    play(total = flow) {
      const length = Math.max(flow, +total || 0);
      const outer = gsap.timeline();
      outer.set(root, { autoAlpha: 1 }, 0);
      outer.add(tl.paused(false), 0);
      outer.fromTo(live, { sway: 0 }, { sway: length, duration: length, ease: 'none', immediateRender: false }, 0);
      // Một nhịp nhỏ lúc vừa cắt vào: tay đưa máy lên vào thế cầm (0,35 s) — sống động, không trượt dài.
      outer.fromTo(live, { lift: H * 0.025 }, { lift: 0, duration: 0.35, ease: 'power2.out', immediateRender: false }, 0);
      outer.set(root, { autoAlpha: 0 }, length);
      return outer;
    },
    /** Số đo cho tools/acting_check.py (px của khung): thân máy, màn hình, chữ đang hiện, hai lớp tay, ngón cái. */
    probe() {
      const stage = root.getBoundingClientRect(), sx = W / (stage.width || W), sy = H / (stage.height || H);
      const box = (e) => { const r = e.getBoundingClientRect(); return { x0: num((r.left - stage.left) * sx), y0: num((r.top - stage.top) * sy), x1: num((r.right - stage.left) * sx), y1: num((r.bottom - stage.top) * sy) }; };
      const seen = (e) => { for (let n = e; n && n !== root.parentNode; n = n.parentNode) { const cs = getComputedStyle(n); if (cs.display === 'none' || cs.visibility === 'hidden' || +cs.opacity < 0.05) return false; } return true; };
      const screenBox = box(scr);
      const texts = [...root.querySelectorAll('.t51')].filter((e) => e.textContent.trim() && seen(e)).map((e) => ({ text: e.textContent.trim().slice(0, 40), ...box(e) }))
        .filter((r) => r.x1 > screenBox.x0 && r.x0 < screenBox.x1 && r.y1 > screenBox.y0 && r.y0 < screenBox.y1);
      const thumbBox = box(thumbG), tipEl = frontEl.querySelector('[data-pov51-tip]'), tb = box(tipEl);
      return { shown: seen(root), phone: box(body), screen: screenBox, texts, back: box(backEl.querySelector('svg > g')), front: box(frontEl.querySelector('svg > g')), fingers: box(frontEl.querySelector('[data-pov51-fingers]')), fingerBoxes: [...frontEl.querySelectorAll('[data-pov51-finger]')].map(box), hand: hand, thumb: thumbBox, tip: { x: num((tb.x0 + tb.x1) / 2), y: num((tb.y0 + tb.y1) / 2) },
               chat: seen(chat), banner: seen(banner), bubbles: [...list.querySelectorAll('[data-pov51-bubble]')].filter(seen).length, ripple: seen(ripple) ? box(ripple) : null,
               frame: { w: W, h: H } };
    },
  };
  gsap.set(root, { autoAlpha: 0 });
  return pov;
}
