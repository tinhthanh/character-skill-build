// runtime/pet/cuddle52.js — đợt 52 A: the pet's side of being HELD in the arms — a compact "cuddle" bundle against the holder's chest
// (`carry` and every action built on it). The person's side (size, place, layers) is runtime/person/cuddle52.js.
// Methods of `RigThu`, installed by runtime/rig-thu.js: `this` is the rig, `RigThu` its class.
//
// ĐỢT 52 A — DÁNG ÔM GỌN. Trước đây con vật được bế nằm NGANG sau cẳng tay (dáng `HELD`): mông và đuôi chĩa hẳn ra một bên —
// chó to / corgi thò ra quá nửa khung, mèo để lại cái đuôi dài. Giờ thân GẬP lại thành một bọc tròn trước ngực: vai (ngực con vật)
// ngay trên cẳng tay người bế, hông thu xuống SAU vai một chút (thân dựng chéo), hai chân trước thõng qua cẳng tay, hai chân sau co
// dưới bụng, đuôi quặp xuống / vòng ra trước dưới thân, đầu ngẩng nhìn ra. Mọi số đo theo hình thể của giống (`nv`): corgi mình dài
// cũng gập vừa bề ngang ấy. Con vật vẫn tự diễn (vẫy đuôi, vùng vẫy, liếm): phần lớn các khoá CỘNG vào trạng thái của nó.
// Chỉ có hiệu lực khi hình nó nằm trong SVG người bế (`_view` của rig-thu.js) — con vật dưới sàn y như trước.

import { DAT, clamp, mix } from './shared.js';

export default (RigThu) => mix(RigThu, class {
  // Số của dáng ôm, theo chiều dài thân L = vai − hông lúc đứng (đơn vị khung 400 × 330 của con vật):
  //   lift  vai nhấc lên bấy nhiêu đơn vị; fwd: vai lùi về sau L × fwd (ngực về giữa bọc);
  //   back / drop  hông nằm sau vai L × back, thấp hơn L × drop (thân dựng chéo ≈ 50°, ngắn lại — gập);
  //   sink  đầu hạ xuống bấy nhiêu đơn vị (cằm tựa lên ngực, không vươn cổ); paw: góc thõng của chân trước (độ, dương = ra trước);
  //   tuck  bàn chân sau co tới trước hông L × tuck, cao hơn hông `tuckY`; tail / tailCurl: góc và độ cuộn của đuôi (tuyệt đối).
  static CUDDLE52 = { lift: 6, fwd: 0.18, back: 0.04, drop: 0.2, sink: 12, paw: 22, tuck: 0.3, tuckY: 2, tail: -150, tailCurl: 1.1, ears: 2.2, earWide: 1.12, crown: 1.4, wide: 1.32 };
  // wide: bọc ít nhất bấy nhiêu × bề ngang đầu (xem dưới).
  // ears: thỏ — hai tai NGẢ RA SAU lưng (`taiL` −ears, `taiR` +ears: cùng xoay về phía đuôi), như thỏ được ôm nằm yên; earWide: tai (chó tai cụp
  // hai bên má) làm đầu rộng hơn hình tròn bấy nhiêu lần; crown: thỏ — đỉnh hai tai ngả còn cao hơn tâm đầu bấy nhiêu lần bán kính
  // (người bế đặt cả đỉnh tai dưới cằm mình, không chỉ đỉnh đầu).
  // CHÓ TO không bế ôm như mèo (đợt 52 A): `carry` từ chối, gợi ý quỳ xuống vuốt ve. Hai giống to có sẵn, cộng mọi con có cỡ thân
  // (dài thân + bề dày + chiều cao chân, sau các núm hình dáng) lớn hơn `CUDDLE_BULK52` × cỡ của chó cún vàng.
  static TOO_BIG52 = ['husky', 'black_dog', 'golden'];      // đợt 53: + golden
  static CUDDLE_BULK52 = 1.3;

  // Khoá nào lấy TUYỆT ĐỐI (thay cho trạng thái của nó — dáng nằm `LIE` ghi chính các khoá này) và khoá nào CỘNG thêm (vùng vẫy
  // xoay thân `truocX` / `sauX`, đạp chân `snY` / `tnGoc`, vẫy đuôi `duoi` vẫn hiện trong tay).
  static CUDDLE_ABS52 = ['truocY', 'sauY', 'tnX', 'txX', 'snX', 'sxX'];

  /**
   * Dáng ôm của giống này (tính một lần cho mỗi hình thể): `keys` — các khoá trạng thái; `head` tâm và bán kính đầu, `grip` ngực
   * (chỗ hai tay đỡ), `box` khung bọc — đều trong khung của con vật, hướng mặt sang phải, chưa lật / co.
   */
  _cuddle52() {
    const nv = this.nv;
    if (this._cuddleOf52 === nv && this._cuddleCache52) return this._cuddleCache52;
    const P = RigThu.CUDDLE52, L = nv.S0.x - nv.H0.x, day = nv.dayThan, C = nv.chanS, T = nv.chanT, D = nv.duoi, dd = nv.dau, hs = nv.headScale || 1;
    const S = { x: nv.S0.x - L * P.fwd, y: nv.S0.y - P.lift }, H = { x: S.x - L * P.back, y: S.y + L * P.drop };
    // Bọc hẹp hơn `wide` × bề ngang đầu (mèo: thân mảnh) thì hông lùi thêm cho bọc tròn đầy — không thì con mèo chỉ là cái đầu trên một que.
    const dd0 = nv.dau, hs0 = nv.headScale || 1, fat0 = Math.max(nv.chanS.dui || nv.dayThan, nv.dayThan);
    const left0 = Math.min(H.x - fat0 - 2, S.x - nv.dayThan, S.x + dd0.dx - dd0.r * hs0 * P.earWide), right0 = S.x + dd0.dx + dd0.r * hs0 * P.earWide;
    H.x -= Math.max(0, P.wide * 2 * dd0.r * hs0 - (right0 - left0));
    const foot = { x: H.x + L * P.tuck, y: H.y - P.tuckY }, xSau = nv.H0.x - 3;
    const keys = {
      truocX: S.x - nv.S0.x, truocY: S.y - nv.S0.y, sauX: H.x - nv.H0.x, sauY: H.y - nv.H0.y,
      tnNhac: 1, txNhac: 1, tnGoc: P.paw, txGoc: P.paw - 14, tnX: 0, txX: 0,
      snX: foot.x - xSau, sxX: foot.x + 6 - (xSau + 10), snY: DAT - C.rong * 0.36 - foot.y, sxY: DAT - C.rong * 0.36 - foot.y + 3,
      duoi: P.tail - D.goc, duoiCong: P.tailCurl - D.cong, dauY: P.sink,
      // thỏ: hai tai dài dựng đứng thì chọc lên che cằm người bế — ngả ra sau
      ...(nv.loai === 'rabbit' ? { taiL: -P.ears, taiR: P.ears } : {}),
    };
    const head = { x: S.x + dd.dx, y: S.y + dd.dy + P.sink, r: dd.r * hs, top: dd.r * hs * (nv.loai === 'rabbit' ? P.crown : 1) };
    const fat = Math.max(C.dui || day, day);
    const box = { x0: Math.min(H.x - fat - 2, S.x - day, head.x - head.r * P.earWide), x1: Math.max(head.x + head.r * P.earWide, S.x + day + T.rong), y0: head.y - head.r, y1: Math.max(H.y + day, foot.y + C.rong) };
    this._cuddleOf52 = nv;
    return (this._cuddleCache52 = { keys, head, grip: { x: S.x, y: S.y + 4 }, box });
  }

  /**
   * Dáng ôm ở hướng / cỡ hiện tại của con vật, trong khung 400 × 330 của nó (đã lật theo `huong`, co theo `co`): tâm đầu `head`
   * (+ bán kính `r`), ngực `grip`, khung bọc `box` { x0, x1, y0, y1 }. Người bế đặt khung SVG con vật theo các điểm này.
   */
  cuddlePose52() {
    const c = this._cuddle52(), s = this.s, co = s.co || 1;
    const flip = (s.huong < 0 ? -1 : 1) * (RigThu.FLIP_MIN + (1 - RigThu.FLIP_MIN) * Math.min(1, Math.abs(s.huong)));
    const X = (x) => 200 + (x - 200) * co * flip, Y = (y) => DAT + (y - DAT) * co;
    const xa = X(c.box.x0), xb = X(c.box.x1);
    return { head: { x: X(c.head.x), y: Y(c.head.y), r: c.head.r * co, top: c.head.top * co }, grip: { x: X(c.grip.x), y: Y(c.grip.y) },
             box: { x0: Math.min(xa, xb), x1: Math.max(xa, xb), y0: Y(c.box.y0), y1: Y(c.box.y1) }, co };
  }

  // Trạng thái lúc ĐANG ĐƯỢC BẾ (gọi từ `_view` của rig-thu.js): dáng đứng chuyển dần sang dáng ôm theo `k` (= `heldBlend`).
  _cuddleView52(o, key, k) {
    if (key === 'ngoi') return o.ngoi * (1 - k);
    const keys = this._cuddle52().keys;
    if (!(key in keys)) return o[key];
    if (RigThu.CUDDLE_ABS52.includes(key)) return o[key] + (keys[key] - o[key]) * k;
    if (key === 'tnNhac' || key === 'txNhac') return clamp(o[key] + keys[key] * k, 0, 1);
    return o[key] + keys[key] * k;
  }

  /** Giống / hình thể này QUÁ TO để bế ôm trước ngực: trả về lời giải thích (tiếng Anh), không thì null. */
  tooBigToCarry52() {
    const nv = this.nv, dog = RigThu.LOAI.dog, bulk = (n) => (n.S0.x - n.H0.x + 2 * n.dayThan) * (DAT - Math.min(n.H0.y, n.S0.y));
    const id = Object.keys(RigThu.LOAI).find((key) => RigThu.LOAI[key] === this.base);
    if (RigThu.TOO_BIG52.includes(id)) return `a ${id.replace('_', ' ')} is too big to hold in the arms`;
    const k = bulk(nv) / bulk(dog);
    return k > RigThu.CUDDLE_BULK52 ? `this pet is too big to hold in the arms (${k.toFixed(2)} × the size of a dog; the limit is ${RigThu.CUDDLE_BULK52})` : null;
  }
});
