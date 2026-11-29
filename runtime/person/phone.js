// runtime/person/phone.js — đợt 51: reading a phone held in front of the chest (`readPhone`) — the third-person half of the
// first-person phone shot (runtime/phone-view.js, tools/scene.py `"view": { "phone": … }`).
// Methods of `RigSVG`, installed by runtime/rig-svg.js: `this` is the rig, `RigSVG` its class.
//
// ĐỌC ĐIỆN THOẠI: đưa máy lên trước ngực, MẶT LƯNG quay ra ngoài (màn hình hướng vào người đọc — người xem chỉ thấy lưng máy, như ngoài
// đời), cúi nhìn, mắt lướt theo dòng chữ, ngón cái vuốt (máy nghiêng khẽ), cười nhẹ khi đọc xong. Là dáng nối với góc nhìn thứ nhất:
// cắt vào góc nhìn điện thoại từ dáng này, cắt ra vẫn thấy người đang đọc. Máy đang cất (`holdsHidden`) thì lấy ra rồi cất lại.

import { TAP_POSE, LOOK_DOWN, mix } from './shared.js';

export default (RigSVG) => mix(RigSVG, class {
  /**
   * ĐỌC ĐIỆN THOẠI trong `hold` giây (0,2–60): máy trước ngực, lưng máy quay ra ngoài, đầu cúi, mắt lướt theo dòng. Phải có điện thoại
   * trong tay (đang cất cũng được: lấy ra, xong cất lại). `keep`: giữ nguyên dáng đọc cho bước sau.
   */
  readPhone(hold = 2, { side = 'auto', keep = false } = {}) {
    if (!(typeof hold === 'number' && hold >= 0.2 && hold <= 60)) throw new Error(`[character] readPhone(hold): hold is 0.2–60 seconds — got ${JSON.stringify(hold)}`);
    const t = this.tl(), s = this.s, N = this.NGHI;
    const phoneIn = (k) => this.holds[k] && this.el['item' + k] && this.el['item' + k].querySelector('[data-back]');
    const k = side === 'L' || side === 'R' ? side : ['R', 'L'].find((x) => phoneIn(x) && s['item' + x] > 0.5) || ['R', 'L'].find(phoneIn);
    if (!k || !phoneIn(k)) throw new Error('[character] readPhone: the character is not holding a phone — give it one: createCharacter(host, { id, items: { R: "phone" } })');
    const m = k === 'L' ? -1 : 1;
    if (s['item' + k] <= 0.5) t.to(s, { ['item' + k]: 1, duration: 0.2, ease: 'power1.out' }, 0);
    this._openUp(t);
    t.to(s, { ['carry' + k]: 0, duration: 0.15 }, 0);
    t.to(s, { ['bat' + k]: TAP_POSE.hold[0], ['cang' + k]: TAP_POSE.hold[1], ['itemZoom' + k]: 1.35, ['itemBack' + k]: 1, ['itemTilt' + k]: 0,
              dauY: LOOK_DOWN.head, dau: N.dau + m * 2, nhinY: LOOK_DOWN.eyes, matY: LOOK_DOWN.lids, nhinX: m * 0.4, cuoi: 0.45, duration: 0.45, ease: 'power2.out' }, 0);
    // Đọc: mắt lướt từ đầu dòng tới cuối dòng, mỗi dòng ~1,1 s; ngón cái vuốt — máy nghiêng khẽ rồi về.
    const lines = Math.max(1, Math.round(hold / 1.1)), each = hold / lines;
    for (let n = 0; n < lines; n++) {
      const a = 0.45 + n * each;
      t.to(s, { nhinX: -m * 0.5, duration: each * 0.2, ease: 'sine.inOut' }, a);
      t.to(s, { nhinX: m * 0.6, duration: each * 0.7, ease: 'sine.inOut' }, a + each * 0.22);
      t.to(s, { ['itemTilt' + k]: 3, duration: 0.18, ease: 'sine.inOut', yoyo: true, repeat: 1 }, a + each * 0.55);
    }
    if (hold > 1.2) t.to(s, { cuoi: 0.85, duration: 0.3 }, 0.45 + hold * 0.75);
    this._khep(t, 0.45, 0.45 + hold, keep ? { ['bat' + k]: TAP_POSE.hold[0], ['cang' + k]: TAP_POSE.hold[1], ['itemZoom' + k]: 1.35, ['itemBack' + k]: 1, ['carry' + k]: 0 } : {});
    return t;
  }
}, {
  lists: { WITH_ITEM: ['readPhone'] },      // đợt 51 — cần một điện thoại
});
