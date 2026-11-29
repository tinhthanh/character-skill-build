// runtime/person/cuddle52.js — đợt 52 A: the holder's side of the compact "cuddle" hold — how big a carried pet is drawn and where
// (against the chest, the head under the chin), and the refusal for big dogs. The pet's pose is runtime/pet/cuddle52.js.
// Methods of `RigSVG`, installed by runtime/rig-svg.js: `this` is the rig, `RigSVG` its class.
//
// ĐỢT 52 A — CỠ THEO NGƯỜI BẾ. Trước đây con vật trong tay có cỡ của chính nó (khung host × `CARRY_ZOOM`): cảnh đặt con mèo nhỏ thì
// trong tay nó là cái nhãn dán trên ngực, đặt con chó to thì nó che cằm người bế. Giờ cỡ trong tay tính từ NGƯỜI BẾ:
//   • đầu con vật rộng `CUDDLE_HEAD52` × bề ngang đầu người bế (mặt chibi to: một nửa là vừa, như ảnh bế mèo ngoài đời);
//   • cả bọc (khung dáng ôm của con vật) không rộng quá `CUDDLE_TORSO52` × bề ngang thân trên ở thế ôm (mép ngoài hai bắp tay) — bé
//     trai tay ngắn thì con vật nhỏ lại theo.
// Chỗ đặt: TÂM ĐẦU con vật ở giữa ngực, ngay dưới cằm (cách cằm `CUDDLE_GAP52` × bề ngang đầu người) — không che miệng, cằm. Lúc
// nhấc lên / đặt xuống, cỡ đi dần từ cỡ của nó dưới sàn tới cỡ trong tay theo `omRise` (không nhảy cỡ).

import { CHOT_VAI, DAI, CRADLE, RAD, mix } from './shared.js';

export default (RigSVG) => mix(RigSVG, class {
  static CUDDLE_HEAD52 = 0.5;     // bề ngang đầu con vật / bề ngang đầu người bế
  static CUDDLE_TORSO52 = 0.88;   // bề ngang bọc tối đa / bề ngang thân trên ở thế ôm
  static CUDDLE_GAP52 = 0.03;     // khoảng hở dưới cằm, theo bề ngang đầu người
  static CUDDLE_ROOM52 = 0.36;    // cổ tay ở thế ôm thấp hơn cằm ít nhất bấy nhiêu × bề ngang đầu người (đủ chỗ cho đầu con vật)
  static CUDDLE_CHIN52 = 0.4;     // phần đầu con vật phải nằm trên cổ tay: từ đỉnh tới dưới tâm đầu bấy nhiêu lần bán kính (mõm)

  // Bề ngang THÂN TRÊN ở thế ôm (hệ `than`, hông ở gốc): mép ngoài hai bắp tay — vai (`CHOT_VAI`), bắp tay xoè `CRADLE[0]` độ, cộng
  // nửa bề dày tay áo. Tính từ hình thể, không đo hình vẽ (mỗi khung như nhau, tua tới đâu cũng vậy).
  _torso52() {
    const nv = this.nv;
    return 2 * (CHOT_VAI.x + Math.sin(Math.abs(CRADLE[0]) * RAD) * DAI.canhTay * (nv.daiCanhTay || 1) + 24 * (nv.dayTay || 1));
  }

  // GÓC HAI TAY ở thế ôm [bắp tay, cẳng tay] (tay trái; tay phải đối xứng). Người lớn: `CRADLE`. Người tay NGẮN so với đầu (bé trai —
  // đầu chibi to, cánh tay ngắn) thì cổ tay ở `CRADLE` cao quá, chỉ cách cằm một khúc ngắn hơn cái đầu con vật: giải IK hai đốt cho cổ tay
  // hạ xuống tới `CUDDLE_ROOM52` × bề ngang đầu người dưới cằm (cùng bề ngang như `CRADLE`, hai bàn tay vẫn gặp nhau trước bụng).
  _cradle52() {
    const nv = this.nv;
    if (this._cradleOf52 === nv) return this._cradleCache52;
    const l1 = DAI.canhTay * (nv.daiCanhTay || 1), l2 = DAI.cangTay * (nv.daiCangTay || 1), P = { x: -CHOT_VAI.x, y: CHOT_VAI.y };
    const at = (a, b) => ({ x: P.x - l1 * Math.sin(a * RAD) - l2 * Math.sin((a + b) * RAD), y: P.y + l1 * Math.cos(a * RAD) + l2 * Math.cos((a + b) * RAD) });
    const base = at(CRADLE[0], CRADLE[1]), want = -103 + nv.dauLech + 2 * nv.coDau + RigSVG.CUDDLE_ROOM52 * 128 * nv.coDau;
    let out = [CRADLE[0], CRADLE[1]];
    if (base.y < want - 0.5) {
      const T = { x: base.x, y: want }, dx = T.x - P.x, dy = T.y - P.y, d = Math.min(Math.hypot(dx, dy), l1 + l2 - 0.5);
      const phi = Math.atan2(-dx, dy) / RAD, al = Math.acos(Math.min(1, (l1 * l1 + d * d - l2 * l2) / (2 * l1 * d))) / RAD, be = Math.acos(Math.min(1, (l2 * l2 + d * d - l1 * l1) / (2 * l2 * d))) / RAD;
      out = [phi + al, -(al + be)];
    }
    this._cradleOf52 = nv;
    return (this._cradleCache52 = out);
  }

  // Cao độ CỔ TAY ở thế ôm (hệ `than`): vai (`CHOT_VAI`) + bắp tay + cẳng tay ở góc `_cradle52` (như `apDung`).
  _wrist52() {
    const nv = this.nv, [c0, c1] = this._cradle52(), a = c0 * RAD, b = (c0 + c1) * RAD;
    return CHOT_VAI.y + DAI.canhTay * (nv.daiCanhTay || 1) * Math.cos(a) + DAI.cangTay * (nv.daiCangTay || 1) * Math.cos(b);
  }

  /**
   * Dáng ôm của con vật `pet` trong tay người này, ở khung đang vẽ, hệ SVG gốc của người: `u` — đơn vị gốc trên một đơn vị khung con
   * vật; `head` — chỗ tâm đầu nó; `chin` — cằm người bế; `pose` — dáng ôm của nó (`cuddlePose52`). `fromThan`: hệ `than` → hệ gốc.
   */
  _cuddleFit52(pet, fromThan) {
    if (!pet || typeof pet.cuddlePose52 !== 'function') return null;
    const nv = this.nv, pose = pet.cuddlePose52(), k = Math.hypot(fromThan.a, fromThan.b) || 1;
    const headW = 2 * 64 * nv.coDau * k, torso = this._torso52() * k, boxW = Math.max(1, (pose.box.x1 - pose.box.x0) / pose.co);
    // Cằm: đáy mặt (đầu vẽ trong hệ `than` ở (0, −103 + dauLech), mặt tròn bán kính 64 tâm −62, co theo `coDau`) — không theo
    // gật đầu (`dauY`): con vật không nhấp nhô theo mỗi cái gật.
    const chinY = -103 + nv.dauLech + 2 * nv.coDau, chin = new DOMPoint(0, chinY).matrixTransform(fromThan);
    // Chỗ trống giữa cằm và hai cổ tay ở thế ôm (`_wrist52`): đầu con vật (từ đỉnh tới gần cằm nó) phải lọt vào đó — bàn tay ôm ở ngực
    // con vật, không đè lên mõm. Người tay ngắn / cổ tay cao (bé trai) thì con vật nhỏ lại theo.
    const room = (this._wrist52() - chinY) * k - RigSVG.CUDDLE_GAP52 * headW;
    const u = Math.min(RigSVG.CUDDLE_HEAD52 * headW / (2 * pose.head.r / pose.co), RigSVG.CUDDLE_TORSO52 * torso / boxW,
                       room / ((pose.head.top + RigSVG.CUDDLE_CHIN52 * pose.head.r) / pose.co));
    const head = { x: chin.x, y: chin.y + RigSVG.CUDDLE_GAP52 * headW + pose.head.top * u };
    // Bề ngang: giữa ngực là điểm giữa TÂM ĐẦU và giữa KHUNG BỌC — canh theo đầu thì thân (sau vai) lệch hẳn về phía đuôi.
    const anchorX = (pose.head.x + (pose.box.x0 + pose.box.x1) / 2) / 2;
    return { u, head, chin, pose, anchorX };
  }

  // Cỡ con vật (đơn vị gốc / đơn vị khung nó) khi người này ôm nó ở khung đang vẽ — người nhận (`takePet`) bắt đầu từ cỡ ấy.
  _cuddleU52(pet) {
    const e = this.el;
    if (!e || !e.tren || !this.svg.getScreenCTM || !e.tren.getScreenCTM()) return null;
    const toRoot = this.svg.getScreenCTM().inverse().multiply(e.tren.getScreenCTM()), lift = e.tren.transform.baseVal.consolidate();
    const fit = this._cuddleFit52(pet, toRoot.multiply(lift ? lift.matrix.inverse() : new DOMMatrix()));
    return fit && fit.u;
  }

  // CHÓ TO (đợt 52 A): bế ôm như mèo trông không thật — từ chối, gợi ý quỳ xuống vuốt ve. Dùng cho mọi đường bế (`carry` và các
  // động tác dựng trên nó, bế ra khỏi chuồng).
  _refuseBig52(pet, what = 'carry') {
    const why = pet && typeof pet.tooBigToCarry52 === 'function' ? pet.tooBigToCarry52() : null;
    if (why) throw new Error(`[character] ${what}: ${why} — kneel down next to it and stroke it instead (["kneel"], then ["stroke", pet]), or let it walk (walkOnLeash)`);
  }

  /**
   * SỐ ĐO thế ôm (đợt 52 A, cho tools/acting_check.py qua `set.careProbe()`) — px trên màn hình (client): bề ngang đầu người `headW`, cằm
   * `chinY`, mép ngoài hai bắp tay ở thế ôm `torso` { x0, x1 }; đang bế: đầu con vật (hình tròn) `petHead` { x, y, r }, khung bọc
   * (thân + đầu, không tính đuôi) `bundle` { x0, y0, x1, y1 }, lớp phụ kiện vắt vai có nằm SAU con vật không (`accBehind`).
   */
  cuddle52Probe() {
    const e = this.el, s = this.s, c = this._carriedNow ? this._carriedNow() : null;
    if (!e || !e.than || !e.than.getScreenCTM()) return null;
    const M = e.than.getScreenCTM(), k = Math.hypot(M.a, M.b), nv = this.nv, pt = (x, y) => new DOMPoint(x, y).matrixTransform(M);
    const chin = pt(0, -103 + nv.dauLech + 2 * nv.coDau), mid = pt(0, -62), half = this._torso52() / 2 * k;
    const out = { headW: 2 * 64 * nv.coDau * k, chinY: chin.y, torso: { x0: mid.x - half, x1: mid.x + half }, wristY: pt(0, this._wrist52()).y, held: false };
    const pet = c && c.pet;
    if (!(s.om >= 0.5 && pet && pet.svg && pet.svg.parentNode === e.om)) return out;
    const P = pet.cuddlePose52(), m = pet.svg.getScreenCTM(), q = new DOMPoint(P.head.x, P.head.y).matrixTransform(m), r = P.head.r * Math.hypot(m.a, m.b);
    // Đầu: hình tròn của nó nới `earWide` (tai cụp hai bên má) — không tính hai tai thỏ ngả ra sau (như không tính đuôi).
    const ear = (pet.constructor.CUDDLE52 && pet.constructor.CUDDLE52.earWide) || 1.12;
    const parts = [pet.el.thanE, pet.el.mong, pet.el.nguc].filter(Boolean).map((el) => el.getBoundingClientRect()).filter((b) => b.width || b.height)
      .concat([{ left: q.x - r * ear, right: q.x + r * ear, top: q.y - r, bottom: q.y + r }]);
    const kids = [...e.tren.children];
    return Object.assign(out, { held: true, rise: s.omRise || 0, petHead: { x: q.x, y: q.y, r }, petTop: pet.el.dau.getBoundingClientRect().top,
      bundle: { x0: Math.min(...parts.map((b) => b.left)), y0: Math.min(...parts.map((b) => b.top)), x1: Math.max(...parts.map((b) => b.right)), y1: Math.max(...parts.map((b) => b.bottom)) },
      accBehind: kids.indexOf(e.phuKienTren) < kids.indexOf(e.om) });
  }

  // ĐÁY BỌC con vật đang ôm (hệ SVG gốc của người, như `shotBox`) — góc trung ngang ngực phải lấy cả nó (thân con vật gập dưới đầu nó, thấp hơn
  // hông người tay ngắn). Không bế: −∞.
  _cuddleBottom52() {
    const c = this._carriedNow ? this._carriedNow() : null, pet = c && c.pet;
    if (!(this.s.om >= 0.5 && pet && pet.svg && this.el && pet.svg.parentNode === this.el.om && typeof pet.cuddlePose52 === 'function')) return -Infinity;
    const y = +pet.svg.getAttribute('y'), w = +pet.svg.getAttribute('width'), vb = pet.svg.viewBox && pet.svg.viewBox.baseVal, u = w / ((vb && vb.width) || 400);
    return Number.isFinite(y) && Number.isFinite(u) ? y + pet.cuddlePose52().box.y1 * u : -Infinity;
  }
});
