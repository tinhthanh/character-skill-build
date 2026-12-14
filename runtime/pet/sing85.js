// runtime/pet/sing85.js — đợt 85: a pet SINGS (the TikTok singing cat / howling dog): `sing(text, dur)` — the same step name as a person's, so
// a person and a pet sing in one "together" turn and the captions show the line (with a ♪). The muzzle opens on each sung syllable and stays
// open between them, the last word of a phrase is a long note — chin up, eyes shut, the mouth wide and trembling (a dog's is a howl); the head
// sways with the tune, the tail swings; a cat standing on two legs (wave 67) puts a paw on its chest and opens the other out on the long notes.
// Music notes float around the head (the notes of wave 84's dance).
// Methods of `RigThu`, installed by runtime/rig-thu.js: `this` is the rig, `RigThu` its class.
//
// Kênh: `sing85` (0…1 — đang hát, số đo); nốt nhạc là `notes84` / `notesT84` của đợt 84 (`_veDance84` vẽ).

import { clamp, mix, nhieu } from './shared.js';

export default (RigThu) => {
  mix(RigThu, class {
    /** HÁT: `text` là lời (mỗi tiếng một nốt, tiếng cuối cụm ngân dài), `dur` giây (0,8…20). Lời do `captions()` hiện; con vật há mõm theo. */
    sing(text = null, dur = 3) {
      const D = +dur;
      if (!(D >= 0.8 && D <= 20)) throw new Error(`[character] sing(text, dur): dur is a number of seconds from 0.8 to 20 — got ${JSON.stringify(dur)}`);
      const t = this.tl(), s = this.s, up = clamp(+s.up67 || 0, 0, 1) > 0.5, dog = this.nv.loai === 'dog';
      t.to(s, { sing85: 1, dau: -6, dauY: -2, taiL: 0.3, taiR: 0.3, matY: 0, cuoi: 1, duration: 0.25, ease: 'power2.out' }, 0);
      t.to(s, { notes84: 1, duration: 0.4, ease: 'power1.out' }, 0.2);
      t.fromTo(s, { notesT84: 0 }, { notesT84: D / 1.8, duration: D, ease: 'none', immediateRender: false }, 0);
      const words = String(text || '').trim().split(/\s+/).filter(Boolean);
      const n = words.length || Math.max(3, Math.round(D / 0.45));
      const ws = Array.from({ length: n }, (_, i) => (i === n - 1 || /[,.!?…;:]$/.test(words[i] || '') ? 2.4 : 1));
      const total = ws.reduce((a, b) => a + b, 0), unit = (D - 0.25) / total;
      let at = 0.15, phrase = 0;
      ws.forEach((w, i) => {
        const len = w * unit, open = w > 1 ? 0.95 : nhieu(0.55, 0.78);
        t.to(s, { mieng: open, duration: Math.min(0.12, len * 0.35), ease: 'power1.out' }, at);
        if (w > 1) {
          // NỐT NGÂN: ngẩng cao (chó: tru lên), mắt nhắm, mõm rung.
          const shakes = Math.max(2, Math.floor((len - 0.25) / 0.16));
          for (let j = 0; j < shakes; j++) t.to(s, { mieng: open - (j % 2 ? 0 : 0.16), duration: 0.08, ease: 'sine.inOut' }, at + 0.15 + j * 0.16);
          t.to(s, { dau: dog ? -18 : -12, dauY: -4, matY: 0.85, taiL: dog ? -0.2 : 0.3, taiR: dog ? -0.2 : 0.3, duration: 0.25, ease: 'sine.out' }, at + 0.05)
           .to(s, { dau: -6, dauY: -2, matY: 0, taiL: 0.3, taiR: 0.3, duration: 0.2, ease: 'sine.in' }, at + len - 0.2);
          if (up) t.to(s, { txGoc: phrase % 2 ? -120 : -100, txCo67: -0.15, duration: 0.35, ease: 'power2.out' }, at);
          phrase++;
        } else if (up && (i === 0 || ws[i - 1] > 1)) {
          // Đầu cụm: mèo đứng hai chân đặt một chân trước lên ngực, chân kia hạ.
          t.to(s, { tnGoc: 70, tnCo67: 0.6, txGoc: -30, txCo67: 0.25, duration: 0.35, ease: 'power2.inOut' }, at);
        }
        t.to(s, { mieng: w > 1 ? 0.15 : 0.3, duration: Math.min(0.1, len * 0.25), ease: 'power1.in' }, at + len * 0.85);
        at += len;
      });
      // ĐUNG ĐƯA: đầu nghiêng qua lại (`dauX`), đuôi đưa, chậm.
      const sways = Math.max(1, Math.floor((D - 0.2) / 0.9));
      for (let i = 0; i < sways; i++) {
        const g = i % 2 ? 1 : -1;
        t.to(s, { dauX: g * 3, duoi: g * 28, duoiCong: 0.3, duration: 0.85, ease: 'sine.inOut' }, 0.1 + i * 0.9);
      }
      t.to(s, { mieng: 0, notes84: 0, sing85: 0, dauX: 0, matY: 0, duration: 0.12, ease: 'power1.in' }, D);      // dứt câu gọn — lượt sau có thể bắt đầu ngay
      if (up) t.to(s, { tnGoc: 0, tnCo67: 0, txGoc: 0, txCo67: 0, duration: 0.35, ease: 'power2.inOut' }, D);
      this._khep(t, 0.4, D + 0.15);
      return t;
    }

    /** Số đo (đợt 85 — tools/check.html, tools/acting_check.py qua `set.careProbe()` → `c85`): đang hát, độ há mõm, nốt nhạc, đầu. */
    sing85Probe() {
      const s = this.s, r3 = (x) => +(+x || 0).toFixed(3), g = this._n84;
      const shown = g && g.style.display !== 'none' ? [...g.children].filter((p) => +p.getAttribute('opacity') > 0.15) : [];
      return { sing: r3(s.sing85), mouth: r3(s.mieng), notes: shown.length, note: shown[0] || null, sway: r3(s.dauX), eyes: r3(s.matY), up: r3(s.up67), head: this.el.dau || null };
    }
  });
  for (const kind of ['cat', 'dog', 'rabbit']) if (RigThu.DONG_TAC[kind]) RigThu.DONG_TAC[kind].push('sing');
  Object.assign(RigThu.TEN_DONG_TAC, { sing: 'Hát' });
};
