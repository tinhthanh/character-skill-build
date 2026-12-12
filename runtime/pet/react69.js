// runtime/pet/react69.js — đợt 69: comic reactions of pets — the unblinking judging stare (`stare`) and the sulk, back turned (`turnAway`).
// Methods of `RigThu`, installed by runtime/rig-thu.js: `this` is the rig, `RigThu` its class.
//
// ĐỢT 69 — PHẢN ỨNG HÀI (thú). Không đạo cụ: chỉ dáng và nét mặt. Chó và mèo (thỏ: không — mặt thỏ không đủ nét để "lườm"). Làm từ dáng đang có
// (đứng, ngồi, đứng hai chân — `turnAway` ngồi xuống rồi trả lại thế cũ ở cuối, như mọi động tác: `_khep`).

import { clamp, mix } from './shared.js';

export default (RigThu) => {
  mix(RigThu, class {
    // ── VẼ (gọi trong `apDung`, sau khi vẽ mắt): `glare69` phóng cả con mắt (quanh tâm mắt) và tròng mắt — "lườm" thấy được ở mọi loài (chó không có
    // đồng tử dọc để nở như mèo).
    _veReact69(s) {
      const g = clamp(+s.glare69 || 0, 0, 1), e = this.el;
      if (!(g > 0.001)) return;
      const k = 1 + 0.32 * g;
      for (const b of ['L', 'R']) {
        const m = e['mat' + b], n = e['nguoi' + b];
        if (m) m.setAttribute('transform', m.getAttribute('transform').replace(/scale\(1 ([-\d.]+)\)/, (_, y) => `scale(${k.toFixed(3)} ${(+y * k).toFixed(3)})`));
        if (n) n.setAttribute('transform', `${n.getAttribute('transform')} scale(${(1 + 0.22 * g).toFixed(3)})`);
      }
    }

    /**
     * LƯỜM (nhìn chằm chằm không chớp): đầu hơi cúi, tai dựng hướng tới, mắt mở to, ĐỒNG TỬ nở tròn, người đứng im phăng phắc — chỉ chóp đuôi
     * giật giật; `hold` giây (1…6). Rồi chớp mắt một cái, thôi.
     */
    stare(hold = 2) {
      this._only('stare', ['cat', 'dog']);
      if (!(Number.isFinite(hold) && hold >= 1 && hold <= 6)) throw new Error(`[character] stare: hold must be 1…6 seconds, got ${JSON.stringify(hold)}`);
      const t = this.tl(), s = this.s, N = this.NGHI;
      t.to(s, { glare69: 1, matY: -0.3, dongTu: 2.1, taiL: 0.8, taiR: 0.8, dau: 6, dauY: 3, dauX: 4, nhinX: 0, nhinY: 0, cuoi: 0, mieng: 0, duoi: -6, duration: 0.35, ease: 'power2.out' }, 0);
      const n = Math.max(2, Math.round(hold / 0.35));
      for (let i = 0; i < n; i++) t.to(s, { duoiCong: i % 2 ? 0.15 : 0.55, duration: 0.12, ease: 'power2.inOut' }, 0.4 + i * (hold / n));     // chóp đuôi giật
      const E = 0.4 + hold;
      t.to(s, { matY: 1, duration: 0.1, ease: 'power2.in' }, E).to(s, { matY: N.matY, dongTu: N.dongTu, duration: 0.15 }, E + 0.1);           // chớp một cái
      this._khep(t, 0.4, E + 0.3);
      return t;
    }

    /**
     * DỖI, QUAY LƯNG: quay ngoắt sang hướng kia, ngồi xuống quay lưng, ngẩng mặt lên, mắt nhắm, tai cụp ra sau — "hứ!"; giữa chừng liếc lại một cái
     * qua vai rồi lại ngoảnh đi, đuôi quất; `hold` giây (1…6). Rồi quay lại như cũ.
     */
    turnAway(hold = 2) {
      this._only('turnAway', ['cat', 'dog']);
      if (!(Number.isFinite(hold) && hold >= 1 && hold <= 6)) throw new Error(`[character] turnAway: hold must be 1…6 seconds, got ${JSON.stringify(hold)}`);
      const t = this.tl(), s = this.s, side = s.huong < 0 ? -1 : 1;
      if (s.up67 > 0.01) t.to(s, { up67: 0, duration: 0.35, ease: 'power2.inOut' }, 0);
      const snub = { dau: -12, dauY: -4, matY: 0.85, taiL: -1.2, taiR: -1.2, cuoi: -0.3, nhinX: 0 };
      t.to(s, { huong: -side, duration: 0.3, ease: 'power2.inOut' }, 0.05);
      t.to(s, { ngoi: 1, ...snub, duration: 0.4, ease: 'power2.out' }, 0.2);
      t.to(s, { mieng: 0.15, duration: 0.08, yoyo: true, repeat: 1 }, 0.55);                         // "hứ!"
      t.to(s, { duoi: 30, duration: 0.15, ease: 'power2.out' }, 0.6).to(s, { duoi: -10, duration: 0.2, ease: 'power2.inOut' }, 0.75);
      // liếc lại qua vai
      const g = 0.6 + hold * 0.45;
      t.to(s, { dau: 4, dauX: -4, matY: 0.25, nhinX: -2.4, taiL: 0, taiR: 0, duration: 0.25, ease: 'power2.out' }, g);
      t.to(s, { ...snub, dauX: 0, duration: 0.25, ease: 'power2.inOut' }, g + 0.6);
      t.to(s, { duoi: 28, duration: 0.15, yoyo: true, repeat: 1 }, g + 0.7);
      const E = 0.6 + hold;
      t.to(s, { huong: side, duration: 0.3, ease: 'power2.inOut' }, E);
      this._khep(t, 0.4, E + 0.15);
      return t;
    }

    /** Số đo cho tools/acting_check.py (đợt 69, `set.careProbe` → `c69` của con vật): mắt, đồng tử, hướng, ngồi, đầu, đuôi. */
    react69Probe() {
      const e = this.el, s = this.s, r3 = (x) => +(+x || 0).toFixed(3);
      return { head: e.dau, body: e.thanE, open: r3(-s.matY), pupil: r3(s.dongTu), facing: r3(s.huong), sit: r3(s.ngoi), chin: r3(-s.dau), ears: r3(Math.min(+s.taiL || 0, +s.taiR || 0)),
               tail: r3(s.duoiCong), look: r3(s.nhinX), glare: r3(s.glare69) };
    }
  });
  for (const kind of ['cat', 'dog']) RigThu.DONG_TAC[kind].push('stare', 'turnAway');
  Object.assign(RigThu.TEN_DONG_TAC, { stare: 'Lườm', turnAway: 'Dỗi quay lưng' });
};
