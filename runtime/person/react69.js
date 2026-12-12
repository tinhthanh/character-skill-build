// runtime/person/react69.js — đợt 69: comic reactions — a big sigh (`sigh`), a sneeze ("ah… ah… choo!", `sneeze`), a tantrum of stamping feet
// (`stompFeet`), a dramatic faint onto the floor with stars circling the head (`faint`).
// Methods of `RigSVG`, installed by runtime/rig-svg.js: `this` is the rig, `RigSVG` its class.
//
// ĐỢT 69 — PHẢN ỨNG HÀI. Các hiệu ứng (khói giận trên đầu, làn hơi thở dài, tia hắt hơi, vòng sao quanh đầu) vẽ trong một lớp `data-react69` ở nhóm
// `net` của đầu (cạnh giọt mồ hôi — đi theo đầu khi đầu nghiêng, cúi, nằm), dựng LẦN ĐẦU cần (không đổi SVG của mọi nhân vật). Toạ độ lớp: hệ
// của nhóm `net` (mắt ở y ≈ nv.matY, x ±nv.matX; đỉnh đầu y ≈ −130). Làn hơi / tia hắt hơi bắt đầu ở miệng (đo lại mỗi lần vẽ, qua CTM).

import { HONG, clamp, mix } from './shared.js';

const STARS69 = 3;               // số ngôi sao quay quanh đầu
const STAR_RING69 = { rx: 54, ry: 13 };     // vòng sao (cỡ theo cỡ đầu, hệ gốc)
const STOMP69 = 0.42;            // giây một cú dậm chân
const CHOO69 = 1.0;              // giây một cái hắt hơi
const DROPS69 = 9;               // số giọt hắt hơi

const star = (r) => { let d = ''; for (let i = 0; i < 10; i++) { const a = -Math.PI / 2 + (i * Math.PI) / 5, q = i % 2 ? r * 0.45 : r; d += `${i ? 'L' : 'M'} ${(Math.cos(a) * q).toFixed(2)} ${(Math.sin(a) * q).toFixed(2)} `; } return d + 'Z'; };
const cloud = (r) => `<circle cx="${-r}" cy="0" r="${r * 0.8}"/><circle cx="0" cy="${-r * 0.45}" r="${r}"/><circle cx="${r}" cy="0" r="${r * 0.8}"/><circle cx="0" cy="${r * 0.25}" r="${r * 0.75}"/>`;

export default (RigSVG) => mix(RigSVG, class {
  // ── VẼ (gọi trong `_drawHeldItems`): lớp hiệu ứng trên đầu, dựng lần đầu một kênh khác 0.
  _drawReact69() {
    const e = this.el, s = this.s, f = (v) => v.toFixed(2), on = (k) => clamp(+s[k] || 0, 0, 1);
    const want = on('steam69') > 0.001 || on('puff69') > 0.001 || on('spray69') > 0.001;
    let layer = e.react69;
    const host = e.moHoi && e.moHoi.parentNode;
    if (!layer && want && host) {
      host.insertAdjacentHTML('beforeend', `<g data-react69="1">
        <g data-steam69="1" fill="#eceff1" stroke="#90a4ae" stroke-width="1.4"><g>${cloud(9)}</g><g>${cloud(9)}</g><g>${cloud(7)}</g><g>${cloud(7)}</g></g>
        <g data-puff69="1" fill="#e3f2fd" stroke="#90caf9" stroke-width="1.3">${cloud(8)}<path d="M -22 -2 q 6 -4 12 0 M -24 8 q 6 -4 12 0" fill="none" stroke-linecap="round"/></g>
        <g data-spray69="1" fill="#b3e5fc" stroke="#4fc3f7" stroke-width=".8">${Array.from({ length: DROPS69 }, () => '<circle r="3.6"/>').join('')}
          <path d="M 0 0" fill="none" stroke="#4fc3f7" stroke-width="2.4" stroke-linecap="round"/></g>
      </g>`);
      layer = e.react69 = host.lastElementChild;
    }
    this._drawStars69(host);
    if (!layer) return;
    if (!want) { if (layer.style.display !== 'none') layer.style.display = 'none'; return; }
    layer.style.display = '';
    const [steam, puff, spray] = layer.children, show = (el, v) => { el.style.display = v > 0.001 ? '' : 'none'; if (v > 0.001) el.setAttribute('opacity', f(clamp(v, 0, 1))); };
    // KHÓI GIẬN: bốn cụm mây bốc lên hai bên đỉnh đầu, lặp theo `steamT69`.
    show(steam, on('steam69'));
    if (on('steam69') > 0.001) [...steam.children].forEach((g, i) => {
      const ph = ((+s.steamT69 || 0) + i * 0.5) % 1, side = i % 2 ? 1 : -1;
      g.setAttribute('transform', `translate(${f(side * (44 + ph * 16))} ${f(-50 - ph * 44)}) scale(${f(0.7 + ph * 0.8)})`);
      g.setAttribute('opacity', f(Math.sin(Math.PI * ph)));
    });
    // Miệng (hệ `net`), cho làn hơi và tia hắt hơi.
    const mouth = (on('puff69') > 0.001 || on('spray69') > 0.001) ? this._mouth69(host) : null, m = s.huong < -0.05 ? -1 : s.huong > 0.05 ? 1 : 0;
    // LÀN HƠI THỞ DÀI: một cụm hơi từ miệng trôi xuống, ra trước (theo hướng mặt), to dần, nhạt dần.
    const pf = on('puff69');
    puff.style.display = pf > 0.001 && pf < 0.999 && mouth ? '' : 'none';
    if (pf > 0.001 && pf < 0.999 && mouth) {
      puff.setAttribute('transform', `translate(${f(mouth.x + (m || 0.6) * (10 + pf * 34))} ${f(mouth.y + 12 + pf * 18)}) scale(${f(0.7 + pf * 1.3)})`);
      puff.setAttribute('opacity', f(Math.min(1, (1 - pf) * 2.2)));
    }
    // TIA HẮT HƠI: các giọt bắn tung ra từ miệng (nhìn thẳng: toả ra trước mặt; quay nghiêng: về phía mặt), một nét "bùm".
    const sp = on('spray69');
    spray.style.display = sp > 0.001 && sp < 0.999 && mouth ? '' : 'none';
    if (sp > 0.001 && sp < 0.999 && mouth) {
      const drops = [...spray.children].slice(0, DROPS69), base = m ? (m > 0 ? 0 : 180) : 90, spread = m ? 80 : 220;
      drops.forEach((d, i) => {
        const a = (base - spread / 2 + (spread * i) / (DROPS69 - 1)) * Math.PI / 180, r = 8 + sp * (44 + (i % 3) * 12);
        d.setAttribute('cx', f(mouth.x + Math.cos(a) * r)); d.setAttribute('cy', f(mouth.y + Math.sin(a) * r * (m ? 1 : 0.7) + sp * sp * 14));
      });
      const burst = spray.lastElementChild, k = 10 + sp * 14;
      burst.setAttribute('d', [-1, 0, 1].map((j) => { const a = (base + j * spread * 0.35) * Math.PI / 180; return `M ${f(mouth.x + Math.cos(a) * 6)} ${f(mouth.y + Math.sin(a) * 6)} L ${f(mouth.x + Math.cos(a) * k)} ${f(mouth.y + Math.sin(a) * k)}`; }).join(' '));
      spray.setAttribute('opacity', f(Math.min(1, (1 - sp) * 2.5)));
    }
  }

  // VÒNG SAO quanh đầu, quay theo `spin69` (vòng / đơn vị) — ở hệ GỐC của SVG, luôn PHÍA TRÊN đầu trên màn hình (người nằm: trên mặt, không bên
  // cạnh đỉnh đầu); cỡ theo cỡ đầu. Dựng lần đầu cần.
  _drawStars69(host) {
    const e = this.el, s = this.s, f = (v) => v.toFixed(2), v = clamp(+s.stars69 || 0, 0, 1);
    let g = e.stars69;
    if (!g && v > 0.001 && e.readout && e.readout.parentNode) {
      e.readout.parentNode.insertAdjacentHTML('beforeend', `<g data-stars69="1" fill="#ffd54f" stroke="#f57f17" stroke-width="1.2" stroke-linejoin="round">${Array.from({ length: STARS69 }, () => `<path d="${star(12)}"/>`).join('')}
        <ellipse fill="none" stroke="#f9a825" stroke-width="1" stroke-dasharray="4 5" opacity=".6"/></g>`);
      g = e.stars69 = e.readout.parentNode.lastElementChild;
    }
    if (!g) return;
    if (!(v > 0.001) || !host || !host.getScreenCTM || !this.svg.getScreenCTM) { g.style.display = 'none'; return; }
    const M = this.svg.getScreenCTM().inverse().multiply(host.getScreenCTM()), P = (x, y) => new DOMPoint(x, y).matrixTransform(M);
    const c = P(0, 0), top = P(0, -60), size = Math.hypot(top.x - c.x, top.y - c.y) / 60;
    const cx = c.x, cy = c.y - 92 * size, rx = STAR_RING69.rx * size, ry = STAR_RING69.ry * size;
    g.style.display = ''; g.setAttribute('opacity', f(v));
    [...g.children].slice(0, STARS69).forEach((p, i) => {
      const a = (+s.spin69 || 0) * Math.PI * 2 + (i * Math.PI * 2) / STARS69;
      p.setAttribute('transform', `translate(${f(cx + Math.cos(a) * rx)} ${f(cy + Math.sin(a) * ry)}) scale(${f(size * (0.8 + 0.25 * Math.sin(a)))})`);
    });
    const ring = g.lastElementChild; ring.setAttribute('cx', f(cx)); ring.setAttribute('cy', f(cy)); ring.setAttribute('rx', f(rx)); ring.setAttribute('ry', f(ry));
  }

  // Tâm miệng trong hệ của nhóm `host` (nhóm `net` của đầu).
  _mouth69(host) {
    const e = this.el, mo = e.mieng;
    if (!mo || !mo.getScreenCTM || !host.getScreenCTM) return null;
    const a = mo.getScreenCTM(), b = host.getScreenCTM();
    if (!a || !b) return null;
    let box; try { box = mo.getBBox(); } catch (error) { return null; }
    const q = new DOMPoint(box.x + box.width / 2, box.y + box.height / 2).matrixTransform(b.inverse().multiply(a));
    return { x: q.x, y: q.y };
  }

  /** Số đo cho tools/acting_check.py (đợt 69, `set.careProbe` → `c69`): các hiệu ứng (khói, hơi, tia hắt hơi, sao), mặt, miệng, bàn tay; các mức. */
  react69Probe() {
    const e = this.el, s = this.s, L = e.react69 && e.react69.style.display !== 'none' ? e.react69 : null, r3 = (x) => +(+x || 0).toFixed(3);
    const part = (i) => { const g = L && L.children[i]; return g && g.style.display !== 'none' ? g : null; }, S = e.stars69 && e.stars69.style.display !== 'none' ? e.stars69 : null;
    const palm = (k) => { const el = e['coTay' + k]; if (!el || !el.getScreenCTM || !el.getScreenCTM()) return null; const q = new DOMPoint(0, 10).matrixTransform(el.getScreenCTM()); return { x: q.x, y: q.y, px: true }; };
    return { steam: part(0), puff: part(1), spray: part(2), stars: S, face: e.dau || null, mouth: e.mieng || null, palmL: palm('L'), palmR: palm('R'),
             lie: r3(s.lie42e), floor: r3(s.floor42e), kneel: r3(s.kneel), liftL: r3(s.nhacL), liftR: r3(s.nhacR), shut: r3(s.matY), open: r3(s.mieng), shoulders: r3(s.vai),
             headY: r3(s.dauY), brows: r3(Math.min(+s.mayL || 0, +s.mayR || 0)), drop: r3(s.y) };
  }

  /**
   * THỞ DÀI: hít một hơi sâu (vai nhấc, đầu ngẩng), rồi thở hắt ra thật dài — vai sụp, đầu gục, mắt sụp, môi chu — một LÀN HƠI trôi ra từ
   * miệng; giữ dáng chán nản `hold` giây (0,5…3). Đứng hay ngồi đều được.
   */
  sigh({ hold = 1 } = {}) {
    if (!(Number.isFinite(hold) && hold >= 0.5 && hold <= 3)) throw new Error(`[character] sigh: hold must be 0.5…3 seconds, got ${JSON.stringify(hold)}`);
    const t = this.tl(), s = this.s;
    t.to(s, { vai: -7, dauY: -5, nhinY: -1.2, mieng: 0.18, chum: 0.3, matY: 0.05, mayL: 0.6, mayR: 0.6, duration: 0.6, ease: 'sine.inOut' }, 0);          // hít vào
    t.to(s, { vai: 8, dauY: 7, nhinY: 1.4, matY: 0.5, mayL: 0.85, mayR: 0.85, cuoi: -0.5, mieng: 0.3, chum: 0.75, duration: 0.9, ease: 'power2.out' }, 0.65);   // thở ra
    t.fromTo(s, { puff69: 0.001 }, { puff69: 1, duration: 1.1, ease: 'power1.out', immediateRender: false }, 0.7);
    t.to(s, { mieng: 0.04, chum: 0.1, duration: 0.3 }, 1.6);
    t.set(s, { puff69: 0 }, 1.85);
    this._khep(t, 0.45, 1.6 + hold);
    return t;
  }

  /**
   * HẮT HƠI: "hắt… hắt…" — đầu ngửa dần ra sau, mắt nheo lại, miệng há, mày nhướn; rồi "XÌ!" — đầu bật mạnh xuống trước, mắt nhắm tịt, người
   * giật một cái, TIA HẮT HƠI bắn ra từ miệng. `times` cái liền nhau (1…3). Rồi khịt mũi, chớp mắt.
   */
  sneeze({ times = 1 } = {}) {
    if (!(Number.isInteger(times) && times >= 1 && times <= 3)) throw new Error(`[character] sneeze: times must be 1…3, got ${JSON.stringify(times)}`);
    const t = this.tl(), s = this.s, lean = s.huong < -0.05 ? -1 : s.huong > 0.05 ? 1 : 0;
    // "hắt… hắt…"
    t.to(s, { dauY: -6, nhinY: -1, mieng: 0.35, chum: 0.2, matY: 0.35, mayL: 0.9, mayR: 0.9, vai: -3, duration: 0.4, ease: 'sine.in' }, 0);
    t.to(s, { dauY: -9, mieng: 0.5, matY: 0.62, vai: -5, duration: 0.35, ease: 'sine.in' }, 0.45);
    for (let i = 0; i < times; i++) {
      const a = 0.85 + i * CHOO69;
      // "XÌ!"
      t.to(s, { dauY: 10, than: (lean || 0) * 6, y: 4, vai: 3, matY: 1, mieng: 0.22, chum: 0.85, mayL: 0.2, mayR: 0.2, duration: 0.08, ease: 'power4.out' }, a);
      t.fromTo(s, { spray69: 0.001 }, { spray69: 1, duration: 0.5, ease: 'power2.out', immediateRender: false }, a);
      t.to(s, { dauY: 2, than: 0, y: 0, vai: 0, matY: 0.3, mieng: 0.06, chum: 0.2, duration: 0.3, ease: 'power2.inOut' }, a + 0.3);
      t.set(s, { spray69: 0 }, a + 0.52);
      if (i < times - 1) t.to(s, { dauY: -8, mieng: 0.45, matY: 0.6, mayL: 0.9, mayR: 0.9, duration: 0.3, ease: 'sine.in' }, a + 0.62);
    }
    const E = 0.85 + times * CHOO69 - 0.3;
    t.to(s, { dauY: 3, duration: 0.12, ease: 'sine.inOut', yoyo: true, repeat: 1 }, E);          // khịt mũi
    this._khep(t, 0.4, E + 0.3);
    return t;
  }

  /**
   * DẬM CHÂN (ăn vạ, giận dỗi): quay ra trước, mặt giận đỏ, hai tay nắm chặt duỗi xuống hai bên; dậm chân trái, phải luân phiên `stomps` cái (2…8)
   * — chân nhấc cao rồi nện xuống, người nảy theo, hai nắm tay giật xuống; KHÓI GIẬN bốc lên hai bên đầu. Rồi thở phì, khoanh vai.
   */
  stompFeet({ stomps = 4 } = {}) {
    if (!(Number.isInteger(stomps) && stomps >= 2 && stomps <= 8)) throw new Error(`[character] stompFeet: stomps must be 2…8, got ${JSON.stringify(stomps)}`);
    this._stand57('stompFeet');
    const t = this.tl(), s = this.s, N = this.NGHI, keep = this._free68(t), was = s.huong;
    // Tay nắm duỗi thẳng xuống, hơi bung ra hai bên (góc trực tiếp từ dáng nghỉ — không ngắm điểm); mỗi cú dậm giật thẳng xuống.
    const fist = { L: { bat: N.batL + 16, cang: -4 }, R: { bat: N.batR + 16, cang: -4 } }, pump = { L: { bat: N.batL + 8, cang: 0 }, R: { bat: N.batR + 8, cang: 0 } };
    t.set(s, { aimL: 0, aimR: 0 }, 0);
    t.to(s, { huong: 0, carryL: 0, carryR: 0, cuoi: -0.75, mayL: -0.95, mayR: -0.95, mieng: 0.28, matY: 0.2, doMa: 0.8, dauY: 3,
              batL: fist.L.bat, cangL: fist.L.cang, batR: fist.R.bat, cangR: fist.R.cang, duration: 0.3, ease: 'power2.out' }, 0);
    t.set(s, { tayL: 'nam', tayR: 'nam', steamT69: 0 }, 0.05);
    t.to(s, { steam69: 1, duration: 0.3 }, 0.3);
    t.to(s, { steamT69: stomps * STOMP69 * 1.6, duration: stomps * STOMP69 + 0.3, ease: 'none' }, 0.3);
    for (let i = 0; i < stomps; i++) {
      const a = 0.35 + i * STOMP69, k = i % 2 ? 'R' : 'L', o = k === 'L' ? 'R' : 'L';
      t.to(s, { ['nhac' + k]: 1.25, y: -6, than: (k === 'L' ? 3 : -3), dauY: 0, duration: STOMP69 * 0.45, ease: 'power2.out' }, a);
      t.to(s, { ['nhac' + k]: 0, y: 3, dauY: 6, duration: STOMP69 * 0.2, ease: 'power4.in' }, a + STOMP69 * 0.45);                    // NỆN xuống
      t.to(s, { y: 0, dauY: 3, duration: STOMP69 * 0.3, ease: 'power2.out' }, a + STOMP69 * 0.65);
      t.to(s, { ['bat' + k]: pump[k].bat, ['cang' + k]: pump[k].cang, ['bat' + o]: pump[o].bat, ['cang' + o]: pump[o].cang, duration: STOMP69 * 0.2, ease: 'power3.in' }, a + STOMP69 * 0.45)
        .to(s, { ['bat' + k]: fist[k].bat, ['cang' + k]: fist[k].cang, ['bat' + o]: fist[o].bat, ['cang' + o]: fist[o].cang, duration: STOMP69 * 0.3, ease: 'power2.out' }, a + STOMP69 * 0.65);
    }
    const E = 0.35 + stomps * STOMP69;
    t.to(s, { steam69: 0, than: 0, vai: 4, mieng: 0.1, chum: 0.6, duration: 0.35 }, E);          // thở phì
    t.to(s, { batL: N.batL, cangL: N.cangL, batR: N.batR, cangR: N.cangR, aimL: 0, aimR: 0, duration: 0.35, ease: 'power2.inOut' }, E + 0.1);
    t.set(s, { tayL: 'mo', tayR: 'mo' }, E + 0.4);
    for (const side of Object.keys(keep)) t.to(s, { [side]: 1, duration: 0.15 }, E + 0.45);
    this._khep(t, 0.4, E + 0.45, { ...keep, huong: was, steamT69: 0 });
    return t;
  }

  /**
   * NGẤT XỈU (kiểu kịch): bàn tay ôm ngực, mắt trợn ngược, đầu ngửa, người lảo đảo; rồi khuỵu gối, ngồi phịch xuống và ngã ngửa ra sàn — nằm bất động,
   * mắt nhắm, miệng há, VÒNG SAO quay quanh đầu `hold` giây (0,5…4). Rồi tỉnh lại: ngồi dậy, lắc đầu cho tỉnh, đứng lên. Làm từ dáng đứng.
   */
  faint({ hold = 1.5 } = {}) {
    if (!(Number.isFinite(hold) && hold >= 0.5 && hold <= 4)) throw new Error(`[character] faint: hold must be 0.5…4 seconds, got ${JSON.stringify(hold)}`);
    this._stand57('faint');
    const t = this.tl(), s = this.s, N = this.NGHI, c = this.nv.coThan || 1, keep = this._free68(t), was = s.huong;
    const dir = s.huong < -0.05 ? -1 : 1, k = this._gestureHand('auto') || (dir > 0 ? 'R' : 'L');
    // Bàn tay ÔM NGỰC ("ôi tim tôi"), mắt trợn ngược, đầu ngửa — tay chibi ngắn không với tới trán.
    const face = { nhinY: -2.4, matY: 0.35, mayL: 0.95, mayR: 0.95, mieng: 0.3, cuoi: -0.3, dauY: -5 };
    const heart = this._palmTo(k, { x: HONG.x + (k === 'R' ? -1 : 1) * 6 * c, y: this._shoulderY() + 22 * c }, this._poseGeo({ huong: 0 }));
    this._stage(t, [k]);
    t.to(s, { huong: 0, ['carry' + k]: 0, ['bat' + k]: heart.bat, ['cang' + k]: heart.cang, ...face, duration: 0.4, ease: 'power2.out' }, 0);
    t.set(s, { ['tay' + k]: 'mo' }, 0.05);
    t.to(s, { than: -5, duration: 0.25, ease: 'sine.inOut' }, 0.45).to(s, { than: 5, duration: 0.3, ease: 'sine.inOut' }, 0.7).to(s, { than: 0, duration: 0.2, ease: 'sine.inOut' }, 1.0);
    // Khuỵu gối, ngồi phịch xuống, ngã ngửa ra sàn.
    t.to(s, { seat: 1, kneel: 1, matY: 0.8, dauY: -2, ['bat' + k]: N['bat' + k], ['cang' + k]: N['cang' + k], ['aim' + k]: 0, duration: 0.35, ease: 'power2.in' }, 1.2);
    t.set(s, { ['tay' + k]: N['tay' + k] }, 1.5);
    t.to(s, { seat: 0, kneel: 0, floor42e: 1, duration: 0.3, ease: 'power2.in' }, 1.55);
    t.set(s, { lieDir42e: dir, lieLift42e: 0 }, 1.6);
    t.to(s, { lie42e: 1, floor42e: 0, dauY: 0, nhinY: 0, nap42e: 1, mieng: 0.35, cuoi: 0, duration: 0.45, ease: 'power2.in' }, 1.85);
    t.to(s, { y: -4, duration: 0.08, ease: 'power2.out', yoyo: true, repeat: 1 }, 2.3);                               // nảy nhẹ khi chạm sàn
    t.to(s, { stars69: 1, duration: 0.25 }, 2.3);
    t.fromTo(s, { spin69: 0 }, { spin69: 0.8 * (hold + 0.4), duration: hold + 0.4, ease: 'none', immediateRender: false }, 2.3);
    // Tỉnh lại: sao tắt, ngồi dậy, lắc đầu, đứng lên.
    const W = 2.5 + hold;
    t.to(s, { stars69: 0, nap42e: 0, mieng: 0.1, duration: 0.25 }, W);
    t.to(s, { lie42e: 0, floor42e: 1, duration: 0.7, ease: 'sine.inOut' }, W + 0.1);
    for (let i = 0; i < 2; i++) t.to(s, { dau: i % 2 ? -8 : 8, duration: 0.14, ease: 'sine.inOut' }, W + 0.85 + i * 0.14);
    t.to(s, { dau: N.dau, matY: 0.15, duration: 0.14 }, W + 1.13);
    t.to(s, { floor42e: 0, seat: 1, kneel: 1, duration: 0.5, ease: 'sine.inOut' }, W + 1.3);
    for (const side of Object.keys(keep)) t.to(s, { [side]: 1, duration: 0.15 }, W + 1.8);
    this._khep(t, 0.6, W + 1.8, { ...keep, huong: was, seat: 0, kneel: 0, floor42e: 0, lie42e: 0, lieLift42e: 0, nap42e: 0, spin69: 0 });
    return t;
  }
}, {
  lists: { DONG_TAC: ['sigh', 'sneeze', 'stompFeet', 'faint'] },      // đợt 69 — phản ứng hài
});
