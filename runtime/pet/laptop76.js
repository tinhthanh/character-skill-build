// runtime/pet/laptop76.js — đợt 76: a cat (any pet) walks over to the LAPTOP on the furniture it stands on and sits down right on it, covering it.
// Methods of `RigThu`, installed by runtime/rig-thu.js: `this` is the rig, `RigThu` its class.
//
// Rig 2D không biết cái laptop ở đâu: nó chỉ bước ngang `step` đơn vị khung (có dấu), ngồi phịch xuống, giẫm phím hai cái bằng chân trước, nhìn
// người xem chớp mắt chậm, đuôi phe phẩy — rồi NGỒI LUÔN ở đó (thế ngồi giữ như `sitDown`). Chiều sâu (từ mép mặt hộp tới sát cái máy, phía máy
// quay) do bối cảnh 3D dời CÙNG lúc nó bước (`set.depth`; tools/scenelib/laptop76.py), tính từ CUỐI bước (`LAPTOP76.tail(hold)`).

import { clamp, mix } from './shared.js';

// Nhịp (giây): ngồi xuống, một lần giẫm phím, khép. Ngồi yên ít nhất HOLD_MIN giây.
const SIT = 0.45, PAT = 0.36, CLOSE = 0.35, HOLD_MIN = 1.5, HOLD_MAX = 8;
export const LAPTOP76 = { SIT, PAT, CLOSE, HOLD_MIN, HOLD_MAX, tail: (hold) => SIT + clamp(hold, HOLD_MIN, HOLD_MAX) + CLOSE };

export default (RigThu) => {
  mix(RigThu, class {
    /**
     * NGỒI ĐÈ LÊN laptop: `sitOnLaptop({ step: 30, hold: 2.5 })` — bước ngang `step` đơn vị khung (có dấu: + sang phải màn hình) tới cái
     * máy, ngồi xuống, giẫm phím hai cái, nhìn người xem chớp mắt chậm, đuôi phe phẩy suốt `hold` giây — xong vẫn NGỒI đó.
     */
    sitOnLaptop({ step = 0, hold = 2.5 } = {}) {
      for (const [key, v, low, top] of [['step', step, -600, 600], ['hold', hold, HOLD_MIN, HOLD_MAX]]) if (typeof v !== 'number' || !isFinite(v) || v < low || v > top) throw new Error(`[character] sitOnLaptop: ${key} must be a number (${key === 'step' ? 'frame units, −600…600' : `seconds, ${HOLD_MIN}…${HOLD_MAX}`}) — got ${v}`);
      if (this.s.nam > 0.5 || this.s.flop > 0.5) throw new Error('[character] sitOnLaptop: the pet is lying down — "standUp" first');
      const t = this.tl(), s = this.s, x0 = s.x, h = clamp(hold, HOLD_MIN, HOLD_MAX);
      let at = this._dung(t, 0);
      const dir = step < 0 ? -1 : step > 0 ? 1 : (s.huong < 0 ? -1 : 1);
      if (Math.abs(step) >= 3) at = this._quayVe(t, at, dir);
      at = this._buocToi(t, at, step, x0);
      const x1 = x0 + (Math.abs(step) < 3 ? 0 : step);
      // Ngồi phịch xuống bàn phím: đuôi quấn, tai vểnh, mặt hơi vênh.
      t.to(s, { x: x1, ngoi: 1, duoi: -20, cuoi: 0.5, taiL: 0.6, taiR: 0.6, dau: 4, duration: SIT, ease: 'back.out(1.4)' }, at);
      at += SIT;
      const sat = at;
      // Giẫm phím: chân trước gần nhấc lên rồi dậm xuống, hai lần.
      for (let i = 0; i < 2; i++) {
        const a = sat + 0.1 + i * PAT;
        t.to(s, { tnY: -7, tnX: 3, duration: PAT * 0.45, ease: 'power2.out' }, a).to(s, { tnY: 0, tnX: 0, duration: PAT * 0.45, ease: 'power2.in' }, a + PAT * 0.5);
      }
      // Nhìn người xem, chớp mắt chậm (vẻ "chỗ này của tao"); đuôi phe phẩy chậm suốt lúc ngồi.
      const N = this.NGHI, blink = sat + 0.2 + 2 * PAT;
      if (blink + 1.2 < sat + h) t.to(s, { matY: 0.75, duration: 0.45, ease: 'sine.inOut' }, blink).to(s, { matY: N.matY, duration: 0.45, ease: 'sine.inOut' }, blink + 0.75);
      for (let a = sat, i = 0; a < sat + h - 0.3; a += 0.6, i++) t.to(s, { duoi: i % 2 ? -20 : -8, duration: 0.6, ease: 'sine.inOut' }, a);
      this._khep(t, CLOSE, sat + h, { ngoi: 1, x: x1, huong: dir });
      return t;
    }

    /** Số đo cho tools/acting_check.py (đợt 76): đang ngồi bao nhiêu (0…1), chân trước gần nhấc cao bao nhiêu (đơn vị khung). */
    laptop76Probe() { return { sit: +(+this.s.ngoi || 0).toFixed(2), paw: +clamp(-(+this.s.tnY || 0), 0, 99).toFixed(2) }; }
  });
  for (const kind of ['cat', 'dog', 'rabbit']) if (RigThu.DONG_TAC[kind]) RigThu.DONG_TAC[kind].push('sitOnLaptop');
  Object.assign(RigThu.TEN_DONG_TAC, { sitOnLaptop: 'Ngồi lên bàn phím laptop' });
};
