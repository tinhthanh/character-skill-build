// runtime/person/sing85.js — đợt 85: a person SINGS — `sing(text, dur, { mood })`: a line of a song, the mouth held open on each sung syllable
// (it never shuts between them, unlike speech), the last word of a phrase a long note with a vibrato, the eyes closed and the chin up on it,
// the head and body swaying with the tune, a hand on the heart then opened out to the audience; music notes float up around the head. With a
// MICROPHONE in hand (`items: { R: 'mic' }`, scene "holds": "mic") the hand holds it up at the mouth for the whole line and the other hand
// does the gestures. A step of the speech family (`timeline.data` gets the text — captions show it, with a ♪).
// Methods of `RigSVG`, installed by runtime/rig-svg.js: `this` is the rig, `RigSVG` its class.
//
// Kênh: `sing85` (0…1 — đang hát, số đo), `notes85` (0…1 — độ hiện của nốt nhạc), `notesT85` (pha bay lên của nốt: mỗi 1 là một lượt bay hết),
// Nốt nhạc vẽ trong lớp `data-sing85` ở gốc SVG (máy quay không đo nó), đặt theo nhóm `net` của
// đầu (đỉnh đầu y ≈ −130), dựng LẦN ĐẦU cần.

import { clamp, mix, nhieu } from './shared.js';

const NOTES85 = [{ dx: -78, color: '#ff5fa2', k: 1.15 }, { dx: 70, color: '#3fa9f5', k: 1 }, { dx: -40, color: '#ffbf1f', k: 0.9 }];
const NOTE_PATH85 = 'M 3.6 -18 L 5.4 -18 Q 13 -14 11.5 -5 Q 10 -10 5.4 -11.5 L 5.4 0 A 5.4 4 -20 1 1 3.6 -1.2 Z';
export const MIC_POSE85 = [10, -155];      // tay cầm micro: dáng đưa bàn tay tới gần miệng nhất (như `drink`)
const HEART85 = [18, -128];                // tay đặt lên ngực (trái tim) — đầu câu hát
const OPEN85 = [[62, 18], [70, 10]];       // tay mở ra phía khán giả, lòng bàn tay ngửa — nốt ngân

/** MICRO cầm tay (đợt 85): tay cầm đen, đầu lưới tròn bạc; hệ cổ tay như các món đồ khác (lòng bàn tay ở (0, 10)). `data-mic85` để rig nhận ra. */
export function mic85(c, { color = '#22262e', grille = '#c9ced6' } = {}) {
  const line = c.lineStroke || c.topShadow || '#3a3f4a';
  return `
        <g data-mic85="1" transform="translate(0 10) rotate(90)">
          <path d="M -3.2 14 L -4.4 -27 L 4.4 -27 L 3.2 14 Z" fill="${color}" stroke="${line}" stroke-width=".9" stroke-linejoin="round"/>
          <rect x="-5.6" y="-31" width="11.2" height="4.5" rx="1.5" fill="#8a929c" stroke="${line}" stroke-width=".8"/>
          <circle cx="0" cy="-39" r="9" fill="${grille}" stroke="${line}" stroke-width="1"/>
          <path d="M -6.5 -42 h 13 M -8 -38 h 16 M -6.5 -34 h 13 M -3.4 -47 v 15 M 3.4 -47 v 15" stroke="#8a929c" stroke-width=".8" stroke-linecap="round"/>
          <circle data-mic85-head="1" cx="0" cy="-42" r="0.6" fill="none"/>
        </g>
        <g data-grip="1">${[-6.6, -2.2, 2.2, 6.6].map((x, i) => `<rect x="${x - 2.2}" y="-1" width="4.4" height="${11 - (i % 3)}" rx="2.2" fill="${c.skin}" stroke="${line}" stroke-width=".9"/>`).join('')}</g>`;
}

export default (RigSVG) => mix(RigSVG, class {
  /** Tay đang cầm micro (L | R), không có thì null. */
  _micHand85() {
    for (const k of ['R', 'L']) if (this.holds[k] && this.s['item' + k] > 0.5 && this.el['item' + k] && this.el['item' + k].querySelector('[data-mic85]')) return k;
    return null;
  }

  /**
   * HÁT một câu: `text` là lời (mỗi tiếng một nốt; tiếng cuối cụm — trước dấu câu, và tiếng cuối câu — là nốt NGÂN dài, rung), `dur` giây
   * (0,8…20). `mood` là nét mặt giữ suốt câu (như `speak`). Đang cầm micro thì đưa lên miệng; không thì tay đặt lên ngực rồi mở ra ở nốt ngân.
   */
  sing(text = null, dur = 3, { mood = null } = {}) {
    const D = +dur;
    if (!(D >= 0.8 && D <= 20)) throw new Error(`[character] sing(text, dur): dur is a number of seconds from 0.8 to 20 — got ${JSON.stringify(dur)}`);
    const t = this.tl(), s = this.s, N = this.NGHI, tone = this._tone(mood, 0.75, 0.75);
    const mic = this._micHand85(), arm = mic ? (mic === 'L' ? 'R' : 'L') : this._chestHand();
    const chin = mic ? 4 : 0;      // cầm micro: cằm cúi xuống đón micro (tay chibi ngắn — như `drink`)
    if (Math.abs(s.huong) > 0.02) t.to(s, { huong: 0, duration: 0.3, ease: 'sine.inOut' }, 0);       // hát về phía người xem
    t.to(s, { ...tone.start, sing85: 1, nhinX: 0, nhinY: -0.6, duration: 0.25, ease: 'power2.out' }, 0);
    t.to(s, { notes85: 1, duration: 0.4, ease: 'power1.out' }, 0.2);
    t.fromTo(s, { notesT85: 0 }, { notesT85: D / 1.8, duration: D, ease: 'none', immediateRender: false }, 0);
    if (mic) {
      t.set(s, { ['tay' + mic]: 'nam' }, 0);
      t.to(s, { ['carry' + mic]: 0, ['bat' + mic]: MIC_POSE85[0], ['cang' + mic]: MIC_POSE85[1], ['itemTilt' + mic]: 24, vai: N.vai - 4, dauY: 4, duration: 0.4, ease: 'power2.out' }, 0);      // nghiêng micro vào miệng (nhấc lên trong lòng bàn tay)
    }
    // NỐT: mỗi tiếng một nốt; tiếng cuối cụm ngân gấp 2,4.
    const words = String(text || '').trim().split(/\s+/).filter(Boolean);
    const n = words.length || Math.max(3, Math.round(D / 0.45));
    const weight = (w, i) => (i === n - 1 || /[,.!?…;:]$/.test(w || '') ? 2.4 : 1);
    const ws = Array.from({ length: n }, (_, i) => weight(words[i], i)), total = ws.reduce((a, b) => a + b, 0), unit = (D - 0.25) / total;
    let at = 0.15, phrase = 0;
    const longs = [];
    ws.forEach((w, i) => {
      const len = w * unit, open = w > 1 ? 0.82 : nhieu(0.5, 0.72), round = i % 3 === 1 ? 0.55 : 0.15;
      t.to(s, { mieng: open, chum: round, duration: Math.min(0.12, len * 0.35), ease: 'power1.out' }, at);
      if (w > 1) {
        // NỐT NGÂN: miệng mở to, RUNG (vibrato ~6 lần / giây), mắt nhắm, cằm ngẩng; tay mở ra (không cầm micro: tay chính; có micro: tay kia).
        const shakes = Math.max(2, Math.floor((len - 0.25) / 0.16));
        for (let j = 0; j < shakes; j++) t.to(s, { mieng: open - (j % 2 ? 0 : 0.14), duration: 0.08, ease: 'sine.inOut' }, at + 0.15 + j * 0.16);
        t.to(s, { matY: 0.85, dauY: chin - 3, duration: 0.25, ease: 'sine.out' }, at + 0.05).to(s, { matY: tone.eyes, dauY: chin, duration: 0.2, ease: 'sine.in' }, at + len - 0.2);
        const [a, b] = OPEN85[phrase % 2];
        t.set(s, { ['tay' + arm]: 'mo' }, at);
        t.to(s, { ['bat' + arm]: a, ['cang' + arm]: b, duration: 0.4, ease: 'power2.out' }, at);
        longs.push(at);
        phrase++;
      } else if (i === 0 || ws[i - 1] > 1) {
        // Đầu cụm: tay (không cầm micro) đặt lên ngực.
        t.set(s, { ['tay' + arm]: 'mo' }, at);
        t.to(s, { ['bat' + arm]: HEART85[0], ['cang' + arm]: HEART85[1], duration: 0.35, ease: 'power2.inOut' }, at);
      }
      // Giữa hai tiếng miệng KHÔNG khép hẳn — hát liền hơi.
      t.to(s, { mieng: w > 1 ? 0.12 : 0.28, duration: Math.min(0.1, len * 0.25), ease: 'power1.in' }, at + len * 0.85);
      at += len;
    });
    // ĐUNG ĐƯA theo giai điệu: đầu nghiêng, thân lắc nhẹ, chậm (mỗi nhịp ~0,9 s).
    const sways = Math.max(1, Math.floor((D - 0.2) / 0.9));
    for (let i = 0; i < sways; i++) {
      const g = i % 2 ? 1 : -1;
      t.to(s, { dau: N.dau + g * 7, than: g * 2.5, duration: 0.85, ease: 'sine.inOut' }, 0.1 + i * 0.9);
    }
    t.to(s, { mieng: 0, chum: 0, notes85: 0, sing85: 0, dau: N.dau, than: 0, matY: 0, dauY: 0, duration: 0.12, ease: 'power1.in' }, D);      // dứt câu gọn — lượt sau có thể bắt đầu ngay
    if (mic) t.to(s, { ['itemTilt' + mic]: 0, duration: 0.4, ease: 'power2.inOut' }, D);
    this.blinkTo = 0;
    this._khep(t, 0.45, D + 0.15);
    return t;
  }

  // ── VẼ (gọi trong apDung, cạnh `_drawReact69`): ba nốt nhạc màu bay lên quanh đầu, lệch pha. Lớp ở GỐC SVG (không `data-in-frame`), đặt theo
  // nhóm `net` của đầu — để trong đầu / trong nhóm thân thì máy quay đo cả nốt nhạc: khung người phình to, góc trung rộng hơn góc toàn.
  _drawSing85() {
    const s = this.s, e = this.el, a = clamp(+s.notes85 || 0, 0, 1), host = e.moHoi && e.moHoi.parentNode;
    if (!(a > 0.001) && !this._n85) return;
    if (!this._n85) {
      if (!this.svg) return;
      this.svg.insertAdjacentHTML('beforeend', `<g data-sing85="1">${NOTES85.map((n) => `<path d="${NOTE_PATH85}" fill="${n.color}" stroke="#3a2a33" stroke-width="1.3" stroke-linejoin="round"/>`).join('')}</g>`);
      this._n85 = this.svg.lastElementChild;
    }
    const g = this._n85;
    if (!(a > 0.001) || !host || !host.getScreenCTM || !this.svg.getScreenCTM) { g.style.display = 'none'; return; }
    const M = this.svg.getScreenCTM().inverse().multiply(host.getScreenCTM()), P = (x, y) => new DOMPoint(x, y).matrixTransform(M);
    const c = P(0, 0), top = P(0, -60), size = Math.hypot(top.x - c.x, top.y - c.y) / 60;
    g.style.display = '';
    [...g.children].forEach((p, i) => {
      const n = NOTES85[i], ph = (((+s.notesT85 || 0) + i / 3) % 1 + 1) % 1;
      p.setAttribute('transform', `translate(${(c.x + (n.dx + Math.sin(ph * 6.3 + i) * 6) * size).toFixed(1)} ${(c.y + (-95 - ph * 70) * size).toFixed(1)}) scale(${(n.k * 1.6 * size).toFixed(2)})`);
      p.setAttribute('opacity', (a * Math.min(1, ph * 5, (1 - ph) * 3)).toFixed(2));
    });
  }

  /** Số đo (đợt 85 — tools/check.html, tools/acting_check.py qua `set.careProbe()` → `c85`): đang hát, độ há miệng, nốt nhạc, đầu, micro, miệng. */
  sing85Probe() {
    const s = this.s, e = this.el, r3 = (x) => +(+x || 0).toFixed(3), g = this._n85, k = this._micHand85();
    const shown = g && g.style.display !== 'none' ? [...g.children].filter((p) => +p.getAttribute('opacity') > 0.15) : [];
    return { sing: r3(s.sing85), mouth: r3(s.mieng), rest: r3(this.NGHI.mieng), notes: shown.length, note: shown[0] || null, sway: r3(s.dau - this.NGHI.dau), eyes: r3(s.matY),
             mic: k ? e['item' + k].querySelector('[data-mic85-head]') : null, lips: e.mieng || null, head: e.dau || null };
  }
}, {
  lists: { DONG_TAC: ['sing'] },      // đợt 85 — hát
});
