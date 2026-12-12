// runtime/pet/mischief66.js — đợt 66: cat mischief, the clips owners film — pushing a cup off the edge while looking at you (`knockOff`), the toy
// mouse caught (`catchMouse`) and brought as a gift (`bringGift`), the cucumber fright (`startledJump`), sharpening claws on a scratching post
// (`scratchPost`).
// Methods of `RigThu`, installed by runtime/rig-thu.js: `this` is the rig, `RigThu` its class.
//
// ĐỢT 66 — MÈO NGHỊCH. Các đạo cụ KHÔNG có sẵn trong markup: `_veMischief66` dựng lần đầu cần, ở GỐC của SVG (không trong `goc`): cái ly, vũng
// nước đổ, quả dưa leo, con chuột đồ chơi trên sàn, trụ cào đứng YÊN một chỗ trong phòng dù con mèo quay đầu hay nhảy (đặt ở `goc` thì nó lật theo
// hướng con mèo — quả dưa leo nhảy sang bên kia khi mèo quay lại). Toạ độ GỐC = toạ độ khung con vật khi `x` = 0, không lật (đặt lúc bắt đầu bước,
// `…At66` + `dir66`). Đạo cụ vẽ TRƯỚC `goc` (dưới thân: bàn chân đè lên), vụn sợi trụ cào vẽ SAU. Con chuột trong miệng ở trong nhóm `dau`.
// Đạo cụ mang `data-in-frame` — máy quay đo cả chúng (set3d `frameOn`, như hộp của `sitInBox` đợt 64).

import { DAT, clamp, mix } from './shared.js';

const SHRED_N66 = 7;           // số vụn sợi bay cùng lúc lúc cào
const SHRED_BEAT66 = 0.45;     // giây một vụn bay hết quãng

export default (RigThu) => {
  mix(RigThu, class {
    static CUP_OFF66 = 40;       // cái ly: cách vai chừng ấy (đơn vị khung, về phía đầu)
    static MOUSE_OFF66 = 38;     // chuột đồ chơi: cách vai chừng ấy — chỗ hai chân trước đáp sau cú vồ
    static CUKE_OFF66 = -46;     // dưa leo: cách hông chừng ấy (âm = sau đuôi)
    static POST_OFF66 = 70;      // trụ cào: cách vai chừng ấy

    // Toạ độ GỐC (ngang) của một điểm cách tâm khung `off` đơn vị khung về phía con mèo đang quay mặt, ở chỗ nó đang đứng.
    _root66(off) {
      const s = this.s, dir = s.huong < 0 ? -1 : 1;
      return 200 + s.x + this.dropX() + dir * (s.co || 1) * off;
    }

    // ── VẼ (gọi trong `apDung`).
    _veMischief66(s) {
      const e = this.el, f = (v) => v.toFixed(2), C = this._m66 || (this._m66 = {});
      const want = (+s.cup66 || 0) > 0.001 || (+s.spill66 || 0) > 0.001 || (+s.cuke66 || 0) > 0.001 || (+s.mouse66 || 0) > 0.001 || (+s.mouseM66 || 0) > 0.001 || (+s.post66 || 0) > 0.001;
      if (!C.cup && want && e.goc && e.dau) {
        // Dưới thân (trước `goc`): vũng nước, ly, dưa leo, chuột, trụ cào.
        e.goc.insertAdjacentHTML('beforebegin', `<g data-spill66="1" data-in-frame style="display:none"><ellipse rx="22" ry="5" fill="#9fd3f0" fill-opacity=".85" stroke="#4c9cc9" stroke-width="1.3"/>
            <ellipse cx="-6" cy="-1.2" rx="6" ry="1.4" fill="#ffffff" opacity=".7"/></g>
          <g data-cup66="1" data-in-frame style="display:none"><g data-cupbody66="1">
            <path d="M -9 -27 L 9 -27 L 6.5 0 L -6.5 0 Z" fill="#e8f6fd" fill-opacity=".9" stroke="#5d8fa8" stroke-width="1.6" stroke-linejoin="round"/>
            <path d="M -8.2 -17 L 8.2 -17 L 6.5 -0.8 L -6.5 -0.8 Z" fill="#6fc0ea" fill-opacity=".8"/>
            <path d="M -5.5 -23 L -4.5 -4" stroke="#ffffff" stroke-width="1.8" stroke-linecap="round" opacity=".85"/></g></g>
          <g data-cuke66="1" data-in-frame style="display:none"><rect x="-26" y="-12" width="52" height="12" rx="6" fill="#4f8f33" stroke="#24521a" stroke-width="1.6"/>
            <path d="M -20 -8 H 18" stroke="#86c25a" stroke-width="2.4" stroke-linecap="round"/>
            ${[-16, -6, 4, 14].map((x, n) => `<circle cx="${x}" cy="${n % 2 ? -3.5 : -6}" r="1.2" fill="#24521a"/>`).join('')}
            <path d="M 25 -6 l 4 -2" stroke="#24521a" stroke-width="1.8" stroke-linecap="round"/></g>
          <g data-mouse66="1" data-in-frame style="display:none">${this._mouseSVG66()}</g>
          <g data-post66="1" data-in-frame style="display:none"><rect x="-26" y="-7" width="52" height="7" rx="2" fill="#b99363" stroke="#6e5130" stroke-width="1.6"/>
            <rect x="-9" y="-124" width="18" height="118" fill="#dcc08a" stroke="#7d6236" stroke-width="1.6"/>
            ${Array.from({ length: 13 }, (_, n) => `<path d="M -9 ${-118 + n * 9} L 9 ${-114 + n * 9}" stroke="#a88a54" stroke-width="1.4"/>`).join('')}
            <rect x="-22" y="-132" width="44" height="9" rx="3" fill="#8b6fb0" stroke="#4f3a70" stroke-width="1.6"/>
            <g data-claw66="1" style="display:none"><path d="M -4 -100 l 2 16 M 0 -102 l 2 17 M 4 -100 l 2 16" stroke="#7a4a1c" stroke-width="1.3" stroke-linecap="round"/></g></g>`);
        C.spill = e.goc.previousElementSibling.previousElementSibling.previousElementSibling.previousElementSibling.previousElementSibling;
        C.cup = C.spill.nextElementSibling; C.cuke = C.cup.nextElementSibling; C.mouse = C.cuke.nextElementSibling; C.post = C.mouse.nextElementSibling;
        C.cupBody = C.cup.firstElementChild; C.claw = C.post.querySelector('[data-claw66]');
        // Trên thân (sau `goc`): vụn sợi bay ra lúc cào.
        e.goc.insertAdjacentHTML('afterend', `<g data-shred66="1" style="display:none">${Array.from({ length: SHRED_N66 }, (_, n) => `<path d="M 0 0 l ${n % 2 ? 4 : -3} 3" stroke="${n % 3 ? '#c9a868' : '#a88a54'}" stroke-width="1.6" stroke-linecap="round"/>`).join('')}</g>`);
        C.shred = e.goc.nextElementSibling;
        // Chuột trong miệng: trong nhóm đầu, ở môi dưới.
        e.dau.insertAdjacentHTML('beforeend', `<g data-mouth66="1" style="display:none" transform="translate(4 ${(this.nv.mom.y + 9).toFixed(1)}) scale(.9)">${this._mouseSVG66(true)}</g>`);
        C.mouth = e.dau.lastElementChild;
      }
      if (!C.cup) return;
      const show = (el, on) => { el.style.display = on ? '' : 'none'; return on; };
      const dir = (+s.dir66 || 1) < 0 ? -1 : 1, co = this.s.co || 1;
      // CÁI LY: trượt tới (`cupX66`), lật quanh mép đáy phía trước (`cupR66` độ), rơi (`cupY66`).
      const cup = clamp(+s.cup66 || 0, 0, 1.3);
      if (show(C.cup, cup > 0.01)) {
        C.cup.setAttribute('transform', `translate(${f(s.cupAt66 + dir * co * (+s.cupX66 || 0))} ${f(DAT + (+s.cupY66 || 0))}) scale(${f(dir * co * cup)} ${f(co * cup)})`);
        C.cupBody.setAttribute('transform', `rotate(${f(+s.cupR66 || 0)} 6.5 0)`);
        C.cup.setAttribute('opacity', f(clamp(1 - Math.max(0, (+s.cupY66 || 0) - 90) / 60, 0, 1)));
        C.cup.toggleAttribute('data-in-frame', (+s.cupY66 || 0) < 5);          // đang rơi khỏi mép: máy quay không đuổi theo nó xuống gầm bàn
      }
      const spill = clamp(+s.spill66 || 0, 0, 1);
      if (show(C.spill, spill > 0.01)) C.spill.setAttribute('transform', `translate(${f(s.cupAt66 + dir * co * ((+s.cupX66 || 0) + 16))} ${f(DAT + 1)}) scale(${f(co * (0.3 + 0.7 * spill))} ${f(co * (0.5 + 0.5 * spill))})`);
      // DƯA LEO: hiện dần (mờ → rõ), nằm yên.
      const cuke = clamp(+s.cuke66 || 0, 0, 1);
      if (show(C.cuke, cuke > 0.01)) { C.cuke.setAttribute('transform', `translate(${f(s.cukeAt66)} ${f(DAT - 1)}) scale(${f(dir * co)} ${f(co)})`); C.cuke.setAttribute('opacity', f(cuke)); }
      // CHUỘT ĐỒ CHƠI trên sàn: `mouseX66` dời (chuột chạy lên dây cót), hiện 0…1.
      const mouse = clamp(+s.mouse66 || 0, 0, 1.3);
      if (show(C.mouse, mouse > 0.01)) C.mouse.setAttribute('transform', `translate(${f(s.mouseAt66 + dir * co * (+s.mouseX66 || 0))} ${f(DAT - 1)}) scale(${f(1.3 * dir * co * Math.min(1, mouse))} ${f(1.3 * co * Math.min(1, mouse))})`);
      if (show(C.mouse, mouse > 0.01)) C.mouse.setAttribute('opacity', f(Math.min(1, mouse)));
      show(C.mouth, (+s.mouseM66 || 0) > 0.5);
      // TRỤ CÀO + vết cào + vụn sợi.
      const post = clamp(+s.post66 || 0, 0, 1);
      if (show(C.post, post > 0.01)) { C.post.setAttribute('transform', `translate(${f(s.postAt66)} ${DAT}) scale(${f(dir * co)} ${f(co)})`); C.post.setAttribute('opacity', f(post)); }
      show(C.claw, post > 0.01 && (+s.claw66 || 0) > 0.5);
      const shred = +s.shred66 || 0;
      if (show(C.shred, shred > 0.001 && post > 0.01)) {
        const x0 = s.postAt66 - dir * co * 8, y0 = DAT - co * 96;
        [...C.shred.children].forEach((bit, n) => {
          const p = (shred + n / SHRED_N66) % 1, x = x0 - dir * co * (6 + 34 * p + (n % 3) * 5), y = y0 - co * (10 + n % 2 * 6) * 4 * p * (1 - p) + co * 70 * p * p;
          bit.setAttribute('transform', `translate(${f(x)} ${f(y)}) rotate(${f(200 * p + n * 40)})`);
          bit.setAttribute('opacity', f(p > 0.8 ? (1 - p) / 0.2 : 1));
        });
      }
    }

    // Chuột đồ chơi (mũi về +x, đáy ở y = 0): thân xám, tai hồng, mắt, ria, đuôi dây; `hang`: treo ở miệng (đuôi rủ xuống).
    _mouseSVG66(hang = false) {
      return `<path d="${hang ? 'M -12 -4 Q -22 4 -18 16' : 'M -13 -3 Q -26 -2 -30 -10'}" stroke="#d98ba0" stroke-width="2" fill="none" stroke-linecap="round"/>
        <path d="M -14 -1 Q -14 -15 0 -15 Q 10 -15 16 -4 Q 17 -1 14 0 Z" fill="#9aa0a6" stroke="#4d5257" stroke-width="1.5" stroke-linejoin="round"/>
        <circle cx="3" cy="-14" r="4.5" fill="#f2b8c6" stroke="#4d5257" stroke-width="1.3"/>
        <circle cx="10" cy="-7" r="1.4" fill="#222"/><circle cx="16" cy="-2" r="1.6" fill="#e07a93"/>
        <path d="M 14 -3 l 7 -2 M 14 -1 l 7 1" stroke="#4d5257" stroke-width=".8" stroke-linecap="round"/>`;
    }

    // Đặt đạo cụ: hướng (`dir66`) và chỗ (toạ độ gốc) lúc bắt đầu bước.
    // Chỗ / góc của đạo cụ (RigThu.KHEP_GIU) về giá trị nghỉ NGAY SAU `_khep` — lúc ấy đạo cụ đã ẩn hẳn (không thấy nó nhảy về), và động
    // tác xong là mọi kênh ở dáng nghỉ như mọi động tác khác (tools/check.html: "does not return to the rest pose").
    _rest66(t) { t.set(this.s, Object.fromEntries(this.constructor.KHEP_GIU.map((key) => [key, this.NGHI[key]])), '>'); return t; }

    _place66(t, at, key, off) {
      t.set(this.s, { dir66: this.s.huong < 0 ? -1 : 1, [key]: this._root66(off) }, at);
    }

    /**
     * GẠT LY RƠI (mèo — clip "mèo đẩy đồ khỏi bàn"): một cái ly nước hiện ngay trước chân; mèo nhìn cái ly, rồi NHÌN THẲNG người xem, mặt tỉnh bơ — chân
     * trước khều cái ly `taps` lần (1…4, ly lắc), rồi đẩy hẳn: ly trượt tới, lật đổ. `fall: true` (con mèo đứng trên bàn / quầy — tools/scene.py tự đặt):
     * ly rơi khỏi mép xuống dưới; không thì nước đổ loang ra sàn. Mèo nhìn xuống chỗ ly, rồi nhìn lại người xem, đắc ý, đuôi vẫy.
     */
    knockOff(taps = 2, { fall = false } = {}) {
      this._only('knockOff', ['cat']);
      const sat66 = !!this.s.ngoi;
      const t = this.tl(), s = this.s, n = clamp(Math.round(+taps || 2), 1, 4);
      let at = this._dung(t, 0);
      this._place66(t, at, 'cupAt66', this.nv.S0.x - 200 + RigThu.CUP_OFF66);
      t.set(s, { cupX66: 0, cupR66: 0, cupY66: 0, spill66: 0 }, at);
      t.fromTo(s, { cup66: 0 }, { cup66: 1, duration: 0.3, ease: 'back.out(2)', immediateRender: false }, at);
      // nhìn cái ly
      t.to(s, { truocY: 10, dauY: 8, dauX: 8, dau: 8, nhinX: 2, nhinY: 1.3, taiL: 0.8, taiR: 0.8, duoi: -18, duration: 0.35, ease: 'power2.out' }, at);
      at += 0.6;
      // nhìn thẳng người xem, mặt tỉnh bơ
      const stare = { dau: 0, dauX: 2, dauY: 2, nhinX: 0, nhinY: 0, matY: 0.12, cuoi: 0, taiL: 0.5, taiR: 0.5 };
      t.to(s, { ...stare, duration: 0.3, ease: 'power2.inOut' }, at);
      at += 0.75;
      // khều: chân nhấc, chạm ly (ly lắc), thu về — mắt vẫn nhìn người xem
      for (let i = 0; i < n; i++) {
        const a = at + i * 0.7;
        t.to(s, { tnNhac: 1, tnGoc: 42, truocX: 2, duration: 0.22, ease: 'power2.out' }, a)
         .to(s, { tnGoc: 70, duration: 0.12, ease: "power2.in" }, a + 0.28)
         .to(s, { tnGoc: 42, duration: 0.2, ease: 'power2.out' }, a + 0.42);
        t.to(s, { cupR66: 9, duration: 0.1, ease: 'power1.out' }, a + 0.38).to(s, { cupR66: -4, duration: 0.12 }, a + 0.48).to(s, { cupR66: 0, duration: 0.12 }, a + 0.6);
      }
      at += n * 0.7;
      // đẩy hẳn: ly trượt tới mép chân, lật đổ
      t.to(s, { tnGoc: 86, truocX: 10, truocY: 12, duration: 0.4, ease: 'power1.inOut' }, at);
      t.to(s, { cupX66: 14, duration: 0.4, ease: 'power1.inOut' }, at);
      at += 0.4;
      t.to(s, { cupR66: 96, cupX66: 22, duration: 0.3, ease: 'power2.in' }, at);
      if (fall) t.to(s, { cupY66: 170, cupX66: 34, duration: 0.5, ease: 'power2.in' }, at + 0.22);
      else t.fromTo(s, { spill66: 0 }, { spill66: 1, duration: 0.5, ease: 'power2.out', immediateRender: false }, at + 0.25);
      // nhìn theo cái ly…
      t.to(s, { tnGoc: 30, truocX: 2, dauY: 12, dauX: 10, dau: 12, nhinX: 2, nhinY: 1.6, duration: 0.3, ease: 'power2.out' }, at + 0.15);
      at += 0.9;
      // … rồi nhìn lại người xem, đắc ý
      t.to(s, { tnNhac: 0, tnGoc: 0, truocX: 0, truocY: 0, ...stare, matY: 0.35, cuoi: 0.8, duoi: 30, duoiCong: 0.5, duration: 0.35, ease: 'power2.inOut' }, at);
      at += 0.35;
      this._vay(t, at, 4, 14, 0.25, 26);
      at += 1.0;
      t.to(s, { cup66: 0, spill66: 0, duration: 0.3, ease: 'power1.in' }, at);
      this._khep(t, 0.4, at + 0.3); this._rest66(t);
      return this._even57(t, sat66);          // đang đứng: đợi 0,32 s như lúc đứng dậy — nhịp như nhau (tools/scenelib/mischief66.py)
    }

    /**
     * BẮT CHUỘT (mèo): một con chuột đồ chơi chạy lăng xăng trước mặt (chuột lên dây cót); mèo thụp người rình, lắc mông, rồi VỒ — đáp xuống, hai chân
     * trước đè lên con chuột; nhìn người xem, đắc ý `hold` giây (0,6…4). Chuột còn đó một lúc rồi mờ đi.
     */
    catchMouse(hold = 1.2) {
      this._only('catchMouse', ['cat']);
      const sat66 = !!this.s.ngoi;
      const t = this.tl(), s = this.s, h = clamp(+hold || 1.2, 0.6, 4);
      let at = this._dung(t, 0);
      this._place66(t, at, 'mouseAt66', this.nv.S0.x - 200 + RigThu.MOUSE_OFF66);
      t.set(s, { mouseX66: 26 }, at);
      t.fromTo(s, { mouse66: 0 }, { mouse66: 1, duration: 0.25, ease: 'power1.out', immediateRender: false }, at);
      // chuột chạy qua lại; mèo dõi theo, thụp người
      t.to(s, { mouseX66: 44, duration: 0.35, ease: 'sine.inOut' }, at + 0.1).to(s, { mouseX66: 18, duration: 0.45, ease: 'sine.inOut' }, at + 0.45).to(s, { mouseX66: 30, duration: 0.3, ease: 'sine.inOut' }, at + 0.9);
      t.to(s, { truocY: 15, sauY: 5, dauY: 6, dauX: 8, taiL: 0.9, taiR: 0.9, dongTu: 1.9, duoi: -34, nhinX: 2, nhinY: 1, cuoi: 0, duration: 0.3, ease: 'power2.out' }, at);
      for (let i = 0; i < 6; i++) t.to(s, { sauX: i % 2 ? -3 : 3, duoi: i % 2 ? -40 : -28, duration: 0.09, ease: 'sine.inOut' }, at + 0.4 + i * 0.09);   // lắc mông
      at += 1.2;
      t.to(s, { mouseX66: 0, duration: 0.2, ease: 'power1.inOut' }, at);
      // VỒ: bật lên, chân trước duỗi tới, đáp đè lên chuột
      t.to(s, { y: -30, truocY: -8, sauY: 2, sauX: 0, tnX: 18, txX: 18, tnY: 14, txY: 14, snY: 8, sxY: 8, taiL: -0.5, taiR: -0.5, duoi: 20, mieng: 0.3, duration: 0.22, ease: 'power2.out' }, at);
      t.to(s, { y: 0, truocY: 12, tnX: 16, txX: 12, tnY: 0, txY: 0, snY: 0, sxY: 0, mieng: 0, duration: 0.18, ease: 'power2.in' }, at + 0.22);
      at += 0.45;
      // giữ chuột dưới chân, nhìn người xem đắc ý
      t.to(s, { truocY: 8, dauY: 2, dauX: 4, dau: 0, nhinX: 0, nhinY: 0, dongTu: 1.2, taiL: 0.7, taiR: 0.7, matY: 0.3, cuoi: 0.9, duoi: 30, duoiCong: 0.5, duration: 0.35, ease: 'power2.out' }, at);
      at += 0.35;
      this._vay(t, at, Math.max(2, Math.round(h / 0.3)), 12, h / Math.max(2, Math.round(h / 0.3)), 28);
      at += h;
      t.to(s, { mouse66: 0, duration: 0.35, ease: 'power1.in' }, at);
      this._khep(t, 0.45, at + 0.35); this._rest66(t);
      return this._even57(t, sat66);          // đang đứng: đợi 0,32 s như lúc đứng dậy — nhịp như nhau (tools/scenelib/mischief66.py)
    }

    /**
     * MANG QUÀ VỀ (mèo): ngậm con chuột đồ chơi, ngẩng cao đầu kiệu tới `distance` đơn vị (0, mặc định: kiệu tại chỗ) về phía đang quay mặt, nhả nó xuống
     * sàn trước mặt, ngồi xuống nhìn lên (người xem / chủ), kêu một tiếng, đuôi dựng — "quà của tao đây". Chuột nằm đó một lúc rồi mờ đi.
     */
    bringGift(distance = 0) {
      this._only('bringGift', ['cat']);
      const sat66 = !!this.s.ngoi;
      const t = this.tl(), s = this.s, x0 = s.x, held = s.huong < 0 ? -1 : 1, dx = +distance > 0 ? held * Math.max(60, +distance) : 0;
      let at = this._dung(t, 0);
      const proud = { dauY: -8, dauX: 4, dau: -6, truocY: -3, duoi: 40, duoiCong: 0.55, cuoi: 0.6, taiL: 0.8, taiR: 0.8, mieng: 0.08, matY: 0.2 };
      t.set(s, { mouseM66: 1 }, at);
      t.to(s, { ...proud, duration: 0.3, ease: 'power2.out' }, at);
      at += 0.35;
      const cycles = dx ? Math.max(3, Math.round(Math.abs(dx) / 46)) : 4;
      at = this._diThem(t, at, cycles, 0.4, { quang: dx, x0, A: 13, cao: 8 }, { dauY: proud.dauY, truocY: proud.truocY, duoi: proud.duoi - 4 });
      t.set(s, proud, at - 0.01);
      at += 0.2;
      // nhả chuột xuống sàn trước mõm
      t.to(s, { truocY: 12, dauY: 26, dauX: 14, dau: 14, duration: 0.25, ease: 'power2.in' }, at);
      t.set(s, { mouseM66: 0, mouse66: 1, mouseX66: 0, dir66: held }, at + 0.25);
      t.set(s, { mouseAt66: 200 + x0 + dx + this.dropX() + held * (s.co || 1) * (this.nv.S0.x - 200 + this.nv.dau.dx + 26) }, at + 0.25);
      // ngồi, nhìn lên, kêu một tiếng
      t.to(s, { ngoi: 1, truocY: 0, dauY: -6, dauX: 2, dau: -10, nhinX: 0, nhinY: -0.8, mieng: 0, matY: 0.1, cuoi: 0.7, taiL: 0.9, taiR: 0.9, duoi: 44, duration: 0.4, ease: 'power2.out' }, at + 0.3);
      t.to(s, { mieng: 0.6, duration: 0.15 }, at + 0.85).to(s, { mieng: 0, duration: 0.2 }, at + 1.25);
      at += 0.7;
      this._vay(t, at, 6, 10, 0.25, 40);
      at += 1.5;
      t.to(s, { mouse66: 0, duration: 0.3, ease: 'power1.in' }, at);
      this._khep(t, 0.45, at + 0.3, { x: x0 + dx }); this._rest66(t);
      return this._even57(t, sat66);          // đang đứng: đợi 0,32 s như lúc đứng dậy — nhịp như nhau (tools/scenelib/mischief66.py)
    }

    /**
     * GIẬT MÌNH NHẢY DỰNG (mèo — clip "quả dưa leo"): đang cúi ngửi sàn thì một quả dưa leo lặng lẽ xuất hiện sau lưng; mèo ngẩng lên, liếc ra sau —
     * mắt trợn — rồi BẬT THẲNG LÊN CAO, bốn chân xoè, lông dựng, quay ngoắt giữa không trung; đáp xuống đối mặt quả dưa leo, cong lưng khè `hold` giây
     * (0,6…3). Dưa leo biến mất, mèo quay lại như cũ.
     */
    startledJump(hold = 1) {
      this._only('startledJump', ['cat']);
      const sat66 = !!this.s.ngoi;
      const t = this.tl(), s = this.s, h = clamp(+hold || 1, 0.6, 3), side = s.huong < 0 ? -1 : 1;
      let at = this._dung(t, 0);
      this._place66(t, at, 'cukeAt66', this.nv.H0.x - 200 + RigThu.CUKE_OFF66);
      // cúi ngửi sàn trước mặt; dưa leo hiện dần sau lưng
      t.to(s, { truocY: 10, dauY: 22, dauX: 12, dau: 14, nhinY: 1.4, taiL: 0.5, taiR: 0.5, duoi: -10, duration: 0.35, ease: 'power2.out' }, at);
      for (let i = 0; i < 3; i++) t.to(s, { dauY: 25, duration: 0.15, ease: 'sine.inOut', yoyo: true, repeat: 1 }, at + 0.4 + i * 0.32);
      t.fromTo(s, { cuke66: 0 }, { cuke66: 1, duration: 0.5, ease: 'power1.out', immediateRender: false }, at + 0.3);
      at += 1.4;
      // ngẩng lên, liếc ra sau
      t.to(s, { truocY: 0, dauY: -2, dauX: -6, dau: -4, nhinX: -2.6, nhinY: 0.6, taiL: 0.9, taiR: 0.9, duration: 0.3, ease: 'power2.out' }, at);
      at += 0.45;
      t.to(s, { matY: -0.35, dongTu: 0.45, mieng: 0.5, duration: 0.1 }, at);
      at += 0.15;
      // BẬT LÊN, xoè chân, lông dựng, quay ngoắt giữa không trung
      t.to(s, { y: -112, cong: 1.6, phong: 1, xu: 1.5, tnX: 16, txX: -8, snX: 10, sxX: -14, tnY: 8, txY: 8, snY: 6, sxY: 6, duoi: 40, duoiCong: 0.9, taiL: -2.2, taiR: -2.2, duration: 0.3, ease: 'power2.out' }, at);
      t.to(s, { huong: -side, duration: 0.24, ease: 'power1.inOut' }, at + 0.08);
      t.to(s, { y: 0, tnX: 0, txX: 0, snX: 0, sxX: 0, tnY: 0, txY: 0, snY: 0, sxY: 0, duration: 0.26, ease: 'power2.in' }, at + 0.34);
      at += 0.6;
      // đáp xuống đối mặt quả dưa leo: cong lưng, khè
      t.to(s, { cong: 2.6, phong: 1, xu: 1.5, truocY: -10, sauY: -12, tnX: -6, snX: 6, duoi: 28, duoiCong: 0.95, taiL: -2.6, taiR: -2.6, dongTu: 0.35, matY: 0.3, cuoi: -0.8, dau: -6, dauY: 6, nhinX: 1.6, nhinY: 0.8,
                mieng: 0.85, nanh: 1, duration: 0.25, ease: 'back.out(1.6)' }, at);
      for (let i = 0; i < Math.round(h / 0.1); i++) t.to(s, { dauX: i % 2 ? -1.4 : 1.4, phong: i % 2 ? 0.92 : 1, duration: 0.1 }, at + 0.3 + i * 0.1);
      at += 0.3 + h;
      t.to(s, { cuke66: 0, mieng: 0.1, nanh: 0, duration: 0.3, ease: 'power1.in' }, at);
      at += 0.3;
      t.to(s, { huong: side, duration: 0.25, ease: 'power1.inOut' }, at);
      this._khep(t, 0.5, at + 0.1, { huong: side }); this._rest66(t);
      return this._even57(t, sat66);          // đang đứng: đợi 0,32 s như lúc đứng dậy — nhịp như nhau (tools/scenelib/mischief66.py)
    }

    /**
     * CÀO TRỤ (mèo): một trụ cào (cuộn dây gai, đế, mặt thảm trên đỉnh) hiện ngay trước mặt; mèo đứng lên hai chân sau, vươn dài người, hai chân trước bấu
     * cao lên trụ và cào xuống luân phiên `times` lần (2…8) — vụn sợi bay ra, vết cào còn lại trên trụ; mắt lim dim khoái chí. Rồi hạ xuống, trụ mờ đi.
     */
    scratchPost(times = 4) {
      this._only('scratchPost', ['cat']);
      const sat66 = !!this.s.ngoi;
      const t = this.tl(), s = this.s, n = clamp(Math.round(+times || 4), 2, 8), beat = 0.4;
      let at = this._dung(t, 0);
      this._place66(t, at, 'postAt66', this.nv.S0.x - 200 + RigThu.POST_OFF66);
      t.set(s, { claw66: 0 }, at);
      t.fromTo(s, { post66: 0 }, { post66: 1, duration: 0.3, ease: 'power1.out', immediateRender: false }, at);
      at += 0.2;
      // đứng lên, vươn tới trụ
      const up = { truocY: -40, truocX: 14, sauY: -6, sauX: -2, snX: 6, sxX: 6, tnNhac: 1, txNhac: 1, tnGoc: 122, txGoc: 112, dauY: -6, dauX: 4, dau: -6, taiL: 0.4, taiR: 0.4, duoi: -20, duoiCong: 0.3 };
      t.to(s, { ...up, duration: 0.5, ease: 'power2.out' }, at);
      at += 0.55;
      t.fromTo(s, { shred66: 0.001 }, { shred66: (n * beat) / SHRED_BEAT66, duration: n * beat, ease: 'none', immediateRender: false }, at);
      t.set(s, { claw66: 1 }, at + beat);
      for (let i = 0; i < n; i++) {
        const a = at + i * beat, [k, o] = i % 2 ? ['tx', 'tn'] : ['tn', 'tx'];
        t.to(s, { [k + 'Goc']: 96, [o + 'Goc']: 124, truocY: -38 + (i % 2 ? -2 : 2), matY: 0.55, cuoi: 0.6, duration: beat * 0.55, ease: 'power1.in' }, a)
         .to(s, { [k + 'Goc']: 122, duration: beat * 0.45, ease: 'power1.out' }, a + beat * 0.55);
      }
      at += n * beat;
      t.set(s, { shred66: 0 }, at);
      t.to(s, { truocY: 0, truocX: 0, sauY: 0, sauX: 0, snX: 0, sxX: 0, tnNhac: 0, txNhac: 0, tnGoc: 0, txGoc: 0, dauY: 0, dauX: 0, dau: 0, matY: 0.2, duration: 0.45, ease: 'power2.inOut' }, at);
      at += 0.6;
      t.to(s, { post66: 0, duration: 0.35, ease: 'power1.in' }, at);
      this._khep(t, 0.4, at + 0.35); this._rest66(t);
      return this._even57(t, sat66);          // đang đứng: đợi 0,32 s như lúc đứng dậy — nhịp như nhau (tools/scenelib/mischief66.py)
    }

    /** Số đo cho tools/acting_check.py (đợt 66, `set.careProbe` → `c66`): đạo cụ (ly, vũng nước, dưa leo, chuột trên sàn / trong miệng, trụ cào, vụn sợi), đầu,
     * bàn chân trước, thân; các mức. */
    mischief66Probe() {
      const C = this._m66 || {}, e = this.el, s = this.s, on = (el) => (el && el.style.display !== 'none' ? el : null), r3 = (x) => +(+x || 0).toFixed(3);
      return { cup: on(C.cup), spill: on(C.spill), cuke: on(C.cuke), mouse: on(C.mouse), mouth: on(C.mouth), post: on(C.post), shred: on(C.shred), claw: on(C.claw),
               head: e.dau, paw: e.tnBan, paw2: e.txBan, body: e.thanE, tilt: r3(s.cupR66), fall: r3(s.cupY66), lift: r3(-s.y), sit: r3(s.ngoi), arch: r3(s.phong), facing: r3(s.huong) };
    }
  });
  RigThu.DONG_TAC.cat.push('knockOff', 'catchMouse', 'bringGift', 'startledJump', 'scratchPost');
  Object.assign(RigThu.TEN_DONG_TAC, { knockOff: 'Gạt ly rơi', catchMouse: 'Bắt chuột', bringGift: 'Mang quà về', startledJump: 'Giật mình nhảy dựng', scratchPost: 'Cào trụ' });
};
