// runtime/person/home68.js — đợt 68: daily life in a Vietnamese home — eat rice from a bowl with chopsticks (`eatWithChopsticks`), stir-fry in
// a pan on a little gas stove (`cook`), sweep the floor with a long broom (`sweepFloor`), fan oneself in the heat (`fanSelf`), water a
// potted plant (`waterPlants`), hang the washing on a line (`hangLaundry`).
// Methods of `RigSVG`, installed by runtime/rig-svg.js: `this` is the rig, `RigSVG` its class.
//
// ĐỢT 68 — ĐỜI SỐNG TRONG NHÀ. Dụng cụ 86 đôi đũa, 87 chén cơm, 89 xẻng chiên, 90 chổi cán dài, 91 quạt nan, 92 bình tưới, 93 cái áo — dựng
// vào ngăn `gadgetL/R` lần đầu dùng (`_drawHome68`), như đợt 57 (hệ cổ tay: lòng bàn tay ở (0, 10), dụng cụ chĩa theo +y; `_downTo57` xoay +y
// chúc thẳng xuống màn hình). Đồ trên sàn — bếp ga mini trên cái bàn con với chảo, đống rác, chậu cây, dây phơi với rổ đồ — người này tự vẽ ở hệ
// gốc SVG (chỗ `this.home68`), chỉ trong lúc làm, như khay cát đợt 57. Tia nước tưới vẽ ở hệ gốc từ vòi bình tới gốc cây (rơi thẳng xuống).

import { HONG, DOI_Y, DAI, RAD, clamp, mix } from './shared.js';

const CHOP_TIP68 = 40;          // đầu đũa cách cổ tay chừng ấy (gadget 86)
const BOWL_AT68 = 4;            // chén ngồi trên lòng bàn tay: tâm miệng chén (gadget 87, đã xoay chúc xuống)
const SPAT_TIP68 = 44;          // mép xẻng chiên (gadget 89)
const BROOM_TIP68 = 134;        // đầu chổi (gadget 90); tay kia nắm đầu cán ở −BROOM_TOP68
const BROOM_TOP68 = 32;
const FAN_MID68 = 34;           // giữa mặt quạt (gadget 91)
const SPOUT68 = { x: 30, y: 10 };   // vòi bình tưới (gadget 92, đã xoay chúc xuống): lệch ra trước, ngang tầm tay
const BITE68 = 1.3;             // giây một miếng: gắp, đưa lên miệng, nhai
const STIR68 = 0.8;             // giây một lượt đảo chảo
const SWEEP68 = 0.6;            // giây một nhát chổi
const HANG68 = 2.3;             // giây phơi một cái áo
const CLOTHES68 = ['#e57373', '#64b5f6', '#ffd54f', '#81c784'];

const TOOL68 = {
  86: `<g data-gadget="86"><path d="M -1.2 0 L -2.6 ${CHOP_TIP68} M 1.6 0 L 0.4 ${CHOP_TIP68}" stroke="#a1703f" stroke-width="2" stroke-linecap="round"/>
        <g data-rice68="1" style="display:none"><ellipse cx="-1" cy="${CHOP_TIP68 - 1}" rx="4.6" ry="3.6" fill="#ffffff" stroke="#c9c2b0" stroke-width=".8"/></g></g>`,
  87: `<g data-gadget="87"><path d="M -17 ${BOWL_AT68} Q -15 ${BOWL_AT68 + 15} 0 ${BOWL_AT68 + 16} Q 15 ${BOWL_AT68 + 15} 17 ${BOWL_AT68} Z" fill="#f4f8fb" stroke="#4f7fa8" stroke-width="1.3"/>
        <path d="M -13 ${BOWL_AT68 + 7} Q 0 ${BOWL_AT68 + 10} 13 ${BOWL_AT68 + 7}" stroke="#4f7fa8" stroke-width="1.4" fill="none"/>
        <g data-heap68="1"><path d="M -14 ${BOWL_AT68} Q -8 ${BOWL_AT68 - 10} 0 ${BOWL_AT68 - 11} Q 8 ${BOWL_AT68 - 10} 14 ${BOWL_AT68} Z" fill="#ffffff" stroke="#cfc8b6" stroke-width=".9"/></g>
        <ellipse cx="0" cy="${BOWL_AT68}" rx="17" ry="3.4" fill="none" stroke="#4f7fa8" stroke-width="1.3"/></g>`,
  89: `<g data-gadget="89"><rect x="-1.6" y="2" width="3.2" height="${SPAT_TIP68 - 14}" rx="1.4" fill="#5d4037" stroke="#2e1f1a" stroke-width=".7"/>
        <path d="M -6 ${SPAT_TIP68 - 14} L -7 ${SPAT_TIP68} L 7 ${SPAT_TIP68} L 6 ${SPAT_TIP68 - 14} Z" fill="#b0bec5" stroke="#546e7a" stroke-width="1" stroke-linejoin="round"/></g>`,
  90: `<g data-gadget="90"><rect x="-1.8" y="${-BROOM_TOP68 - 4}" width="3.6" height="${BROOM_TOP68 + BROOM_TIP68 - 36}" rx="1.6" fill="#d7b27a" stroke="#8a6a3a" stroke-width=".8"/><rect x="-3.2" y="${BROOM_TIP68 - 42}" width="6.4" height="5" fill="#c62828"/>
        <path d="M -3.2 ${BROOM_TIP68 - 37} L -14 ${BROOM_TIP68} L 14 ${BROOM_TIP68} L 3.2 ${BROOM_TIP68 - 37} Z" fill="#e8cf8f" stroke="#a88a46" stroke-width="1" stroke-linejoin="round"/>
        <path d="M -2 ${BROOM_TIP68 - 35} L -9 ${BROOM_TIP68 - 1} M 0 ${BROOM_TIP68 - 35} L 0 ${BROOM_TIP68 - 1} M 2 ${BROOM_TIP68 - 35} L 9 ${BROOM_TIP68 - 1}" stroke="#a88a46" stroke-width=".9"/></g>`,
  91: `<g data-gadget="91"><rect x="-1.6" y="0" width="3.2" height="16" rx="1.4" fill="#a1703f" stroke="#6d4a26" stroke-width=".7"/>
        <circle cy="${FAN_MID68}" r="20" fill="#f3e2b3" stroke="#a1703f" stroke-width="1.4"/>
        <path d="M 0 16 L 0 ${FAN_MID68 + 15} M 0 16 L -10 ${FAN_MID68 + 11} M 0 16 L 10 ${FAN_MID68 + 11} M 0 16 L -14 ${FAN_MID68 + 3} M 0 16 L 14 ${FAN_MID68 + 3}" stroke="#c9a868" stroke-width=".8"/>
        <path d="M -7 ${FAN_MID68 - 4} Q 0 ${FAN_MID68 - 9} 7 ${FAN_MID68 - 4}" stroke="#d32f2f" stroke-width="1.6" fill="none" stroke-linecap="round"/>
        <g data-wind68="1" style="display:none"><path d="M -20 ${FAN_MID68 - 18} q 4 -4 8 0 M -24 ${FAN_MID68 - 10} q 5 -4 10 0 M -21 ${FAN_MID68 - 2} q 4 -4 8 0" stroke="#90caf9" stroke-width="1.6" fill="none" stroke-linecap="round"/></g></g>`,
  92: `<g data-gadget="92"><g data-can68="1"><path d="M -4 6 Q -2 -2 6 -2 Q 13 -2 13 6" stroke="#2e7d32" stroke-width="2.6" fill="none"/>
        <rect x="-10" y="6" width="26" height="24" rx="4" fill="#4caf50" stroke="#1b5e20" stroke-width="1.2"/>
        <path d="M 14 14 L ${SPOUT68.x} ${SPOUT68.y} L ${SPOUT68.x + 1} ${SPOUT68.y + 3} L 15 19 Z" fill="#43a047" stroke="#1b5e20" stroke-width="1"/>
        <ellipse cx="${SPOUT68.x + 1}" cy="${SPOUT68.y + 1}" rx="2" ry="3.4" fill="#66bb6a" stroke="#1b5e20" stroke-width=".8"/></g></g>`,
  93: `<g data-gadget="93"><g data-shirt68="1"><path d="M -14 6 L -6 2 Q 0 6 6 2 L 14 6 L 20 16 L 13 20 L 12 14 L 12 40 L -12 40 L -12 14 L -13 20 L -20 16 Z" stroke="#00000055" stroke-width="1.1" stroke-linejoin="round"/></g></g>`,
};
const TOOL_AT68 = { 86: CHOP_TIP68, 87: BOWL_AT68, 89: SPAT_TIP68, 90: BROOM_TIP68, 91: FAN_MID68, 92: SPOUT68.y, 93: 6 };

export default (RigSVG) => mix(RigSVG, class {
  // ── VẼ (gọi trong `_drawHeldItems`): dụng cụ 86–93 (dựng lần đầu dùng); đồ trên sàn ở hệ gốc (bếp, đống rác, chậu cây, dây phơi), tia nước.
  _drawHome68() {
    const e = this.el, s = this.s, f = (v) => v.toFixed(2);
    for (const side of ['L', 'R']) {
      const box = e['gadget' + side], kind = Math.round(s['gadget' + side]);
      if (!box || kind < 86 || kind > 93) continue;
      let tool = [...box.children].find((child) => +child.getAttribute('data-gadget') === kind);
      if (!tool) { box.insertAdjacentHTML('beforeend', TOOL68[kind]); tool = box.lastElementChild; }
      tool.style.display = '';
      const show = (sel, on) => { const el = tool.querySelector(sel); if (el && (el.style.display === 'none') === on) el.style.display = on ? '' : 'none'; };
      if (kind === 86) show('[data-rice68]', (+s.rice68 || 0) > 0.5);
      if (kind === 87) tool.querySelector('[data-heap68]').setAttribute('transform', `translate(0 ${BOWL_AT68}) scale(1 ${f(clamp(1 - 0.18 * (+s.eaten68 || 0), 0.2, 1))}) translate(0 ${-BOWL_AT68})`);
      if (kind === 91) show('[data-wind68]', (+s.wind68 || 0) > 0.5);
      if (kind === 90) {      // tay nắm cao hơn trên cán (người tay ngắn): chổi tụt xuống trong tay, cán vẫn tới tay kia
        const sl = +s.slide68 || 0, stick = tool.firstElementChild;
        tool.setAttribute('transform', `translate(0 ${f(sl)})`);
        stick.setAttribute('y', f(-BROOM_TOP68 - 4 - sl)); stick.setAttribute('height', f(BROOM_TOP68 + BROOM_TIP68 - 36 + sl));
      }
      // Bình tưới, cái áo: vẽ quay về phía người đang quay mặt (lật theo tay cầm và hướng).
      if (kind === 92 || kind === 93) {
        const inner = tool.firstElementChild, flip = (s.huong < 0 ? -1 : 1) * (side === 'L' ? 1 : -1);
        inner.setAttribute('transform', `scale(${flip} 1)`);
        if (kind === 93) inner.firstElementChild.setAttribute('fill', CLOTHES68[Math.round(+s.hung68 || 0) % CLOTHES68.length]);
      }
    }
    const p = this.home68, on = (k) => clamp(+s[k] || 0, 0, 1);
    const want = p && (on('stove68') > 0.001 || on('dust68') > 0.001 || on('plant68') > 0.001 || on('line68') > 0.001);
    let layer = e.home68;
    if (!layer && want && e.readout && e.readout.parentNode) {
      e.readout.parentNode.insertAdjacentHTML('beforeend', `<g data-home68="1" data-in-frame><g data-stove68="1"></g><g data-dust68="1"></g><g data-plant68="1"></g><g data-line68="1"></g><g data-water68="1"></g></g>`);
      layer = e.home68 = e.readout.parentNode.lastElementChild;
    }
    if (!layer) return;
    if (!want) { if (layer.style.display !== 'none') layer.style.display = 'none'; return; }
    layer.style.display = '';
    const [stove, dust, plant, line, water] = layer.children;
    // BẾP: bàn con, bếp ga mini, lửa, chảo; thức ăn nảy lên khi đảo, hơi bốc lên.
    const B = p.stove, sv = on('stove68');
    stove.style.display = B && sv > 0.01 ? '' : 'none';
    if (B && sv > 0.01) {
      const c = B.c, key = `${f(B.x)},${f(B.y)},${f(c)},${B.dir}`;
      if (stove.getAttribute('data-for') !== key) {
        const x0 = B.x - 46 * c, x1 = B.x + 46 * c, top = B.top, d = B.dir, hx = B.x - d * 30 * c;
        stove.innerHTML = `<rect x="${f(x0 + 6 * c)}" y="${f(top)}" width="${f(5 * c)}" height="${f(B.y - top)}" fill="#8d6e63"/><rect x="${f(x1 - 11 * c)}" y="${f(top)}" width="${f(5 * c)}" height="${f(B.y - top)}" fill="#8d6e63"/>
          <rect x="${f(x0)}" y="${f(top - 6 * c)}" width="${f(92 * c)}" height="${f(7 * c)}" rx="${f(2 * c)}" fill="#a1887f" stroke="#5d4037" stroke-width="1.2"/>
          <rect x="${f(B.x - 26 * c)}" y="${f(top - 20 * c)}" width="${f(52 * c)}" height="${f(14 * c)}" rx="${f(3 * c)}" fill="#eceff1" stroke="#455a64" stroke-width="1.2"/>
          <circle cx="${f(B.x + 18 * c)}" cy="${f(top - 13 * c)}" r="${f(3 * c)}" fill="#546e7a"/>
          <g data-flame68="1"><path d="M ${f(B.x - 12 * c)} ${f(top - 20 * c)} q ${f(3 * c)} ${f(-9 * c)} ${f(6 * c)} 0 q ${f(3 * c)} ${f(-11 * c)} ${f(6 * c)} 0 q ${f(3 * c)} ${f(-9 * c)} ${f(6 * c)} 0 q ${f(3 * c)} ${f(-8 * c)} ${f(6 * c)} 0 Z" fill="#42a5f5" stroke="#1565c0" stroke-width=".8"/></g>
          <g data-pan68="1"><path d="M ${f(B.x - 30 * c)} ${f(top - 30 * c)} Q ${f(B.x)} ${f(top - 14 * c)} ${f(B.x + 30 * c)} ${f(top - 30 * c)} Z" fill="#37474f" stroke="#212121" stroke-width="1.3"/>
            <path d="M ${f(B.x - d * 29 * c)} ${f(top - 29 * c)} L ${f(hx - d * 24 * c)} ${f(top - 36 * c)}" stroke="#212121" stroke-width="${f(4 * c)}" stroke-linecap="round"/>
            <g data-food68="1">${[[-14, '#8bc34a'], [-5, '#ff7043'], [4, '#fff176'], [12, '#8bc34a'], [19, '#ff7043']].map(([dx, col]) => `<ellipse cx="${f(B.x + dx * c)}" cy="${f(top - 31 * c)}" rx="${f(4 * c)}" ry="${f(2.6 * c)}" fill="${col}" stroke="#00000044" stroke-width=".6"/>`).join('')}</g></g>
          <g data-steam68="1">${[-12, 0, 12].map((dx) => `<path d="M ${f(B.x + dx * c)} ${f(top - 40 * c)} q ${f(5 * c)} ${f(-7 * c)} 0 ${f(-14 * c)} q ${f(-5 * c)} ${f(-7 * c)} 0 ${f(-14 * c)}" stroke="#ffffff" stroke-width="${f(3 * c)}" fill="none" stroke-linecap="round" opacity=".8"/>`).join('')}</g>`;
        stove.setAttribute('data-for', key);
      }
      stove.setAttribute('opacity', f(sv));
      const food = stove.querySelector('[data-food68]'), steam = stove.querySelector('[data-steam68]'), toss = +s.toss68 || 0;
      food.setAttribute('transform', `translate(0 ${f(-toss * 14 * B.c)})`);
      steam.setAttribute('opacity', f(clamp(+s.steam68 || 0, 0, 1)));
      steam.setAttribute('transform', `translate(0 ${f(-((+s.steam68 || 0) * 6 % 6) * B.c)})`);
    }
    // ĐỐNG RÁC trước chổi: dời theo `dustX68`, bụi bay lên (`puff68`).
    const D = p.dust, dv = on('dust68');
    dust.style.display = D && dv > 0.01 ? '' : 'none';
    if (D && dv > 0.01) {
      if (!dust.firstElementChild) dust.innerHTML = `<g data-pile68="1"><ellipse rx="13" ry="3" fill="#8d7b68" opacity=".7"/><circle cx="-6" cy="-2" r="2.2" fill="#6d5c4b"/><circle cx="3" cy="-2.5" r="1.8" fill="#a1887f"/>
          <path d="M 6 -2 l 4 -3 l 2 3 Z" fill="#bcaaa4"/><path d="M -2 -1 l -3 -4 l 4 1 Z" fill="#c5e1a5"/></g>
        <g data-puff68="1">${[[-8, -8, 4], [2, -12, 5], [10, -7, 3.5]].map(([x, y, r]) => `<circle cx="${x}" cy="${y}" r="${r}" fill="#d7ccc8" opacity=".75"/>`).join('')}</g>`;
      const [pile, puff] = dust.children, pf = clamp(+s.puff68 || 0, 0, 1);
      pile.setAttribute('transform', `translate(${f(D.x + D.dir * (+s.dustX68 || 0) * D.c)} ${f(D.y)}) scale(${f(D.c)})`);
      puff.setAttribute('transform', `translate(${f(D.x + D.dir * ((+s.dustX68 || 0) - 6) * D.c)} ${f(D.y - pf * 6 * D.c)}) scale(${f(D.c * (0.6 + 0.6 * pf))})`);
      puff.setAttribute('opacity', f(Math.sin(Math.PI * pf)));
      dust.setAttribute('opacity', f(dv));
    }
    // CHẬU CÂY: lá ủ rũ (`perk68` 0) rồi tươi lên (1); đất ướt sẫm màu.
    const P = p.plant, pv = on('plant68');
    plant.style.display = P && pv > 0.01 ? '' : 'none';
    if (P && pv > 0.01) {
      if (!plant.firstElementChild) plant.innerHTML = `<g data-pot68="1"><path d="M -16 -26 L -12 0 L 12 0 L 16 -26 Z" fill="#d84315" stroke="#8d2a0b" stroke-width="1.3" stroke-linejoin="round"/>
          <rect x="-18" y="-30" width="36" height="6" rx="2" fill="#e64a19" stroke="#8d2a0b" stroke-width="1.2"/><ellipse data-soil68="1" cy="-29" rx="15" ry="2.6" fill="#6d4c41"/>
          <g data-leaves68="1"><path d="M 0 -29 C -2 -44 -1 -56 0 -66" stroke="#2e7d32" stroke-width="2.4" fill="none"/>
            ${[[-1, -40, -18], [1, -48, 16], [-1, -56, -14], [1, -62, 10]].map(([sd, y, dx]) => `<path d="M 0 ${y} q ${dx / 2} -10 ${dx} -4 q ${-dx / 2} 8 ${-dx} 4 Z" fill="#43a047" stroke="#1b5e20" stroke-width=".9"/>`).join('')}
            <circle cy="-68" r="4.5" fill="#ffca28" stroke="#c49000" stroke-width=".9"/></g></g>`;
      const pot = plant.firstElementChild, perk = clamp(+s.perk68 || 0, 0, 1);
      pot.setAttribute('transform', `translate(${f(P.x)} ${f(P.y)}) scale(${f(P.c)})`);
      pot.querySelector('[data-leaves68]').setAttribute('transform', `translate(0 -29) rotate(${f(P.dir * (1 - perk) * 22)}) scale(1 ${f(0.8 + 0.2 * perk)}) translate(0 29)`);
      pot.querySelector('[data-soil68]').setAttribute('fill', perk > 0.5 ? '#4e342e' : '#6d4c41');
      plant.setAttribute('opacity', f(pv));
    }
    // DÂY PHƠI: hai cọc, dây, rổ đồ dưới chân; áo đã phơi trên dây (`hung68` cái).
    const W = p.line, lv = on('line68');
    line.style.display = W && lv > 0.01 ? '' : 'none';
    if (W && lv > 0.01) {
      const c = W.c, n = Math.round(+s.hung68 || 0), key = `${f(W.x0)},${f(W.x1)},${f(W.y)},${n}`;
      if (line.getAttribute('data-for') !== key) {
        const shirts = Array.from({ length: n }, (_, i) => { const x = W.spots[i] ?? W.spots[W.spots.length - 1]; return `<g transform="translate(${f(x)} ${f(W.y)}) scale(${f(c)})"><path d="M -14 4 L -6 0 Q 0 4 6 0 L 14 4 L 20 14 L 13 18 L 12 12 L 12 38 L -12 38 L -12 12 L -13 18 L -20 14 Z" fill="${CLOTHES68[i % CLOTHES68.length]}" stroke="#00000055" stroke-width="1.1" stroke-linejoin="round"/>
            <rect x="-9" y="-3" width="3" height="7" fill="#8d6e63"/><rect x="6" y="-3" width="3" height="7" fill="#8d6e63"/></g>`; }).join('');
        line.innerHTML = `<rect x="${f(W.x0 - 2.5 * c)}" y="${f(W.y - 8 * c)}" width="${f(5 * c)}" height="${f(W.floor - W.y + 8 * c)}" fill="#a1887f" stroke="#5d4037" stroke-width="1"/>
          <rect x="${f(W.x1 - 2.5 * c)}" y="${f(W.y - 8 * c)}" width="${f(5 * c)}" height="${f(W.floor - W.y + 8 * c)}" fill="#a1887f" stroke="#5d4037" stroke-width="1"/>
          <path d="M ${f(W.x0)} ${f(W.y)} Q ${f((W.x0 + W.x1) / 2)} ${f(W.y + 5 * c)} ${f(W.x1)} ${f(W.y)}" stroke="#455a64" stroke-width="1.6" fill="none"/>${shirts}
          <g data-basket68="1" transform="translate(${f(W.basket)} ${f(W.floor)}) scale(${f(c)})"><path d="M -22 -24 L -18 0 L 18 0 L 22 -24 Z" fill="#d7b27a" stroke="#8a6a3a" stroke-width="1.3"/>
            <path d="M -20 -16 H 20 M -19 -8 H 19" stroke="#8a6a3a" stroke-width="1"/><path d="M -16 -24 Q -8 -32 0 -26 Q 8 -32 16 -24" fill="#90caf9" stroke="#1565c0" stroke-width="1"/></g>`;
        line.setAttribute('data-for', key);
      }
      line.setAttribute('opacity', f(lv));
    }
    // TIA NƯỚC: từ vòi bình tưới (đang cầm) rơi thẳng xuống gốc cây.
    const pour = clamp(+s.pour68 || 0, 0, 1), can = pour > 0.05 && P ? this._tool68(92) : null;
    water.style.display = can ? '' : 'none';
    if (can) {
      const q = this._toRoot68(can.tool, SPOUT68.x + 1, SPOUT68.y + 2);
      if (q) {
        const yEnd = P.y - 29 * P.c, xs = [-3, 0, 3];
        water.innerHTML = xs.map((dx, i) => `<path d="M ${f(q.x + dx)} ${f(q.y)} Q ${f(q.x + dx * 2 + P.dir * 4)} ${f((q.y + yEnd) / 2)} ${f(P.x + dx * 3)} ${f(yEnd)}" stroke="#4fc3f7" stroke-width="1.8" stroke-dasharray="5 4" stroke-dashoffset="${f(-(+s.flow68 || 0) * 9 - i * 3)}" fill="none" opacity="${f(0.9 * pour)}"/>`).join('');
      }
    }
  }

  // Dụng cụ `kind` đang cầm (tay nào, phần tử) hay null.
  _tool68(kind) {
    for (const side of ['L', 'R']) {
      if (Math.round(this.s['gadget' + side]) !== kind || !this.el['gadget' + side]) continue;
      const tool = [...this.el['gadget' + side].children].find((child) => +child.getAttribute('data-gadget') === kind);
      if (tool) return { side, tool };
    }
    return null;
  }

  // Điểm (x, y) trong hệ dụng cụ → hệ gốc của SVG (nơi vẽ đồ trên sàn).
  _toRoot68(el, x, y) {
    const root = this.svg && this.svg.getScreenCTM && this.svg.getScreenCTM(), m = el && el.getScreenCTM && el.getScreenCTM();
    if (!root || !m) return null;
    const q = new DOMPoint(x, y).matrixTransform(root.inverse().multiply(m));
    return Number.isFinite(q.x + q.y) ? q : null;
  }

  /** Số đo (đợt 68 — tools/acting_check.py qua `set.careProbe()` → `c68`): dụng cụ trong tay, các điểm mút (px), đồ trên sàn, các mức. */
  home68Probe() {
    const e = this.el, s = this.s, layer = e.home68 && e.home68.style.display !== 'none' ? e.home68 : null;
    const at = (kind, x, y) => { const h = this._tool68(kind); if (!h || !h.tool.getScreenCTM()) return null; const q = new DOMPoint(x, y).matrixTransform(h.tool.getScreenCTM()); return { x: q.x, y: q.y, px: true }; };
    const part = (i, sel) => { const g = layer && layer.children[i]; if (!g || g.style.display === 'none') return null; return sel ? g.querySelector(sel) : g; };
    const shown = (kind, sel) => { const h = this._tool68(kind), el = h && h.tool.querySelector(sel); return !!(el && el.style.display !== 'none'); };
    return { chopsticks: at(86, -1, CHOP_TIP68), bowl: at(87, 0, BOWL_AT68), spatula: at(89, 0, SPAT_TIP68 - 4), broom: at(90, 0, BROOM_TIP68), fan: at(91, 0, FAN_MID68),
             spout: at(92, SPOUT68.x + 1, SPOUT68.y + 2), shirt: at(93, 0, 20), rice: shown(86, '[data-rice68]'), wind: shown(91, '[data-wind68]'),
             mouth: e.mieng || null, face: e.dau || null, pan: part(0, '[data-pan68]'), food: part(0, '[data-food68]'), pile: part(1, '[data-pile68]'), pot: part(2, '[data-pot68]'),
             line: part(3), basket: part(3, '[data-basket68]'), water: part(4) && part(4).firstElementChild ? part(4) : null,
             hung: Math.round(+s.hung68 || 0), perk: +clamp(+s.perk68 || 0, 0, 1).toFixed(3), eaten: +(+s.eaten68 || 0).toFixed(3), toss: +(+s.toss68 || 0).toFixed(3),
             dustX: +(+s.dustX68 || 0).toFixed(2), chew: +(+s.mieng || 0).toFixed(3), lean: +(+s.than || 0).toFixed(2) };
  }

  // Số nguyên trong khoảng — hay báo lỗi rõ ràng.
  _count68(name, label, v, lo, hi) {
    if (!(Number.isInteger(v) && v >= lo && v <= hi)) throw new Error(`[character] ${name}: ${label} must be ${lo}…${hi}, got ${JSON.stringify(v)}`);
  }
  _secs68(name, v, lo, hi) {
    if (!(Number.isFinite(v) && v >= lo && v <= hi)) throw new Error(`[character] ${name}: hold must be ${lo}…${hi} seconds, got ${JSON.stringify(v)}`);
  }
  // Cất đồ đang cầm (hai tay cần rảnh), trả lại ở cuối.
  _free68(t) {
    const keep = {};
    for (const side of ['L', 'R']) if (this.holds[side] && this.s['item' + side] > 0.5) { t.to(this.s, { ['item' + side]: 0, ['carry' + side]: 0, duration: 0.15 }, 0); keep['item' + side] = 1; }
    return keep;
  }

  /**
   * ĂN CƠM BẰNG ĐŨA: quay về phía người xem, tay kia bưng CHÉN CƠM trước ngực (dưới cằm), tay này cầm ĐÔI ĐŨA — gắp một miếng cơm trong chén, đưa
   * lên miệng, há miệng ăn, nhai (má phồng, mắt híp), `bites` miếng (1…6) — cơm trong chén vơi dần. Rồi hạ chén đũa, cười.
   */
  eatWithChopsticks({ bites = 3 } = {}) {
    this._count68('eatWithChopsticks', 'bites', bites, 1, 6);
    this._stand57('eatWithChopsticks');
    const t = this.tl(), s = this.s, N = this.NGHI, c = this.nv.coThan || 1, keep = this._free68(t);
    const k = 'R', o = 'L', huong = 0, geo = this._poseGeo({ huong }), sy = this._shoulderY();
    const bowl = { x: HONG.x - 12 * c, y: sy + 26 * c }, bowlPose = this._downTo57(o, bowl, geo, BOWL_AT68);
    const pick = { x: bowl.x + 2 * c, y: bowl.y - 8 * c }, mouth = { x: geo.mouth.x + 8 * c, y: geo.mouth.y + 36 * c };
    const P = (p) => this._tipTo57(k, p, geo, CHOP_TIP68), dip = P(pick), lift = P({ x: pick.x + 10 * c, y: pick.y - 14 * c }), eat = P(mouth);
    this._stage(t, [k, o]);
    t.to(s, { huong, ['carry' + k]: 0, ['carry' + o]: 0, duration: 0.3, ease: 'sine.inOut' }, 0);
    t.set(s, { ['gadget' + o]: 87, ['gadget' + k]: 86, ['tay' + o]: 'nam', ['tay' + k]: 'nam', ['gadgetTurn' + o]: bowlPose.spin, eaten68: 0, rice68: 0 }, 0.15);
    t.to(s, { ['bat' + o]: bowlPose.bat, ['cang' + o]: bowlPose.cang, ['bat' + k]: lift.bat, ['cang' + k]: lift.cang, cuoi: 0.5, duration: 0.45, ease: 'power2.out' }, 0.1);
    this._lookTo(t, bowl, 0.1, { d: 0.35, huong });
    const B0 = 0.6;
    for (let i = 0; i < bites; i++) {
      const a = B0 + i * BITE68;
      t.to(s, { ['bat' + k]: dip.bat, ['cang' + k]: dip.cang, duration: 0.25, ease: 'power2.in' }, a);                     // gắp
      t.set(s, { rice68: 1, eaten68: i + 1 }, a + 0.25);
      t.to(s, { ['bat' + k]: eat.bat, ['cang' + k]: eat.cang, dauY: 4, nhinY: 0.6, duration: 0.3, ease: 'power2.out' }, a + 0.3);   // đưa lên miệng
      t.to(s, { mieng: 0.6, duration: 0.12 }, a + 0.42);
      t.set(s, { rice68: 0 }, a + 0.62);
      t.to(s, { ['bat' + k]: lift.bat, ['cang' + k]: lift.cang, dauY: 0, nhinY: 0, duration: 0.25, ease: 'sine.inOut' }, a + 0.7);
      for (let j = 0; j < 3; j++) t.to(s, { mieng: j % 2 ? 0.25 : 0.05, mayL: 0.45, mayR: 0.45, duration: 0.1, ease: 'sine.inOut' }, a + 0.62 + j * 0.12);   // nhai
      t.to(s, { mieng: 0, duration: 0.1 }, a + 0.98);
    }
    const E = B0 + bites * BITE68;
    t.to(s, { cuoi: 1, mayL: 0.55, mayR: 0.55, duration: 0.25 }, E);
    t.to(s, { ['bat' + k]: N['bat' + k], ['cang' + k]: N['cang' + k], ['bat' + o]: N['bat' + o], ['cang' + o]: N['cang' + o], ['aim' + k]: 0, ['aim' + o]: 0, ['gadgetTurn' + o]: 0, duration: 0.45, ease: 'power2.inOut' }, E + 0.1);
    t.set(s, { ['gadget' + k]: 0, ['gadget' + o]: 0, ['tay' + k]: 'mo', ['tay' + o]: 'mo', eaten68: 0 }, E + 0.5);
    for (const side of Object.keys(keep)) t.to(s, { [side]: 1, duration: 0.15 }, E + 0.55);
    this._khep(t, 0.4, E + 0.55, keep);
    return t;
  }

  /**
   * NẤU ĂN (xào): quay nghiêng; một CÁI BÀN CON với BẾP GA MINI, lửa xanh, CÁI CHẢO trước mặt (người này tự vẽ, chỉ trong lúc làm); tay kia nắm cán
   * chảo, tay này cầm XẺNG CHIÊN đảo `times` lượt (1…6) — thức ăn nảy lên, hơi bốc lên; nếm một miếng, gật gù. Rồi tắt bếp.
   */
  cook({ times = 3 } = {}) {
    this._count68('cook', 'times', times, 1, 6);
    this._stand57('cook');
    const t = this.tl(), s = this.s, N = this.NGHI, c = this.nv.coThan || 1, keep = this._free68(t), was = s.huong, dir = s.huong < -0.05 ? -1 : 1;
    const k = dir > 0 ? 'L' : 'R', o = k === 'L' ? 'R' : 'L', huong = dir;
    const geo = this._poseGeo({ huong, lean: dir * 8 }), floor = 428, top = geo.hip.y - 4 * c, cx = HONG.x + dir * 78 * c;
    this.home68 = { ...(this.home68 || {}), stove: { x: cx + (s.x || 0), y: floor + DOI_Y + (s.y || 0), top: top + DOI_Y + (s.y || 0), c, dir } };
    const panY = top - 30 * c, handle = { x: cx - dir * 54 * c, y: top - 36 * c };
    const stir = [{ x: cx + dir * 10 * c, y: panY + 2 * c }, { x: cx - dir * 12 * c, y: panY + 1 * c }];
    const S = (p) => this._downTo57(k, p, geo, SPAT_TIP68 - 4), hold = this._palmTo(o, handle, geo);
    const ready = this._tipTo57(k, { x: cx, y: panY - 24 * c }, geo, SPAT_TIP68 - 4);
    this._stage(t, [k, o]);
    t.fromTo(s, { stove68: 0 }, { stove68: 1, duration: 0.3, ease: 'power1.out', immediateRender: false }, 0);
    t.to(s, { huong, than: N.than + dir * 8, dau: N.dau - dir * 6, dauY: 5, nhinY: 1.8, ['carry' + k]: 0, ['carry' + o]: 0, duration: 0.4, ease: 'power2.inOut' }, 0);
    t.set(s, { ['gadget' + k]: 89, ['tay' + k]: 'nam', ['tay' + o]: 'nam' }, 0.2);
    t.to(s, { ['bat' + k]: ready.bat, ['cang' + k]: ready.cang, ['bat' + o]: hold.bat, ['cang' + o]: hold.cang, duration: 0.45, ease: 'power2.out' }, 0.15);
    t.to(s, { steam68: 1, duration: 0.6 }, 0.4);
    const C0 = 0.7, a0 = S(stir[0]), a1 = S(stir[1]);
    for (let i = 0; i < times; i++) {
      const a = C0 + i * STIR68;
      t.to(s, { ['bat' + k]: a0.bat, ['cang' + k]: a0.cang, ['gadgetTurn' + k]: a0.spin, duration: STIR68 * 0.4, ease: 'sine.inOut' }, a);
      t.to(s, { ['bat' + k]: a1.bat, ['cang' + k]: a1.cang, ['gadgetTurn' + k]: a1.spin, duration: STIR68 * 0.4, ease: 'sine.inOut' }, a + STIR68 * 0.4);
      t.to(s, { toss68: 1, duration: STIR68 * 0.25, ease: 'power2.out' }, a + STIR68 * 0.45).to(s, { toss68: 0, duration: STIR68 * 0.3, ease: 'power2.in' }, a + STIR68 * 0.7);
      t.to(s, { ['cang' + o]: hold.cang + (o === 'L' ? -5 : 5), duration: STIR68 * 0.25, ease: 'sine.inOut', yoyo: true, repeat: 1 }, a + STIR68 * 0.45);       // lắc chảo
    }
    const E = C0 + times * STIR68;
    // Nếm: xẻng lên gần miệng, gật gù.
    const taste = this._tipTo57(k, { x: geo.mouth.x + dir * 10 * c, y: geo.mouth.y + 8 * c }, this._poseGeo({ huong }), SPAT_TIP68 - 4);
    t.to(s, { ['bat' + k]: taste.bat, ['cang' + k]: taste.cang, ['gadgetTurn' + k]: 0, than: N.than, dau: N.dau, dauY: 0, nhinY: 0.4, mieng: 0.3, duration: 0.35, ease: 'power2.out' }, E);
    t.to(s, { mieng: 0, mayL: 0.5, mayR: 0.5, cuoi: 1, duration: 0.2 }, E + 0.45);
    t.to(s, { dauY: 10, duration: 0.18, ease: 'sine.inOut', yoyo: true, repeat: 1 }, E + 0.55);
    t.to(s, { ['bat' + k]: N['bat' + k], ['cang' + k]: N['cang' + k], ['bat' + o]: N['bat' + o], ['cang' + o]: N['cang' + o], aimL: 0, aimR: 0, duration: 0.4, ease: 'power2.inOut' }, E + 1.0);
    t.to(s, { stove68: 0, steam68: 0, duration: 0.35, ease: 'power1.in' }, E + 1.05);
    t.set(s, { ['gadget' + k]: 0, ['tay' + k]: 'mo', ['tay' + o]: 'mo' }, E + 1.35);
    for (const side of Object.keys(keep)) t.to(s, { [side]: 1, duration: 0.15 }, E + 1.4);
    this._khep(t, 0.45, E + 1.4, { ...keep, huong: was });
    return t;
  }

  /**
   * QUÉT NHÀ: quay nghiêng, hơi khom lưng, hai tay cầm CHỔI cán dài (tay này giữa cán, tay kia đầu cán), quét `strokes` nhát (2…8) — đầu chổi miết
   * trên sàn, ĐỐNG RÁC (người này tự vẽ) dịch dần tới trước, bụi bay lên mỗi nhát. Rồi đứng thẳng, cười.
   */
  sweepFloor({ strokes = 4 } = {}) {
    this._count68('sweepFloor', 'strokes', strokes, 2, 8);
    this._stand57('sweepFloor');
    const t = this.tl(), s = this.s, N = this.NGHI, c = this.nv.coThan || 1, keep = this._free68(t), was = s.huong, dir = s.huong < -0.05 ? -1 : 1;
    const k = dir > 0 ? 'L' : 'R', o = k === 'L' ? 'R' : 'L', floor = 428;
    const px = HONG.x + dir * 72 * c, back = { x: px - dir * 24 * c, y: floor - 2 * c }, front = { x: px + dir * 14 * c, y: floor - 2 * c };
    this.home68 = { ...(this.home68 || {}), dust: { x: px + dir * 24 * c + (s.x || 0), y: floor + DOI_Y + (s.y || 0), c, dir } };
    const u = this._handUnit57(k), arm = DAI.canhTay * this.nv.daiCanhTay + DAI.cangTay * this.nv.daiCangTay, reach = (BROOM_TIP68 - 10) * u;
    // Tay này nắm giữa cán, tay kia nắm đầu cán (trên, sau) — cùng một đường thẳng với chổi. Chổi xoay trong tay (`gadgetTurn`) cho chéo xuống sàn
    // một góc `down` (độ dưới phương ngang): lòng bàn tay ở chỗ VỚI TỚI, đầu chổi chạm sàn. Người tay ngắn / thân cao: khom thêm, chổi dựng đứng hơn.
    const palmOf = (p, down, slide = 0) => { const r = (dir > 0 ? down : 180 - down) * RAD, l = reach + slide * u; return { x: p.x - Math.cos(r) * l, y: p.y - Math.sin(r) * l }; };
    // Tay ngắn so với thân: khom tới 36°, rồi nắm CAO HƠN trên cán (`slide68`, đơn vị bàn tay — chổi tụt xuống trong tay) — không gập người quá mức.
    const fits = (g, d, slide) => [[back, d + 6], [front, d - 6]].every(([p, dd]) => { const q = palmOf(p, Math.min(dd, 88), slide); return Math.hypot(q.x - g[k].x, q.y - g[k].y) <= arm * 0.95; });
    let lean = 26, down = 68, slide = 0, geo = null, found = false;
    for (lean = 26; lean <= 36 && !found; lean += 2) {
      geo = this._poseGeo({ huong: dir, lean: dir * lean });
      for (down = 68; down <= 84 && !found; down += 2) found = fits(geo, down, 0);
    }
    if (found) { lean -= 2; down -= 2; } else {
      lean = 36; down = 78; geo = this._poseGeo({ huong: dir, lean: dir * lean });
      for (slide = 4; slide < 56 && !fits(geo, down, slide); slide += 4);
    }
    geo = this._poseGeo({ huong: dir, lean: dir * lean });
    const grip = (p, d) => {
      const th = dir > 0 ? d : 180 - d, r = th * RAD, palm = palmOf(p, d, slide);
      const a = this._tipTo57(k, palm, geo, 10), spin = (k === 'L' ? -1 : 1) * (((th - a.dir + 540) % 360) - 180);
      const top = { x: palm.x - Math.cos(r) * (BROOM_TOP68 + 6) * u, y: palm.y - Math.sin(r) * (BROOM_TOP68 + 6) * u };
      return { a: { ...a, spin }, b: this._palmTo(o, top, geo) };
    };
    const pb = grip(back, Math.min(down + 6, 88)), pf = grip(front, down - 6);
    this._stage(t, [k, o]);
    t.fromTo(s, { dust68: 0 }, { dust68: 1, duration: 0.25, ease: 'power1.out', immediateRender: false }, 0);
    t.set(s, { dustX68: 0, puff68: 0, slide68: slide }, 0);
    t.set(s, { ['gadget' + k]: 90, ['tay' + k]: 'nam', ['tay' + o]: 'nam' }, 0.2);
    t.to(s, { huong: dir, than: N.than + dir * lean, dau: N.dau - dir * lean * 0.4, dauY: 6, nhinY: 2.4, ['carry' + k]: 0, ['carry' + o]: 0,
              ['bat' + k]: pb.a.bat, ['cang' + k]: pb.a.cang, ['gadgetTurn' + k]: pb.a.spin, ['bat' + o]: pb.b.bat, ['cang' + o]: pb.b.cang, duration: 0.6, ease: 'power2.inOut' }, 0);
    const S0 = 0.65;
    for (let i = 0; i < strokes; i++) {
      const a = S0 + i * SWEEP68;
      t.to(s, { ['bat' + k]: pf.a.bat, ['cang' + k]: pf.a.cang, ['gadgetTurn' + k]: pf.a.spin, ['bat' + o]: pf.b.bat, ['cang' + o]: pf.b.cang, duration: SWEEP68 * 0.45, ease: 'power2.inOut' }, a);
      t.to(s, { dustX68: (i + 1) * 5, duration: SWEEP68 * 0.45, ease: 'power2.out' }, a);
      t.fromTo(s, { puff68: 0 }, { puff68: 1, duration: SWEEP68 * 0.7, ease: 'power1.out', immediateRender: false }, a + SWEEP68 * 0.2);
      t.to(s, { ['bat' + k]: pb.a.bat, ['cang' + k]: pb.a.cang, ['gadgetTurn' + k]: pb.a.spin, ['bat' + o]: pb.b.bat, ['cang' + o]: pb.b.cang, duration: SWEEP68 * 0.45, ease: 'sine.inOut' }, a + SWEEP68 * 0.5);
    }
    const E = S0 + strokes * SWEEP68;
    t.to(s, { than: N.than, dau: N.dau, dauY: 0, nhinY: 0, puff68: 0, duration: 0.5, ease: 'power2.inOut' }, E);
    t.to(s, { ['bat' + k]: N['bat' + k], ['cang' + k]: N['cang' + k], ['bat' + o]: N['bat' + o], ['cang' + o]: N['cang' + o], ['gadgetTurn' + k]: 0, aimL: 0, aimR: 0, duration: 0.45, ease: 'power2.inOut' }, E + 0.05);
    t.set(s, { ['gadget' + k]: 0, ['tay' + k]: 'mo', ['tay' + o]: 'mo' }, E + 0.45);
    t.to(s, { dust68: 0, duration: 0.3 }, E + 0.5);
    t.to(s, { cuoi: 0.8, duration: 0.25 }, E + 0.5);
    for (const side of Object.keys(keep)) t.to(s, { [side]: 1, duration: 0.15 }, E + 0.8);
    this._khep(t, 0.35, E + 0.8, { ...keep, huong: was, dustX68: 0, slide68: 0 });
    return t;
  }

  /**
   * QUẠT (trời nóng): tay này cầm QUẠT NAN phe phẩy bên má `hold` giây (1…8) — gió thổi qua mặt, mắt lim dim, miệng thở "phù", tóc mai bay; tay kia
   * kéo cổ áo. Rồi hạ quạt.
   */
  fanSelf({ hold = 2 } = {}) {
    this._secs68('fanSelf', hold, 1, 8);
    const t = this.tl(), s = this.s, N = this.NGHI, c = this.nv.coThan || 1, keep = this._free68(t);
    const k = s.huong < -0.1 ? 'L' : 'R', o = k === 'L' ? 'R' : 'L', m = k === 'L' ? -1 : 1, huong = clamp(s.huong, -0.25, 0.25), geo = this._poseGeo({ huong });
    const F = geo.face, at = (dy, dx = 0) => this._tipTo57(k, { x: F.x + m * (F.r + 4 + dx) * c, y: F.y + dy * c }, geo, FAN_MID68);
    const up = at(-6), down = at(14, 4), collar = this._palmTo(o, { x: HONG.x - m * 6 * c, y: this._shoulderY() - 2 * c }, geo);
    this._stage(t, [k, o]);
    t.set(s, { ['gadget' + k]: 91, ['tay' + k]: 'nam', ['tay' + o]: 'nam', wind68: 0 }, 0.15);
    t.to(s, { huong, ['carry' + k]: 0, ['carry' + o]: 0, ['bat' + k]: up.bat, ['cang' + k]: up.cang, ['bat' + o]: collar.bat, ['cang' + o]: collar.cang,
              matY: 0.45, mieng: 0.2, chum: 0.3, dau: N.dau + m * 6, duration: 0.4, ease: 'power2.out' }, 0);
    t.set(s, { wind68: 1 }, 0.4);
    const beat = 0.3, n = Math.max(2, Math.round(hold / beat));
    for (let i = 0; i < n; i++) {
      const p = i % 2 ? up : down;
      t.to(s, { ['bat' + k]: p.bat, ['cang' + k]: p.cang, ['gadgetTurn' + k]: i % 2 ? -18 * m : 18 * m, duration: beat, ease: 'sine.inOut' }, 0.4 + i * beat);
    }
    for (let i = 0; i < Math.floor(hold / 1.2); i++) t.to(s, { mieng: 0.45, duration: 0.2, ease: 'sine.out', yoyo: true, repeat: 1 }, 0.7 + i * 1.2);     // thở "phù"
    const E = 0.4 + n * beat;
    t.set(s, { wind68: 0 }, E);
    t.to(s, { ['bat' + k]: N['bat' + k], ['cang' + k]: N['cang' + k], ['bat' + o]: N['bat' + o], ['cang' + o]: N['cang' + o], ['gadgetTurn' + k]: 0, aimL: 0, aimR: 0,
              matY: 0, mieng: 0, chum: 0, dau: N.dau, duration: 0.4, ease: 'power2.inOut' }, E);
    t.set(s, { ['gadget' + k]: 0, ['tay' + k]: 'mo', ['tay' + o]: 'mo' }, E + 0.35);
    for (const side of Object.keys(keep)) t.to(s, { [side]: 1, duration: 0.15 }, E + 0.4);
    this._khep(t, 0.35, E + 0.4, keep);
    return t;
  }

  /**
   * TƯỚI CÂY: quay nghiêng; một CHẬU CÂY trên sàn trước mặt (người này tự vẽ), lá ủ rũ; tay này xách BÌNH TƯỚI, khom người, nghiêng bình — TIA NƯỚC rơi
   * xuống gốc cây `hold` giây (1…6), đất sẫm màu, lá tươi dựng lên. Rồi đứng thẳng, ngắm cây, cười.
   */
  waterPlants({ hold = 2 } = {}) {
    this._secs68('waterPlants', hold, 1, 6);
    this._stand57('waterPlants');
    const t = this.tl(), s = this.s, N = this.NGHI, c = this.nv.coThan || 1, keep = this._free68(t), was = s.huong, dir = s.huong < -0.05 ? -1 : 1;
    const k = dir > 0 ? 'L' : 'R', o = k === 'L' ? 'R' : 'L', floor = 428, px = HONG.x + dir * 96 * c;
    this.home68 = { ...(this.home68 || {}), plant: { x: px + (s.x || 0), y: floor + DOI_Y + (s.y || 0), c, dir } };
    const lean = 14, geo = this._poseGeo({ huong: dir, lean: dir * lean });
    const over = { x: px - dir * 30 * c, y: floor - 120 * c }, carry = this._downTo57(k, { x: HONG.x + dir * 30 * c, y: this._shoulderY() + 70 * c }, this._poseGeo({ huong: dir }), 10);
    const pourPose = this._downTo57(k, over, geo, 10), tilt = (k === 'L' ? -1 : 1) * dir * -38;
    this._stage(t, [k, o]);
    t.fromTo(s, { plant68: 0 }, { plant68: 1, duration: 0.3, ease: 'power1.out', immediateRender: false }, 0);
    t.set(s, { perk68: 0, pour68: 0, flow68: 0 }, 0);
    t.set(s, { ['gadget' + k]: 92, ['tay' + k]: 'nam' }, 0.15);
    t.to(s, { huong: dir, ['carry' + k]: 0, ['carry' + o]: 0, ['bat' + k]: carry.bat, ['cang' + k]: carry.cang, ['gadgetTurn' + k]: carry.spin, duration: 0.4, ease: 'power2.out' }, 0);
    t.to(s, { than: N.than + dir * lean, dau: N.dau - dir * 6, dauY: 6, nhinY: 2.4, ['bat' + k]: pourPose.bat, ['cang' + k]: pourPose.cang, ['gadgetTurn' + k]: pourPose.spin, duration: 0.5, ease: 'power2.inOut' }, 0.45);
    const W0 = 1.0;
    t.to(s, { ['gadgetTurn' + k]: pourPose.spin + tilt, duration: 0.3, ease: 'power2.out' }, W0);
    t.to(s, { pour68: 1, duration: 0.2 }, W0 + 0.2);
    t.fromTo(s, { flow68: 0 }, { flow68: hold * 4, duration: hold, ease: 'none', immediateRender: false }, W0 + 0.2);
    t.to(s, { perk68: 1, duration: Math.min(1.2, hold), ease: 'sine.out' }, W0 + 0.2 + hold * 0.4);
    const E = W0 + 0.2 + hold;
    t.to(s, { pour68: 0, duration: 0.15 }, E);
    t.to(s, { ['gadgetTurn' + k]: pourPose.spin, duration: 0.25, ease: 'sine.inOut' }, E);
    t.to(s, { than: N.than, dau: N.dau, dauY: 2, nhinY: 1.4, cuoi: 1, mayL: 0.5, mayR: 0.5, ['bat' + k]: carry.bat, ['cang' + k]: carry.cang, ['gadgetTurn' + k]: carry.spin, duration: 0.45, ease: 'power2.inOut' }, E + 0.2);
    t.to(s, { ['bat' + k]: N['bat' + k], ['cang' + k]: N['cang' + k], aimL: 0, aimR: 0, ['gadgetTurn' + k]: 0, duration: 0.35, ease: 'power2.inOut' }, E + 1.0);
    t.to(s, { plant68: 0, duration: 0.3, ease: 'power1.in' }, E + 1.1);
    t.set(s, { ['gadget' + k]: 0, ['tay' + k]: 'mo' }, E + 1.3);
    for (const side of Object.keys(keep)) t.to(s, { [side]: 1, duration: 0.15 }, E + 1.4);
    this._khep(t, 0.4, E + 1.4, { ...keep, huong: was, perk68: 0, flow68: 0 });
    return t;
  }

  /**
   * PHƠI ĐỒ: quay nghiêng; DÂY PHƠI căng giữa hai cọc trước mặt, RỔ ĐỒ dưới chân (người này tự vẽ); mỗi cái áo (`items` 1…4): khom xuống rổ lấy ÁO,
   * đứng lên giũ một cái, hai tay vắt áo lên dây, kẹp lại — áo ở lại trên dây (các cái sau xếp tiếp). Rồi phủi tay, ngắm.
   */
  hangLaundry({ items = 2 } = {}) {
    this._count68('hangLaundry', 'items', items, 1, 4);
    this._stand57('hangLaundry');
    const t = this.tl(), s = this.s, N = this.NGHI, c = this.nv.coThan || 1, keep = this._free68(t), was = s.huong, dir = s.huong < -0.05 ? -1 : 1;
    const k = dir > 0 ? 'L' : 'R', o = k === 'L' ? 'R' : 'L', floor = 428, sy = this._shoulderY();
    const lineY = sy - 36 * c, x0 = HONG.x + dir * 98 * c, x1 = HONG.x + dir * 250 * c, basket = HONG.x + dir * 56 * c;
    const spots = Array.from({ length: 4 }, (_, i) => HONG.x + dir * (114 + i * 32) * c);
    const R = (x, y) => ({ x: x + (s.x || 0), y: y + DOI_Y + (s.y || 0) });
    this.home68 = { ...(this.home68 || {}), line: { x0: R(Math.min(x0, x1), 0).x, x1: R(Math.max(x0, x1), 0).x, y: R(0, lineY).y, floor: R(0, floor).y, basket: R(basket, 0).x, c, spots: spots.map((x) => R(x, 0).x) } };
    const up = this._poseGeo({ huong: dir }), grab = { x: basket, y: floor - 30 * c };
    const { geo: low, lean } = this._squat57(dir, k, [[grab, 10]]), pick = this._downTo57(k, grab, low, 10);
    const lift = this._downTo57(k, { x: HONG.x + dir * 40 * c, y: sy + 6 * c }, up, 6);
    this._stage(t, [k, o]);
    t.fromTo(s, { line68: 0 }, { line68: 1, duration: 0.3, ease: 'power1.out', immediateRender: false }, 0);
    t.set(s, { hung68: 0 }, 0);
    t.to(s, { huong: dir, ['carry' + k]: 0, ['carry' + o]: 0, duration: 0.35, ease: 'power2.inOut' }, 0);
    let a = 0.4;
    for (let i = 0; i < items; i++) {
      const spot = spots[i], hangK = this._downTo57(k, { x: spot - dir * 12 * c, y: lineY }, up, 6), hangO = this._palmTo(o, { x: spot + dir * 12 * c, y: lineY + 2 * c }, up);
      // khom xuống rổ, lấy áo
      t.to(s, { squat42e: 1, than: N.than + dir * lean, dau: N.dau - dir * lean * 0.45, dauY: 6, nhinY: 2.4, ['bat' + k]: pick.bat, ['cang' + k]: pick.cang, ['gadgetTurn' + k]: pick.spin, duration: 0.5, ease: 'power2.inOut' }, a);
      t.set(s, { ['gadget' + k]: 93, ['tay' + k]: 'nam' }, a + 0.45);
      // đứng lên, giũ
      t.to(s, { squat42e: 0, than: N.than, dau: N.dau, dauY: 0, nhinY: -0.4, ['bat' + k]: lift.bat, ['cang' + k]: lift.cang, ['gadgetTurn' + k]: lift.spin, duration: 0.5, ease: 'power2.inOut' }, a + 0.6);
      t.to(s, { ['gadgetTurn' + k]: lift.spin + 25, duration: 0.1, ease: 'sine.inOut', yoyo: true, repeat: 1 }, a + 1.1);
      // vắt lên dây, tay kia kẹp
      t.to(s, { ['bat' + k]: hangK.bat, ['cang' + k]: hangK.cang, ['gadgetTurn' + k]: hangK.spin, ['bat' + o]: hangO.bat, ['cang' + o]: hangO.cang, ['tay' + o]: 'nam', nhinY: -1.2, dauY: -4, duration: 0.45, ease: 'power2.inOut' }, a + 1.35);
      t.set(s, { hung68: i + 1, ['gadget' + k]: 0, ['tay' + k]: 'mo' }, a + 1.85);
      t.to(s, { ['bat' + k]: N['bat' + k], ['cang' + k]: N['cang' + k], ['bat' + o]: N['bat' + o], ['cang' + o]: N['cang' + o], nhinY: 0, dauY: 0, duration: 0.35, ease: 'power2.inOut' }, a + 1.95);
      a += HANG68;
    }
    t.set(s, { ['tay' + o]: 'mo' }, a);
    t.to(s, { cuoi: 1, mayL: 0.5, mayR: 0.5, duration: 0.3 }, a);
    t.to(s, { line68: 0, duration: 0.35, ease: 'power1.in' }, a + 0.6);
    t.to(s, { aimL: 0, aimR: 0, duration: 0.3 }, a + 0.6);
    for (const side of Object.keys(keep)) t.to(s, { [side]: 1, duration: 0.15 }, a + 0.9);
    this._khep(t, 0.4, a + 0.9, { ...keep, huong: was, hung68: 0 });
    return t;
  }
}, {
  lists: { DONG_TAC: ['eatWithChopsticks', 'cook', 'sweepFloor', 'fanSelf', 'waterPlants', 'hangLaundry'] },      // đợt 68 — đời sống trong nhà
});
