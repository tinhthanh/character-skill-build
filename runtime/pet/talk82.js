// runtime/pet/talk82.js — đợt 82: a pet that TALKS — a voiced line ("say" on a pet's turn) with its mouth moving to the words: `explain(text, dur)`
// guesses the beat from the words (no voice file), `speakCues(cue)` follows the mouth cues measured from the voice file (tools/cues.py, like a
// person's). The same step names as a person's speech, so the captions, the karaoke word times (wave 81) and the camera treat it as a line.
// Methods of `RigThu`, installed by runtime/rig-thu.js: `this` is the rig, `RigThu` its class.
//
// Mõm há theo từng âm (kênh `mieng` sẵn có — cùng cái miệng của `meow`), đầu ngẩng lên và gật nhẹ ở đầu mỗi cụm lời, tai dựng, đuôi đưa;
// mèo đang ĐỨNG HAI CHÂN (đợt 67) thì chân trước gần vung theo nhịp như `pawTalk`. `talk82` (0…1) bật suốt câu — số đo cho acting_check.

import { clamp, mix, nhieu } from './shared.js';

// Độ há mõm theo hình miệng Rhubarb (A…H, X im lặng) — mõm thú không tròn môi được, chỉ còn độ há.
const OPEN82 = { X: 0, A: 0.1, B: 0.4, C: 0.62, D: 0.85, E: 0.55, F: 0.32, G: 0.26, H: 0.48 };
const BREATH82 = 0.16;      // khoảng im dài hơn chừng này là chỗ ngắt hơi: một cụm lời mới (đầu gật)
const SYL82 = 0.28;         // giây mỗi âm khi đoán nhịp từ lời (không có tệp tiếng)

export default (RigThu) => {
  mix(RigThu, class {
    static OPEN82 = OPEN82;

    /**
     * NÓI (đoán nhịp): `text` là lời — mỗi chữ (tiếng Việt: một âm tiết) một nhịp há mõm, chữ cuối cụm (trước dấu câu) há to và dài hơn;
     * `dur` giây. Lời và giờ từng chữ do `captions()` hiện; con vật chỉ nhép mõm.
     */
    explain(text = null, dur = 2.4) {
      const D = Math.max(0.6, +dur || 2.4);
      const words = String(text || '').trim().split(/\s+/).filter(Boolean);
      const n = words.length || Math.max(2, Math.round(D / SYL82));
      const weight = (w) => (/[,.!?…;:]$/.test(w) ? 1.6 : 1);
      const ws = words.length ? words.map(weight) : Array(n).fill(1);
      const total = ws.reduce((a, b) => a + b, 0), unit = (D - 0.1) / total;
      const cues = [];
      let at = 0.05;
      ws.forEach((w, i) => {
        const len = w * unit, open = w > 1 ? 0.8 : 0.42 + 0.36 * (((i * 7) % 5) / 4);
        cues.push({ start: at, end: at + len * 0.72, open });
        if (w > 1 && i < n - 1) cues.push({ start: at + len * 0.72, end: at + len, open: 0, pause: true });
        at += len;
      });
      return this._talk82(cues, D);
    }

    /** NÓI THEO CUE THẬT: `cue` từ tools/cues.py (định dạng Rhubarb) — mõm há theo đúng tiếng. Không có cue thì đoán nhịp như `explain`. */
    speakCues(cue, dur = null, opts = {}) {
      const ds = Array.isArray(cue) ? cue : (cue && cue.mouthCues) || [];
      const D = dur || (cue && cue.metadata && cue.metadata.duration) || (ds.length ? ds[ds.length - 1].end : 2);
      if (!ds.length) return this.explain((opts && opts.text) || (cue && cue.metadata && cue.metadata.text) || null, D);
      const cues = ds.map((c) => ({ start: +c.start, end: +c.end, open: OPEN82[c.value] ?? 0.3, pause: c.value === 'X' && c.end - c.start >= BREATH82 }));
      return this._talk82(cues, D);
    }

    _talk82(cues, D) {
      const t = this.tl(), s = this.s;
      const up = clamp(+s.up67 || 0, 0, 1) > 0.5;
      t.set(s, { talk82: 1 }, 0);
      t.to(s, { dau: -5, dauY: -2, taiL: 0.3, taiR: 0.3, matY: 0, duration: 0.2, ease: 'power2.out' }, 0);
      // Mõm: vuốt tới độ há của từng cue (không nhảy hình), khép dần trong khoảng im.
      for (const c of cues) {
        const len = Math.max(0.03, c.end - c.start);
        // Cue DÀI (một quãng mở phủ vài âm — tools/cues.py đo theo độ to): chia thành từng nhịp âm ~0,17 s, mỗi nhịp mở rồi khép bớt —
        // giữ há suốt quãng thì đọc thành một tiếng kêu dài, không phải đang nói.
        const k = c.open > 0 ? Math.max(1, Math.round(len / 0.17)) : 1, part = len / k;
        for (let j = 0; j < k; j++) {
          const a = c.start + j * part, v = c.open * (j ? nhieu(0.75, 1.05) : nhieu(0.9, 1.05));
          t.to(s, { mieng: v, duration: Math.min(0.07, part * 0.5), ease: 'power1.out' }, a);
          if (c.open > 0 && part > 0.12) t.to(s, { mieng: v * 0.4, duration: part * 0.4, ease: 'sine.in' }, a + part * 0.55);
        }
      }
      // Đầu cụm lời: đầu gật / nghiêng một nhịp; đuôi đưa (mèo đứng hai chân: chân trước vung).
      const phrases = [0];
      cues.forEach((c) => { if (c.pause && c.end < D - 0.4) phrases.push(c.end); });
      const paws = [[70, 0.25], [45, 0.15], [85, 0.3], [55, 0.2]];
      phrases.forEach((a, i) => {
        const g = i % 2 ? 1 : -1;
        t.to(s, { dau: -5 + g * 4, dauX: g * 2, dauY: -3, duration: 0.18, ease: 'power2.out' }, a + 0.02)
         .to(s, { dau: -4, dauX: 0, dauY: -2, duration: 0.35, ease: 'sine.inOut' }, a + 0.22);
        if (up) { const [goc, co] = paws[i % 4]; t.to(s, { tnGoc: goc, tnCo67: co, txGoc: goc * 0.35, duration: 0.3, ease: 'sine.inOut' }, a + 0.05); }
        else t.to(s, { duoi: g * 22, duoiCong: 0.3, duration: 0.4, ease: 'sine.inOut' }, a + 0.05);
      });
      t.to(s, { mieng: 0, talk82: 0, duration: 0.15 }, D);
      if (up) t.to(s, { tnGoc: 0, tnCo67: 0, txGoc: 0, duration: 0.3, ease: 'power2.inOut' }, D);
      this._khep(t, 0.4, D + 0.05);
      return t;
    }

    /** Số đo (đợt 82 — tools/check.html, tools/acting_check.py qua `set.careProbe()` → `c82`): đang nói, độ há mõm, cái đầu. */
    talk82Probe() {
      const s = this.s, r3 = (x) => +(+x || 0).toFixed(3);
      return { talk: r3(s.talk82), mouth: r3(s.mieng), up: r3(s.up67), head: this.el.dau || null };
    }
  });
  for (const kind of ['cat', 'dog', 'rabbit']) if (RigThu.DONG_TAC[kind]) RigThu.DONG_TAC[kind].push('explain');
  Object.assign(RigThu.TEN_DONG_TAC, { explain: 'Nói (có lời)' });
};
