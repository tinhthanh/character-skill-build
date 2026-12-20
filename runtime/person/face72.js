// runtime/person/face72.js — đợt 72: four more expressions for comic videos — smug (`smug`), scared (`scared`), disgusted (`disgusted`), smitten
// (`smitten`, heart eyes) — and a person's cough (`cough`).
// Methods of `RigSVG`, installed by runtime/rig-svg.js: `this` is the rig, `RigSVG` its class.
//
// ĐỢT 72 — BIỂU CẢM HÀI & HO. Bốn nét mặt mới thêm vào `RigSVG.EXPRESSIONS` (dùng được ở `express`, ở `mood` của lượt có lời — `_tone` giữ cả kênh
// hiệu ứng suốt câu). Mỗi nét có một DẤU HIỆU vẽ trong lớp `data-face72` ở nhóm `net` của đầu (cạnh giọt mồ hôi — đi theo đầu), dựng LẦN ĐẦU cần
// (không đổi SVG của mọi nhân vật):
//   tim72  — hai trái tim đỏ thay mắt, đập nhịp; tim nhỏ bay lên trên đầu (mê mẩn)
//   so72   — ba vạch xanh tím rủ xuống trên trán, mặt tái (sợ)
//   gom72  — mảng xanh lá ở nửa dưới mặt, một làn sóng "ọe" ở miệng (ghê tởm)
//   loe72  — một ngôi sao lấp lánh "ting" cạnh khoé mắt (tự đắc)
//   ho72   — cụm hơi ho bật ra từ miệng (0 → 1 mỗi tiếng ho)
//   gian105 — ĐỢT 105: gân giận đỏ (bốn cung rời, dấu 💢) nổi ở góc trán; trán đỏ ngay trên chân mày (giận — `angry` cũ chỉ có mày chau, miệng trễ:
//             lúc nói không đọc ra giận — demo đợt 104 "Anh ăn gian!")
//   soc106 — ĐỢT 106: sáu vạch "giật mình" toả ra quanh đỉnh đầu, ba mỗi bên (ngạc nhiên — `surprised` chỉ có mày nhướn, mắt hơi to, miệng
//             chữ O: lúc nói ở cỡ trung / toàn thân trông như một mặt đang nói bình thường)
// Toạ độ lớp: hệ của nhóm `net`; mắt và miệng đo lại mỗi lần vẽ (qua CTM) — đúng cả khi quay nghiêng.

import { FOLD_POSE, CLAP_POSE, STOP_POSE, PONDER_POSE, clamp, mix } from './shared.js';

const COUGH72 = 0.55;            // giây một tiếng ho
const HEARTS72 = 3;              // số tim nhỏ bay lên
// Đợt 106: góc (độ, 0 = thẳng lên) của các vạch giật mình quanh đầu. ĐỢT 110: gom lên đỉnh đầu (±78° thì vạch ngoài cùng nằm NGANG ngoài
// hai bên đầu — góc toàn thân khung dọc dời máy cho TV, vạch trái ló ra ngoài mép khung; demo đợt 109).
const SHOCK106 = [-58, -42, -26, 26, 42, 58];
const heart = (r) => `M 0 ${(r * 0.9).toFixed(2)} C ${(-r * 1.6).toFixed(2)} ${(-r * 0.2).toFixed(2)} ${(-r * 0.7).toFixed(2)} ${(-r * 1.3).toFixed(2)} 0 ${(-r * 0.45).toFixed(2)} `
  + `C ${(r * 0.7).toFixed(2)} ${(-r * 1.3).toFixed(2)} ${(r * 1.6).toFixed(2)} ${(-r * 0.2).toFixed(2)} 0 ${(r * 0.9).toFixed(2)} Z`;
const sparkle = (r) => `M 0 ${-r} Q ${r * 0.15} ${-r * 0.15} ${r} 0 Q ${r * 0.15} ${r * 0.15} 0 ${r} Q ${-r * 0.15} ${r * 0.15} ${-r} 0 Q ${-r * 0.15} ${-r * 0.15} 0 ${-r} Z`;
// Gân giận kiểu truyện tranh: bốn cung cong quay lưng vào nhau quanh một tâm (dấu "💢").
const vein = (r) => [0, 1, 2, 3].map((i) => {
  // Bốn cung RỜI nhau ở bốn góc chéo, mỗi cung cong VÀO tâm (như dấu 💢).
  const a = i * Math.PI / 2 + Math.PI / 4, c = Math.cos(a), sn = Math.sin(a), px = -sn, py = c, d = r * 0.72, h = r * 0.4, k = r * 0.3;
  const x0 = c * d + px * h, y0 = sn * d + py * h, x1 = c * d - px * h, y1 = sn * d - py * h;
  return `M ${x0.toFixed(2)} ${y0.toFixed(2)} Q ${(c * (d - k)).toFixed(2)} ${(sn * (d - k)).toFixed(2)} ${x1.toFixed(2)} ${y1.toFixed(2)}`; }).join(' ');
const puff = (r) => `<circle cx="${-r * 0.7}" cy="0" r="${r * 0.7}"/><circle cx="0" cy="${-r * 0.35}" r="${r * 0.8}"/><circle cx="${r * 0.7}" cy="0" r="${r * 0.65}"/>`;

// Nét mặt (các kênh ở đỉnh biểu cảm, như `RigSVG.EXPRESSIONS`) — runtime/person/basic.js đọc bảng ấy.
export const FACES72 = {
  smug:      { cuoi: 0.6, mieng: 0, mayL: 0.9, mayR: -0.35, matY: 0.48, dau: -7, dauY: -4, nhinX: 1.2, nhinY: 0.4, vai: -2, loe72: 1 },     // mắt lim dim, một mày nhướn, hếch cằm
  scared:    { cuoi: -0.75, mieng: 0.42, chum: 0.55, mayL: 1, mayR: 1, matY: -0.28, dauY: 4, vai: -6, moHoi: 1, so72: 1 },                 // mắt trợn, vai rụt, mồ hôi, vạch tái
  disgusted: { cuoi: -0.6, mieng: 0.2, chum: 0.1, mayL: -0.55, mayR: 0.65, matY: 0.38, dau: 9, dauX: -3, nhinX: -1.8, than: -2, gom72: 1 },  // nhăn mặt, ngả ra, mặt xanh
  smitten:   { cuoi: 0.95, mieng: 0.22, mayL: 0.85, mayR: 0.85, matY: 0, dau: -6, doMa: 1, tim72: 1 },                                    // cười tít, má đỏ, mắt tim
};

export default (RigSVG) => {
  Object.assign(RigSVG.EXPRESSIONS, FACES72);
  // Đợt 105: GIẬN có dấu hiệu — gân chữ thập, mặt đỏ bừng (cả `express('angry')` lẫn lời nói giận — `_tone` giữ kênh suốt câu).
  if (RigSVG.EXPRESSIONS.angry) RigSVG.EXPRESSIONS.angry = { ...RigSVG.EXPRESSIONS.angry, gian105: 1 };
  // Đợt 106: NGẠC NHIÊN có dấu hiệu — vạch giật mình quanh đầu.
  if (RigSVG.EXPRESSIONS.surprised) RigSVG.EXPRESSIONS.surprised = { ...RigSVG.EXPRESSIONS.surprised, soc106: 1 };
  // ĐỢT 118: lo lắng — mày nhíu đầu trong nhướn (`nhau118`, rig-svg.js) và giọt mồ hôi ở thái dương; buồn, khóc — mày nhíu vừa.
  for (const [mood, extra] of [['worried', { nhau118: 1, moHoi: 0.8 }], ['sad', { nhau118: 0.7 }], ['crying', { nhau118: 0.8 }]])
    if (RigSVG.EXPRESSIONS[mood]) RigSVG.EXPRESSIONS[mood] = { ...RigSVG.EXPRESSIONS[mood], ...extra };
  return mix(RigSVG, class {
    // ── VẼ (gọi trong `_drawHeldItems`): lớp dấu hiệu trên đầu, dựng lần đầu một kênh khác 0.
    _drawFace72() {
      const e = this.el, s = this.s, f = (v) => v.toFixed(2), on = (k) => clamp(+s[k] || 0, 0, 1);
      const want = ['tim72', 'so72', 'gom72', 'loe72', 'ho72', 'gian105', 'soc106'].some((k) => on(k) > 0.001);
      let layer = e.face72;
      const host = e.moHoi && e.moHoi.parentNode;
      if (!layer && want && host) {
        host.insertAdjacentHTML('beforeend', `<g data-face72="1">
          <g data-gloom72="1" stroke="#5c6bc0" stroke-width="2.6" stroke-linecap="round" fill="none"><path/><path/><path/></g>
          <g data-green72="1"><ellipse fill="#7cb342" opacity=".38"/><path fill="none" stroke="#558b2f" stroke-width="2" stroke-linecap="round"/></g>
          <g data-hearts72="1" fill="#e53935" stroke="#8e0000" stroke-width="1.3" stroke-linejoin="round"><path d="${heart(11)}"/><path d="${heart(11)}"/>
            <g data-float72="1" fill="#ff5c8a" stroke="#c2185b" stroke-width="1">${Array.from({ length: HEARTS72 }, () => `<path d="${heart(6)}"/>`).join('')}</g></g>
          <g data-sparkle72="1" fill="#fff59d" stroke="#f9a825" stroke-width="1.2"><path d="${sparkle(8)}"/><path d="${sparkle(4)}"/></g>
          <g data-cough72="1" fill="#eceff1" stroke="#90a4ae" stroke-width="1.2">${puff(7)}</g>
          <g data-anger105="1"><ellipse fill="#e53935" opacity=".22"/><path d="${vein(12)}" fill="none" stroke="#e53935" stroke-width="3.4" stroke-linecap="round"/></g>
          <g data-shock106="1" stroke="#37474f" stroke-width="3" stroke-linecap="round" fill="none">${'<path/>'.repeat(SHOCK106.length)}</g>
        </g>`);
        layer = e.face72 = host.lastElementChild;
      }
      if (!layer) return;
      if (!want) { if (layer.style.display !== 'none') layer.style.display = 'none'; return; }
      layer.style.display = '';
      const [gloom, green, hearts, spark, cough, anger, shock] = layer.children;
      const show = (el, v) => { el.style.display = v > 0.001 ? '' : 'none'; if (v > 0.001) el.setAttribute('opacity', f(v)); return v > 0.001; };
      const eyeL = this._at72(e.matL, host), eyeR = this._at72(e.matR, host), mouth = this._at72(e.mieng, host);
      const m = s.huong < -0.05 ? -1 : s.huong > 0.05 ? 1 : 0, beat = +s.beatT72 || 0;
      // SỢ: ba vạch rủ xuống trên trán (giữa hai mắt, phía trên chân mày).
      if (show(gloom, on('so72')) && eyeL && eyeR) {
        const cx = (eyeL.x + eyeR.x) / 2, top = Math.min(eyeL.y, eyeR.y) - 46, w = Math.abs(eyeR.x - eyeL.x) * 0.55 + 6;
        [...gloom.children].forEach((p, i) => { const x = cx + (i - 1) * w * 0.5, len = 14 + (i === 1 ? 6 : 0); p.setAttribute('d', `M ${f(x)} ${f(top)} L ${f(x)} ${f(top + len * on('so72'))}`); });
      }
      // GHÊ TỞM: mảng xanh ở nửa dưới mặt quanh miệng, một làn sóng dưới môi.
      if (show(green, on('gom72')) && mouth && eyeL && eyeR) {
        const ell = green.firstElementChild, wave = green.lastElementChild, rx = Math.abs(eyeR.x - eyeL.x) * 0.55 + 8;
        ell.setAttribute('cx', f(mouth.x)); ell.setAttribute('cy', f(mouth.y + 1)); ell.setAttribute('rx', f(rx)); ell.setAttribute('ry', f(rx * 0.42));
        const y = mouth.y + 9, w = 7;
        wave.setAttribute('d', `M ${f(mouth.x - 2 * w)} ${f(y)} q ${w / 2} -4 ${w} 0 t ${w} 0 t ${w} 0 t ${w} 0`);
      }
      // MÊ MẨN: hai trái tim đè lên mắt, đập theo `beatT72`; ba tim nhỏ bay lên trên đầu.
      if (show(hearts, on('tim72')) && eyeL && eyeR) {
        const pulse = 1 + 0.16 * Math.max(0, Math.sin(beat * Math.PI * 2)), k = on('tim72');
        [eyeL, eyeR].forEach((p, i) => hearts.children[i].setAttribute('transform', `translate(${f(p.x)} ${f(p.y)}) scale(${f(k * pulse * (m ? (i === (m > 0 ? 0 : 1) ? 0.8 : 1.05) : 1))})`));
        const top = Math.min(eyeL.y, eyeR.y) - 70, cx = (eyeL.x + eyeR.x) / 2;
        [...hearts.children[2].children].forEach((h, i) => {
          const ph = (beat * 0.5 + i / HEARTS72) % 1, x = cx + (i - 1) * 26 + Math.sin((ph + i) * Math.PI * 2) * 5;
          h.setAttribute('transform', `translate(${f(x)} ${f(top - ph * 40)}) scale(${f(0.7 + ph * 0.5)})`);
          h.setAttribute('opacity', f(Math.sin(Math.PI * ph)));
        });
      }
      // TỰ ĐẮC: ngôi sao "ting" cạnh khoé mắt ngoài (phía mày nhướn).
      if (show(spark, on('loe72')) && eyeL && eyeR) {
        const out = eyeL, k = 0.6 + 0.4 * Math.abs(Math.sin(beat * Math.PI * 2));
        spark.children[0].setAttribute('transform', `translate(${f(out.x - 18)} ${f(out.y - 14)}) scale(${f(k)})`);
        spark.children[1].setAttribute('transform', `translate(${f(out.x - 27)} ${f(out.y - 2)}) scale(${f(1.4 - k * 0.6)})`);
      }
      // GIẬN (đợt 105): mảng đỏ bừng ngang hai mắt; gân chữ thập ở góc trán phía trên mắt (bên xa người xem khi quay nghiêng), đập theo nhịp.
      if (anger && show(anger, on('gian105')) && eyeL && eyeR) {
        const flush = anger.firstElementChild, mark = anger.lastElementChild, cx = (eyeL.x + eyeR.x) / 2, w = Math.abs(eyeR.x - eyeL.x);
        flush.setAttribute('cx', f(cx)); flush.setAttribute('cy', f(Math.min(eyeL.y, eyeR.y) - 20)); flush.setAttribute('rx', f(w * 0.62 + 6)); flush.setAttribute('ry', f(w * 0.2 + 4));      // trán đỏ ngay trên chân mày
        const side = eyeR.x > eyeL.x ? eyeR : eyeL, out = Math.sign(side.x - cx) || 1, pulse = 1 + 0.14 * Math.abs(Math.sin((beat || +s.t105 || 0) * Math.PI * 2));
        mark.setAttribute('transform', `translate(${f(side.x + out * 10)} ${f(Math.min(eyeL.y, eyeR.y) - 40)}) scale(${f(on('gian105') * pulse)})`);
      }
      // NGẠC NHIÊN (đợt 106): vạch ngắn toả ra từ quanh đỉnh đầu, ba mỗi bên, bật ra theo `soc106` (dài dần từ ngoài vào).
      if (shock && show(shock, on('soc106')) && eyeL && eyeR) {
        const cx = (eyeL.x + eyeR.x) / 2, cy = Math.min(eyeL.y, eyeR.y) - 14, w = Math.abs(eyeR.x - eyeL.x), r0 = w * 0.9 + 38, k = on('soc106');
        [...shock.children].forEach((p, i) => {
          const a = (SHOCK106[i] - 90) * Math.PI / 180, c = Math.cos(a), sn = Math.sin(a), r1 = r0 + (i % 3 === 1 ? 16 : 12) * k;
          p.setAttribute('d', `M ${f(cx + c * r0)} ${f(cy + sn * r0)} L ${f(cx + c * r1)} ${f(cy + sn * r1)}`);
        });
      }
      // HO: cụm hơi bật ra trước miệng (theo hướng mặt), to dần, nhạt dần.
      const h = on('ho72');
      cough.style.display = h > 0.001 && h < 0.999 && mouth ? '' : 'none';
      if (h > 0.001 && h < 0.999 && mouth) {
        cough.setAttribute('transform', `translate(${f(mouth.x + (m || 0.7) * (8 + h * 26))} ${f(mouth.y + 2 + h * 6)}) scale(${f(0.6 + h * 1.1)})`);
        cough.setAttribute('opacity', f(Math.min(1, (1 - h) * 2.4)));
      }
    }

    // Tâm một phần tử của mặt trong hệ `host` (nhóm `net`).
    _at72(el, host) {
      if (!el || !el.getScreenCTM || !host || !host.getScreenCTM) return null;
      const a = el.getScreenCTM(), b = host.getScreenCTM();
      if (!a || !b) return null;
      let box; try { box = el.getBBox(); } catch (error) { return null; }
      const q = new DOMPoint(box.x + box.width / 2, box.y + box.height / 2).matrixTransform(b.inverse().multiply(a));
      return { x: q.x, y: q.y };
    }

    // Phần THÂN của bốn nét mặt mới — `express` (runtime/person/basic.js) gọi; trả true nếu là nét của đợt này.
    _express72(t, name, face, into, hold, free) {
      if (!FACES72[name]) return false;
      const s = this.s, N = this.NGHI, both = free.length === 2;
      t.fromTo(s, { beatT72: 0 }, { beatT72: Math.max(1, Math.round((into + hold) / 0.7)), duration: into + hold + 0.4, ease: 'none', immediateRender: false }, 0);
      if (name === 'smug') {                                  // khoanh tay, hếch cằm, gật gù một cái
        if (both) { this._ovPose(t, FOLD_POSE, {}, into); t.set(s, { tayL: 'nam', tayR: 'nam' }, 0.05); }
        t.to(s, { dauY: face.dauY - 3, duration: 0.3, ease: 'sine.inOut', yoyo: true, repeat: 1 }, into + hold * 0.35);
      } else if (name === 'scared') {                          // hai nắm tay co dưới cằm, run bần bật
        if (free.length) { this._ovPose(t, Object.fromEntries(free.map((k) => [k, [22, -150]])), {}, into); t.set(s, Object.fromEntries(free.map((k) => ['tay' + k, 'nam'])), 0.05); }
        const n = Math.max(4, Math.round(hold / 0.08));
        t.to(s, { dauX: (face.dauX || 0) + 2.4, vai: face.vai + 1.5, duration: 0.04, ease: 'none', yoyo: true, repeat: n }, into);
      } else if (name === 'disgusted') {                       // một bàn tay giơ chặn "eo ơi", ngả người, lắc đầu
        const k = free.includes(this._freeHand()) ? this._freeHand() : free[0];
        if (k) { this._ovPose(t, { [k]: STOP_POSE }, {}, into); t.set(s, { ['tay' + k]: 'mo' }, 0.05); }
        t.to(s, { dau: face.dau + 6, duration: 0.2, ease: 'sine.inOut', yoyo: true, repeat: 3 }, into + 0.1);
      } else if (name === 'smitten') {                         // hai tay chắp dưới cằm, lắc lư người theo nhịp tim
        if (both) { this._ovPose(t, { L: CLAP_POSE, R: CLAP_POSE }, {}, into); t.set(s, { tayL: 'nam', tayR: 'nam' }, 0.05); }
        const n = Math.max(1, 2 * Math.round(hold / 0.7) - 1);
        t.to(s, { dau: face.dau + 10, than: (N.than || 0) + 1.5, duration: 0.35, ease: 'sine.inOut', yoyo: true, repeat: n }, into);
      }
      return true;
    }

    /**
     * HO: một tay nắm đưa lên che miệng, `times` tiếng ho (1…5): người gập tới, vai giật, mắt nhắm, cụm hơi bật ra trước miệng; rồi hắng giọng, hạ tay.
     * (Con vật có `cough` riêng — runtime/pet/play.js.)
     */
    cough({ times = 3 } = {}) {
      if (!(Number.isInteger(times) && times >= 1 && times <= 5)) throw new Error(`[character] cough: times must be 1…5, got ${JSON.stringify(times)}`);
      const t = this.tl(), s = this.s, k = this._gestureHand('auto');
      if (k) { this._ovPose(t, { [k]: PONDER_POSE }, { ['handZoom' + k]: 1.2 }, 0.35); t.set(s, { ['tay' + k]: 'nam' }, 0.05); }
      t.to(s, { mayL: 0.7, mayR: 0.7, cuoi: -0.3, duration: 0.3 }, 0);
      const C0 = 0.45;
      for (let i = 0; i < times; i++) {
        const a = C0 + i * COUGH72;
        t.to(s, { dauY: 9, than: (s.than || 0) + 3, vai: 4, matY: 0.9, mieng: 0.35, chum: 0.5, duration: 0.09, ease: 'power3.out' }, a);
        t.fromTo(s, { ho72: 0.001 }, { ho72: 1, duration: 0.45, ease: 'power2.out', immediateRender: false }, a);
        t.to(s, { dauY: 3, than: s.than || 0, vai: 0, matY: 0.35, mieng: 0.05, chum: 0.2, duration: 0.3, ease: 'power2.inOut' }, a + 0.12);
        t.set(s, { ho72: 0 }, a + 0.47);
      }
      const E = C0 + times * COUGH72;
      t.to(s, { dauY: -2, duration: 0.15, ease: 'sine.inOut', yoyo: true, repeat: 1 }, E);      // hắng giọng
      this._khep(t, 0.4, E + 0.3);
      return t;
    }

    // Đợt 108: DÁNG MIỆNG đo trên hình vẽ — `oval` = cao / rộng của khoang miệng; `corners` = khoé miệng nằm ở đâu trên chiều cao khoang
    // (0 = ngang mép trên: nửa vầng trăng "D" úp, môi trên phẳng; 0,5 = giữa: chữ O). Khép miệng thì null.
    _mouth108() {
      const e = this.el; let m = null;
      try { m = e.mieng && e.mieng.getBBox(); } catch (error) { m = null; }
      if (!m || !(m.width > 0) || !(m.height > 0.5)) return { oval: null, corners: null };
      return { oval: +(m.height / m.width).toFixed(3), corners: +(-m.y / m.height).toFixed(3) };      // khoé ở y = 0 trong hệ của khoang
    }

    /** Số đo cho tools/acting_check.py (đợt 72, `set.careProbe` → `c72`): các dấu hiệu, mặt, miệng, nắm tay; các mức. */
    face72Probe() {
      const e = this.el, s = this.s, L = e.face72 && e.face72.style.display !== 'none' ? e.face72 : null, r3 = (x) => +(+x || 0).toFixed(3);
      const part = (i) => { const g = L && L.children[i]; return g && g.style.display !== 'none' ? g : null; };
      const palm = (k) => { const el = e['coTay' + k]; if (!el || !el.getScreenCTM || !el.getScreenCTM()) return null; const q = new DOMPoint(0, 10).matrixTransform(el.getScreenCTM()); return { x: q.x, y: q.y, px: true }; };
      return { gloom: part(0), green: part(1), hearts: part(2), sparkle: part(3), cough: part(4), vein: part(5), shock: part(6), surprise: r3(s.soc106), anger: r3(s.gian105), brows: r3((+s.mayL + +s.mayR) / 2), knit: r3(+s.nhau118 || 0), face: e.dau || null, mouth: e.mieng || null, palmL: palm('L'), palmR: palm('R'),
               fear: r3(s.so72), disgust: r3(s.gom72), love: r3(s.tim72), smug: r3(s.loe72), puff: r3(s.ho72), headY: r3(s.dauY), shut: r3(s.matY),
               // đợt 96: nét mặt LÚC NÓI — đầu nghiêng, hướng nhìn, miệng tròn / mở, nước mắt, má đỏ, mồ hôi
               tilt: r3(s.dau - this.NGHI.dau), ...this._mouth108(), lookX: r3(s.nhinX), lookY: r3(s.nhinY), round: r3(s.chum), open: r3(s.mieng), tears: r3(s.khoc), blush: r3(s.doMa), sweat: r3(s.moHoi) };
    }
  }, { lists: { DONG_TAC: ['cough'] } });
};
