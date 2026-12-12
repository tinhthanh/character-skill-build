// runtime/pet/upright67.js — đợt 67: a cat standing on its hind legs like a person (the TikTok cartoon cats that talk and act like people):
// rise (`standUpright`) and stay up — a held stance like sitting — walk on two legs (`walkUpright`), point (`pawPoint`), cross the arms
// (`crossArms`), facepalm (`facepalm`), talk with the paws (`pawTalk`), and back on all fours (`dropToFours`).
// Methods of `RigThu`, installed by runtime/rig-thu.js: `this` is the rig, `RigThu` its class.
//
// ĐỨNG HAI CHÂN là kênh `up67` (0…1), THẾ ĐỨNG như `ngoi`: `_khep` giữ nguyên giá trị lúc bắt đầu động tác (rig-thu.js), động tác đổi thế
// (sitDown, standUp, lieDown, sleep) về bốn chân; động tác đi / đánh hơi (gọi `_dung`) hạ xuống bốn chân trước rồi dựng lại. `_khung` pha hông
// và vai về dáng đứng (`_upright67`): hông nhấc lên trên hai chân sau gần thẳng, vai ngay trên hông; `apDung` đặt bàn chân sau dưới hông và
// đầu lên trên vai. Lúc đứng, hai chân trước là TAY: treo từ vai theo góc `tnGoc` / `txGoc` (0 = buông xuống, 90 = chìa ra trước, 180 = giơ
// thẳng lên), `tnCo67` / `txCo67` co khuỷu (tầm với 0,8 − co của cả chân). Ôm mặt: bàn chân gần vẽ đè lên mặt (`gp`, như `groomFace`).
// Các động tác cử chỉ tự đứng lên nếu đang bốn chân, xong thì về thế lúc đầu.

import { DAT, clamp, mix } from './shared.js';

const RISE67 = 0.6;            // giây dựng người lên / hạ xuống
const STEP67 = 0.34;           // giây một bước đi hai chân
const STRIDE67 = 26;           // đơn vị khung một bước

export default (RigThu) => {
  mix(RigThu, class {
    // Dáng ĐỨNG HAI CHÂN: hông trên hai chân sau gần thẳng (90 % chiều dài), vai thẳng trên hông (lệch tới trước 6 đơn vị), thân dài như lúc đứng.
    _upright67(s) {
      const nv = this.nv, C = nv.chanS, foot = DAT - C.rong * 0.36;
      const H = { x: nv.H0.x + 34 + s.sauX, y: foot - (C.a + C.b) * 0.96 + s.sauY };
      const len = Math.hypot(nv.S0.x - nv.H0.x, nv.S0.y - nv.H0.y);
      return { H, S: { x: H.x + 6 + s.truocX, y: H.y - len * 0.95 + s.truocY } };
    }

    // Dựng lên (nếu đang bốn chân): trả về thời điểm đã đứng. Ngồi thì đứng dậy luôn trong cùng nhịp.
    _rise67(t, at) {
      const s = this.s;
      if (s.up67 > 0.99 && !s.ngoi && !s.nam) return at;
      t.to(s, { sauY: 6, truocY: 6, duration: 0.18, ease: 'power1.in' }, at);                 // nhún xuống lấy đà
      t.to(s, { up67: 1, ngoi: 0, nam: 0, sauY: 0, truocY: 0, duoi: -30, duration: RISE67, ease: 'back.out(1.3)' }, at + 0.18);
      return at + 0.18 + RISE67;
    }

    /**
     * ĐỨNG HAI CHÂN (mèo): nhún, dựng thẳng người trên hai chân sau, hai tay buông, đuôi chấm đất — và GIỮ dáng ấy (như `sitDown`) cho các động tác
     * sau (`pawPoint`, `crossArms`, `facepalm`, `pawTalk`, `walkUpright`); `dropToFours` (hay `standUp`, `sitDown`) về bốn chân. `hold` giây đứng yên
     * sau khi dựng (0…4).
     */
    standUpright(hold = 0.4) {
      this._only('standUpright', ['cat']);
      const t = this.tl(), s = this.s;
      let at = this._rise67(t, 0);
      t.to(s, { dau: -4, nhinY: -0.3, taiL: 0.2, taiR: 0.2, duration: 0.3, ease: 'sine.out' }, at - 0.2);
      at += clamp(+hold || 0, 0, 4);
      this._khep(t, 0.3, at, { up67: 1, ngoi: 0, nam: 0, duoi: -30 });
      return t;
    }

    /** VỀ BỐN CHÂN (mèo): hạ người xuống, hai chân trước chạm sàn. Đang bốn chân thì chỉ đứng yên một nhịp. */
    dropToFours() {
      this._only('dropToFours', ['cat']);
      const t = this.tl(), s = this.s;
      if (s.up67 > 0.01) t.to(s, { up67: 0, duration: RISE67, ease: 'power2.inOut' }, 0);
      this._khep(t, 0.3, s.up67 > 0.01 ? RISE67 : 0.3, { up67: 0 });
      return t;
    }

    /**
     * ĐI HAI CHÂN (mèo): đứng lên nếu chưa đứng, đi `distance` đơn vị khung về phía đang quay mặt (âm = lùi lại phía sau, 0…±600) — hai chân sau
     * bước luân phiên, người nhún theo bước, hai tay đánh ngược chân, đuôi lắc. Xong vẫn đứng (thế lúc đầu: bốn chân thì hạ xuống).
     */
    walkUpright(distance = 200) {
      this._only('walkUpright', ['cat']);
      const t = this.tl(), s = this.s, x0 = s.x, dir = s.huong < 0 ? -1 : 1, far = clamp(+distance || 0, -600, 600);
      let at = this._rise67(t, 0);
      const n = Math.max(2, Math.round(Math.abs(far) / STRIDE67)), back = far < 0 ? -1 : 1, A = 11 * back;
      t.to(s, { x: x0 + dir * far, duration: n * STEP67, ease: 'none' }, at);
      for (let i = 0; i < n; i++) {
        const a = at + i * STEP67, odd = i % 2;
        // chân bước nhấc lên đưa tới, chân trụ lùi về; người nhô lên giữa bước
        t.to(s, { ...(odd ? { sxX: A, sxY: 7, snX: -A, snY: 0 } : { snX: A, snY: 7, sxX: -A, sxY: 0 }), duration: STEP67 * 0.5, ease: 'sine.out' }, a);
        t.to(s, { ...(odd ? { sxY: 0 } : { snY: 0 }), duration: STEP67 * 0.5, ease: 'sine.in' }, a + STEP67 * 0.5);
        t.to(s, { sauY: -3, duration: STEP67 * 0.5, ease: 'sine.out' }, a).to(s, { sauY: 0, duration: STEP67 * 0.5, ease: 'sine.in' }, a + STEP67 * 0.5);
        t.to(s, { tnGoc: odd ? 26 : -14, txGoc: odd ? -14 : 26, duoi: odd ? -22 : -38, duration: STEP67, ease: 'sine.inOut' }, a);
      }
      at += n * STEP67;
      t.to(s, { snX: 0, sxX: 0, snY: 0, sxY: 0, tnGoc: 0, txGoc: 0, duration: 0.2 }, at);
      this._khep(t, 0.3, at + 0.15, { x: x0 + dir * far });
      return t;
    }

    /**
     * CHỈ TAY (mèo): đứng lên nếu chưa đứng, giơ thẳng chân trước gần về phía trước (hơi chếch lên), mắt nhìn theo, giữ `hold` giây (0,6…4) rồi hạ.
     */
    pawPoint(hold = 1.2) {
      this._only('pawPoint', ['cat']);
      const t = this.tl(), s = this.s;
      let at = this._rise67(t, 0);
      t.to(s, { tnGoc: 102, tnCo67: -0.15, dau: -5, nhinX: 1.2, nhinY: -0.3, taiL: 0.5, taiR: 0.5, mieng: 0.25, duration: 0.3, ease: 'back.out(2)' }, at);
      t.to(s, { tnGoc: 96, duration: 0.15, ease: 'sine.inOut' }, at + 0.35).to(s, { tnGoc: 102, mieng: 0, duration: 0.15, ease: 'sine.inOut' }, at + 0.5);
      at += 0.3 + clamp(+hold || 1.2, 0.6, 4);
      t.to(s, { tnGoc: 0, tnCo67: 0, nhinX: 0, duration: 0.3, ease: 'power2.inOut' }, at);
      this._khep(t, 0.3, at + 0.25);
      return t;
    }

    /**
     * KHOANH TAY (mèo): đứng lên nếu chưa đứng, hai chân trước co lại bắt chéo trước ngực, cằm hếch lên, mắt lim dim kênh kiệu, đuôi quất qua lại;
     * giữ `hold` giây (0,8…6).
     */
    crossArms(hold = 1.6) {
      this._only('crossArms', ['cat']);
      const t = this.tl(), s = this.s, h = clamp(+hold || 1.6, 0.8, 6);
      let at = this._rise67(t, 0);
      t.to(s, { tnGoc: 44, txGoc: 40, tnCo67: 0.47, txCo67: 0.45, dau: -8, dauY: -2, matY: 0.45, nhinY: -0.2, taiL: 0.3, taiR: 0.3, cuoi: 0.2, duration: 0.35, ease: 'power2.out' }, at);
      at += 0.35;
      this._vay(t, at, Math.max(2, Math.round(h / 0.4)), 14, 0.4, -30);
      at += h;
      t.to(s, { tnGoc: 0, txGoc: 0, tnCo67: 0, txCo67: 0, duration: 0.3, ease: 'power2.inOut' }, at);
      this._khep(t, 0.3, at + 0.25);
      return t;
    }

    /**
     * ÔM MẶT (mèo, "facepalm"): đứng lên nếu chưa đứng, cúi đầu, một chân trước đưa lên úp lên mặt (bàn chân vẽ đè lên mặt), tai cụp, lắc đầu
     * chậm; giữ `hold` giây (0,8…4) rồi bỏ tay xuống, thở dài.
     */
    facepalm(hold = 1.4) {
      this._only('facepalm', ['cat']);
      const t = this.tl(), s = this.s, h = clamp(+hold || 1.4, 0.8, 4);
      let at = this._rise67(t, 0);
      t.to(s, { tnGoc: 168, tnCo67: 0.26, dau: 12, dauY: 6, taiL: -0.6, taiR: -0.6, matY: 0.9, duration: 0.35, ease: 'power2.out' }, at);
      t.set(s, { gp: 1 }, at + 0.25);
      at += 0.35;
      for (let i = 0; i < Math.max(2, Math.round(h / 0.5)); i++) t.to(s, { dau: i % 2 ? 9 : 15, duration: 0.25, ease: 'sine.inOut' }, at + i * 0.5).to(s, { dau: 12, duration: 0.25, ease: 'sine.inOut' }, at + i * 0.5 + 0.25);
      at += h;
      t.set(s, { gp: 0 }, at + 0.1);
      t.to(s, { tnGoc: 0, tnCo67: 0, dau: 0, dauY: 0, matY: 0.3, sauY: 2, duration: 0.35, ease: 'power2.inOut' }, at);
      t.to(s, { sauY: 0, matY: 0, duration: 0.3, ease: 'sine.inOut' }, at + 0.4);
      this._khep(t, 0.3, at + 0.6);
      return t;
    }

    /**
     * NÓI KÈM CỬ CHỈ (mèo): đứng lên nếu chưa đứng, miệng mấp máy như đang nói, chân trước gần vung lên ngửa ra theo nhịp câu nói, đầu gật nhẹ,
     * `hold` giây (0,8…8). (Chưa có tiếng — lời thoại vẫn do người dẫn hay người nói.)
     */
    pawTalk(hold = 2) {
      this._only('pawTalk', ['cat']);
      const t = this.tl(), s = this.s, h = clamp(+hold || 2, 0.8, 8);
      let at = this._rise67(t, 0);
      const beat = 0.14, n = Math.floor(h / beat);
      for (let i = 0; i < n; i++) t.to(s, { mieng: i % 2 ? 0.08 : 0.3 + 0.2 * ((i * 7) % 3) / 2, duration: beat, ease: 'sine.inOut' }, at + i * beat);
      const g = [[70, 0.25, -4], [40, 0.15, 3], [85, 0.3, -2], [55, 0.2, 4]];
      const k = Math.max(2, Math.round(h / 0.5));
      for (let i = 0; i < k; i++) { const [goc, co, d] = g[i % 4]; t.to(s, { tnGoc: goc, tnCo67: co, txGoc: goc * 0.4, dau: d, duration: h / k, ease: 'sine.inOut' }, at + i * (h / k)); }
      at += h;
      t.to(s, { mieng: 0, tnGoc: 0, txGoc: 0, tnCo67: 0, dau: 0, duration: 0.3, ease: 'power2.inOut' }, at);
      this._khep(t, 0.3, at + 0.25);
      return t;
    }

    // Số đo cho tools/check.html, acting_check: đang đứng hai chân bao nhiêu, vai cao hơn hông bao nhiêu (đơn vị khung), tay ở đâu.
    upright67Probe() {
      const { H, S } = this._khung(), e = this.el, s = this.s, r3 = (x) => +(+x || 0).toFixed(3);
      return { up: r3(s.up67), rise: r3(H.y - S.y), lean: r3(S.x - H.x), hip: { x: r3(H.x), y: r3(H.y) }, shoulder: { x: r3(S.x), y: r3(S.y) },
               arm: r3(s.tnGoc), fold: r3(s.tnCo67), palm: !!(e.gPaw && e.gPaw.style.display !== 'none'), x: r3(s.x), facing: s.huong < 0 ? -1 : 1,
               head: e.dau, paw: e.tnBan, body: e.thanE, face: e.gBan };
    }
  });
  RigThu.DONG_TAC.cat.push('standUpright', 'dropToFours', 'walkUpright', 'pawPoint', 'crossArms', 'facepalm', 'pawTalk');
  Object.assign(RigThu.TEN_DONG_TAC, { standUpright: 'Đứng hai chân', dropToFours: 'Về bốn chân', walkUpright: 'Đi hai chân', pawPoint: 'Chỉ tay', crossArms: 'Khoanh tay', facepalm: 'Ôm mặt', pawTalk: 'Nói kèm cử chỉ' });
};
