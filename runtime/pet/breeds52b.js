// runtime/pet/breeds52b.js — ĐỢT 52 B: đặc điểm GIỐNG của thú (tai cụp / xoăn / chỏm lông, lông dài, mặt dẹt, các kiểu vằn, màu điểm,
// găng trắng, yếm trắng, khoanh đuôi) và dáng TRÒN (`build: 'round'`).
//
// Mọi đặc điểm là DỮ LIỆU trong mục `LOAI` của giống (runtime/pet/shared.js, khối "đợt 52 B") — thêm một giống chỉ là thêm một mục.
// Giống không khai đặc điểm nào thì không có phần tử nào ở đây: markup của các giống cũ y nguyên (`hasBreed52b` = false).
// Hình vẽ theo phong cách của bộ: màu phẳng, viền nâu của bộ lọc viền nhóm (`vien`), một tông bóng.

import { chinhSang, lanhMat, nhanMat, clamp, pha, BUILDS, mix } from './shared.js';
import { DOG_EARS53 } from './dogs53.js';

const EARS52B = ['fold', 'curl', 'tuft'];
const PATTERNS52B = ['mackerel', 'classic', 'spotted', 'ticked', 'solid'];
const ROUND_VAN52B = { mid: 4, squeeze: 0.62 };     // dáng tròn: vằn thân dồn quanh x = mid, nén theo squeeze (dải sườn còn thấy)

/** Giống có đặc điểm nào của đợt 52 B không (thiếu hết = vẽ như cũ). */
export function hasBreed52b(nv) {
  return !!(EARS52B.includes(nv.ears) || nv.coat || nv.face || nv.pattern || nv.points || nv.mitts || nv.bicolor || nv.blaze || nv.tailRings);
}

/** Kiểm các khoá đặc điểm của một giống — sai thì báo rõ (lúc dựng rig). */
export function checkBreed52b(nv, where) {
  const bad = [];
  const ears = nv.loai === 'dog' ? ['pointed', ...DOG_EARS53] : EARS52B, coats = nv.loai === 'dog' ? ['long', 'short', 'curly'] : ['long', 'short'];      // đợt 53: tai, lông của chó
  if (nv.ears !== undefined && !ears.includes(nv.ears)) bad.push(`ears: ${JSON.stringify(nv.ears)} (${ears.join(', ')})`);
  if (nv.coat !== undefined && !coats.includes(nv.coat)) bad.push(`coat: ${JSON.stringify(nv.coat)} (${coats.join(', ')})`);
  if (nv.face !== undefined && nv.face !== 'flat') bad.push(`face: ${JSON.stringify(nv.face)} (flat)`);
  if (nv.pattern !== undefined && !PATTERNS52B.includes(nv.pattern)) bad.push(`pattern: ${JSON.stringify(nv.pattern)} (${PATTERNS52B.join(', ')})`);
  if (nv.points && !nv.mau.diem) bad.push('points: true needs a "diem" (point) colour');
  if (bad.length) throw new Error(`[character] ${where}: bad breed feature — ${bad.join('; ')}`);
}

const f2 = (v) => v.toFixed(2);
// Đường răng cưa (lông xù) trên một cung elip: góc a0 → a1 (rad, y xuống), bán kính rx / ry, mũi lông dài thêm `k` (tỉ lệ).
const zigzag = (cx, cy, rx, ry, a0, a1, n, k, inner = 0.96) => {
  const pt = (a, r) => `${f2(cx + Math.cos(a) * rx * r)} ${f2(cy + Math.sin(a) * ry * r)}`, step = (a1 - a0) / n;
  // Mỗi túm lông là một cung lồi hơi lệch về một phía (mềm, không nhọn như răng cưa): từ chân túm này tới chân túm sau, điểm kéo ở ngoài.
  const pts = [pt(a0, inner)];
  for (let i = 0; i < n; i++) { const a = a0 + step * i; pts.push(`Q ${pt(a + step * 0.62, inner + k * 2)} ${pt(a + step, inner)}`); }
  return pts;
};
// Nối các điểm của `zigzag` thành đường (điểm đầu là toạ độ, các phần sau đã có lệnh Q).
const tuftPath = (pts) => pts[0] + ' ' + pts.slice(1).join(' ');

/* ───────────────────────────────────────────────────────────── ĐẦU MÈO THEO GIỐNG
 * Như `dauMeo` (shared.js) — cùng id phần tử (tai, mắt, con ngươi, miệng…) để mọi động tác, điểm chăm sóc, cận mặt vẫn đúng — cộng
 * thêm: dáng tai, bờm má + yếm lông (lông dài), mặt dẹt, mặt nạ màu điểm, vệt trắng giữa mặt, mõm trắng (bicolor).
 */
export function dauMeo52b(p, m, nv) {
  const pt = !!nv.points, flat = nv.face === 'flat', long = nv.coat === 'long', solid = nv.pattern === 'solid' || pt;
  const fl = nv.fluff || 1, earFill = pt ? m.diem : m.long, earIn = m.taiTrong;
  const hx = flat ? 39.5 : 37, hy = flat ? 34 : 32;
  const ear = (b) => {
    const g = b === 'L' ? -1 : 1;
    if (nv.ears === 'fold') return `
  <g id="${p}-tai${b}"><path d="M ${g * 9} -28 Q ${g * 13} -38 ${g * 24} -38 Q ${g * 33} -37 ${g * 33} -29 Q ${g * 31} -25 ${g * 27} -24 Q ${g * 26} -29 ${g * 21} -29 Q ${g * 15} -29 ${g * 9} -28 Z" fill="${earFill}" stroke="${earFill}" stroke-width="3" stroke-linejoin="round"/>
    <path d="M ${g * 16} -31 Q ${g * 25} -34 ${g * 30} -28" stroke="${chinhSang(earFill, -0.22)}" stroke-width="1.600" fill="none" stroke-linecap="round"/></g>`;
    if (nv.ears === 'curl') return `
  <g id="${p}-tai${b}"><path d="M ${g * 33} -12 L ${g * 35} -37 Q ${g * 39} -41 ${g * 42} -44 Q ${g * 40} -52 ${g * 31} -50 Q ${g * 22} -47 ${g * 5} -29 Z" fill="${earFill}" stroke="${earFill}" stroke-width="3" stroke-linejoin="round"/>
    <path d="M ${g * 28} -19 L ${g * 30} -38 Q ${g * 33} -44 ${g * 37} -45 Q ${g * 30} -47 ${g * 25} -42 L ${g * 12} -28 Z" fill="${earIn}"/>
    <path d="M ${g * 31} -47 Q ${g * 37} -46 ${g * 40} -43" stroke="${chinhSang(earFill, -0.2)}" stroke-width="1.400" fill="none" stroke-linecap="round"/></g>`;
    if (nv.ears === 'tuft') return `
  <g id="${p}-tai${b}"><path d="M ${g * 34} -12 L ${g * 30} -54 L ${g * 5} -29 Z" fill="${earFill}" stroke="${earFill}" stroke-width="3" stroke-linejoin="round"/>
    <path d="M ${g * 28.5} -19 L ${g * 27} -44 L ${g * 12} -28 Z" fill="${earIn}"/>
    <path d="M ${g * 30} -53 l ${g * 0.8} -5.500 M ${g * 29.5} -52 l ${-g * 2.2} -4.500" stroke="${chinhSang(earFill, -0.3)}" stroke-width="3" fill="none" stroke-linecap="round"/>
    <path d="M ${g * 14} -28 l ${g * 7} -8 M ${g * 18} -26 l ${g * 8} -10 M ${g * 22} -24 l ${g * 6} -10" stroke="${m.longSang}" stroke-width="1.500" fill="none" stroke-linecap="round" opacity=".9"/></g>`;
    return `
  <g id="${p}-tai${b}"><path d="M ${g * 33} -12 L ${g * 29} -49 L ${g * 5} -29 Z" fill="${earFill}" stroke="${earFill}" stroke-width="3" stroke-linejoin="round"/>
    <path d="M ${g * 28} -19 L ${g * 26.500} -40 L ${g * 12} -28 Z" fill="${earIn}"/></g>`;
  };
  // Lông dài: yếm lông sáng dưới cằm (vẽ trước tiên — đầu đè lên phần trên), bờm răng cưa quanh má và cằm.
  const ruff = long ? `
  <path d="M 0 14 L ${tuftPath(zigzag(0, 20, 26 * Math.min(1.25, fl), 22 * Math.min(1.25, fl), 0.08 * Math.PI, 0.92 * Math.PI, 6, 0.1))} Z" fill="${m.bom || m.longSang}"/>
  <path d="M 0 0 L ${tuftPath(zigzag(0, 1, hx, hy, -0.06 * Math.PI, 1.06 * Math.PI, 11, 0.055 * fl, 0.97))} Z" fill="${m.long}"/>` : '';
  const stripes = solid ? '' : nv.pattern === 'ticked' ? `
  <path d="M 0 -31 v 7 M -8 -30 l 2 6 M 8 -30 l -2 6" stroke="${m.dom}" stroke-width="2.400" stroke-linecap="round" opacity=".8"/>` : `
  <path d="M 0 -31 v 9 M -9 -30 l 2 8 M 9 -30 l -2 8" stroke="${m.dom}" stroke-width="3.200" stroke-linecap="round"/>
  <path d="M -36 -2 l 9 1.500 M -35 7 l 8 -0.500 M 36 -2 l -9 1.500 M 35 7 l -8 -0.500" stroke="${m.dom}" stroke-width="2.600" stroke-linecap="round"/>`
    + (nv.pattern === 'spotted' ? `
  <path d="M -20 -20 l 3 0.5 M 20 -20 l -3 0.5 M -27 -12 l 2.500 1 M 27 -12 l -2.500 1" stroke="${m.dom}" stroke-width="3" stroke-linecap="round"/>` : '');
  // Mặt nạ màu điểm (Xiêm, Ragdoll): một elip quanh mõm và hai mắt; vệt trắng chữ V ngược (blaze, bicolor) đè lên giữa.
  const mask = pt ? `
  ${nv.blaze ? `<ellipse cx="0" cy="-1" rx="27" ry="14" fill="${m.diem}"/>` : `<path d="M 0 -14 C 15 -14 27 -4 26 6 C 25 18 14 27 0 27 C -14 27 -25 18 -26 6 C -27 -4 -15 -14 0 -14 Z" fill="${m.diem}"/>`}` : '';
  const blaze = nv.blaze || nv.bicolor ? `
  <path d="M 0 -${nv.bicolor && !nv.blaze ? 12 : 22} C -2 -9 -8 2 -17 10 Q 0 31 17 10 C 8 2 2 -9 0 -${nv.bicolor && !nv.blaze ? 12 : 22} Z" fill="${m.longSang}"/>` : '';
  const muzzle = pt && !blaze ? '' : flat ? `
  <ellipse cx="0" cy="14" rx="13.500" ry="9.500" fill="${m.longSang}"/>` : `
  <ellipse cx="0" cy="17" rx="${nv.bicolor ? 18.5 : 16}" ry="${nv.bicolor ? 13.5 : 12}" fill="${m.longSang}"/>`;
  const ex = flat ? 15.5 : 15, ey = flat ? 0 : -2, erx = flat ? 8.6 : 7.8, ery = flat ? 9 : 8.6;
  return `
  ${ruff}${['L', 'R'].map(ear).join('')}
  <ellipse rx="${hx}" ry="${hy}" fill="${m.long}"/>
  ${m.patch ? `<path d="M -36 -6 Q -38 -28 -14 -31 Q -4 -32 -2 -24 Q -6 -12 -18 -8 Q -28 -2 -36 -6 Z" fill="${m.patch}"/>` : ''}${stripes}${mask}${blaze}${muzzle}
  <ellipse cx="-24" cy="12" rx="5.500" ry="3.200" fill="${m.ma}" opacity="${pt ? '.2' : '.45'}"/><ellipse cx="24" cy="12" rx="5.500" ry="3.200" fill="${m.ma}" opacity="${pt ? '.2' : '.45'}"/>
  ${['L', 'R'].map((b) => { const g = b === 'L' ? -1 : 1; return `
  <g id="${p}-mat${b}" transform="translate(${g * ex} ${ey})">
    <ellipse rx="${erx}" ry="${ery}" fill="${m.mat}" stroke="${m.vienNet}" stroke-width="1.400"/>
    <g id="${p}-nguoi${b}"><ellipse id="${p}-dongTu${b}" rx="2.600" ry="${flat ? 7 : 6.8}" fill="#17110c"/>
      <circle cx="-2.400" cy="-3.200" r="2" fill="#fff"/>${lanhMat(p, b, erx, ery)}</g>
  </g>${nhanMat(p, b, g * ex, ey)}`; }).join('')}
  <g id="${p}-mom">
    <path id="${p}-jaw" fill="${pt && !blaze ? m.diem : m.longSang}"/>
    <path id="${p}-ham" fill="${m.mieng}"/>
    <path id="${p}-luoi" fill="${m.luoi}"/>
    <path id="${p}-luoiNet" stroke="${chinhSang(m.luoi, -0.25)}" stroke-width="0.800" fill="none" stroke-linecap="round"/>
    <path id="${p}-nanh" fill="#ffffff" stroke="#3a2a2a" stroke-width=".6" stroke-linejoin="round"/>
    <path id="${p}-moi" stroke="${m.vienNet}" stroke-width="1.500" fill="none" stroke-linecap="round" stroke-linejoin="round"/>
  </g>
  ${flat ? `<path d="M -3.400 6.500 Q 0 5.200 3.400 6.500 Q 2.200 9.800 0 10.400 Q -2.200 9.800 -3.400 6.500 Z" fill="${m.mui}"/>`
    : `<path d="M -4 9 Q 0 7.500 4 9 Q 2.500 13 0 13.800 Q -2.500 13 -4 9 Z" fill="${m.mui}"/>`}
  <path d="M -13 14 l -19 -4 M -13 17 l -20 1 M -13 20 l -18 6 M 13 14 l 19 -4 M 13 17 l 20 1 M 13 20 l 18 6"
        stroke="${pt && !blaze ? '#f4ece0' : '#ffffff'}" stroke-width="0.900" stroke-linecap="round" opacity=".85"/>`;
}

/* ───────────────────────────────────────────────────────────── THÂN THEO GIỐNG
 * Các mảnh markup thêm vào `_dungSVG` (chuỗi rỗng khi giống không có đặc điểm ấy) và màu đuôi / bàn chân. Vằn thân nằm trong hệ của
 * thân (x dọc thân về phía đầu, y xuống, gốc ở giữa thân) — gọn trong |x| ≤ 24 để vẫn nằm trong thân ở dáng tròn (thân ngắn).
 */
export function breedParts52b(p, m, nv) {
  const on = hasBreed52b(nv), d = nv.dayThan, pt = !!nv.points, round = nv.build === 'round';
  const parts = { on, round: false, tail: m.long, tailTip: nv.loai === 'cat' ? m.dom : m.longSang, paw: m.longSang, tailUnder: '', tailOver: '', bodyUnder: '', bodyOver: '', van: null, thigh: '', sock: () => '' };
  // Mèo thường (không đặc điểm giống) ở dáng TRÒN: chỉ vằn thân dồn vào phần sườn còn thấy và vằn trên đùi (xem dưới); dáng thường không đổi gì.
  if (!on && !(round && nv.loai === 'cat')) return parts;
  if (on) {
    if (pt) { parts.tail = m.diem; parts.tailTip = chinhSang(m.diem, -0.15); }
    else if (nv.pattern === 'solid') parts.tailTip = m.long;
    if (pt && !nv.mitts) parts.paw = m.diem;
    if (nv.loai === 'dog') parts.tailTip = m.long;      // đợt 53: chó theo giống — đuôi một màu
    if (nv.coat === 'long' || nv.coat === 'curly') {
      parts.tailUnder = `<path id="${p}-tailFluff52b" stroke="${parts.tail}" fill="none" stroke-linecap="round" stroke-linejoin="round"/>`;
      parts.bodyUnder = `<path id="${p}-fringe52b" fill="${m.long}" stroke="${m.long}" stroke-width="1.500" stroke-linejoin="round"/>`;
    }
    if (nv.tailRings && !pt) parts.tailOver = `<path id="${p}-tailRing52b" stroke="${m.dom}" fill="none" stroke-linecap="butt"/>`;
    if (nv.bicolor) parts.bodyOver = `<ellipse id="${p}-bib52b" fill="${m.longSang}"/>`;
    // Cẳng chân màu điểm / găng trắng / bàn chân trắng (bicolor): một đoạn vẽ đè lên nửa dưới ống chân, dưới bàn chân.
    const sockColour = nv.mitts || nv.bicolor ? m.longSang : pt ? m.diem : null;
    if (sockColour) parts.sock = (k, c) => `<path id="${p}-${k}Sock52b" stroke="${sockColour}" stroke-width="${c.rong}" fill="none" stroke-linecap="round"/>`;
  }
  // DÁNG TRÒN: đầu to che phía trước thân, đùi gần che phía sau — chỉ một dải sườn ở giữa còn thấy. Vằn thân dồn vào dải ấy (x nén quanh
  // ROUND_VAN52B.mid, cỡ từng vệt giữ nguyên) và đùi gần có vằn riêng (đốm hoa thị, xoáy, sọc) — đùi là mảng lông lớn nhất còn thấy.
  const X = round ? (x) => f2(ROUND_VAN52B.mid + x * ROUND_VAN52B.squeeze) : (x) => x;
  const dark = m.dom, s = (x, y, l) => `<path d="M ${X(x)} ${f2(y)} q 3.500 ${f2(l * 0.5)} 0.500 ${f2(l)}" stroke="${dark}" stroke-width="2.800" fill="none" stroke-linecap="round"/>`;
  const fillIn = chinhSang(m.long, -0.14);
  const rosette = (x, y, rx, ry, w = 2.2) => `<ellipse cx="${x}" cy="${f2(y)}" rx="${rx}" ry="${ry}" fill="${fillIn}" stroke="${dark}" stroke-width="${w}" stroke-dasharray="${f2(rx * 1.15)} ${f2(rx * 0.5)}"/>`;
  const kind = !on ? (m.dom !== m.long ? 'default' : 'solid') : nv.pattern === 'solid' || pt || (nv.loai !== 'cat' && !nv.pattern) ? 'solid' : nv.pattern || 'default';      // đợt 53: chó không vằn
  if (kind === 'solid') parts.van = '';
  else if (kind === 'mackerel') parts.van = [-24, -13, -2, 9, 20].map((x) => s(x, -d + 1, d * 0.62)).join('');
  else if (kind === 'classic') parts.van = `<path d="M ${X(-26)} ${f2(-d * 0.9)} Q ${X(-2)} ${f2(-d * 1.04)} ${X(22)} ${f2(-d * 0.9)}" stroke="${dark}" stroke-width="3.600" fill="none" stroke-linecap="round"/>
        <ellipse cx="${X(-7)}" cy="${f2(d * 0.02)}" rx="${round ? 8 : 11}" ry="${f2(d * 0.34)}" fill="none" stroke="${dark}" stroke-width="3.400"/><ellipse cx="${X(-7)}" cy="${f2(d * 0.02)}" rx="3.800" ry="${f2(d * 0.12)}" fill="${dark}"/>
        ${s(13, -d * 0.86, d * 0.55)}${s(20, -d * 0.82, d * 0.45)}`;
  else if (kind === 'spotted') parts.van = (round
    ? [[-16, -0.52], [0, -0.6], [15, -0.5], [-9, 0], [7, -0.04], [-2, 0.42], [13, 0.4]]
    : [[-22, -0.5], [-9, -0.62], [5, -0.5], [17, -0.6], [-16, 0.02], [-1, -0.04], [12, 0.02], [-6, 0.42], [8, 0.42]]).map(([x, y], i, all) =>
      rosette(X(x), d * y, i >= all.length - 2 ? 3 : 4.4, i >= all.length - 2 ? 2.2 : 3.3)).join('');
  else if (kind === 'ticked') parts.van = `<ellipse cx="${X(-1)}" cy="${f2(-d * 0.62)}" rx="${round ? 18 : 26}" ry="${f2(d * 0.3)}" fill="${chinhSang(m.long, -0.12)}"/>
        ${[-18, -9, 0, 9, 16].map((x, i) => `<path d="M ${X(x)} ${f2(-d * (0.4 - (i % 2) * 0.1))} l 1.400 3" stroke="${chinhSang(m.long, -0.3)}" stroke-width="1.400" stroke-linecap="round"/>`).join('')}`;
  else if (kind === 'default' && round) parts.van = (m.patch ? `<ellipse cx="${X(-14)}" cy="${(-d * 0.35).toFixed(1)}" rx="12" ry="${(d * 0.55).toFixed(1)}" fill="${m.patch}"/><ellipse cx="${X(16)}" cy="${(-d * 0.5).toFixed(1)}" rx="8" ry="${(d * 0.4).toFixed(1)}" fill="${m.dom}"/>` : '')
      + [-17, -2, 13].map((x) => `<path d="M ${X(x)} ${-d + 1} q 4 7 1 14" stroke="${m.dom}" stroke-width="3.400" fill="none" stroke-linecap="round"/>`).join('');
  if (round && kind !== 'solid' && kind !== 'ticked') {
    // Vằn trên đùi gần (tâm đùi, bán kính r): nằm gọn trong vòng đùi nên không đổi đường viền.
    const r = nv.chanS.dui, bar = (x) => `<path d="M ${f2(x * r)} ${f2(-r * 0.8)} q ${f2(r * 0.16)} ${f2(r * 0.25)} 0 ${f2(r * 0.5)}" stroke="${dark}" stroke-width="3" fill="none" stroke-linecap="round"/>`;
    const marks = kind === 'spotted' ? [[-0.42, -0.4], [0.2, -0.5], [-0.62, 0.12], [-0.1, 0.05], [0.5, -0.02], [-0.35, 0.55], [0.25, 0.5]].map(([x, y], i) => rosette(f2(x * r), y * r, i % 3 === 2 ? 4 : 5, i % 3 === 2 ? 3 : 3.8, 2.7)).join('')
      : m.patch ? `<path d="M ${f2(-r * 0.75)} ${f2(-r * 0.2)} Q ${f2(-r * 0.6)} ${f2(-r * 0.8)} ${f2(r * 0.05)} ${f2(-r * 0.7)} Q ${f2(r * 0.4)} ${f2(-r * 0.3)} ${f2(-r * 0.1)} ${f2(r * 0.05)} Q ${f2(-r * 0.5)} ${f2(r * 0.2)} ${f2(-r * 0.75)} ${f2(-r * 0.2)} Z" fill="${dark}"/>`      // tam thể: một mảng màu, không sọc
      : kind === 'classic' ? `<ellipse cx="${f2(r * 0.05)}" cy="${f2(r * 0.05)}" rx="${f2(r * 0.5)}" ry="${f2(r * 0.42)}" fill="none" stroke="${dark}" stroke-width="3.200"/><ellipse cx="${f2(r * 0.05)}" cy="${f2(r * 0.05)}" rx="${f2(r * 0.16)}" ry="${f2(r * 0.13)}" fill="${dark}"/>`
      : [-0.42, 0, 0.42].map(bar).join('');
    parts.thigh = `<g id="${p}-thigh52b">${marks}</g>`;
  }
  parts.round = round && !!(parts.thigh || parts.van);
  return parts;
}

// Đoạn "M x y L x y L x y" của một chân (gốc → khớp → bàn chân) → ba điểm.
const legPts = (el) => {
  const n = (el.getAttribute('d') || '').match(/-?\d+(?:\.\d+)?/g);
  return n && n.length >= 6 ? n.slice(0, 6).map(Number) : null;
};

export default (RigThu) => mix(RigThu, class {
  static BUILDS = BUILDS;

  /** Dáng đang dùng: 'normal' hay 'round' (đợt 52 B). */
  get build() { return this.nv.build || 'normal'; }

  /**
   * ĐỔI DÁNG (đợt 52 B): 'round' — kiểu chibi: đầu to hơn so với thân, thân ngắn tròn, chân ngắn mập, đuôi dày; 'normal' — dáng gốc.
   * Dựng lại SVG như `setShape` (núm hình dáng, màu, trạng thái, timeline còn nguyên). Trả về rig để gọi nối.
   */
  setBuild(build = 'normal') {
    if (!BUILDS.includes(build)) throw new Error(`[character] build: ${JSON.stringify(build)} must be one of ${BUILDS.join(', ')}`);
    this._build52b = build;
    this.setShape({});
    return this;
  }

  // Vẽ các phần theo giống mỗi khung (gọi từ `apDung` khi giống có đặc điểm): đuôi bông / khoanh đuôi, viền lông xù dưới thân, yếm trắng,
  // cẳng chân màu điểm / găng.
  _veBreed52b(s, H, S) {
    const e = this.el, nv = this.nv, b = this._b52;
    if (!b) return;
    const fl = nv.fluff || 1;
    if (b.tailFluff || b.tailRing) {
      const d = e.duoi.getAttribute('d'), w = +e.duoi.getAttribute('stroke-width') || nv.duoi.rong;
      if (b.tailFluff) { b.tailFluff.setAttribute('d', d); b.tailFluff.setAttribute('stroke-width', f2(w * (1 + 0.38 * fl))); b.tailFluff.setAttribute('stroke-dasharray', `0 ${f2(w * 0.62)}`); }
      if (b.tailRing) { b.tailRing.setAttribute('d', d); b.tailRing.setAttribute('stroke-width', f2(w)); b.tailRing.setAttribute('stroke-dasharray', `${f2(w * 0.38)} ${f2(w * 0.72)}`); }
    }
    if (b.fringe) {
      // Viền lông xù: răng cưa quanh nửa dưới thân và vòng ra sau mông; nằm thì bớt xù (lông ép xuống sàn).
      const rx = +e.thanE.getAttribute('rx'), ry = +e.thanE.getAttribute('ry'), k = 0.17 * fl * (1 - 0.6 * clamp(s.nam || 0, 0, 1));
      // Đợt 53: lông XOĂN (poodle) — túm tròn đều quanh cả thân, không chỉ nửa dưới.
      b.fringe.setAttribute('d', nv.coat === 'curly' ? 'M ' + tuftPath(zigzag(0, 0, rx, ry, 0, 2 * Math.PI, 16, k * 0.45, 1)) + ' Z'
        : 'M 0 0 L ' + tuftPath(zigzag(0, 0, rx, ry, 0.12 * Math.PI, 1.28 * Math.PI, 11, k * 0.5, 0.96)) + ' Z');
      b.fringe.setAttribute('transform', e.thanE.getAttribute('transform'));
    }
    if (b.bib) {
      const r = nv.dayThan;
      b.bib.setAttribute('transform', `translate(${f2(S.x + 7)} ${f2(S.y + 5)})`);
      b.bib.setAttribute('rx', f2(r * 0.72)); b.bib.setAttribute('ry', f2(r * 0.86));
    }
    if (b.thigh) b.thigh.setAttribute('transform', e.duiN.getAttribute('transform'));      // vằn đùi đi theo đùi gần
    if (b.socks) {
      const from = nv.mitts ? 0.72 : nv.bicolor ? 0.78 : 0.3;
      for (const [k, el] of b.socks) {
        const q = legPts(e[k]);
        if (!q) continue;
        const [, , jx, jy, bx, by] = q;
        el.setAttribute('d', `M ${f2(pha(jx, bx, from))} ${f2(pha(jy, by, from))} L ${f2(bx)} ${f2(by)}`);
      }
    }
  }

  // DÁNG TRÒN: chân ngắn không với tới điểm đặt (nằm duỗi chân trước 46 đơn vị) thì IK kéo bàn chân về phía vai theo đường thẳng — xuống
  // DƯỚI sàn. Ở đây điểm đặt quá tầm mà nằm trên / gần sàn thì dời về điểm xa nhất với tới được trên cùng cao độ ấy (cùng phía).
  _reach52b(R, T, c) {
    const L = c.a + c.b - 0.6, dx = T.x - R.x, dy = T.y - R.y;
    if (Math.hypot(dx, dy) <= L || Math.abs(dy) >= L) return T;      // (vai nằm sát / dưới sàn: dy âm — vẫn dời theo sàn)
    return { x: R.x + Math.sign(dx || 1) * Math.sqrt(L * L - dy * dy), y: T.y };
  }

  // Tìm các phần tử của giống sau khi dựng SVG (gọi trong `_dungLai`).
  _bind52b() {
    if (!this._parts52b || !(this._parts52b.on || this._parts52b.round)) { this._b52 = null; return; }
    const q = (n) => this.svg.querySelector('#' + this.id + '-' + n);
    this._b52 = { tailFluff: q('tailFluff52b'), tailRing: q('tailRing52b'), fringe: q('fringe52b'), bib: q('bib52b'), thigh: q('thigh52b'),
      socks: ['tn', 'tx', 'sn', 'sx'].map((k) => [k, q(k + 'Sock52b')]).filter(([, el]) => el) };
    if (!this._b52.socks.length) this._b52.socks = null;
  }
});

