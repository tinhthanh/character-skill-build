// runtime/person/xray77.js — đợt 77: position a pet for an X-ray (`xrayPosition`) — lay it on its side on the table, hold its front and hind legs
// stretched out, keep it still while the picture is taken (a short flash on the pet), then let it up.
// Methods of `RigSVG`, installed by runtime/rig-svg.js: `this` is the rig, `RigSVG` its class.
//
// ĐỢT 77 — CHỤP X-QUANG. Như đợt 50 A / 73: quay nghiêng về con vật (`_care38`) ở phía đầu nó; con vật đọc kênh tay người (runtime/pet/xray77.js):
// `petXray77` — nằm nghiêng, chân duỗi; `petXflash77` — chớp lúc chụp. Hai tay NẮM hai bàn chân phía người xem: bàn chân trước (`paw`) và bàn chân sau
// (`hind77` — RigThu#carePoint), mỗi tay một chân (chọn cách chia để cả hai tay với tới); kéo nhẹ cho duỗi thẳng suốt lúc giữ. Mắt nheo lúc chớp.

import { mix } from './shared.js';

export const XRAY77 = { READY: 1.1, FLASH: 0.5, LET_GO: 0.35 };          // giây: nằm xuống + nắm chân xong; chớp ở giữa lúc giữ; buông

export default (RigSVG) => mix(RigSVG, class {
  /** Số đo (đợt 77 — tools/check.html, tools/acting_check.py qua `set.careProbe()` → `c77`): hai lòng bàn tay, tay nào nắm chân nào, các mức. */
  xray77Probe() {
    const e = this.el, s = this.s, r3 = (v) => +(+v || 0).toFixed(3);
    const at = (el, y) => { if (!el || !el.getScreenCTM || !el.getScreenCTM()) return null; const q = new DOMPoint(0, y).matrixTransform(el.getScreenCTM()); return { x: q.x, y: q.y, px: true }; };
    return { palmL: at(e.coTayL, 10), palmR: at(e.coTayR, 10), front: this._front77 || null, pose: r3(s.petXray77), flash: r3(s.petXflash77) };
  }

  /**
   * ĐẶT TƯ THẾ CHỤP X-QUANG: quay nghiêng về con vật `target` (trên bàn khám), cúi; con vật NẰM NGHIÊNG xuống, hai tay nắm bàn chân trước và bàn chân
   * sau phía người xem, kéo DUỖI ra (trước ra trước, sau ra sau) và giữ yên `hold` giây (1.5…6); giữa lúc giữ máy chụp — một cái CHỚP sáng trên con
   * vật, người nheo mắt. Buông, con vật dậy; vuốt lưng, cười.
   */
  xrayPosition(target = null, { hold = 2.4 } = {}) {
    if (!(Number.isFinite(hold) && hold >= 1.5 && hold <= 6)) throw new Error(`[character] xrayPosition: hold must be 1.5…6 seconds of holding still, got ${JSON.stringify(hold)}`);
    const t = this.tl(), s = this.s, c = this._care38(t, target, 'xrayPosition', 0.3), { k, o, dir } = c;
    const F = c.spot('paw', 'petXray77', 1), H = c.pet ? c.spot('hind77', 'petXray77', 1) : { x: F.x - dir * 60, y: F.y }, S = c.spot('back'), E = c.spot('eye');
    // Mỗi tay một chân: cách chia nào cả hai tay với tới (ít hụt nhất) thì dùng; bằng nhau thì tay gần (phía đầu) nắm chân trước.
    const grip = (side, P, pull = 0) => c.arm(side, P.x + pull * (P === F ? -dir : dir), P.y + 6, 15);
    const miss = (a, b) => (+a.short || 0) + (+b.short || 0);
    const way1 = [grip(k, F), grip(o, H)], way2 = [grip(o, F), grip(k, H)];
    const front = miss(...way2) + 0.5 < miss(...way1) ? o : k, back = front === k ? o : k;
    this._front77 = front;
    const f0 = grip(front, F), h0 = grip(back, H), f1 = grip(front, F, 2.5), h1 = grip(back, H, 2.5);
    const rf = c.arm(front, F.x, F.y - 16, 15), rh = c.arm(back, H.x, H.y - 16, 15);
    // 0. Hai tay tới trên hai bàn chân; con vật nằm nghiêng ra, chân duỗi.
    t.to(s, { ['bat' + front]: rf.bat, ['cang' + front]: rf.cang, ['bat' + back]: rh.bat, ['cang' + back]: rh.cang, dauY: 8, cuoi: 0.45, chum: 0.15, mayL: 0.3, mayR: 0.3, duration: 0.45, ease: 'power2.out' }, 0.05);
    t.set(s, { ['tay' + k]: 'nam', ['tay' + o]: 'nam' }, 0.1);
    t.to(s, { petXray77: 1, duration: 0.8, ease: 'sine.inOut' }, 0.1);
    if (c.pet) { (this.caring || (this.caring = new Set())).add(c.pet); t.to(s, { onTopL: 1, onTopR: 1, careFront: 1, duration: 0.02 }, 0.12); }
    c.look({ x: (F.x + H.x) / 2, y: (F.y + H.y) / 2 }, 0.1, { d: 0.45 });
    // 1. Nắm hai bàn chân, kéo nhẹ cho duỗi thẳng, giữ yên.
    t.to(s, { ['bat' + front]: f0.bat, ['cang' + front]: f0.cang, ['bat' + back]: h0.bat, ['cang' + back]: h0.cang, duration: 0.35, ease: 'sine.out' }, 0.6);
    const X0 = XRAY77.READY, E1 = X0 + hold;
    t.to(s, { ['bat' + front]: f1.bat, ['cang' + front]: f1.cang, ['bat' + back]: h1.bat, ['cang' + back]: h1.cang, duration: 0.4, ease: 'sine.inOut' }, X0);
    // 2. CHỤP: chớp sáng trên con vật giữa lúc giữ; người nheo mắt, miệng mím.
    const shot = X0 + hold * XRAY77.FLASH;
    t.to(s, { petXflash77: 1, duration: 0.06, ease: 'none' }, shot).to(s, { petXflash77: 0, duration: 0.4, ease: 'power2.in' }, shot + 0.12);
    t.to(s, { matY: 0.55, chum: 0.3, duration: 0.08 }, shot).to(s, { matY: this.NGHI.matY, chum: 0.15, duration: 0.3 }, shot + 0.3);
    // 3. Buông: tay nhấc khỏi chân, con vật dậy; vuốt lưng, cười.
    t.to(s, { ['bat' + front]: rf.bat, ['cang' + front]: rf.cang, ['bat' + back]: rh.bat, ['cang' + back]: rh.cang, duration: 0.3, ease: 'power2.out' }, E1);
    t.to(s, { petXray77: 0, duration: 0.7, ease: 'sine.inOut' }, E1 + 0.15);
    if (c.pet) t.to(s, { onTopL: 0, onTopR: 0, careFront: 0, duration: 0.02 }, E1 + 0.3);
    const end = this._finish55(t, c, E1 + XRAY77.LET_GO, E, { stroke: [c.arm(o, S.x + dir * 8, S.y - 1, 15), c.arm(o, S.x - dir * 8, S.y + 1, 15)] });
    this._khep(t, 0.5, end, { ...c.keep, petXray77: 0, petXflash77: 0 });
    return t;
  }
}, {
  lists: { DONG_TAC: ['xrayPosition'] },      // đợt 77 — chụp X-quang
});
