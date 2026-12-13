// runtime/pet/perch75.js — đợt 75: a pet JUMPS ONTO a piece of furniture (sofa, table, counter) and back DOWN to the floor.
// Methods of `RigThu`, installed by runtime/rig-thu.js: `this` is the rig, `RigThu` its class.
//
// Rig 2D không biết căn phòng: nó chỉ chạy lấy đà (`run`, đơn vị khung, có dấu), nhún, bật một cú (`leap`) theo đường vòng cung nhỏ của chính nó và
// đáp xuống (lún rồi bật). ĐỘ CAO thật (mặt hộp trong phòng) do bối cảnh 3D nâng — `set.lift(rig, y, PERCH75.LEAP, …)` đúng lúc bay, tính từ CUỐI bước
// (`PERCH75.TAIL` giây trước khi bước xong; tools/scene.py), nên lúc đứng dậy / quay đầu ở đầu bước dài ngắn thế nào cũng khớp.

import { clamp, mix } from './shared.js';

// Nhịp (giây): nhún lấy đà, bay, đáp (lún rồi bật), khép. TAIL = từ lúc rời đất tới hết bước.
const CROUCH = 0.3, LEAP = 0.5, LAND = 0.3, CLOSE = 0.4;
export const PERCH75 = { CROUCH, LEAP, LAND, CLOSE, TAIL: LEAP + LAND + CLOSE };
const ARC = { up: 22, down: 14 };          // độ vồng riêng của rig (đơn vị khung) — phần nâng lên mặt hộp là của bối cảnh

export default (RigThu) => {
  mix(RigThu, class {
    /**
     * NHẢY LÊN đồ đạc: `jumpOnto({ run: 60, leap: 40 })` — chạy lấy đà `run` đơn vị khung (có dấu: + sang phải màn hình), nhún, bật `leap` đơn vị
     * theo đường vòng cung rồi đáp xuống. Trong bối cảnh 3D, tools/scene.py nâng nó lên mặt hộp (`set.lift`) đúng lúc bay.
     */
    jumpOnto({ run = 0, leap = 0, perch = null } = {}) { return this._perch75('up', run, leap, perch); }

    /** NHẢY XUỐNG sàn: `jumpDown({ leap: 30 })` — nhún ở mép, bật xuống theo vòng cung thấp, đáp, lún rồi bật. */
    jumpDown({ run = 0, leap = 0, perch = null } = {}) { return this._perch75('down', run, leap, perch); }

    // `perch`: hàm gọi mỗi lần DỰNG xong bước (`sequence` có thể dựng hai lần — hàm phải lặp lại được) (bối cảnh 3D đặt độ cao mới — `set.elevate` — để các bước dựng sau nhắm theo chỗ mới).
    _perch75(way, run, leap, perch) {
      const name = way === 'up' ? 'jumpOnto' : 'jumpDown';
      for (const [key, v] of [['run', run], ['leap', leap]]) if (typeof v !== 'number' || !isFinite(v) || Math.abs(v) > 600) throw new Error(`[character] ${name}: ${key} must be a number of frame units (−600…600) — got ${v}`);
      if (this.s.nam > 0.5 || this.s.flop > 0.5) throw new Error(`[character] ${name}: the pet is lying down — "standUp" first`);
      const t = this.tl(), s = this.s, x0 = s.x;
      let at = this._dung(t, 0);
      const held = s.huong < 0 ? -1 : 1, dir = run + leap < 0 ? -1 : run + leap > 0 ? 1 : held;
      at = this._quayVe(t, at, dir);
      t.to(s, { taiL: 0.7, taiR: 0.7, cuoi: 0.6, duration: 0.2 }, 0);
      at = this._buocToi(t, at, run, x0);
      const x1 = x0 + (Math.abs(run) < 3 ? 0 : run), x2 = x1 + leap;
      // Nhún: hông hạ, ngực hạ, đầu ngẩng về phía chỗ sẽ đáp; đuôi vung lên.
      t.to(s, { x: x1, truocY: way === 'up' ? 8 : 5, sauY: way === 'up' ? 12 : 7, dauY: way === 'up' ? -3 : 2, duoi: 18, tnX: 0, txX: 0, snX: 0, sxX: 0, tnY: 0, txY: 0, snY: 0, sxY: 0,
                duration: CROUCH, ease: 'power2.in' }, at);
      at += CROUCH;
      // Bay: x đi đều, y riêng của rig theo nửa vòng sin; chân trước với ra trước, chân sau duỗi ra sau, tai dẹp.
      const arc = ARC[way], fly = { _u: 0, get u() { return this._u; }, set u(v) { this._u = v; s.x = x1 + (x2 - x1) * v; s.y = -arc * Math.sin(Math.PI * v); } };
      t.to(fly, { u: 1, duration: LEAP, ease: 'none' }, at);
      t.to(s, { truocY: -4, sauY: -2, tnX: 12, txX: 12, snX: -12, sxX: -12, tnY: 6, txY: 6, snY: 4, sxY: 4, taiL: -0.5, taiR: -0.5, duoi: 26, dauY: 0,
                duration: LEAP * 0.45, ease: 'power2.out' }, at);
      t.to(s, { tnX: 4, txX: 4, snX: -2, sxX: -2, tnY: 0, txY: 0, snY: 0, sxY: 0, duration: LEAP * 0.45, ease: 'power1.in' }, at + LEAP * 0.55);
      at += LEAP;
      // Đáp: lún xuống rồi bật lại; tai dựng.
      t.to(s, { y: 0, truocY: 8, sauY: 7, tnX: 0, txX: 0, snX: 0, sxX: 0, taiL: 0.8, taiR: 0.8, duoi: -6, duration: LAND * 0.4, ease: 'power2.out' }, at);
      t.to(s, { truocY: 0, sauY: 0, duration: LAND * 0.6, ease: 'power2.out' }, at + LAND * 0.4);
      at += LAND;
      this._khep(t, CLOSE, at, { x: x2, huong: dir });
      if (typeof perch === 'function') perch();
      return t;
    }

    /** Số đo cho tools/acting_check.py (đợt 75): độ vồng riêng của rig lúc này (đơn vị khung) và chỗ đứng ngang. */
    perch75Probe() { return { air: +clamp(-(this.s.y || 0), 0, 99).toFixed(2), x: +(+this.s.x || 0).toFixed(2) }; }
  });
  for (const kind of ['cat', 'dog', 'rabbit']) if (RigThu.DONG_TAC[kind]) RigThu.DONG_TAC[kind].push('jumpOnto', 'jumpDown');
  Object.assign(RigThu.TEN_DONG_TAC, { jumpOnto: 'Nhảy lên ghế / bàn', jumpDown: 'Nhảy xuống sàn' });
};
