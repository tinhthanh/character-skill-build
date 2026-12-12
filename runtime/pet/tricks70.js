// runtime/pet/tricks70.js — đợt 70: dog tricks — play dead (`playDead`), balance a treat on the nose and catch it (`balanceTreat`), the zoomies
// (`dashAround`), steal food off a plate and look guilty (`stealFood`), walk on the hind legs (`walkOnHindLegs`).
// Methods of `RigThu`, installed by runtime/rig-thu.js: `this` is the rig, `RigThu` its class.
//
// ĐỢT 70 — TRÒ CỦA CHÓ (chỉ chó). Đạo cụ (cái bánh trên mũi, đĩa đùi gà) do con chó tự vẽ, chỉ dựng khi dùng (lớp `data-tricks70`): bánh và đùi gà
// trong miệng ở nhóm ĐẦU (theo đầu), đĩa trên sàn trước `goc` (dưới thân). Đi hai chân dùng thế đứng `up67` của đợt 67 (chó cũng dựng được), nhưng
// không giữ: xong là về bốn chân. Chạy điên (`dashAround`) chạy đi rồi chạy về đúng chỗ cũ, quay đúng hướng cũ.

import { DAT, clamp, mix } from './shared.js';

const STEP70 = 0.3;            // giây một bước đi hai chân
const STRIDE70 = 22;           // đơn vị khung một bước
const RUN70 = 0.2;             // giây một sải chạy (chu kỳ bốn chân)
const DASH70 = 220;            // đơn vị khung một lượt chạy

// Bánh quy hình khúc xương (đơn vị nhóm đầu), tâm ở giữa.
const biscuit = () => `<path d="M -10 -2.6 a 3.4 3.4 0 1 1 2.6 -3.4 h 14.8 a 3.4 3.4 0 1 1 2.6 3.4 v 5.2 a 3.4 3.4 0 1 1 -2.6 3.4 h -14.8 a 3.4 3.4 0 1 1 -2.6 -3.4 z"
  fill="#d9a35c" stroke="#7a4f1f" stroke-width="1.3" stroke-linejoin="round"/><circle cx="-3" cy="0" r="0.9" fill="#7a4f1f"/><circle cx="3" cy="-1" r="0.9" fill="#7a4f1f"/>`;
// Đùi gà (thịt nâu, đầu xương trắng); `meat` 0…1 phần thịt còn lại.
const drumstick = () => `<g data-meat70="1"><ellipse cx="-6" cy="0" rx="11" ry="7.5" fill="#c9782f" stroke="#6b3a12" stroke-width="1.3"/>
  <path d="M -12 -3 q 4 -3 9 -2" stroke="#e8a560" stroke-width="1.6" fill="none" stroke-linecap="round"/></g>
  <rect x="4" y="-1.8" width="11" height="3.6" fill="#fbf4e6" stroke="#8d7a5c" stroke-width="1"/>
  <circle cx="16" cy="-2.4" r="2.6" fill="#fbf4e6" stroke="#8d7a5c" stroke-width="1"/><circle cx="16" cy="2.4" r="2.6" fill="#fbf4e6" stroke="#8d7a5c" stroke-width="1"/>`;

export default (RigThu) => {
  mix(RigThu, class {
    _root70(off) {
      const s = this.s, dir = s.huong < 0 ? -1 : 1;
      return 200 + s.x + this.dropX() + dir * (s.co || 1) * off;
    }

    // ── VẼ (gọi trong `apDung`).
    _veTricks70(s) {
      const e = this.el, f = (v) => v.toFixed(2), C = this._t70 || (this._t70 = {});
      const want = (+s.treat70 || 0) > 0.001 || (+s.plate70 || 0) > 0.001 || (+s.food70 || 0) > 0.001;
      if (!C.plate && want && e.goc && e.dau) {
        const my = this.nv.mom.y;
        e.goc.insertAdjacentHTML('beforebegin', `<g data-tricks70="plate" data-in-frame style="display:none">
            <ellipse cx="0" cy="-2" rx="24" ry="6" fill="#ffffff" stroke="#8a9aa6" stroke-width="1.4"/><ellipse cx="0" cy="-2.6" rx="15" ry="3.4" fill="#eef3f6"/>
            <g data-onplate70="1" transform="translate(0 -6) rotate(-8)">${drumstick()}</g></g>`);
        C.plate = e.goc.previousElementSibling; C.onPlate = C.plate.querySelector('[data-onplate70]');
        e.dau.insertAdjacentHTML('beforeend', `<g data-tricks70="head"><g data-treat70="1" style="display:none">${biscuit()}</g>
            <g data-inmouth70="1" style="display:none" transform="translate(6 ${f(my + 9)}) rotate(6) scale(.95)">${drumstick()}</g></g>`);
        C.head = e.dau.lastElementChild; C.treat = C.head.firstElementChild; C.mouth = C.head.lastElementChild;
      }
      if (!C.plate) return;
      const show = (el, on) => { el.style.display = on ? '' : 'none'; return on; };
      const my = this.nv.mom.y, k = this.nv.mom.co || 1;
      // BÁNH: nằm trên sống mũi (`treatY70` < 0: tung lên, đơn vị nhóm đầu; `treatR70` độ xoay).
      if (show(C.treat, (+s.treat70 || 0) > 0.5)) C.treat.setAttribute('transform', `translate(0 ${f(my - 8 * k + (+s.treatY70 || 0))}) rotate(${f(+s.treatR70 || 0)}) scale(1.15)`);
      // ĐĨA: trên sàn trước mõm; đùi gà trên đĩa (`food70` = 1) hay trong miệng (2), `bite70` phần thịt còn lại.
      const plate = clamp(+s.plate70 || 0, 0, 1), food = Math.round(+s.food70 || 0), meat = clamp(+s.bite70 || 0, 0, 1);
      if (show(C.plate, plate > 0.01)) {
        const dir = (+s.dir70 || 1) < 0 ? -1 : 1, co = s.co || 1;
        C.plate.setAttribute('transform', `translate(${f(+s.plateAt70 || 0)} ${f(DAT)}) scale(${f(dir * co * plate * 1.5)} ${f(co * plate * 1.5)})`);
        C.plate.setAttribute('opacity', f(plate));
      }
      show(C.onPlate, food === 1);
      if (show(C.mouth, food === 2)) for (const m of C.mouth.querySelectorAll('[data-meat70]')) m.setAttribute('transform', `translate(${f(-6 * (1 - meat))} 0) scale(${f(0.25 + 0.75 * meat)})`);
    }

    /**
     * GIẢ CHẾT (chó — "pằng!"): giật nảy một cái, lảo đảo, rồi lăn ra nằm ngửa, bốn chân duỗi thẳng cứng đơ chổng lên trời, lưỡi thè, mắt nhắm,
     * đuôi rũ — nằm im `hold` giây (1…5), giữa chừng hé mắt nhìn một cái; rồi bật dậy, vẫy đuôi, sủa một tiếng.
     */
    playDead(hold = 2) {
      this._only('playDead', ['dog']);
      if (!(Number.isFinite(hold) && hold >= 1 && hold <= 5)) throw new Error(`[character] playDead: hold must be 1…5 seconds, got ${JSON.stringify(hold)}`);
      const t = this.tl(), s = this.s;
      let at = this._dung(t, 0);
      // "pằng!": giật nảy, mắt mở to, rồi lảo đảo
      t.to(s, { y: -10, matY: -0.3, taiL: 0.8, taiR: 0.8, mieng: 0.4, duration: 0.12, ease: 'power2.out' }, at).to(s, { y: 0, duration: 0.14, ease: 'power2.in' }, at + 0.12);
      t.to(s, { dauX: -5, sauX: 3, duration: 0.18, ease: 'sine.inOut' }, at + 0.3).to(s, { dauX: 5, sauX: -3, duration: 0.18, ease: 'sine.inOut' }, at + 0.48);
      at += 0.7;
      // lăn ra nằm ngửa, bốn chân duỗi cứng
      const stiff = { tnNhac: 1, txNhac: 1, tnGoc: -4, txGoc: 6, snX: 4, sxX: 10, snY: -20, sxY: -18 };
      t.to(s, { truocY: 12, sauY: 12, dauX: 0, sauX: 0, duration: 0.25, ease: 'power2.in' }, at);
      t.to(s, { lan: 1, ...stiff, dau: -24, dauY: 0, mieng: 0.55, luoi: 1, matY: 1, taiL: -0.8, taiR: -0.8, duoi: -100, duoiCong: 0, duration: 0.35, ease: 'power3.in' }, at + 0.2);
      t.to(s, { y: -5, duration: 0.07, ease: 'power1.out' }, at + 0.55).to(s, { y: 0, duration: 0.1, ease: 'bounce.out' }, at + 0.62);           // phịch
      at += 0.75;
      // hé một mắt nhìn
      const peek = at + hold * 0.55;
      t.to(s, { matY: 0.35, nhinX: 1.6, duration: 0.15, ease: 'power1.out' }, peek).to(s, { matY: 1, nhinX: 0, duration: 0.12, ease: 'power1.in' }, peek + 0.45);
      at += hold;
      // bật dậy, vẫy đuôi, sủa
      t.to(s, { lan: 0, tnNhac: 0, txNhac: 0, tnGoc: 0, txGoc: 0, snX: 0, sxX: 0, snY: 0, sxY: 0, dau: 0, luoi: 0.6, mieng: 0.4, matY: 0, cuoi: 1, taiL: 0.7, taiR: 0.7,
                duration: 0.35, ease: 'back.out(1.6)' }, at);
      t.to(s, { truocY: 0, sauY: 0, y: -12, duration: 0.18, ease: 'power2.out' }, at + 0.2).to(s, { y: 0, duration: 0.15, ease: 'power2.in' }, at + 0.38);
      this._vay(t, at + 0.35, 8, 40, 0.11);
      t.to(s, { mieng: 0.8, duration: 0.08 }, at + 0.7).to(s, { mieng: 0.3, duration: 0.1 }, at + 0.78);
      this._khep(t, 0.35, at + 1.25);
      return t;
    }

    /**
     * GIỮ BÁNH TRÊN MŨI (chó): ngồi thẳng, một cái bánh quy hình khúc xương đặt trên sống mũi; ngồi im phăng phắc `hold` giây (1…5), mắt lé nhìn cái
     * bánh, tai dựng, chỉ chóp đuôi run run — rồi hất mũi: bánh tung lên xoay một vòng, đớp gọn, nhai, vẫy đuôi.
     */
    balanceTreat(hold = 2) {
      this._only('balanceTreat', ['dog']);
      if (!(Number.isFinite(hold) && hold >= 1 && hold <= 5)) throw new Error(`[character] balanceTreat: hold must be 1…5 seconds, got ${JSON.stringify(hold)}`);
      const t = this.tl(), s = this.s, sat = !!s.ngoi;
      if (!sat) t.to(s, { ngoi: 1, duration: 0.35, ease: 'power2.inOut' }, 0);
      t.set(s, { treat70: 1, treatY70: -26, treatR70: 0 }, 0.2);
      t.to(s, { treatY70: 0, duration: 0.25, ease: 'bounce.out' }, 0.2);                                                   // bánh đặt xuống mũi
      t.to(s, { dau: 0, dauY: 0, dauX: 0, nhinX: 0, nhinY: 0.9, dongTu: 0.85, taiL: 0.9, taiR: 0.9, mieng: 0, luoi: 0, cuoi: 0.2, duoi: -20, duration: 0.3, ease: 'power2.out' }, 0.3);
      let at = 0.6;
      const n = Math.max(2, Math.round(hold / 0.3));
      for (let i = 0; i < n; i++) t.to(s, { duoi: i % 2 ? -18 : -24, duration: hold / n, ease: 'sine.inOut' }, at + i * (hold / n));     // chóp đuôi run run
      at += hold;
      // hất mũi: bánh tung lên, xoay, rơi vào miệng đang há
      t.to(s, { dau: -14, dauY: -4, duration: 0.12, ease: 'power2.out' }, at);
      t.to(s, { treatY70: -58, treatR70: 200, duration: 0.3, ease: 'power2.out' }, at + 0.05);
      t.to(s, { nhinY: -0.9, mieng: 0.9, duration: 0.2, ease: 'power2.out' }, at + 0.15);
      t.to(s, { treatY70: 14, treatR70: 360, duration: 0.25, ease: 'power2.in' }, at + 0.35);
      t.to(s, { dau: 4, dauY: 3, duration: 0.2, ease: 'power2.inOut' }, at + 0.4);
      t.set(s, { treat70: 0, treatY70: 0, treatR70: 0 }, at + 0.6);
      t.to(s, { mieng: 0, duration: 0.06 }, at + 0.58);
      for (let i = 0; i < 3; i++) t.to(s, { mieng: 0.3, duration: 0.1, yoyo: true, repeat: 1 }, at + 0.7 + i * 0.22);    // nhai
      t.to(s, { nhinY: 0, dongTu: this.NGHI.dongTu, cuoi: 1, matY: 0.4, taiL: 0.5, taiR: 0.5, duration: 0.25 }, at + 0.7);
      this._vay(t, at + 0.7, 7, 40, 0.11);
      this._khep(t, 0.35, at + 1.5);
      return t;
    }

    /**
     * CHẠY ĐIÊN (chó — "dashAround"): hạ thấp người, tai cụp ra sau, lưỡi thè, rồi phóng hết tốc lực qua lại: chạy một quãng, phanh gấp quay đầu, chạy
     * về quá chỗ cũ, quay lại — `laps` lượt đi về (1…4); xong thở hổn hển, đứng đúng chỗ cũ, quay đúng hướng cũ.
     */
    dashAround(laps = 2) {
      this._only('dashAround', ['dog']);
      if (!(Number.isInteger(laps) && laps >= 1 && laps <= 4)) throw new Error(`[character] dashAround: laps must be 1…4, got ${JSON.stringify(laps)}`);
      const t = this.tl(), s = this.s, x0 = s.x, side = s.huong < 0 ? -1 : 1;
      t.set(s, { home70: x0, face70: side }, 0);          // chỗ và hướng lúc đầu — acting_check so với chúng (lúc đầu con chó có thể chưa ở trong khung)
      let at = this._dung(t, 0);
      const crouch = { truocY: 6, sauY: 4, dau: 8, dauY: 4, taiL: -1, taiR: -1, mieng: 0.6, luoi: 1, matY: -0.15, cuoi: 1, duoi: 18 };
      t.to(s, { ...crouch, duration: 0.2, ease: 'power2.out' }, at);
      at += 0.2;
      // mỗi lượt: chạy tới (DASH), quay, chạy về qua chỗ cũ (DASH), quay, về chỗ cũ — chạy ra hai phía cho cảnh còn trong khung
      const legs = [];
      for (let i = 0; i < laps; i++) legs.push([side, 0.5], [-side, 1], [side, 0.5]);
      let x = x0;
      for (const [dir, part] of legs) {
        at = this._quayVe(t, at, dir) - 0.08;
        const dx = dir * DASH70 * part, cycles = Math.max(2, Math.round(Math.abs(dx) / 55));
        at = this._diThem(t, at, cycles, RUN70, { quang: dx, x0: x, A: 22, cao: 16 }, { truocY: 4, sauY: 3, dau: 6, duoi: 16 });
        x += dx;
      }
      at = this._quayVe(t, at, side);
      // hổn hển
      t.to(s, { truocY: 0, sauY: 0, dau: 0, dauY: 0, taiL: 0.3, taiR: 0.3, mieng: 0.7, luoi: 1, matY: 0.3, duration: 0.3, ease: 'power2.out' }, at);
      for (let i = 0; i < 4; i++) t.to(s, { dauY: i % 2 ? 0 : 2, mieng: i % 2 ? 0.75 : 0.55, duration: 0.15, ease: 'sine.inOut' }, at + 0.3 + i * 0.15);
      this._khep(t, 0.35, at + 0.95, { x: x0, huong: side });
      return t;
    }

    /**
     * ĂN VỤNG (chó): một đĩa đùi gà trên sàn trước mặt; con chó rón rén hạ thấp người, ngó trái ngó phải, rồi đớp cái đùi gà, nhai ngấu nghiến
     * `bites` miếng (1…4) — thịt hết dần; rồi khựng lại như bị bắt quả tang: tai cụp, đầu cúi, mắt ngước lên "có lỗi", đuôi cụp. Đĩa không biến mất
     * cho đến cuối.
     */
    stealFood(bites = 2) {
      this._only('stealFood', ['dog']);
      if (!(Number.isInteger(bites) && bites >= 1 && bites <= 4)) throw new Error(`[character] stealFood: bites must be 1…4, got ${JSON.stringify(bites)}`);
      const t = this.tl(), s = this.s;
      let at = this._dung(t, 0);
      t.set(s, { dir70: s.huong < 0 ? -1 : 1, plateAt70: this._root70(this.nv.S0.x - 200 + this.nv.dau.dx + 44), food70: 1, bite70: 1 }, at);
      t.fromTo(s, { plate70: 0 }, { plate70: 1, duration: 0.3, ease: 'back.out(2)', immediateRender: false }, at);
      // rón rén, ngó trái ngó phải
      t.to(s, { truocY: 8, sauY: 6, dau: 6, dauY: 4, taiL: 0.4, taiR: 0.4, duoi: -6, matY: 0.15, duration: 0.35, ease: 'power2.out' }, at + 0.2);
      t.to(s, { nhinX: -2.2, dauX: -3, duration: 0.22, ease: 'power2.out' }, at + 0.6).to(s, { nhinX: 2.2, dauX: 3, duration: 0.3, ease: 'power2.inOut' }, at + 1.0)
       .to(s, { nhinX: 0, dauX: 0, duration: 0.2 }, at + 1.45);
      at += 1.7;
      // đớp
      t.to(s, { truocY: 16, dau: 20, dauY: 10, mieng: 0.8, nhinY: 1.2, duration: 0.18, ease: 'power2.in' }, at);
      t.set(s, { food70: 2 }, at + 0.18);
      t.to(s, { truocY: 4, dau: -2, dauY: 0, mieng: 0.15, nhinY: 0, duration: 0.25, ease: 'power2.out' }, at + 0.2);
      at += 0.5;
      // nhai ngấu nghiến — thịt hết dần
      const per = 0.55;
      for (let i = 0; i < bites; i++) {
        const a = at + i * per;
        t.to(s, { mieng: 0.45, dau: -6, matY: 0.5, duration: 0.14, ease: 'power1.out' }, a).to(s, { mieng: 0.12, dau: 0, duration: 0.14, ease: 'power1.in' }, a + 0.14);
        t.to(s, { mieng: 0.4, duration: 0.12, yoyo: true, repeat: 1 }, a + 0.3);
        t.to(s, { bite70: 1 - (i + 1) / bites, duration: 0.2 }, a + 0.2);
        t.to(s, { duoi: i % 2 ? -4 : 14, duration: per / 2, ease: 'sine.inOut' }, a);
      }
      at += bites * per;
      // bị bắt quả tang: khựng lại, mắt to; rồi "có lỗi"
      t.set(s, { food70: 0, bite70: 0 }, at + 0.05);
      t.to(s, { mieng: 0, matY: -0.3, taiL: 0.6, taiR: 0.6, dau: -4, duoi: 0, duration: 0.12, ease: 'power2.out' }, at);
      at += 0.4;
      const guilty = { dau: 14, dauY: 8, truocY: 6, taiL: -0.45, taiR: -0.45, nhinY: -1.3, matY: 0.25, dongTu: 1.25, cuoi: -0.6, duoi: 24, duoiCong: -0.5 };
      t.to(s, { ...guilty, duration: 0.45, ease: 'power2.inOut' }, at);
      for (let i = 0; i < 3; i++) t.to(s, { nhinX: i % 2 ? 0.8 : -0.8, duration: 0.3, ease: 'sine.inOut' }, at + 0.5 + i * 0.3);
      at += 1.6;
      t.to(s, { plate70: 0, duration: 0.25, ease: 'power2.in' }, at);
      t.set(s, { food70: 0, bite70: 0 }, at + 0.25);
      this._khep(t, 0.4, at);
      t.set(s, { plateAt70: 0, dir70: 1 }, at + 0.4);          // đĩa đã biến: chỗ của nó về như lúc nghỉ
      return t;
    }

    /**
     * ĐI HAI CHÂN SAU (chó — làm xiếc): nhún, dựng người trên hai chân sau, hai chân trước co lên trước ngực đạp đạp như xin, lưỡi thè, đi lạch bạch
     * `distance` đơn vị khung về phía đang quay mặt (−400…400, âm = lùi), đuôi vẫy; rồi hạ xuống bốn chân.
     */
    walkOnHindLegs(distance = 120) {
      this._only('walkOnHindLegs', ['dog']);
      if (!(Number.isFinite(distance) && Math.abs(distance) <= 400)) throw new Error(`[character] walkOnHindLegs: distance must be −400…400, got ${JSON.stringify(distance)}`);
      const t = this.tl(), s = this.s, x0 = s.x, dir = s.huong < 0 ? -1 : 1;
      let at = this._rise67(t, 0);
      t.to(s, { tnGoc: 78, txGoc: 66, tnCo67: 0.5, txCo67: 0.5, mieng: 0.5, luoi: 0.8, cuoi: 1, taiL: 0.6, taiR: 0.6, duration: 0.25, ease: 'back.out(1.6)' }, at - 0.15);
      const n = Math.max(2, Math.round(Math.abs(distance) / STRIDE70)), back = distance < 0 ? -1 : 1, A = 9 * back;
      t.to(s, { x: x0 + dir * distance, duration: n * STEP70, ease: 'none' }, at);
      for (let i = 0; i < n; i++) {
        const a = at + i * STEP70, odd = i % 2;
        t.to(s, { ...(odd ? { sxX: A, sxY: 7, snX: -A, snY: 0 } : { snX: A, snY: 7, sxX: -A, sxY: 0 }), duration: STEP70 * 0.5, ease: 'sine.out' }, a);
        t.to(s, { ...(odd ? { sxY: 0 } : { snY: 0 }), duration: STEP70 * 0.5, ease: 'sine.in' }, a + STEP70 * 0.5);
        t.to(s, { sauY: -4, duration: STEP70 * 0.5, ease: 'sine.out' }, a).to(s, { sauY: 0, duration: STEP70 * 0.5, ease: 'sine.in' }, a + STEP70 * 0.5);
        t.to(s, { tnGoc: odd ? 62 : 86, txGoc: odd ? 80 : 58, dauX: odd ? 3 : -3, duoi: odd ? -10 : -40, duration: STEP70, ease: 'sine.inOut' }, a);
      }
      at += n * STEP70;
      t.to(s, { snX: 0, sxX: 0, snY: 0, sxY: 0, tnGoc: 0, txGoc: 0, tnCo67: 0, txCo67: 0, dauX: 0, duration: 0.2 }, at);
      t.to(s, { up67: 0, duration: 0.45, ease: 'power2.inOut' }, at + 0.1);
      this._khep(t, 0.3, at + 0.5, { x: x0 + dir * distance, up67: 0 });
      return t;
    }

    /** Số đo cho tools/acting_check.py (đợt 70, `set.careProbe` → `c70` của con vật). */
    tricks70Probe() {
      const e = this.el, s = this.s, C = this._t70 || {}, r3 = (x) => +(+x || 0).toFixed(3);
      const on = (el) => (el && el.style.display !== 'none' ? el : null);
      return { head: e.dau, body: e.thanE, treat: on(C.treat), plate: on(C.plate), onPlate: on(C.plate) && on(C.onPlate), inMouth: on(C.mouth),
               roll: r3(s.lan), up: r3(s.up67), sit: r3(s.ngoi), shut: r3(s.matY), tongue: r3(s.luoi), ears: r3(Math.min(+s.taiL || 0, +s.taiR || 0)),
               look: r3(s.nhinY), facing: r3(s.huong), x: r3(s.x), homeX: r3(s.home70), homeFacing: r3(s.face70), meat: r3(s.bite70), treatY: r3(s.treatY70), legsUp: r3(Math.min(+s.tnNhac || 0, +s.txNhac || 0)) };
    }
  });
  RigThu.DONG_TAC.dog.push('playDead', 'balanceTreat', 'dashAround', 'stealFood', 'walkOnHindLegs');
  Object.assign(RigThu.TEN_DONG_TAC, { playDead: 'Giả chết', balanceTreat: 'Giữ bánh trên mũi', dashAround: 'Chạy điên', stealFood: 'Ăn vụng', walkOnHindLegs: 'Đi hai chân sau' });
};
