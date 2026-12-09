// runtime/pet/surgery59.js — đợt 59: the pet's side of the pre-surgery steps (runtime/person/surgery59.js) — the shaved patch on the near front leg,
// the iodine mark on it (both stay), and calm, half-closed eyes under the oxygen mask.
// Methods of `RigThu`, installed by runtime/rig-thu.js: `this` is the rig, `RigThu` its class.
//
// Như đợt 55: con vật đọc kênh của NGƯỜI đang làm (tập `heldBy38`) mỗi lần vẽ. Mảng da cạo và vệt i-ốt KHÔNG có trong markup: `_veSurgery59` dựng chúng
// lần đầu cần, ngay dưới băng chân (băng quấn sau thì che lên), dọc đoạn khuỷu → bàn chân như băng (`_legNear`).

import { clamp, pha, mix } from './shared.js';

const SHAVE_FROM59 = 0.26, SHAVE_LEN59 = 0.4;      // mảng cạo: từ 26 % đoạn khuỷu → bàn chân, dài tới 40 % khi cạo xong

export default (RigThu) => mix(RigThu, class {
  // Mức các kênh đợt 59 gộp từ những người đang làm / đã làm: mảng cạo, vệt i-ốt, lim dim. Không có gì: null.
  _surgery59Levels() {
    let shave = 0, iodine = 0, calm = 0;
    for (const rig of this.heldBy38 || []) {
      const q = rig && rig.s;
      if (!q) continue;
      shave = Math.max(shave, clamp(+q.petShave59 || 0, 0, 1)); iodine = Math.max(iodine, clamp(+q.petIodine59 || 0, 0, 1)); calm = Math.max(calm, clamp(+q.petCalm59 || 0, 0, 1));
    }
    if (!shave && !iodine && !calm) return null;
    return { shave, iodine, calm };
  }

  // Phần cộng vào nét mặt (`_careView`): dưới mặt nạ oxy — mắt lim dim. Không có gì thì null.
  _surgery59View() {
    const L = this._surgery59Levels();
    if (!L || !L.calm) return null;
    return { matY: (v) => Math.max(v, 0.5 * L.calm) };
  }

  // Vẽ phần đợt 59 (sau phần chân): mảng da hồng nhạt (lông cạo) và vệt i-ốt nâu cam dọc ống chân trước phía người xem.
  _veSurgery59() {
    const L = this._surgery59Levels();
    if (!L && !this._s59) return;
    const e = this.el, nv = this.nv, f = (v) => v.toFixed(2), Z = L || { shave: 0, iodine: 0 };
    if (!this._s59) this._s59 = {};
    const C = this._s59;
    if ((Z.shave > 0.01 || Z.iodine > 0.01) && !C.shave && e.bang) {
      const w = nv.chanT.rong;
      e.bang.insertAdjacentHTML('beforebegin', `<path data-shave59="1" stroke="#f4cfc4" stroke-width="${f(w * 0.82)}" fill="none" stroke-linecap="round" style="display:none"/>
        <path data-iodine59="1" stroke="#a8551c" stroke-opacity=".78" stroke-width="${f(w * 0.7)}" fill="none" stroke-linecap="round" style="display:none"/>`);
      C.shave = e.bang.parentNode.querySelector('[data-shave59]'); C.iodine = e.bang.parentNode.querySelector('[data-iodine59]');
    }
    if (!C.shave) return;
    const seg = (el, from, len) => {
      if (!(len > 0.01) || !this._legNear) { el.style.display = 'none'; return; }
      const { J, ban } = this._legNear, a = { x: pha(J.x, ban.x, from), y: pha(J.y, ban.y, from) }, b = { x: pha(J.x, ban.x, from + len), y: pha(J.y, ban.y, from + len) };
      el.style.display = ''; el.setAttribute('d', `M ${f(a.x)} ${f(a.y)} L ${f(b.x)} ${f(b.y)}`);
    };
    seg(C.shave, SHAVE_FROM59, SHAVE_LEN59 * Z.shave);
    seg(C.iodine, SHAVE_FROM59 + 0.03, (SHAVE_LEN59 - 0.06) * Z.iodine);
  }

  /** Số đo cho tools/acting_check.py (đợt 59, `set.careProbe` → `c59`): mảng cạo, vệt i-ốt, mức lim dim, ống chân, đầu, mõm. */
  surgery59Probe() {
    const C = this._s59 || {}, L = this._surgery59Levels() || { shave: 0, iodine: 0, calm: 0 }, on = (el) => (el && el.style.display !== 'none' ? el : null), r3 = (x) => +(+x || 0).toFixed(3);
    return { shave: on(C.shave), iodine: on(C.iodine), shaveLevel: r3(L.shave), iodineLevel: r3(L.iodine), calm: r3(L.calm), leg: this.el.tn, head: this.el.dau, lips: this.el.moi };
  }
});
