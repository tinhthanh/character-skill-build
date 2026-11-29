// runtime/pet/dogs53.js — ĐỢT 53: đặc điểm GIỐNG CHÓ (đầu theo giống): tai to / nhỏ / bông xoăn / rủ có tua, bờm xù quanh đầu, chỏm lông
// xoăn trên đỉnh đầu, mõm ngắn, mắt to — cho các giống chó hay gặp ở Việt Nam (poodle nâu, phốc sóc, Chihuahua, Golden).
//
// Như đợt 52 B: mọi đặc điểm là DỮ LIỆU trong mục `LOAI` của giống (runtime/pet/shared.js, khối "đợt 53"). Phần thân (viền lông xù / xoăn,
// đuôi bông) dùng chung bộ vẽ của runtime/pet/breeds52b.js (`coat`). Một con chó không khai đặc điểm nào của đợt 53 thì đầu vẫn vẽ bằng
// `dauCho` như cũ (`hasDog53` = false): markup của các giống cũ y nguyên.

import { chinhSang, lanhMat, nhanMat } from './shared.js';

export const DOG_EARS53 = ['big', 'small', 'puff', 'feathered'];

/** Con chó có đặc điểm đầu nào của đợt 53 không (thiếu hết = vẽ bằng `dauCho` như cũ). */
export function hasDog53(nv) {
  return nv.loai === 'dog' && !!(DOG_EARS53.includes(nv.ears) || nv.coat || nv.ruff || nv.muzzle || nv.eyes || nv.blaze === false);
}

const f2 = (v) => v.toFixed(2);
// Một vòng túm lông quanh elip (tâm cx cy, bán kính rx ry) từ góc a0 tới a1 — mỗi túm một cung lồi (như `zigzag` của đợt 52 B).
const tufts = (cx, cy, rx, ry, a0, a1, n, k) => {
  const pt = (a, r) => `${f2(cx + Math.cos(a) * rx * r)} ${f2(cy + Math.sin(a) * ry * r)}`, step = (a1 - a0) / n;
  let d = `M ${pt(a0, 1)}`;
  for (let i = 0; i < n; i++) { const a = a0 + step * i; d += ` Q ${pt(a + step * 0.55, 1 + k)} ${pt(a + step, 1)}`; }
  return d;
};
// Cụm lông xoăn: các vòng tròn chồng nhau, viền tối một nấc — dùng cho tai bông và chỏm đầu poodle.
const curls = (list, fill) => list.map(([x, y, r]) => `<circle cx="${f2(x)}" cy="${f2(y)}" r="${f2(r)}" fill="${fill}" stroke="${chinhSang(fill, -0.16)}" stroke-width="1.300"/>`).join('');

/* ───────────────────────────────────────────────────────────── ĐẦU CHÓ THEO GIỐNG
 * Như `dauCho` (shared.js) — cùng id phần tử (tai, mắt, con ngươi, miệng…) để mọi động tác, điểm chăm sóc, cận mặt vẫn đúng — cộng thêm:
 *   ears    'big' tai to dựng xoè hai bên (Chihuahua) · 'small' tai nhỏ nhọn lấp trong bờm (phốc sóc) · 'puff' tai bông xoăn rủ (poodle)
 *           · 'feathered' tai rủ dài có tua lông (Golden) · 'pointed' / thiếu: như cũ
 *   ruff    true: bờm lông xù tròn quanh cả đầu, yếm sáng dưới cằm (`mau.bom`) — `fluff` độ xù
 *   coat    'curly': chỏm lông xoăn trên đỉnh đầu (và thân xoăn — breeds52b.js)
 *   muzzle  'short': mõm ngắn, mũi nhỏ · eyes 'big': mắt to tròn · blaze false: bỏ vệt sáng giữa trán
 */
export function dauCho53(p, m, nv) {
  const short = nv.muzzle === 'short', big = nv.eyes === 'big', curly = nv.coat === 'curly', fl = nv.fluff || 1;
  const ear = (b) => {
    const g = b === 'L' ? -1 : 1;
    if (nv.ears === 'big') return `
  <g id="${p}-tai${b}"><path d="M ${g * 36} -6 Q ${g * 52} -30 ${g * 50} -62 Q ${g * 26} -52 ${g * 10} -31 Z" fill="${m.long}" stroke="${m.long}" stroke-width="3" stroke-linejoin="round"/>
    <path d="M ${g * 34} -14 Q ${g * 45} -32 ${g * 44} -53 Q ${g * 28} -46 ${g * 17} -31 Z" fill="${m.taiTrong || m.ma}"/></g>`;
    if (nv.ears === 'small') return `
  <g id="${p}-tai${b}"><path d="M ${g * 30} -24 L ${g * 27} -52 L ${g * 10} -34 Z" fill="${m.long}" stroke="${m.long}" stroke-width="3" stroke-linejoin="round"/>
    <path d="M ${g * 26} -30 L ${g * 25} -45 L ${g * 16} -35 Z" fill="${m.longSang}"/></g>`;
    if (nv.ears === 'puff') return `
  <g id="${p}-tai${b}">${curls([[g * 34, -22, 11], [g * 42, -10, 12], [g * 45, 4, 12.5], [g * 42, 18, 11], [g * 34, 26, 9]], m.longToi)}</g>`;
    if (nv.ears === 'feathered') return `
  <g id="${p}-tai${b}"><path d="M ${g * 20} -31 Q ${g * 52} -37 ${g * 52} 4 Q ${g * 54} 12 ${g * 49} 14 Q ${g * 50} 20 ${g * 44} 19 Q ${g * 42} 25 ${g * 37} 20 Q ${g * 32} 14 ${g * 32} 6 Q ${g * 30} -10 ${g * 15} -24 Z" fill="${m.longToi}"/>
    <path d="M ${g * 40} -4 Q ${g * 44} 6 ${g * 42} 14 M ${g * 35} -8 Q ${g * 38} 4 ${g * 37} 12" stroke="${chinhSang(m.longToi, -0.18)}" stroke-width="1.500" fill="none" stroke-linecap="round"/></g>`;
    if (nv.ears === 'pointed') return `
  <g id="${p}-tai${b}"><path d="M ${g * 37} -12 L ${g * 33} -54 L ${g * 6} -31 Z" fill="${m.long}" stroke="${m.long}" stroke-width="3" stroke-linejoin="round"/>
    <path d="M ${g * 31.500} -20 L ${g * 30} -44 L ${g * 14} -30 Z" fill="${m.longSang}"/></g>`;
    return `
  <g id="${p}-tai${b}"><path d="M ${g * 20} -31 Q ${g * 50} -36 ${g * 50} 0 Q ${g * 47} 15 ${g * 36} 8 Q ${g * 30} -10 ${g * 15} -24 Z" fill="${m.longToi}"/></g>`;
  };
  // Bờm xù (phốc sóc): vòng túm lông quanh cả đầu, vẽ SAU đầu; yếm sáng dưới cằm; tai nhỏ ló ra trên bờm (tai vẽ sau bờm thì bị che).
  const ruff = nv.ruff ? `
  <path d="${tufts(0, 6, 40 + 5 * Math.min(1.6, fl), 37 + 5 * Math.min(1.6, fl), -0.5 * Math.PI, 1.5 * Math.PI, 16, 0.12)} Z" fill="${m.long}"/>
  <path d="${tufts(0, 28, 26, 15, 0.05 * Math.PI, 0.95 * Math.PI, 6, 0.16)} Z" fill="${m.bom || m.longSang}"/>` : '';
  const topknot = curly ? curls([[-20, -30, 11], [20, -30, 11], [-10, -38, 13], [10, -38, 13], [0, -42, 13]], m.long) : '';
  const blaze = nv.blaze === false ? '' : `
  <path d="M -8 -35 Q 0 -20 -3 -4 Q 0 0 3 -4 Q 0 -20 8 -35 Q 0 -37.500 -8 -35 Z" fill="${m.longSang}"/>`;
  const muzzle = short ? `<ellipse cx="0" cy="13" rx="18" ry="13.500" fill="${m.longSang}"/>` : `<ellipse cx="0" cy="15" rx="23" ry="17.500" fill="${m.longSang}"/>`;
  const ex = big ? 17 : 16, ey = big ? -5 : -4, erx = big ? 7.8 : 6.4, ery = big ? 8.8 : 7.6;
  const nose = short ? `<path d="M -5 3.500 Q 0 1.200 5 3.500 Q 4.200 8.800 0 10 Q -4.200 8.800 -5 3.500 Z" fill="${m.mui}"/>
  <ellipse cx="-1.400" cy="4.400" rx="1.800" ry="0.900" fill="#fff" opacity=".45"/>` : `<path d="M -6.500 4 Q 0 1.200 6.500 4 Q 5.500 10.500 0 12 Q -5.500 10.500 -6.500 4 Z" fill="${m.mui}"/>
  <ellipse cx="-1.800" cy="5.200" rx="2.200" ry="1.100" fill="#fff" opacity=".45"/>`;
  const earsFirst = nv.ears !== 'small';
  return `
  ${earsFirst ? ['L', 'R'].map(ear).join('') + ruff : ruff + ['L', 'R'].map(ear).join('')}
  <ellipse rx="40" ry="36" fill="${m.long}"/>${topknot}${blaze}
  ${muzzle}
  ${nv.blaze === false ? '' : `<ellipse cx="-15.500" cy="-18" rx="4.600" ry="3" fill="${m.longSang}"/><ellipse cx="15.500" cy="-18" rx="4.600" ry="3" fill="${m.longSang}"/>`}
  <ellipse cx="-25" cy="11" rx="6" ry="3.600" fill="${m.ma}" opacity=".5"/><ellipse cx="25" cy="11" rx="6" ry="3.600" fill="${m.ma}" opacity=".5"/>
  ${['L', 'R'].map((b) => { const g = b === 'L' ? -1 : 1; return `
  <g id="${p}-mat${b}" transform="translate(${g * ex} ${ey})">
    <ellipse rx="${erx}" ry="${ery}" fill="${m.mat}"/>
    <g id="${p}-nguoi${b}"><circle cx="-2" cy="-2.800" r="${big ? 2.8 : 2.3}" fill="#fff"/><circle cx="2.200" cy="2.600" r="1.100" fill="#fff" opacity=".8"/>${lanhMat(p, b, erx, ery)}</g>
  </g>${nhanMat(p, b, g * ex, ey)}`; }).join('')}
  <g id="${p}-mom">
    <path id="${p}-jaw" fill="${m.longSang}"/>
    <path id="${p}-ham" fill="${m.mieng}"/>
    <path id="${p}-luoi" fill="${m.luoi}"/>
    <path id="${p}-luoiNet" stroke="${chinhSang(m.luoi, -0.25)}" stroke-width="1" fill="none" stroke-linecap="round"/>
    <path id="${p}-nanh" fill="#ffffff" stroke="#3a2a2a" stroke-width=".6" stroke-linejoin="round"/>
    <path id="${p}-moi" stroke="${m.mui}" stroke-width="1.800" fill="none" stroke-linecap="round" stroke-linejoin="round"/>
  </g>
  ${nose}`;
}
