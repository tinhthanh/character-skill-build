// runtime/pet/spa56.js — đợt 56: the pet's side of the spa finish and the accessories (runtime/person/spa56.js) — a ribbon bow on the head, a
// bandana round the neck, a harness round the chest, a little shirt on the body (put on by a person, or `wear('bow' | 'bandana' | 'harness' |
// 'shirt')`), and a few sparkles of perfume on the coat after `sprayPerfume`.
// Methods of `RigThu`, installed by runtime/rig-thu.js: `this` is the rig, `RigThu` its class.
//
// Như đợt 55: con vật đọc kênh của NGƯỜI đang làm / đã làm (tập `heldBy38` và `careBy`) mỗi lần vẽ — mức hiện (0…1) và MÀU (số thứ tự trong
// `SPA_COLORS56`, kênh theo thời gian: hai lần thắt nơ hai màu trên một con mỗi lần một màu). Các hình KHÔNG có trong markup: `_veSpa56` dựng
// chúng lần đầu cần (con vật chưa từng được làm thì SVG y như trước đợt này).

import { clamp, chinhSang, pha, mix } from './shared.js';

/** Màu phụ kiện đợt 56 (tên → mã). Thứ tự là số trong kênh `pet…C56` (1 = phần tử đầu). */
export const SPA_COLORS56 = { pink: '#f06292', red: '#e53935', blue: '#42a5f5', yellow: '#fdd835', green: '#43a047', purple: '#ab47bc' };
export const SPA_COLOR_NAMES56 = Object.keys(SPA_COLORS56);
/** Màu mặc định của từng món (khi `wear(kind)` hay không có `color`). */
export const SPA_DEFAULT56 = { bow: 'pink', bandana: 'red', harness: 'blue', shirt: 'yellow' };
export const SPA_KINDS56 = ['bow', 'bandana', 'harness', 'shirt'];
const CH56 = { bow: 'petBow56', bandana: 'petBandana56', harness: 'petHarness56', shirt: 'petShirt56' };

export default (RigThu) => mix(RigThu, class {
  // Mức + màu của bốn món và mức "thơm" (lấp lánh) gộp từ những người đang làm / đã làm. Món đeo sẵn (`wear`) mức 1, màu mặc định.
  _spa56Levels() {
    const people = new Set([...(this.heldBy38 || []), ...(this.careBy || [])]);
    const L = { fresh: 0 };
    for (const kind of SPA_KINDS56) L[kind] = { v: this.wearing && this.wearing.has(kind) ? 1 : 0, c: SPA_DEFAULT56[kind] };
    for (const rig of people) {
      const q = rig && rig.s;
      if (!q) continue;
      for (const kind of SPA_KINDS56) {
        const v = clamp(+q[CH56[kind]] || 0, 0, 1);
        if (v > 0.01 && v >= L[kind].v) { L[kind].v = v;      // món người đeo cho (màu của họ) thay món đeo sẵn cùng loại
        const n = Math.round(+q[CH56[kind].replace('56', 'C56')] || 0); if (n >= 1 && n <= SPA_COLOR_NAMES56.length) L[kind].c = SPA_COLOR_NAMES56[n - 1]; }
      }
      L.fresh = Math.max(L.fresh, clamp(+q.petFresh56 || 0, 0, 1));
    }
    return L;
  }

  /** Món đợt 56 đang trên con vật (0…1): `'bow' | 'bandana' | 'harness' | 'shirt'`. */
  spaLevel56(kind) { const L = this._spa56Levels(); return L[kind] ? L[kind].v : 0; }

  // Vẽ phần đợt 56 (sau `_veClinic55`): áo trên thân, yếm quanh ngực, khăn quanh cổ (ba món sau khăn tắm, trước đầu), nơ trên đỉnh đầu (trong
  // nhóm đầu), lấp lánh trên lưng. `H` hông, `S` vai. Các món co lại về chỗ của nó khi đang được đeo (mức < 1).
  _veSpa56(s, H, S) {
    const L = this._spa56Levels(), any = SPA_KINDS56.some((k) => L[k].v > 0.01) || L.fresh > 0.01;
    if (!any && !this._s56) return;
    const e = this.el, nv = this.nv, f = (v) => v.toFixed(2), day = nv.dayThan;
    if (!this._s56) this._s56 = {};
    const C = this._s56, P = (q) => `${f(q.x)} ${f(q.y)}`;
    const dx = S.x - H.x, dy = S.y - H.y, len = Math.hypot(dx, dy) || 1, tx = dx / len, ty = dy / len, nx = ty, ny = -tx;
    // Điểm trên thân: `u` 0 (hông) … 1 (vai), `h` > 0 phía lưng, < 0 phía bụng — như khăn tắm (đợt 42 F).
    const at = (u, h) => ({ x: pha(H.x - tx * day * 0.85, S.x + tx * day * 0.55, u) + nx * h, y: pha(H.y - ty * day * 0.85, S.y + ty * day * 0.55, u) + ny * h });
    const grow = (el, v, c) => {      // hiện / ẩn, co về tâm `c` khi đang đeo
      el.style.display = v > 0.01 ? '' : 'none';
      if (v > 0.01) el.setAttribute('transform', v < 0.999 ? `translate(${f(c.x)} ${f(c.y)}) scale(${f(0.35 + 0.65 * v)}) translate(${f(-c.x)} ${f(-c.y)})` : '');
      if (v > 0.01) el.setAttribute('opacity', f(clamp(v * 2, 0, 1)));
    };
    const anchor = e.towel42f || e.vong.parentNode;
    // ÁO: vải ôm thân từ giữa lưng tới vai, cổ áo bo quanh gốc cổ, tay áo ngắn trùm gốc chân trước; sọc trắng ngang.
    if (L.shirt.v > 0.01 && !C.shirt) {
      anchor.insertAdjacentHTML('afterend', `<g data-shirt56="1" style="display:none"><path data-cloth fill="#fff" stroke="#3a2a2a" stroke-width="1.500" stroke-linejoin="round"/>
        <path data-stripes fill="none" stroke="#ffffff" stroke-width="3.200" stroke-linecap="round" opacity=".75"/><path data-rim fill="none" stroke-width="3.600" stroke-linecap="round"/>
        <path data-sleeve stroke-width="${f(nv.chanT.rong + 5)}" stroke-linecap="round" fill="none"/></g>`);
      C.shirt = anchor.nextElementSibling;
    }
    if (C.shirt) {
      const v = L.shirt.v, col = SPA_COLORS56[L.shirt.c];
      if (v > 0.01) {
        const top = [], bottom = [];
        for (let i = 0; i <= 8; i++) { const u = 0.3 + 0.78 * i / 8; top.push(at(u, day * (1.1 + 0.05 * Math.sin(u * Math.PI)))); bottom.push(at(u, -day * (0.95 + 0.08 * Math.sin(u * 2.2)))); }
        C.shirt.querySelector('[data-cloth]').setAttribute('d', `M ${P(top[0])} ` + top.slice(1).map((q) => `L ${P(q)}`).join(' ') + ` Q ${P(at(1.14, 0))} ${P(bottom[8])} ` + bottom.slice(0, 8).reverse().map((q) => `L ${P(q)}`).join(' ') + ` Q ${P(at(0.24, 0))} ${P(top[0])} Z`);
        C.shirt.querySelector('[data-cloth]').setAttribute('fill', col);
        C.shirt.querySelector('[data-cloth]').setAttribute('stroke', chinhSang(col, -0.45));
        C.shirt.querySelector('[data-stripes]').setAttribute('d', [0.48, 0.66, 0.84].map((u) => `M ${P(at(u, day * 1.02))} L ${P(at(u, -day * 0.88))}`).join(' '));
        C.shirt.querySelector('[data-rim]').setAttribute('d', `M ${P(at(1.07, day * 1.05))} Q ${P(at(1.15, 0))} ${P(at(1.06, -day * 0.9))}`);
        C.shirt.querySelector('[data-rim]').setAttribute('stroke', chinhSang(col, -0.3));
        const sh = e.tn && e.tn.getAttribute('d') ? this._framePointLocal56(e.tn, 0.12) : null;
        const sl = C.shirt.querySelector('[data-sleeve]');
        if (sh) { const a = at(0.98, -day * 0.55); sl.setAttribute('d', `M ${P(a)} L ${P({ x: pha(a.x, sh.x, 0.85), y: pha(a.y, sh.y, 0.85) })}`); sl.setAttribute('stroke', col); sl.style.display = ''; } else sl.style.display = 'none';
      }
      grow(C.shirt, v, at(1.05, 0));
    }
    // YẾM: đai quanh ngực sau chân trước, đai chéo qua vai lên vòng cổ, đệm lưng, khoen kim loại trên lưng (chỗ móc dây dắt).
    if (L.harness.v > 0.01 && !C.harness) {
      const after = C.shirt || anchor;
      after.insertAdjacentHTML('afterend', `<g data-harness56="1" style="display:none"><path data-band fill="none" stroke-width="5.600" stroke-linecap="round"/>
        <path data-pad stroke-width="9" stroke-linecap="round" fill="none"/><path data-edge fill="none" stroke="#ffffff" stroke-width="1.100" stroke-dasharray="2.200 2" opacity=".85"/>
        <circle data-ring r="3.600" fill="none" stroke="#9aa3ad" stroke-width="1.800"/></g>`);
      C.harness = after.nextElementSibling;
    }
    if (C.harness) {
      const v = L.harness.v, col = SPA_COLORS56[L.harness.c];
      if (v > 0.01) {
        const band = `M ${P(at(0.8, day * 1.08))} Q ${P(at(0.76, 0))} ${P(at(0.82, -day * 1.02))} M ${P(at(0.8, day * 1.08))} Q ${P(at(1.0, day * 0.75))} ${P(at(1.12, day * 0.1))} Q ${P(at(1.1, -day * 0.5))} ${P(at(0.98, -day * 0.9))}`;
        const b = C.harness.querySelector('[data-band]'); b.setAttribute('d', band); b.setAttribute('stroke', col);
        const pad = C.harness.querySelector('[data-pad]'); pad.setAttribute('d', `M ${P(at(0.62, day * 1.06))} L ${P(at(0.9, day * 1.08))}`); pad.setAttribute('stroke', chinhSang(col, -0.25));
        C.harness.querySelector('[data-edge]').setAttribute('d', `M ${P(at(0.64, day * 1.06))} L ${P(at(0.88, day * 1.08))}`);
        const r = at(0.76, day * 1.3); C.harness.querySelector('[data-ring]').setAttribute('cx', f(r.x)); C.harness.querySelector('[data-ring]').setAttribute('cy', f(r.y));
      }
      grow(C.harness, v, at(0.8, 0));
    }
    // KHĂN TAM GIÁC quanh cổ: mép trên dọc vòng cổ, chóp rủ xuống trước ngực; chấm bi trắng. Trước đầu (sau yếm, sau áo).
    if (L.bandana.v > 0.01 && !C.bandana) {
      const after = C.harness || C.shirt || anchor;
      after.insertAdjacentHTML('afterend', `<g data-bandana56="1" style="display:none"><path data-cloth stroke-width="1.400" stroke-linejoin="round"/>
        <g data-dots fill="#ffffff" opacity=".9">${[0, 1, 2, 3].map(() => '<circle r="1.600"/>').join('')}</g><path data-knot stroke-width="4.400" stroke-linecap="round" fill="none"/></g>`);
      C.bandana = after.nextElementSibling;
    }
    if (C.bandana) {
      const v = L.bandana.v, col = SPA_COLORS56[L.bandana.c];
      if (v > 0.01) {
        const d = e.vong.getAttribute('d') || '', n = d.match(/-?\d+(?:\.\d+)?/g) || [];
        if (n.length >= 4) {
          const A = { x: +n[0], y: +n[1] }, B = { x: +n[2], y: +n[3] }, mid = { x: (A.x + B.x) / 2, y: (A.y + B.y) / 2 };
          // Chóp: từ giữa vòng cổ ra phía ngực (phía mặt con vật nhìn, hơi xuống) — vuông góc với vòng cổ, về phía dưới.
          let px = -(B.y - A.y), py = B.x - A.x; const pl = Math.hypot(px, py) || 1; px /= pl; py /= pl; if (py < 0) { px = -px; py = -py; }
          const w = Math.hypot(B.x - A.x, B.y - A.y), tip = { x: mid.x + px * w * 1.35 + tx * 5, y: mid.y + py * w * 1.35 };
          const A2 = { x: A.x - (B.x - A.x) * 0.12, y: A.y - (B.y - A.y) * 0.12 }, B2 = { x: B.x + (B.x - A.x) * 0.12, y: B.y + (B.y - A.y) * 0.12 };
          const cl = C.bandana.querySelector('[data-cloth]');
          cl.setAttribute('d', `M ${P(A2)} L ${P(B2)} Q ${P({ x: pha(B2.x, tip.x, 0.55) + px * 2, y: pha(B2.y, tip.y, 0.55) })} ${P(tip)} Q ${P({ x: pha(A2.x, tip.x, 0.55) - px * 2, y: pha(A2.y, tip.y, 0.55) })} ${P(A2)} Z`);
          cl.setAttribute('fill', col); cl.setAttribute('stroke', chinhSang(col, -0.45));
          [...C.bandana.querySelector('[data-dots]').children].forEach((dot, i) => { const a = [0.3, 0.55, 0.45, 0.7][i], b = [0.25, 0.3, 0.6, 0.55][i];
            dot.setAttribute('cx', f(pha(pha(A2.x, B2.x, a), tip.x, b))); dot.setAttribute('cy', f(pha(pha(A2.y, B2.y, a), tip.y, b))); });
          const kn = C.bandana.querySelector('[data-knot]'); kn.setAttribute('d', `M ${P(A2)} L ${P(B2)}`); kn.setAttribute('stroke', chinhSang(col, -0.2));
          grow(C.bandana, v, mid);
        }
      } else grow(C.bandana, 0, { x: 0, y: 0 });
    }
    // NƠ trên đỉnh đầu (nhóm đầu: tâm đầu ở 0, 0): hai vòng ruy băng, nút giữa, hai đuôi.
    if (L.bow.v > 0.01 && !C.bow && e.dau) {
      const r = nv.dau.r, y = -r * 0.86, k = Math.max(0.8, r / 30);
      e.dau.insertAdjacentHTML('beforeend', `<g data-bow56="1" style="display:none" data-at="${f(y)}"><g transform="translate(0 ${f(y)}) scale(${f(k)})">
        <path data-tails d="M -1.5 1.5 L -6 11 L -3 10 L -2 13 Z M 1.5 1.5 L 6 11 L 3 10 L 2 13 Z" stroke-width=".9" stroke-linejoin="round"/>
        <path data-loops d="M 0 0 C -6 -9 -15 -7 -14 0 C -15 7 -6 9 0 0 Z M 0 0 C 6 -9 15 -7 14 0 C 15 7 6 9 0 0 Z" stroke-width="1.100" stroke-linejoin="round"/>
        <path d="M -11 -2 Q -7 -4 -4 -1 M 11 -2 Q 7 -4 4 -1" stroke="#ffffff" stroke-width="1.100" fill="none" stroke-linecap="round" opacity=".7"/>
        <ellipse data-knot rx="3.600" ry="4.200" stroke-width="1"/></g></g>`);
      C.bow = e.dau.lastElementChild;
    }
    if (C.bow) {
      const v = L.bow.v, col = SPA_COLORS56[L.bow.c], dark = chinhSang(col, -0.45);
      if (v > 0.01) for (const sel of ['[data-tails]', '[data-loops]', '[data-knot]']) { const el = C.bow.querySelector(sel); el.setAttribute('fill', sel === '[data-knot]' ? chinhSang(col, -0.15) : col); el.setAttribute('stroke', dark); }
      grow(C.bow, v, { x: 0, y: +C.bow.getAttribute('data-at') });
    }
    // LẤP LÁNH (thơm): vài ngôi sao trắng trên lưng, nhấp nháy, nhạt dần theo `fresh`.
    if (L.fresh > 0.01 && !C.fresh) {
      e.vong.parentNode.parentNode.insertAdjacentHTML('beforeend', `<g data-fresh56="1" style="display:none">${[0, 1, 2, 3, 4].map(() => '<path d="M 0 -5 L 1.2 -1.2 L 5 0 L 1.2 1.2 L 0 5 L -1.2 1.2 L -5 0 L -1.2 -1.2 Z" fill="#ffffff" stroke="#f5c542" stroke-width=".8"/>').join('')}</g>`);
      C.fresh = e.vong.parentNode.parentNode.lastElementChild;
    }
    if (C.fresh) {
      const v = L.fresh;
      C.fresh.style.display = v > 0.01 ? '' : 'none';
      if (v > 0.01) [...C.fresh.children].forEach((star, i) => {
        const u = [0.15, 0.4, 0.62, 0.85, 1.05][i], h = day * (1.35 + 0.35 * ((i * 7) % 3) / 2), q = at(u, h), tw = 0.6 + 0.4 * Math.abs(Math.sin(v * 9 + i * 1.7));
        star.setAttribute('transform', `translate(${P(q)}) scale(${f(tw * (0.7 + 0.5 * ((i * 3) % 2)))})`);
        star.setAttribute('opacity', f(clamp(v * 1.4, 0, 1)));
      });
    }
  }

  // Điểm cách gốc một đoạn `u` (0…1) dọc đường `d` (chân), trong hệ khung con vật (không phải màn hình).
  _framePointLocal56(path, u) {
    const n = (path.getAttribute('d') || '').match(/-?\d+(?:\.\d+)?/g) || [];
    if (n.length < 4) return null;
    const a = { x: +n[0], y: +n[1] }, b = { x: +n[n.length - 2], y: +n[n.length - 1] };
    return { x: pha(a.x, b.x, u), y: pha(a.y, b.y, u) };
  }

  /** Số đo cho tools/acting_check.py (đợt 56, `set.careProbe` → `c56`): bốn món (phần tử khi đang hiện), mức, màu, lấp lánh, đầu, cổ. */
  spa56Probe() {
    const C = this._s56 || {}, L = this._spa56Levels(), on = (el) => (el && el.style.display !== 'none' ? el : null), r3 = (x) => +(+x || 0).toFixed(3);
    return { bow: on(C.bow), bandana: on(C.bandana), harness: on(C.harness), shirt: on(C.shirt), fresh: on(C.fresh),
             levels: Object.fromEntries(SPA_KINDS56.map((k) => [k, r3(L[k].v)])), colors: Object.fromEntries(SPA_KINDS56.map((k) => [k, L[k].c])),
             freshLevel: r3(L.fresh), head: this.el.dau, collar: this.el.vong, body: this.el.thanE };
  }
});
