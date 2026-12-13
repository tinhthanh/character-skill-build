// runtime/person/yard79.js — đợt 79: chores in a Vietnamese country yard — scoop water from a clay jar with a coconut-shell ladle and drink it
// (`scoopWater`), scatter rice grain from a flat basket for the chicks (`scatterGrain`), carry two buckets of water on a shoulder pole
// (`carryYoke`).
// Methods of `RigSVG`, installed by runtime/rig-svg.js: `this` is the rig, `RigSVG` its class.
//
// ĐỢT 79 — VIỆC Ở SÂN QUÊ. Dụng cụ 98 cái gáo dừa, 99 cái mẹt thóc, 100 cây đòn gánh — dựng vào ngăn `gadgetL/R` lần đầu dùng (`_drawYard79`), như
// đợt 68 (hệ cổ tay: lòng bàn tay ở (0, 10), dụng cụ chĩa theo +y). Đồ trên sàn / quanh người — cái lu nước, hạt thóc bay và rơi, hai con gà con,
// hai cái thùng treo hai đầu đòn gánh — người này tự vẽ ở hệ gốc SVG (chỗ `this.yard79`), chỉ trong lúc làm. Thùng nước treo theo HAI ĐẦU THẬT của
// đòn gánh (đọc vị trí đòn gánh mỗi khung), nên người nhún thì thùng nhún theo.

import { HONG, DOI_Y, RAD, clamp, mix } from './shared.js';

const LADLE_TIP79 = 46;         // tâm gáo (gadget 98) cách cổ tay chừng ấy
const TRAY_AT79 = 12;           // mặt mẹt (gadget 99, đã xoay chúc xuống) cách cổ tay
const POLE_FRONT79 = 120;        // đòn gánh (gadget 100) ra trước lòng bàn tay chừng ấy, ra sau chừng kia — giữa đòn nằm trên vai
const POLE_BACK79 = 190;
const SIP79 = 2.4;              // giây một gáo: ngồi xuống, múc, đứng lên, uống
const THROW79 = 0.9;            // giây một nắm thóc
const STRIDE79 = 0.45;          // giây một nhịp nhún khi gánh
const JAR_H79 = 72;             // lu cao chừng ấy (đơn vị khung × cỡ thân), miệng lu ở đó
const GRAIN79 = [[-6, -2], [-2, 1], [3, -1], [7, 2], [-9, 2], [1, 3], [5, -3], [10, 0]];

const TOOL79 = {
  98: `<g data-gadget="98"><rect x="-1.6" y="0" width="3.2" height="${LADLE_TIP79 - 8}" rx="1.4" fill="#a1703f" stroke="#6d4a26" stroke-width=".7"/>
        <ellipse cx="0" cy="${LADLE_TIP79}" rx="10" ry="8.5" fill="#6d4c2f" stroke="#3e2a18" stroke-width="1.2"/>
        <ellipse cx="0" cy="${LADLE_TIP79 - 1}" rx="7" ry="5.5" fill="#8d6748"/>
        <g data-full79="1" style="display:none"><ellipse cx="0" cy="${LADLE_TIP79 - 1}" rx="6.4" ry="4.8" fill="#4fc3f7" stroke="#0288d1" stroke-width=".7"/></g></g>`,
  99: `<g data-gadget="99"><ellipse cx="0" cy="${TRAY_AT79}" rx="30" ry="7" fill="#d7b27a" stroke="#8a6a3a" stroke-width="1.3"/>
        <path d="M -20 ${TRAY_AT79 - 1} Q 0 ${TRAY_AT79 + 4} 20 ${TRAY_AT79 - 1}" stroke="#8a6a3a" stroke-width=".8" fill="none"/>
        <g data-heap79="1"><path d="M -17 ${TRAY_AT79 - 1} Q -8 ${TRAY_AT79 - 9} 0 ${TRAY_AT79 - 10} Q 8 ${TRAY_AT79 - 9} 17 ${TRAY_AT79 - 1} Z" fill="#f2c94c" stroke="#c49a1c" stroke-width=".9"/></g></g>`,
  100: `<g data-gadget="100"><rect x="-2.6" y="${-POLE_BACK79}" width="5.2" height="${POLE_BACK79 + POLE_FRONT79}" rx="2.6" fill="#c9a25e" stroke="#7a5a2a" stroke-width="1"/>
        <path d="M -2.6 ${-POLE_BACK79 + 6} H 2.6 M -2.6 ${POLE_FRONT79 - 6} H 2.6" stroke="#7a5a2a" stroke-width="1.6"/></g>`,
};

export default (RigSVG) => mix(RigSVG, class {
  // ── VẼ (gọi trong `_drawHeldItems`): dụng cụ 98–100 (dựng lần đầu dùng); đồ ở hệ gốc (lu nước, hạt thóc, gà con, hai thùng nước).
  _drawYard79() {
    const e = this.el, s = this.s, f = (v) => v.toFixed(2);
    for (const side of ['L', 'R']) {
      const box = e['gadget' + side], kind = Math.round(s['gadget' + side]);
      if (!box || kind < 98 || kind > 100) continue;
      let tool = [...box.children].find((child) => +child.getAttribute('data-gadget') === kind);
      if (!tool) { box.insertAdjacentHTML('beforeend', TOOL79[kind]); tool = box.lastElementChild; }
      tool.style.display = '';
      if (kind === 98) { const w = tool.querySelector('[data-full79]'), on = (+s.full79 || 0) > 0.5; if ((w.style.display === 'none') === on) w.style.display = on ? '' : 'none'; }
      if (kind === 99) tool.querySelector('[data-heap79]').setAttribute('transform', `translate(0 ${TRAY_AT79}) scale(1 ${f(clamp(1 - 0.14 * (+s.grain79 || 0), 0.2, 1))}) translate(0 ${-TRAY_AT79})`);
    }
    const p = this.yard79, on = (k) => clamp(+s[k] || 0, 0, 1);
    const want = p && (on('jar79') > 0.001 || on('yard79') > 0.001 || on('yoke79') > 0.001);
    let layer = e.yard79;
    if (!layer && want && e.readout && e.readout.parentNode) {
      e.readout.parentNode.insertAdjacentHTML('beforeend', `<g data-yard79="1" data-in-frame><g data-jar79="1"></g><g data-grain79="1"></g><g data-chicks79="1"></g><g data-buckets79="1"></g></g>`);
      layer = e.yard79 = e.readout.parentNode.lastElementChild;
    }
    if (!layer) return;
    if (!want) { if (layer.style.display !== 'none') layer.style.display = 'none'; return; }
    layer.style.display = '';
    const [jar, grain, chicks, buckets] = layer.children;
    // LU NƯỚC: lu sành nâu, miệng loe, mặt nước trong lu; gợn sóng khi múc (`ripple79`).
    const J = p.jar, jv = on('jar79');
    jar.style.display = J && jv > 0.01 ? '' : 'none';
    if (J && jv > 0.01) {
      if (!jar.firstElementChild) {
        const H = JAR_H79;
        jar.innerHTML = `<g data-lu79="1"><path d="M -20 ${-H} Q -40 ${-H * 0.7} -34 ${-H * 0.3} Q -30 -4 -16 0 L 16 0 Q 30 -4 34 ${-H * 0.3} Q 40 ${-H * 0.7} 20 ${-H} Z" fill="#8d5a3a" stroke="#4e2f1c" stroke-width="1.5" stroke-linejoin="round"/>
            <path d="M -31 ${-H * 0.45} Q 0 ${-H * 0.38} 31 ${-H * 0.45}" stroke="#6d4228" stroke-width="1.4" fill="none"/><path d="M -24 ${-H * 0.8} Q -30 ${-H * 0.55} -24 ${-H * 0.25}" stroke="#b07a56" stroke-width="3" fill="none" stroke-linecap="round" opacity=".6"/>
            <ellipse cy="${-H}" rx="22" ry="5" fill="#2b4a5e" stroke="#4e2f1c" stroke-width="1.6"/><ellipse cy="${-H + 1}" rx="17" ry="3.4" fill="#4f8fb8"/>
            <ellipse data-ripple79="1" cy="${-H + 1}" rx="8" ry="1.8" fill="none" stroke="#bfe6ff" stroke-width="1.2"/></g>`;
      }
      const lu = jar.firstElementChild, rp = clamp(+s.ripple79 || 0, 0, 1);
      lu.setAttribute('transform', `translate(${f(J.x)} ${f(J.y)}) scale(${f(J.c)})`);
      const ring = lu.querySelector('[data-ripple79]');
      ring.setAttribute('transform', `translate(0 ${-JAR_H79 + 1}) scale(${f(0.6 + 1.4 * rp)}) translate(0 ${JAR_H79 - 1})`);
      ring.setAttribute('opacity', f(Math.sin(Math.PI * rp)));
      jar.setAttribute('opacity', f(jv));
    }
    // HẠT THÓC: nắm đang bay (`fly79` 0→1 theo đường vòng từ tay xuống sàn), các nắm đã rơi (`grain79` nắm) nằm lại trên sàn; gà con chạy tới mổ.
    const G = p.grain, yv = on('yard79');
    grain.style.display = chicks.style.display = G && yv > 0.01 ? '' : 'none';
    if (G && yv > 0.01) {
      const n = Math.round(+s.grain79 || 0), fly = clamp(+s.fly79 || 0, 0, 1), key = `${n}`;
      if (grain.getAttribute('data-for') !== key || !grain.firstElementChild) {
        const spots = G.spots.slice(0, Math.min(n, G.spots.length));
        grain.innerHTML = `<g data-landed79="1">${spots.map((x) => GRAIN79.map(([dx, dy]) => `<ellipse cx="${f(x + dx * 2.6 * G.c)}" cy="${f(G.floor + dy * G.c)}" rx="${f(3 * G.c)}" ry="${f(1.9 * G.c)}" fill="#e2b33c"/>`).join('')).join('')}</g><g data-fly79="1"></g>`;
        grain.setAttribute('data-for', key);
      }
      const flying = grain.lastElementChild, to = G.spots[Math.min(n, G.spots.length - 1)];
      if (fly > 0.01 && fly < 0.99 && to !== undefined) {
        flying.innerHTML = GRAIN79.map(([dx, dy], i) => {
          const u = clamp(fly * (0.85 + 0.03 * i), 0, 1), x = G.from.x + (to + dx * 2.6 * G.c - G.from.x) * u, y = G.from.y + (G.floor + dy * G.c - G.from.y) * u - Math.sin(Math.PI * u) * 34 * G.c;
          return `<ellipse cx="${f(x)}" cy="${f(y)}" rx="${f(3 * G.c)}" ry="${f(1.9 * G.c)}" fill="#e2b33c"/>`;
        }).join('');
        flying.style.display = '';
      } else if (flying.style.display !== 'none') flying.style.display = 'none';
      // Gà con: chạy từ xa tới chỗ thóc (`chick79` 0→1), mổ (`peck79` nhịp), quay mặt về phía người.
      if (!chicks.firstElementChild) chicks.innerHTML = [0, 1].map(() => `<g data-chick79="1"><g data-cbody79="1"><path d="M -3 0 L -4 5 M 3 0 L 4 5" stroke="#f57c00" stroke-width="1.3"/>
            <ellipse cy="-6" rx="9" ry="7" fill="#ffd54f" stroke="#c49000" stroke-width="1"/><path d="M -8 -7 Q -12 -10 -11 -4" fill="#ffca28" stroke="#c49000" stroke-width=".8"/></g>
            <g data-chead79="1"><circle cx="6" cy="-13" r="5" fill="#ffd54f" stroke="#c49000" stroke-width="1"/><circle cx="7.6" cy="-14" r="1" fill="#3e2723"/><path d="M 10.6 -13.6 L 14 -12.4 L 10.6 -11.2 Z" fill="#fb8c00"/></g></g>`).join('');
      const come = clamp(+s.chick79 || 0, 0, 1), peck = +s.peck79 || 0;
      [...chicks.children].forEach((chick, j) => {
        const home = G.chicks[j], x = home + G.dir * (1 - come) * (120 + 40 * j) * G.c, hop = come < 0.99 ? Math.abs(Math.sin((come * 9 + j) * Math.PI)) * 6 * G.c : 0;
        chick.setAttribute('transform', `translate(${f(x)} ${f(G.floor - hop)}) scale(${f(-G.dir * G.c * 2.8)} ${f(G.c * 2.8)})`);
        const bob = come > 0.99 ? Math.max(0, Math.sin((peck + j * 0.5) * Math.PI * 2)) : 0;
        chick.lastElementChild.setAttribute('transform', `translate(6 -13) rotate(${f(bob * 55)}) translate(${f(-6 + bob * 2)} ${f(13 + bob * 3)})`);
      });
      grain.setAttribute('opacity', f(yv)); chicks.setAttribute('opacity', f(yv * clamp(come * 4, 0, 1)));
      if (come < 0.02) chicks.style.display = 'none';          // chưa tới: không đo vào khung (đợt 80 — máy quay lấy đồ vật `data-in-frame`)
    }
    // HAI THÙNG NƯỚC treo ở hai đầu đòn gánh (đang cầm — vị trí thật của đầu đòn mỗi khung), dây thẳng xuống, đung đưa (`sway79` độ).
    const Y = p.yoke, kv = on('yoke79'), pole = kv > 0.01 && Y ? this._tool79(100) : null;
    buckets.style.display = pole ? '' : 'none';
    if (pole) {
      const ends = [this._toRoot68(pole.tool, 0, -POLE_BACK79 + 5), this._toRoot68(pole.tool, 0, POLE_FRONT79 - 5)];
      if (ends[0] && ends[1]) {
        const sw = +s.sway79 || 0, c = Y.c, L = Y.rope;
        buckets.innerHTML = ends.map((q, i) => {
          const a = (i ? sw : -sw * 0.8) * RAD, bx = q.x + Math.sin(a) * L, by = q.y + Math.cos(a) * L;
          return `<g data-bucket79="${i}"><path d="M ${f(q.x)} ${f(q.y)} L ${f(bx - 16 * c)} ${f(by)} M ${f(q.x)} ${f(q.y)} L ${f(bx + 16 * c)} ${f(by)}" stroke="#6d4c41" stroke-width="1.2" fill="none"/>
            <g transform="translate(${f(bx)} ${f(by)}) rotate(${f((i ? sw : -sw * 0.8) * 0.5)}) scale(${f(c * 1.45)})"><path d="M -14 0 L -11 30 L 11 30 L 14 0 Z" fill="#a1887f" stroke="#4e342e" stroke-width="1.3" stroke-linejoin="round"/>
              <path d="M -13 8 H 13 M -12 22 H 12" stroke="#4e342e" stroke-width="1.4"/><ellipse cy="0" rx="14" ry="3.2" fill="#4fc3f7" stroke="#4e342e" stroke-width="1.2"/></g></g>`;
        }).join('');
      }
      buckets.setAttribute('opacity', f(kv));
    }
  }

  // Dụng cụ `kind` đang cầm (tay nào, phần tử) hay null.
  _tool79(kind) {
    for (const side of ['L', 'R']) {
      if (Math.round(this.s['gadget' + side]) !== kind || !this.el['gadget' + side]) continue;
      const tool = [...this.el['gadget' + side].children].find((child) => +child.getAttribute('data-gadget') === kind);
      if (tool) return { side, tool };
    }
    return null;
  }

  /** Số đo (đợt 79 — tools/acting_check.py qua `set.careProbe()` → `c79`): dụng cụ trong tay, các điểm mút (px), đồ ở hệ gốc, các mức. */
  yard79Probe() {
    const e = this.el, s = this.s, layer = e.yard79 && e.yard79.style.display !== 'none' ? e.yard79 : null;
    const at = (kind, x, y) => { const h = this._tool79(kind); if (!h || !h.tool.getScreenCTM()) return null; const q = new DOMPoint(x, y).matrixTransform(h.tool.getScreenCTM()); return { x: q.x, y: q.y, px: true }; };
    const part = (i, sel) => { const g = layer && layer.children[i]; if (!g || g.style.display === 'none') return null; return sel ? g.querySelector(sel) : g; };
    const shown = (sel) => { const h = this._tool79(98), el = h && h.tool.querySelector(sel); return !!(el && el.style.display !== 'none'); };
    const fly = part(1, '[data-fly79]');
    return { ladle: at(98, 0, LADLE_TIP79), tray: at(99, 0, TRAY_AT79), poleBack: at(100, 0, -POLE_BACK79 + 5), poleFront: at(100, 0, POLE_FRONT79 - 5),
             full: shown('[data-full79]'), mouth: e.mieng || null, face: e.dau || null, jar: part(0, '[data-lu79]'),
             landed: part(1, '[data-landed79]'), flying: fly && fly.style.display !== 'none' && fly.firstElementChild ? fly : null,
             chick: part(2, '[data-chick79]'), bucket0: part(3, '[data-bucket79="0"]'), bucket1: part(3, '[data-bucket79="1"]'),
             grains: Math.round(+s.grain79 || 0), come: +clamp(+s.chick79 || 0, 0, 1).toFixed(3), ripple: +clamp(+s.ripple79 || 0, 0, 1).toFixed(3),
             sips: Math.round(+s.sip79 || 0), sway: +(+s.sway79 || 0).toFixed(2) };
  }

  /**
   * MÚC NƯỚC LU: quay nghiêng; một CÁI LU nước trên sàn trước mặt (người này tự vẽ); tay này cầm GÁO DỪA — mỗi gáo (`sips` 1…4): ngồi xổm, nhúng gáo vào
   * miệng lu (mặt nước gợn), múc đầy, đứng lên, đưa gáo lên miệng uống, "khà" một cái. Rồi cất gáo, cười.
   */
  scoopWater({ sips = 2 } = {}) {
    this._count68('scoopWater', 'sips', sips, 1, 4);
    this._stand57('scoopWater');
    const t = this.tl(), s = this.s, N = this.NGHI, c = this.nv.coThan || 1, keep = this._free68(t), was = s.huong, dir = s.huong < -0.05 ? -1 : 1;
    const k = dir > 0 ? 'L' : 'R', o = k === 'L' ? 'R' : 'L', floor = 428, px = HONG.x + dir * 74 * c;
    this.yard79 = { ...(this.yard79 || {}), jar: { x: px + (s.x || 0), y: floor + DOI_Y + (s.y || 0), c, dir } };
    const scoop = { x: px - dir * 2 * c, y: floor - (JAR_H79 - 3) * c };
    const { geo: low, lean } = this._squat57(dir, k, [[scoop, LADLE_TIP79]]), dip = this._downTo57(k, scoop, low, LADLE_TIP79);
    const up = this._poseGeo({ huong: dir }), sip = this._tipTo57(k, { x: up.mouth.x + dir * 9 * c, y: up.mouth.y + 4 * c }, up, LADLE_TIP79);
    const hold = this._tipTo57(k, { x: HONG.x + dir * 40 * c, y: this._shoulderY() + 40 * c }, up, LADLE_TIP79);
    this._stage(t, [k, o]);
    t.fromTo(s, { jar79: 0 }, { jar79: 1, duration: 0.3, ease: 'power1.out', immediateRender: false }, 0);
    t.set(s, { full79: 0, ripple79: 0, sip79: 0 }, 0);
    t.set(s, { ['gadget' + k]: 98, ['tay' + k]: 'nam' }, 0.15);
    t.to(s, { huong: dir, ['carry' + k]: 0, ['carry' + o]: 0, ['bat' + k]: hold.bat, ['cang' + k]: hold.cang, duration: 0.35, ease: 'power2.inOut' }, 0);
    let a = 0.4;
    for (let i = 0; i < sips; i++) {
      // ngồi xổm, nhúng gáo vào lu
      t.to(s, { squat42e: 1, than: N.than + dir * lean, dau: N.dau - dir * lean * 0.45, dauY: 6, nhinY: 2.4, ['bat' + k]: dip.bat, ['cang' + k]: dip.cang, ['gadgetTurn' + k]: dip.spin, duration: 0.55, ease: 'power2.inOut' }, a);
      t.fromTo(s, { ripple79: 0 }, { ripple79: 1, duration: 0.6, ease: 'power1.out', immediateRender: false }, a + 0.5);
      t.set(s, { full79: 1 }, a + 0.7);
      // đứng lên, đưa gáo lên miệng, uống
      t.to(s, { squat42e: 0, than: N.than, dau: N.dau, dauY: -3, nhinY: -0.6, ['bat' + k]: sip.bat, ['cang' + k]: sip.cang, ['gadgetTurn' + k]: 0, duration: 0.55, ease: 'power2.inOut' }, a + 0.85);
      t.to(s, { mieng: 0.45, matY: 0.5, duration: 0.15 }, a + 1.4);
      t.set(s, { full79: 0, sip79: i + 1 }, a + 1.85);
      t.to(s, { mieng: 0.15, matY: 0, cuoi: 0.9, mayL: 0.5, mayR: 0.5, dauY: 0, nhinY: 0, ['bat' + k]: hold.bat, ['cang' + k]: hold.cang, duration: 0.35, ease: 'power2.inOut' }, a + 1.95);
      a += SIP79;
    }
    t.to(s, { mieng: 0, duration: 0.2 }, a);
    t.to(s, { ['bat' + k]: N['bat' + k], ['cang' + k]: N['cang' + k], aimL: 0, aimR: 0, ['gadgetTurn' + k]: 0, duration: 0.35, ease: 'power2.inOut' }, a + 0.1);
    t.to(s, { jar79: 0, duration: 0.3, ease: 'power1.in' }, a + 0.3);
    t.set(s, { ['gadget' + k]: 0, ['tay' + k]: 'mo' }, a + 0.4);
    for (const side of Object.keys(keep)) t.to(s, { [side]: 1, duration: 0.15 }, a + 0.5);
    this._khep(t, 0.35, a + 0.5, { ...keep, huong: was, sip79: 0, ripple79: 0 });
    return t;
  }

  /**
   * RẢI THÓC: quay nghiêng; tay kia bưng CÁI MẸT đầy thóc trước bụng, tay này bốc một nắm rồi vung ra trước — HẠT THÓC bay vòng xuống sàn, nằm lại
   * (`throws` nắm, 2…6, mỗi nắm một chỗ xa dần); HAI CON GÀ CON chạy tới mổ thóc. Rồi hạ mẹt, cười. (Gà con và thóc chỉ có trong lúc làm.)
   */
  scatterGrain({ throws = 3 } = {}) {
    this._count68('scatterGrain', 'throws', throws, 2, 6);
    this._stand57('scatterGrain');
    const t = this.tl(), s = this.s, N = this.NGHI, c = this.nv.coThan || 1, keep = this._free68(t), was = s.huong, dir = s.huong < -0.05 ? -1 : 1;
    const o = dir > 0 ? 'L' : 'R', k = o === 'L' ? 'R' : 'L', floor = 428, sy = this._shoulderY();      // mẹt ở tay GẦN người xem (`o`), tay xa vung
    const geo = this._poseGeo({ huong: dir }), trayAt = { x: HONG.x + dir * 34 * c, y: geo.hip.y - 26 * c };
    const tray = this._downTo57(o, trayAt, geo, TRAY_AT79), grab = this._palmTo(k, { x: trayAt.x, y: trayAt.y - 8 * c }, geo);
    const flingAt = { x: HONG.x + dir * 72 * c, y: sy - 4 * c }, fling = this._palmTo(k, flingAt, geo);
    const R = (x, y) => ({ x: x + (s.x || 0), y: y + DOI_Y + (s.y || 0) });
    const spots = Array.from({ length: 6 }, (_, i) => R(HONG.x + dir * (108 + i * 22) * c, 0).x);
    this.yard79 = { ...(this.yard79 || {}), grain: { from: R(flingAt.x + dir * 6 * c, flingAt.y), floor: R(0, floor).y, spots, c, dir,
                                                    chicks: [R(HONG.x + dir * 132 * c, 0).x, R(HONG.x + dir * 196 * c, 0).x] } };
    this._stage(t, [k, o]);
    t.fromTo(s, { yard79: 0 }, { yard79: 1, duration: 0.25, ease: 'power1.out', immediateRender: false }, 0);
    t.set(s, { grain79: 0, fly79: 0, chick79: 0, peck79: 0 }, 0);
    t.set(s, { ['gadget' + o]: 99, ['tay' + o]: 'nam', ['tay' + k]: 'nam' }, 0.15);
    t.to(s, { huong: dir, ['carry' + k]: 0, ['carry' + o]: 0, ['bat' + o]: tray.bat, ['cang' + o]: tray.cang, ['gadgetTurn' + o]: tray.spin,
              ['bat' + k]: grab.bat, ['cang' + k]: grab.cang, dauY: 4, nhinY: 1.4, duration: 0.4, ease: 'power2.out' }, 0);
    const T0 = 0.5;
    for (let i = 0; i < throws; i++) {
      const a = T0 + i * THROW79;
      t.to(s, { ['bat' + k]: grab.bat, ['cang' + k]: grab.cang, ['tay' + k]: 'nam', duration: 0.25, ease: 'power2.inOut' }, a);                 // bốc
      t.to(s, { ['bat' + k]: fling.bat, ['cang' + k]: fling.cang, dauY: 0, nhinY: 0.8, duration: 0.25, ease: 'power3.out' }, a + 0.3);          // vung
      t.set(s, { ['tay' + k]: 'xoe' }, a + 0.45);
      t.fromTo(s, { fly79: 0 }, { fly79: 1, duration: 0.4, ease: 'none', immediateRender: false }, a + 0.45);
      t.set(s, { grain79: i + 1, fly79: 0 }, a + 0.86);
    }
    t.to(s, { chick79: 1, duration: Math.max(0.8, THROW79 * 1.4), ease: 'sine.out' }, T0 + 0.6);
    const E = T0 + throws * THROW79;
    t.fromTo(s, { peck79: 0 }, { peck79: Math.max(2, Math.round((E + 0.9 - T0 - 0.6) * 2.4)), duration: E + 0.9 - T0 - 0.6, ease: 'none', immediateRender: false }, T0 + 0.6);
    t.to(s, { cuoi: 1, mayL: 0.5, mayR: 0.5, dauY: 3, nhinY: 2, duration: 0.3 }, E);
    t.to(s, { ['bat' + k]: N['bat' + k], ['cang' + k]: N['cang' + k], ['bat' + o]: N['bat' + o], ['cang' + o]: N['cang' + o], ['gadgetTurn' + o]: 0, aimL: 0, aimR: 0, duration: 0.4, ease: 'power2.inOut' }, E + 0.5);
    t.set(s, { ['gadget' + o]: 0, ['tay' + k]: 'mo', ['tay' + o]: 'mo' }, E + 0.85);
    t.to(s, { yard79: 0, dauY: 0, nhinY: 0, duration: 0.3, ease: 'power1.in' }, E + 0.9);
    for (const side of Object.keys(keep)) t.to(s, { [side]: 1, duration: 0.15 }, E + 1.2);
    this._khep(t, 0.35, E + 1.2, { ...keep, huong: was, grain79: 0, chick79: 0, peck79: 0 });
    return t;
  }

  /**
   * GÁNH NƯỚC: quay nghiêng; CÂY ĐÒN GÁNH đặt ngang trên vai, tay này giữ đòn phía trước; HAI THÙNG NƯỚC treo hai đầu (người này tự vẽ); nhún nhẹ theo
   * nhịp bước tại chỗ `hold` giây (1…6), hai thùng đung đưa. Rồi hạ gánh, thở phào.
   */
  carryYoke({ hold = 2 } = {}) {
    this._secs68('carryYoke', hold, 1, 6);
    this._stand57('carryYoke');
    const t = this.tl(), s = this.s, N = this.NGHI, c = this.nv.coThan || 1, keep = this._free68(t), was = s.huong, dir = s.huong < -0.05 ? -1 : 1;
    const k = dir > 0 ? 'L' : 'R', o = k === 'L' ? 'R' : 'L', floor = 428, sy = this._shoulderY(), geo = this._poseGeo({ huong: dir });
    // Lòng bàn tay trước vai, đòn gánh nằm ngang qua đó (chĩa +y về phía trước): xoay dụng cụ cho nằm ngang.
    const palm = { x: geo[k].x + dir * 22 * c, y: sy - 6 * c }, a = this._tipTo57(k, palm, geo, 10), th = dir > 0 ? 0 : 180;
    const grip = { ...a, spin: (k === 'L' ? -1 : 1) * (((th - a.dir + 540) % 360) - 180) };
    const bucketTop = sy + 120 * c;          // miệng thùng ngang đùi
    this.yard79 = { ...(this.yard79 || {}), yoke: { c, rope: Math.max(40 * c, bucketTop - sy), floor: floor + DOI_Y + (s.y || 0) } };
    this._stage(t, [k, o]);
    t.set(s, { sway79: 0 }, 0);
    t.set(s, { ['gadget' + k]: 100, ['tay' + k]: 'nam' }, 0.2);
    t.fromTo(s, { yoke79: 0 }, { yoke79: 1, duration: 0.3, ease: 'power1.out', immediateRender: false }, 0.2);
    t.to(s, { huong: dir, ['carry' + k]: 0, ['carry' + o]: 0, ['bat' + k]: grip.bat, ['cang' + k]: grip.cang, ['gadgetTurn' + k]: grip.spin, dau: N.dau - dir * 4, duration: 0.45, ease: 'power2.out' }, 0);
    const B0 = 0.55, n = Math.max(2, Math.round(hold / STRIDE79));
    for (let i = 0; i < n; i++) {
      const at = B0 + i * STRIDE79;
      t.to(s, { squat42e: 0.14, duration: STRIDE79 / 2, ease: 'sine.inOut', yoyo: true, repeat: 1 }, at);                        // nhún
      t.to(s, { sway79: i % 2 ? -9 : 9, duration: STRIDE79, ease: 'sine.inOut' }, at);                                                 // thùng đung đưa
    }
    for (let i = 0; i < Math.floor(hold / 1.4); i++) t.to(s, { mieng: 0.35, duration: 0.2, ease: 'sine.out', yoyo: true, repeat: 1 }, B0 + 0.4 + i * 1.4);   // thở
    const E = B0 + n * STRIDE79;
    t.to(s, { sway79: 0, squat42e: 0, duration: 0.3, ease: 'sine.out' }, E);
    t.to(s, { yoke79: 0, duration: 0.3, ease: 'power1.in' }, E + 0.25);
    t.set(s, { ['gadget' + k]: 0, ['tay' + k]: 'mo' }, E + 0.55);
    t.to(s, { ['bat' + k]: N['bat' + k], ['cang' + k]: N['cang' + k], ['gadgetTurn' + k]: 0, aimL: 0, aimR: 0, dau: N.dau, cuoi: 0.8, duration: 0.4, ease: 'power2.inOut' }, E + 0.55);
    for (const side of Object.keys(keep)) t.to(s, { [side]: 1, duration: 0.15 }, E + 0.95);
    this._khep(t, 0.35, E + 0.95, { ...keep, huong: was, sway79: 0 });
    return t;
  }
}, {
  lists: { DONG_TAC: ['scoopWater', 'scatterGrain', 'carryYoke'] },      // đợt 79 — việc ở sân quê
});
