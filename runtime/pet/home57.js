// runtime/pet/home57.js — đợt 57: at home and the symptoms owners film — vomiting (`vomit`), turning away from the food bowl (`refuseFood`), a cat in
// its litter tray (`useLitter`), waiting at the door for the owner (`waitAtDoor`).
// Methods of `RigThu`, installed by runtime/rig-thu.js: `this` is the rig, `RigThu` its class.
//
// ĐỢT 57 — Ở NHÀ & TRIỆU CHỨNG. Các hình KHÔNG có sẵn trong markup: `_veHome57` dựng lần đầu cần — VŨNG NÔN trên sàn trước mõm (kênh `puke57`, vẽ
// ngay sau bóng: dưới đầu và thân), KHAY CÁT quanh bốn chân (`litter57`: thành sau + mặt cát sau bóng, thành trước SAU cùng — che bàn chân như đứng
// trong cát), HẠT CÁT văng ra sau lúc bới lấp (`sand57` pha). Tất cả ở hệ của `goc` (khung 400 × 330, quay theo hướng con vật).

import { DAT, clamp, mix } from './shared.js';

const SAND_N57 = 9;          // số hạt cát bay cùng lúc
const SAND_BEAT57 = 0.5;     // giây một hạt cát bay hết quãng (pha `sand57` tăng 1 mỗi chừng ấy)

export default (RigThu) => {
  mix(RigThu, class {
    // Khay cát (khung con vật): mép sau thân − 34 … trước vai + 30; thành trước cao 16.
    _tray57() {
      const nv = this.nv;
      return { x0: nv.H0.x - nv.dayThan - 8, x1: nv.S0.x + nv.dayThan + 6, wall: 16, back: 25 };
    }

    // Chỗ vũng nôn (khung con vật): trước mõm lúc cúi rướn cổ.
    _pukeAt57() {
      const nv = this.nv;
      return { x: nv.S0.x + nv.dau.dx + 30, y: DAT + 1 };
    }

    // Đứng dậy nếu đang ngồi (0,32 s) — đang đứng thì đợi chừng ấy: nhịp của động tác như nhau dù con vật đang ngồi hay đứng (tools/scenelib/home57.py đo theo nhịp ấy).
    _even57(t, sat) {
      if (!sat) t.shiftChildren(0.32);
      return t;
    }

    // ── VẼ (gọi trong `apDung`).
    _veHome57(s) {
      const e = this.el, f = (v) => v.toFixed(2), C = this._h57 || (this._h57 = {});
      const puke = clamp(+s.puke57 || 0, 0, 1), box = clamp(+s.litter57 || 0, 0, 1), sand = +s.sand57 || 0;
      if (!C.pool && (puke > 0.001 || box > 0.001 || sand > 0) && e.bong && e.goc) {
        const T = this._tray57(), P = this._pukeAt57(), mid = (T.x0 + T.x1) / 2;
        // Sau bóng (dưới thân): thành sau + mặt cát của khay, vũng nôn.
        e.bong.insertAdjacentHTML('afterend', `<g data-trayback57="1" style="display:none">
          <path d="M ${f(T.x0)} ${DAT - 2} L ${f(T.x0 + 7)} ${DAT - T.back} L ${f(T.x1 - 7)} ${DAT - T.back} L ${f(T.x1)} ${DAT - 2} Z" fill="#2f7fa8" stroke="#1d5674" stroke-width="1.6" stroke-linejoin="round"/>
          <ellipse cx="${f(mid)}" cy="${DAT - T.wall + 1}" rx="${f((T.x1 - T.x0) / 2 - 7)}" ry="7.5" fill="#e9dcb5" stroke="#c4b27f" stroke-width="1"/>
          ${[-0.6, -0.3, 0, 0.25, 0.5, 0.7].map((u, n) => `<circle cx="${f(mid + u * (T.x1 - T.x0) / 2)}" cy="${f(DAT - T.wall + (n % 2 ? 3 : -1))}" r="1.6" fill="#b9a36b"/>`).join('')}</g>
          <g data-pool57="1" style="display:none"><ellipse rx="22" ry="5.5" fill="#c9a94e" stroke="#8a6d22" stroke-width="1.4"/>
          <ellipse cx="-7" cy="-1" rx="6" ry="2" fill="#a8862f"/><circle cx="6" cy="0" r="2.2" fill="#7d5a1e"/><circle cx="12" cy="1" r="1.6" fill="#7d5a1e"/><circle cx="-14" cy="1.5" r="1.4" fill="#7d5a1e"/>
          <ellipse cx="2" cy="-2.2" rx="5" ry="1.2" fill="#fff4cf" opacity=".7"/></g>`);
        C.back = e.bong.nextElementSibling;
        C.pool = C.back.nextElementSibling;
        C.pool.setAttribute('data-x', f(P.x));
        // Cuối nhóm `goc` (trên chân): thành trước của khay; hạt cát bay.
        e.goc.insertAdjacentHTML('beforeend', `<g data-tray57="1" style="display:none">
          <rect x="${f(T.x0)}" y="${DAT - T.wall}" width="${f(T.x1 - T.x0)}" height="${T.wall + 3}" rx="4" fill="#4fa3c7" stroke="#1d5674" stroke-width="1.6"/>
          <path d="M ${f(T.x0 + 5)} ${DAT - T.wall + 3} H ${f(T.x1 - 5)}" stroke="#bfe3f3" stroke-width="2.2" stroke-linecap="round"/></g>
          <g data-sand57="1" style="display:none">${Array.from({ length: SAND_N57 }, (_, n) => `<circle r="${(1.8 + (n % 3) * 0.6).toFixed(1)}" fill="${n % 2 ? '#d9c690' : '#c4b27f'}" stroke="#8f7c45" stroke-width=".6"/>`).join('')}</g>`);
        C.sand = e.goc.lastElementChild;
        C.tray = C.sand.previousElementSibling;
      }
      if (!C.pool) return;
      // VŨNG NÔN: loang ra từ 60 % tới đủ cỡ, mờ đi khi về 0.
      C.pool.style.display = puke > 0.01 ? '' : 'none';
      if (puke > 0.01) {
        const P = this._pukeAt57(), k = 0.6 + 0.4 * puke;
        C.pool.setAttribute('transform', `translate(${f(P.x)} ${f(P.y)}) scale(${f(k)} ${f(k)})`);
        C.pool.setAttribute('opacity', f(Math.min(1, puke * 1.6)));
      }
      // KHAY CÁT: hiện dần.
      for (const el of [C.back, C.tray]) { el.style.display = box > 0.01 ? '' : 'none'; if (box > 0.01) el.setAttribute('opacity', f(box)); }
      // HẠT CÁT: bay vòng cung từ chân trước ra sau lưng, rơi xuống sau hông.
      const on = sand > 0.001;
      C.sand.style.display = on ? '' : 'none';
      if (on) {
        const T = this._tray57(), nv = this.nv, from = nv.S0.x - 4, to = T.x0 - 26;
        [...C.sand.children].forEach((grain, n) => {
          const p = (sand + n / SAND_N57) % 1, x = from + (to - from) * p, y = DAT - T.wall - 4 - (30 + (n % 3) * 6) * 4 * p * (1 - p);
          grain.setAttribute('cx', f(x)); grain.setAttribute('cy', f(y));
          grain.setAttribute('opacity', f(p > 0.85 ? (1 - p) / 0.15 : 1));
        });
      }
    }

    /**
     * NÔN (chó, mèo): rướn cổ, đầu hạ, tai cụp, mắt nheo; bụng thót lại từng cơn — `times` (1…4) lần ọe, mỗi lần há miệng, đầu giật xuống —, rồi há
     * to nôn ra: một VŨNG NÔN loang ra trên sàn trước mõm. Liếm mép, ngẩng lên mệt mỏi; vũng nôn còn đó tới lúc con vật về dáng nghỉ thì mờ đi.
     */
    vomit(times = 2) {
      this._only('vomit', ['dog', 'cat']);
      const t = this.tl(), s = this.s, n = clamp(Math.round(+times || 2), 1, 4), beat = 0.55, sat = !!s.ngoi;
      let at = this._dung(t, 0);
      t.to(s, { truocY: 9, dauX: 12, dauY: 20, dau: 16, taiL: -0.5, taiR: -0.5, matY: 0.55, cuoi: -0.6, mieng: 0.15, duration: 0.35, ease: 'power2.out' }, at);
      at += 0.35;
      for (let i = 0; i < n; i++) {
        const a = at + i * beat;
        t.to(s, { sauY: -7, truocY: 13, tho: 1, dauY: 16, mieng: 0.1, gape: 0, duration: beat * 0.45, ease: 'power2.in' }, a)                       // bụng thót, lưng cong
         .to(s, { sauY: 0, truocY: 9, tho: 0, dauY: 26, dauX: 15, mieng: 0.75, gape: 0.5, duration: beat * 0.3, ease: 'power3.out' }, a + beat * 0.45)   // ọe
         .to(s, { dauY: 20, dauX: 12, mieng: 0.2, gape: 0, duration: beat * 0.25, ease: 'sine.inOut' }, a + beat * 0.75);
      }
      at += n * beat;
      // NÔN RA: há to, đầu chúi; vũng nôn loang ra trước mõm.
      t.to(s, { dauY: 30, dauX: 16, dau: 22, mieng: 0.95, gape: 0.9, sauY: -6, duration: 0.18, ease: 'power3.out' }, at);
      t.fromTo(s, { puke57: 0 }, { puke57: 1, duration: 0.45, ease: 'power2.out', immediateRender: false }, at + 0.1);
      t.to(s, { mieng: 0.2, gape: 0, sauY: 0, duration: 0.3, ease: 'sine.inOut' }, at + 0.5);
      at += 0.8;
      // Liếm mép, ngẩng lên mệt.
      t.to(s, { dauY: 8, dauX: 4, dau: 6, luoi: 0.7, mieng: 0.3, truocY: 4, duration: 0.3, ease: 'sine.out' }, at).to(s, { luoi: 0, mieng: 0.05, duration: 0.25 }, at + 0.35);
      t.to(s, { taiL: -0.6, taiR: -0.6, matY: 0.5, cuoi: -0.8, duration: 0.3 }, at);
      at += 1.2;
      this._khep(t, 0.5, at);
      return this._even57(t, sat);
    }

    /**
     * BỎ ĂN (chó, mèo, thỏ): cúi xuống bát (đạo cụ `bowl` trước mặt, như `eat`), ngửi hai cái — rồi QUAY MẶT ĐI: đầu ngẩng và rụt lại, mắt liếc ra chỗ
     * khác, tai cụp, mặt buồn; ngồi xuống (thỏ: đứng yên) đầu gục, thở dài `hold` giây (0,8…6). Triệu chứng chán ăn.
     */
    refuseFood(hold = 1.6) {
      const h = clamp(+hold || 1.6, 0.8, 6), t = this.tl(), s = this.s, sits = this.nv.loai !== 'rabbit', sat = !!s.ngoi;
      let at = this._toBowl(t);
      for (let i = 0; i < 2; i++) t.to(s, { dauY: this.bowlDip - 3, nhinY: 1.2, duration: 0.14, ease: 'sine.inOut', yoyo: true, repeat: 1 }, at + 0.05 + i * 0.3);
      at += 0.7;
      // QUAY MẶT ĐI khỏi bát.
      t.to(s, { truocY: 0, dauY: -4, dauX: -9, dau: -10, nhinX: -2, nhinY: 0, taiL: -0.6, taiR: -0.6, cuoi: -0.7, mieng: 0, matY: 0.35, duration: 0.4, ease: 'power2.out' }, at);
      at += 0.45;
      if (sits) { t.to(s, { ngoi: 1, dauY: 6, dau: 4, duration: 0.45, ease: 'power2.inOut' }, at); at += 0.45; }
      for (let a = at, i = 0; a + 0.8 <= at + h + 1e-6; a += 0.8, i++) t.to(s, { tho: i % 2 ? 0 : 1, duration: 0.8, ease: 'sine.inOut' }, a);
      at += h;
      this._khep(t, 0.45, at);
      return this._even57(t, sat);
    }

    /**
     * ĐI VỆ SINH TRONG KHAY CÁT (mèo): một KHAY CÁT hiện quanh bốn chân (con mèo đứng trong cát); NGỒI XỔM — hông hạ, đuôi dựng thẳng, mắt lim dim —
     * `hold` giây (0,8…6); rồi đứng lên cúi xuống, hai chân trước BỚI cát lấp lại, cát văng ra sau. Khay mờ đi khi xong.
     */
    useLitter(hold = 1.6) {
      this._only('useLitter', ['cat']);
      const h = clamp(+hold || 1.6, 0.8, 6), t = this.tl(), s = this.s, sat = !!s.ngoi;
      let at = this._dung(t, 0);
      t.fromTo(s, { litter57: 0 }, { litter57: 1, duration: 0.3, ease: 'power1.out', immediateRender: false }, at);
      at += 0.3;
      t.to(s, { sauY: 16, sauX: 4, truocY: -3, duoi: 32, duoiCong: 0, matY: 0.55, taiL: 0.1, taiR: 0.1, cuoi: 0.2, dauY: -2, duration: 0.4, ease: 'power2.inOut' }, at);
      at += 0.4 + h;
      // BỚI LẤP.
      t.to(s, { sauY: 0, sauX: 0, truocY: 10, dauY: 18, dauX: 6, dau: 12, duoi: 10, matY: 0.3, nhinY: 1.4, duration: 0.3, ease: 'power2.out' }, at);
      at += 0.3;
      const n = 3, beat = 0.32, total = n * beat + beat / 2;
      t.fromTo(s, { sand57: 0.001 }, { sand57: total / SAND_BEAT57, duration: total, ease: 'none', immediateRender: false }, at);
      for (let i = 0; i < n; i++) for (const [k, off] of [['tn', 0], ['tx', beat / 2]]) {
        const a = at + i * beat + off;
        t.to(s, { [k + 'X']: -12, [k + 'Y']: 0, duration: beat * 0.55, ease: 'power1.in' }, a).to(s, { [k + 'X']: 14, [k + 'Y']: 8, duration: beat * 0.45, ease: 'power1.out' }, a + beat * 0.55);
      }
      at += total;
      t.set(s, { sand57: 0 }, at);
      t.to(s, { tnX: 0, tnY: 0, txX: 0, txY: 0, truocY: 0, dauY: -3, dau: -4, duoi: 24, matY: 0.2, nhinY: 0, duration: 0.3, ease: 'power2.inOut' }, at);
      at += 0.45;
      this._khep(t, 0.45, at);
      return this._even57(t, sat);
    }

    /**
     * CHỜ CHỦ Ở CỬA (chó, mèo): ngồi quay về phía trước (phía cửa), tai vểnh, đầu ngẩng, mắt mở to nhìn chăm chăm; đuôi quét sàn chầm chậm; nghiêng đầu
     * lắng nghe; rồi NHỔM lên như nghe tiếng động ngoài cửa và ngồi xuống lại — `hold` giây (1…8).
     */
    waitAtDoor(hold = 2.4) {
      this._only('waitAtDoor', ['dog', 'cat']);
      const h = clamp(+hold || 2.4, 1, 8), t = this.tl(), s = this.s, dog = this.nv.loai === 'dog';
      t.to(s, { ngoi: 1, taiL: 0.9, taiR: 0.9, dau: -8, dauY: -5, dauX: 2, matY: 0, nhinX: 2, nhinY: -0.6, cuoi: 0.4, mieng: dog ? 0.15 : 0, duration: 0.45, ease: 'power2.out' }, 0);
      let at = 0.45;
      const beats = Math.max(2, Math.round(h / 0.5));
      this._vay(t, at, beats, dog ? 14 : 9, h / beats, dog ? -12 : 14);
      const tilt = at + 0.1 * h, rise = Math.max(tilt + 0.95, at + 0.55 * h);
      t.to(s, { dau: 4, taiL: 1, taiR: 0.55, duration: 0.25, ease: 'sine.inOut', yoyo: true, repeat: 1, repeatDelay: 0.35 }, tilt);
      t.to(s, { ngoi: 0.55, dauY: -10, dau: -12, taiL: 1, taiR: 1, duration: 0.25, ease: 'power2.out' }, rise)
       .to(s, { ngoi: 1, dauY: -5, dau: -8, duration: 0.35, ease: 'power2.inOut' }, rise + 0.55);
      at = Math.max(at + h, rise + 0.95);
      this._khep(t, 0.45, at);
      return t;
    }

    /** Số đo cho tools/acting_check.py (đợt 57, `set.careProbe` → `c57`): vũng nôn, khay cát, hạt cát, đầu, môi, bàn chân trước, thân; các mức. */
    home57Probe() {
      const C = this._h57 || {}, e = this.el, s = this.s, on = (el) => (el && el.style.display !== 'none' ? el : null), r3 = (x) => +(+x || 0).toFixed(3);
      const v = this._careView(s);
      return { pool: on(C.pool), tray: on(C.tray), sand: on(C.sand), head: e.dau, lips: e.moi, paw: e.tnBan, body: e.thanE,
               puke: r3(s.puke57), litter: r3(s.litter57), sit: r3(s.ngoi), ears: r3((+v.taiL + +v.taiR) / 2), hips: r3(s.sauY), lift: r3(this.careLevel ? Math.max(0, ...[...(this.heldBy38 || [])].map((rig) => +(rig.s && rig.s.petPaw) || 0)) : 0) };
    }
  });
  // Ba loài khác nhau: thỏ không nôn được (sinh lý), không dùng khay cát của mèo, không chờ ở cửa.
  RigThu.DONG_TAC.dog.push('vomit', 'refuseFood', 'waitAtDoor');
  RigThu.DONG_TAC.cat.push('vomit', 'refuseFood', 'useLitter', 'waitAtDoor');
  RigThu.DONG_TAC.rabbit.push('refuseFood');
  Object.assign(RigThu.TEN_DONG_TAC, { vomit: 'Nôn', refuseFood: 'Bỏ ăn', useLitter: 'Đi vệ sinh khay cát', waitAtDoor: 'Chờ chủ ở cửa' });
};
