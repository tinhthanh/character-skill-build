// runtime/pet/music86.js — đợt 86: a pet PLAYS THE PIANO (the TikTok keyboard cat): `playPiano({ bars, bpm })` — it sits behind a toy keyboard on
// the floor (drawn by the pet, in front of its front paws) and taps the keys with its front paws in turn, one paw down on every beat — the same
// beat times as a person's `dance` / `playGuitar` (beat n at 0.25 + n × 60 / bpm), so a person playing the guitar in the same "together" turn
// keeps in time. The key it hits lights up, the head bobs, the ears twitch, the tail sways; music notes float up around the head (wave 84's).
// A cat standing on two legs (wave 67) gets down first. Cats, dogs and rabbits.
// Methods of `RigThu`, installed by runtime/rig-thu.js: `this` is the rig, `RigThu` its class.
//
// Kênh: `piano86` (0…1 — độ hiện của cây đàn, đang đàn), `key86` (phím đang sáng, 0…6), `press86` (0…1 — độ sáng), `tap86` (số phím đã bấm).
// Cây đàn dựng lần đầu cần, trong nhóm gốc `goc` (theo con vật lật hướng), ngay trước hai bàn chân trước lúc ngồi.

import { DAT, clamp, mix } from './shared.js';

const LEAD86 = 0.25;            // phách đầu (như runtime/person/music86.js)
const KEYS86 = 7;               // phím trắng
const KEY_W86 = 11, KEY_H86 = 22, BODY_H86 = 9;

export default (RigThu) => {
  mix(RigThu, class {
    /** ĐÀN PIANO đồ chơi: ngồi sau cây đàn đặt trên sàn, hai chân trước thay nhau bấm phím, mỗi phách một phím. `bars` 1…8, `bpm` 60…180. */
    playPiano({ bars = 2, bpm = 120 } = {}) {
      if (!(Number.isInteger(bars) && bars >= 1 && bars <= 8)) throw new Error(`[character] playPiano({ bars }): bars is a whole number from 1 to 8 — got ${JSON.stringify(bars)}`);
      if (!(typeof bpm === 'number' && bpm >= 60 && bpm <= 180)) throw new Error(`[character] playPiano({ bpm }): bpm is a number from 60 to 180 — got ${JSON.stringify(bpm)}`);
      const t = this.tl(), s = this.s, B = 60 / bpm, total = bars * 4, up = (+s.up67 || 0) > 0.01, sat = (+s.ngoi || 0) > 0.99 && !s.nam;
      // Vào thế: (đứng hai chân thì hạ xuống) ngồi, cây đàn hiện ra trước chân.
      if (up) t.to(s, { up67: 0, tnGoc: 0, txGoc: 0, tnCo67: 0, txCo67: 0, duration: 0.2, ease: 'power2.in' }, 0);
      if (!sat) t.to(s, { ngoi: 1, nam: 0, duration: 0.22, ease: 'power2.out' }, 0);
      t.set(s, { key86: 3, press86: 0, tap86: 0 }, 0);
      t.to(s, { piano86: 1, cuoi: 1, mieng: 0.25, taiL: 0.3, taiR: 0.3, nhinY: 0.6, dau: 8, duration: 0.2, ease: 'power2.out' }, 0);
      t.to(s, { notes84: 1, duration: 0.3, ease: 'power1.out' }, LEAD86);
      t.fromTo(s, { notesT84: 0 }, { notesT84: total / 3, duration: total * B, ease: 'none', immediateRender: false }, LEAD86);
      const tune = [3, 4, 5, 4, 2, 3, 1, 3, 5, 6, 4, 2, 3, 5, 4, 3];
      for (let n = 0; n < total; n++) {
        const at = LEAD86 + n * B, near = n % 2 === 0, k = near ? 'tn' : 'tx', lift = Math.min(0.16, B * 0.35);
        // Nhấc chân lên trước phách, đập xuống ĐÚNG PHÁCH (phím sáng), rồi chân kia.
        t.to(s, { [k + 'Nhac']: 1, [k + 'Goc']: 38, duration: lift, ease: 'power2.out' }, at - lift - 0.06)
         .to(s, { [k + 'Nhac']: 0, [k + 'Goc']: 0, duration: 0.06, ease: 'power2.in' }, at - 0.06);          // chạm phím đúng phách
        t.set(s, { key86: tune[n % tune.length], tap86: n + 1 }, at);
        t.fromTo(s, { press86: 1 }, { press86: 0, duration: Math.min(0.35, B * 0.8), ease: 'power1.out', immediateRender: false }, at);
        t.to(s, { dauY: 3, duration: B * 0.2, ease: 'power2.out' }, at).to(s, { dauY: 0, duration: B * 0.5, ease: 'sine.inOut' }, at + B * 0.2);
        if (n % 2 === 0) t.to(s, { dauX: near ? 2 : -2, duoi: (n % 4 ? -1 : 1) * 28, taiL: n % 4 ? 0.6 : 0.2, taiR: n % 4 ? 0.2 : 0.6, duration: B * 1.6, ease: 'sine.inOut' }, at);
      }
      const E = LEAD86 + total * B;
      t.to(s, { notes84: 0, piano86: 0, press86: 0, tnNhac: 0, txNhac: 0, tnGoc: 0, txGoc: 0, dauX: 0, dauY: 0, duration: 0.25, ease: 'power1.in' }, E);
      this._khep(t, 0.35, E + 0.25, { tap86: 0, ...(sat ? {} : { ngoi: 0 }) });
      return t;
    }

    // CÂY ĐÀN trên sàn trước hai bàn chân trước (chỗ chân trước đặt lúc ngồi — không theo chân đang nhấc, đàn không trôi): thân đàn, phím trắng,
    // phím đen, phím đang bấm sáng vàng.
    _veMusic86() {
      const s = this.s, e = this.el, a = clamp(+s.piano86 || 0, 0, 1), nv = this.nv;
      if (!(a > 0.001) && !this._p86) return;
      if (!this._p86) {
        if (!e.goc) return;
        const W = KEYS86 * KEY_W86, x0 = -W / 2;
        const whites = Array.from({ length: KEYS86 }, (_, i) => `<rect data-key86="${i}" x="${x0 + i * KEY_W86}" y="${-KEY_H86}" width="${KEY_W86}" height="${KEY_H86}" rx="1.5" fill="#fbfbf7" stroke="#55505a" stroke-width=".9"/>`).join('');
        const blacks = [0, 1, 3, 4, 5].map((i) => `<rect x="${x0 + (i + 1) * KEY_W86 - 3.4}" y="${-KEY_H86}" width="6.8" height="${KEY_H86 * 0.58}" rx="1" fill="#2a2730"/>`).join('');
        e.goc.insertAdjacentHTML('beforeend', `<g data-piano86="1">
          <rect x="${x0 - 7}" y="${-KEY_H86 - BODY_H86}" width="${W + 14}" height="${KEY_H86 + BODY_H86 + 4}" rx="5" fill="#e2445c" stroke="#8c1f33" stroke-width="1.4"/>
          <circle cx="${x0 + 6}" cy="${-KEY_H86 - BODY_H86 / 2}" r="2.4" fill="#ffd23f"/><circle cx="${x0 + 14}" cy="${-KEY_H86 - BODY_H86 / 2}" r="2.4" fill="#3fa9f5"/>
          ${whites}${blacks}</g>`);
        this._p86 = e.goc.lastElementChild;
      }
      const g = this._p86;
      g.style.display = a > 0.001 ? '' : 'none';
      if (!(a > 0.001)) return;
      // Chỗ bàn chân trước lúc ngồi (như `dat` trong apDung: xTruoc ở ngoi 1, cộng nửa bề rộng bàn chân), giữa hai chân gần / xa.
      const x = nv.S0.x - 5 + 5 + nv.chanT.rong * 0.22, y = DAT + 3;
      g.setAttribute('transform', `translate(${x.toFixed(1)} ${y.toFixed(1)}) scale(${(0.6 + 0.4 * a).toFixed(3)})`);
      g.setAttribute('opacity', a.toFixed(2));
      const lit = Math.round(+s.key86 || 0), glow = clamp(+s.press86 || 0, 0, 1);
      g.querySelectorAll('[data-key86]').forEach((key, i) => key.setAttribute('fill', i === lit && glow > 0.05 ? (glow > 0.5 ? '#ffd23f' : '#ffe98a') : '#fbfbf7'));
    }

    /** Số đo (đợt 86 — tools/acting_check.py qua `set.careProbe()` → `c86`): đang đàn, cây đàn, phím đang sáng, hai bàn chân trước, nốt nhạc, đầu. */
    music86Probe() {
      const s = this.s, e = this.el, r3 = (x) => +(+x || 0).toFixed(3), g = this._n84, p = this._p86 && this._p86.style.display !== 'none' ? this._p86 : null;
      const shown = g && g.style.display !== 'none' ? [...g.children].filter((q) => +q.getAttribute('opacity') > 0.15) : [];
      const lit = p && clamp(+s.press86 || 0, 0, 1) > 0.05 ? p.querySelector(`[data-key86="${Math.round(+s.key86 || 0)}"]`) : null;
      return { playing: r3(s.piano86), taps: Math.round(+s.tap86 || 0), piano: p, lit, paw: e.tnBan || null, far: e.txBan || null, lift: r3(Math.max(+s.tnNhac || 0, +s.txNhac || 0)),
               notes: shown.length, note: shown[0] || null, head: e.dau || null, sat: r3(s.ngoi) };
    }
  });
  for (const kind of ['cat', 'dog', 'rabbit']) if (RigThu.DONG_TAC[kind]) RigThu.DONG_TAC[kind].push('playPiano');
  Object.assign(RigThu.TEN_DONG_TAC, { playPiano: 'Đàn piano' });
};
