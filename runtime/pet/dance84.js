// runtime/pet/dance84.js — đợt 84: a pet DANCES to a beat (the TikTok dancing cat): `dance(style, bars, { bpm })`, the same call and the same beat
// times as a person's `dance` (runtime/person/motion.js, wave 42 D) — a person and a pet dancing in one turn ("together") bounce on the same beats.
// A cat dances on two legs (it stands up during the first beats if it is on all fours, and goes back down after): a bounce on every beat, the
// paws up one side then the other, then both paws high waving with the hips swaying, a final pose (one paw up to the sky). Dogs and rabbits dance
// on all fours: a hop of the front on every beat, a front paw lifted in turn, the head bobbing, the tail wagging hard; the final pose a play bow.
// Coloured music notes float up around the head while it dances.
// Methods of `RigThu`, installed by runtime/rig-thu.js: `this` is the rig, `RigThu` its class.
//
// Kênh: `dance84` (0…1, đang nhảy — số đo), `notes84` (0…1, độ hiện của nốt nhạc), `notesT84` (pha bay lên của nốt: mỗi 1 là một lượt bay hết).
// Nốt nhạc dựng lần đầu cần, trong nhóm gốc `goc` (theo con vật đi / lật hướng), quanh đầu.

import { clamp, mix } from './shared.js';

const LEAD84 = 0.25;           // phách đầu rơi ở giây này của bước — như `RigSVG.DANCE_LEAD_42D` của người (nhảy cùng nhau thì cùng phách)
const RISE84 = 0.6;            // giây mèo dựng người lên / hạ xuống (như RISE67)
const STYLES84 = { happy: { bob: 1, sway: 1, arm: 1 }, gentle: { bob: 0.55, sway: 0.6, arm: 0.75 } };
const NOTES84 = [{ dx: -34, color: '#ff5fa2', k: 1 }, { dx: 4, color: '#3fa9f5', k: 0.85 }, { dx: 36, color: '#ffbf1f', k: 1.1 }];
const NOTE_PATH84 = 'M 3.6 -18 L 5.4 -18 Q 13 -14 11.5 -5 Q 10 -10 5.4 -11.5 L 5.4 0 A 5.4 4 -20 1 1 3.6 -1.2 Z';

export default (RigThu) => {
  mix(RigThu, class {
    static STYLES84 = STYLES84;

    /**
     * NHẢY MÚA theo nhịp (như `dance` của người): `style` 'happy' | 'gentle', `bars` ô nhịp (4 phách mỗi ô, 1…8), `{ bpm }` 60…180 (mặc định
     * 120) — phách n ở giây 0,25 + n × 60 / bpm của bước. Mèo nhảy trên hai chân (đang bốn chân thì đứng lên trong hai phách đầu, xong thì hạ
     * xuống); chó, thỏ nhảy bốn chân. Không rời chỗ đứng.
     */
    dance(style = 'happy', bars = 2, { bpm = 120 } = {}) {
      const S = STYLES84[style];
      if (!S) throw new Error(`[character] dance(style): style is 'happy' or 'gentle' — got ${JSON.stringify(style)}`);
      if (!(Number.isInteger(bars) && bars >= 1 && bars <= 8)) throw new Error(`[character] dance(style, bars): bars is a whole number from 1 to 8 — got ${JSON.stringify(bars)}`);
      if (!(typeof bpm === 'number' && bpm >= 60 && bpm <= 180)) throw new Error(`[character] dance(style, bars, { bpm }): bpm is a number from 60 to 180 — got ${JSON.stringify(bpm)}`);
      const t = this.tl(), s = this.s, B = 60 / bpm, total = bars * 4, beat = (n) => LEAD84 + n * B, x0 = s.x, y0 = s.y;
      const cat = this.nv.loai === 'cat', rabbit = this.nv.loai === 'rabbit';
      // Mèo: đứng hai chân. Đang bốn chân (hay ngồi / nằm) thì dựng lên ngay từ đầu bước, xong trước phách 2 — phách vẫn ở đúng giờ.
      const rose = cat && !(s.up67 > 0.99 && !s.ngoi && !s.nam);
      let ready = LEAD84;
      if (rose) {
        t.to(s, { sauY: 5, truocY: 5, duration: 0.15, ease: 'power1.in' }, 0);
        t.to(s, { up67: 1, ngoi: 0, nam: 0, sauY: 0, truocY: 0, duration: RISE84, ease: 'back.out(1.3)' }, 0.15);
        ready = 0.15 + RISE84;
      }
      const up = cat;
      t.to(s, { dance84: 1, cuoi: 1, mieng: 0.3, taiL: 0.35, taiR: 0.35, matY: 0, duration: 0.25, ease: 'power2.out' }, 0);
      t.to(s, { notes84: 1, duration: 0.3, ease: 'power1.out' }, LEAD84);
      t.fromTo(s, { notesT84: 0 }, { notesT84: total / 3, duration: total * B, ease: 'none', immediateRender: false }, LEAD84);
      for (let n = 0; n < total; n++) {
        const at = beat(n), bar = Math.floor(n / 4), side = n % 2 ? 1 : -1, last = n === total - 1 && total >= 4;
        if (at < ready - 1e-6) continue;                   // còn đang đứng lên
        if (up) {
          // NHÚN theo phách: hai chân sau khuỵu xuống đúng phách, đứng lên giữa hai phách.
          t.to(s, { sauY: 5 * S.bob, duration: B * 0.3, ease: 'power2.out' }, at).to(s, { sauY: 0, duration: B * 0.6, ease: 'sine.inOut' }, at + B * 0.3);
          if (last) {
            // TẠO DÁNG: chân trước gần chỉ thẳng lên trời, chân kia chống hông, đầu nghiêng, nháy mắt (mắt nhắm một nhịp).
            t.to(s, { tnGoc: 160, tnCo67: -0.15, txGoc: 25, txCo67: 0.55, dau: 10, dauX: 2, x: x0, duoi: 30, duration: B * 0.35, ease: 'back.out(2)' }, at);
            t.to(s, { matY: 0.9, duration: 0.1, ease: 'power2.out', yoyo: true, repeat: 1 }, at + B * 0.45);
            continue;
          }
          if (bar % 2 === 0) {
            // MỘT TAY MỘT BÊN: phách lẻ tay gần giơ chếch lên phía trước, phách chẵn tay xa giơ chếch lên phía sau lưng (tay mèo ngắn hơn cái đầu —
            // giơ thẳng lên thì đầu che mất bàn tay); tay kia hạ ngang bụng; người dạt theo, đầu nghiêng theo.
            const hi = 125 * S.arm, lo = 40;
            t.to(s, { tnGoc: side > 0 ? hi : lo, txGoc: side > 0 ? -lo : -hi, tnCo67: side > 0 ? -0.15 : 0.25, txCo67: side > 0 ? 0.25 : -0.15, x: x0 + side * 5 * S.sway, dau: side * 9 * S.sway, dauX: side * 2,
                      duoi: side * 30, duration: B * 0.45, ease: 'sine.inOut' }, at);
          } else {
            // DANG HAI TAY chếch lên (tay gần ra trước, tay xa ra sau) đung đưa theo phách, hông lắc — cùng chiều với phách như ô nhịp trước (đổi
            // chiều ở chỗ chuyển ô thì hai phách liền nhau dạt cùng một bên), đầu nghiêng theo.
            t.to(s, { tnGoc: (118 + side * 14) * S.arm, txGoc: -(118 - side * 14) * S.arm, tnCo67: -0.15, txCo67: -0.15, x: x0 + side * 6 * S.sway, dau: side * 7 * S.sway, dauX: side * 2,
                      duoi: side * 30, duration: B * 0.5, ease: 'sine.inOut' }, at);
          }
        } else {
          // BỐN CHÂN: phần trước nảy lên đúng phách (thỏ: cả người bật lên), đầu gật, đuôi vẫy mạnh, tai lắc.
          if (rabbit) t.to(s, { y: y0 - 9 * S.bob, duration: B * 0.25, ease: 'power2.out' }, at).to(s, { y: y0, duration: B * 0.45, ease: 'power2.in' }, at + B * 0.25);
          else t.to(s, { truocY: -6 * S.bob, sauY: 2 * S.bob, duration: B * 0.25, ease: 'power2.out' }, at).to(s, { truocY: 0, sauY: 0, duration: B * 0.55, ease: 'sine.inOut' }, at + B * 0.25);
          if (last) {
            // TẠO DÁNG: cúi mời chơi (play bow) — phần trước hạ thấp, mông chổng, đuôi vẫy.
            t.to(s, { truocY: 9, sauY: -3, dau: -6, dauY: 4, duoi: 35, tnNhac: 0, x: x0, duration: B * 0.4, ease: 'back.out(1.6)' }, at + B * 0.1);
            continue;
          }
          const lift = bar % 2 === 0 ? { tnNhac: side > 0 ? 1 : 0, tnGoc: side > 0 ? 60 : 0 } : { tnNhac: 0, tnGoc: 0 };
          t.to(s, { ...lift, x: x0 + side * 4 * S.sway, dau: side * 8 * S.sway, dauX: side * 2, taiL: side > 0 ? 0.8 : -0.1, taiR: side > 0 ? -0.1 : 0.8,
                    duoi: side * 40, duration: B * 0.45, ease: 'sine.inOut' }, at);
        }
      }
      const end = beat(total);
      t.to(s, { notes84: 0, dance84: 0, x: x0, y: y0, duration: 0.25, ease: 'power1.in' }, end);
      if (rose) t.to(s, { up67: 0, tnGoc: 0, txGoc: 0, tnCo67: 0, txCo67: 0, duration: RISE84, ease: 'power2.inOut' }, end + 0.1);
      else if (up) t.to(s, { tnGoc: 0, txGoc: 0, tnCo67: 0, txCo67: 0, duration: 0.35, ease: 'power2.inOut' }, end);
      this._khep(t, 0.35, end + (rose ? RISE84 + 0.1 : 0.3), rose ? { up67: 0, x: x0 } : { x: x0 });
      return t;
    }

    // NỐT NHẠC quanh đầu: ba nốt màu bay lên lệch pha, hiện mờ dần ở trên — dựng lần đầu cần.
    _veDance84() {
      const s = this.s, e = this.el, a = clamp(+s.notes84 || 0, 0, 1);
      if (!(a > 0.001) && !this._n84) return;
      if (!this._n84) {
        if (!(a > 0.001) || !e.goc || !e.dau) return;
        e.goc.insertAdjacentHTML('beforeend', `<g data-notes84="1">${NOTES84.map((n) => `<path d="${NOTE_PATH84}" fill="${n.color}" stroke="#3a2a33" stroke-width="1.3" stroke-linejoin="round"/>`).join('')}</g>`);
        this._n84 = e.goc.lastElementChild;
      }
      const g = this._n84;
      g.style.display = a > 0.001 ? '' : 'none';
      if (!(a > 0.001)) return;
      const m = /translate\(([-\d.]+) ([-\d.]+)\)/.exec(e.dau.getAttribute('transform') || ''), hx = m ? +m[1] : 200, hy = m ? +m[2] : 300;
      const k = this.nv.headScale || 1;
      [...g.children].forEach((p, i) => {
        const n = NOTES84[i], ph = (((+s.notesT84 || 0) + i / 3) % 1 + 1) % 1, rise = ph * 55 * k;
        p.setAttribute('transform', `translate(${(hx + n.dx * k + Math.sin(ph * 6.3 + i) * 5).toFixed(1)} ${(hy - 48 * k - rise).toFixed(1)}) scale(${(n.k * k * 1.25).toFixed(2)})`);
        p.setAttribute('opacity', (a * Math.min(1, ph * 5, (1 - ph) * 3)).toFixed(2));
      });
    }

    /** Số đo (đợt 84 — tools/check.html, tools/acting_check.py qua `set.careProbe()` → `c84`): đang nhảy, nốt nhạc đang hiện, đầu, bàn chân trước, thân. */
    dance84Probe() {
      const s = this.s, e = this.el, r3 = (x) => +(+x || 0).toFixed(3), g = this._n84;
      const shown = g && g.style.display !== 'none' ? [...g.children].filter((p) => +p.getAttribute('opacity') > 0.15) : [];
      return { dance: r3(s.dance84), notes: shown.length, note: shown[0] || null, up: r3(s.up67), head: e.dau || null, paw: e.tnBan || null, far: e.txBan || null, body: e.thanE || null };
    }
  });
  for (const kind of ['cat', 'dog', 'rabbit']) if (RigThu.DONG_TAC[kind]) RigThu.DONG_TAC[kind].push('dance');
  Object.assign(RigThu.TEN_DONG_TAC, { dance: 'Nhảy múa theo nhạc' });
};
