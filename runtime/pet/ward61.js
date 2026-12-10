// runtime/pet/ward61.js — đợt 61: the pet's side of the inpatient-ward steps (runtime/person/ward61.js) — the IV stand behind its shoulders, the bag on
// the hook, the line down to the near front leg (all three stay), and half-closed eyes while it feeds from the bottle.
// Methods of `RigThu`, installed by runtime/rig-thu.js: `this` is the rig, `RigThu` its class.
//
// Như đợt 55 / 60: con vật đọc kênh của NGƯỜI đang làm (tập `heldBy38`) mỗi lần vẽ. Cây treo dịch, túi và dây KHÔNG có trong markup: `_veWard61` dựng
// chúng lần đầu cần, trong nhóm `lan` (hệ của thân và chân): cây + túi là phần tử ĐẦU của nhóm (sau mọi thứ — thân che chân cây), dây truyền ngay sau
// chân gần (đè lên thân và chân, tới chỗ dán băng keo trên ống chân trước).

import { DAT, clamp, pha, mix } from './shared.js';

const HOOK_Y61 = 92;               // móc treo ở đỉnh cây (khung 400 × 330: cao hơn đỉnh đầu mọi giống ~40 đơn vị)
const TAPE_AT61 = 0.4;              // chỗ dán dây: 40 % đoạn khuỷu → bàn chân
const BAG_H61 = 33;                 // túi dài chừng ấy dưới móc

export default (RigThu) => mix(RigThu, class {
  _ward61Levels() {
    let drip = 0, suck = 0;
    for (const rig of this.heldBy38 || []) {
      const q = rig && rig.s;
      if (!q) continue;
      drip = Math.max(drip, clamp(+q.petDrip61 || 0, 0, 1)); suck = Math.max(suck, clamp(+q.petSuck61 || 0, 0, 1));
    }
    if (!drip && !suck) return null;
    return { drip, suck };
  }

  // Phần cộng vào nét mặt (`_careView`): đang bú — mắt lim dim. Không có gì thì null.
  _ward61View() {
    const L = this._ward61Levels();
    if (!L || !L.suck) return null;
    return { matY: (v) => Math.max(v, 0.45 * L.suck) };
  }

  // Cây treo dịch (hệ `lan`): sau vai (người đứng ở phía đầu với tới móc ngay trên đầu nó; dây xuống chân trước ngắn), cố định theo dáng nghỉ của giống.
  _pole61() { const nv = this.nv; return { x: nv.S0.x - nv.dayThan * 0.25, top: HOOK_Y61 }; }

  // Chỗ dán dây trên ống chân trước gần (hệ `lan`).
  _tape61() {
    if (!this._legNear) return null;
    const { J, ban } = this._legNear;
    return { x: pha(J.x, ban.x, TAPE_AT61), y: pha(J.y, ban.y, TAPE_AT61) };
  }

  /** Điểm cho người làm (`carePoint`): 'drip61' — móc treo ở đỉnh cây; 'drip61leg' — chỗ dán dây trên ống chân trước. Khung 400 × 330. */
  _drip61Point(which) {
    const e = this.el;
    if (which === 'drip61') { const P = this._pole61(); return this._framePoint(e.lan, P.x, P.top); }
    const T = this._tape61() || { x: this.nv.S0.x, y: DAT - 20 };
    return this._framePoint(e.lan, T.x, T.y);
  }

  // Vẽ phần đợt 61: cây treo dịch (hiện dần), túi trên móc, dây truyền dài dần tới chân, băng keo.
  _veWard61() {
    const L = this._ward61Levels();
    if (!L && !this._w61) return;
    const e = this.el, f = (v) => v.toFixed(2), v = L ? L.drip : 0;
    if (!this._w61) this._w61 = {};
    const C = this._w61;
    if (v > 0.01 && !C.pole && e.lan && e.chanGan) {
      const P = this._pole61(), b = P.top + 4;
      e.lan.insertAdjacentHTML('afterbegin', `<g data-pole61="1" style="display:none">
        <path d="M ${f(P.x)} ${f(DAT)} V ${f(P.top + 2)} M ${f(P.x - 16)} ${f(DAT)} L ${f(P.x)} ${f(DAT - 10)} L ${f(P.x + 16)} ${f(DAT)}" stroke="#9aa6b2" stroke-width="3" fill="none" stroke-linecap="round" stroke-linejoin="round"/>
        <path d="M ${f(P.x - 9)} ${f(P.top + 2)} H ${f(P.x + 9)} M ${f(P.x + 9)} ${f(P.top + 2)} q 0 4 -3 4" stroke="#7d8a96" stroke-width="2" fill="none" stroke-linecap="round"/>
        <g data-bag61="1" style="display:none"><path d="M ${f(P.x + 6 - 9)} ${f(b + 3)} Q ${f(P.x + 6)} ${f(b)} ${f(P.x + 6 + 9)} ${f(b + 3)} L ${f(P.x + 6 + 9.5)} ${f(b + 28)} Q ${f(P.x + 6)} ${f(b + 33)} ${f(P.x + 6 - 9.5)} ${f(b + 28)} Z" fill="#eef7fb" fill-opacity=".9" stroke="#5f7f99" stroke-width="1"/>
          <path d="M ${f(P.x + 6 - 8.2)} ${f(b + 9)} H ${f(P.x + 6 + 8.2)} L ${f(P.x + 6 + 8.6)} ${f(b + 27.5)} Q ${f(P.x + 6)} ${f(b + 31.5)} ${f(P.x + 6 - 8.6)} ${f(b + 27.5)} Z" fill="#cde8f6"/>
          <rect x="${f(P.x + 6 - 2.2)}" y="${f(b + BAG_H61 - 2)}" width="4.4" height="9" rx="1.6" fill="#f4fbff" stroke="#5f7f99" stroke-width=".8"/>
          <ellipse cx="${f(P.x + 6)}" cy="${f(b + BAG_H61 + 3.5)}" rx="1.2" ry="1.6" fill="#7fc8e8"/></g></g>`);
      C.pole = e.lan.firstElementChild; C.bag = C.pole.querySelector('[data-bag61]');
      e.chanGan.insertAdjacentHTML('afterend', `<g data-line61="1" style="display:none"><path data-tube61="1" stroke="#dfeaf2" stroke-opacity=".95" stroke-width="2.2" fill="none" stroke-linecap="round"/>
        <path data-tube61edge="1" stroke="#8fa3b4" stroke-width=".7" fill="none" stroke-linecap="round"/>
        <rect data-tape61="1" width="11" height="6" rx="1.2" fill="#f7f2e6" stroke="#c9b99a" stroke-width=".7" style="display:none"/></g>`);
      C.line = e.chanGan.nextElementSibling;
    }
    if (!C.pole) return;
    C.pole.style.display = v > 0.01 ? '' : 'none';
    C.pole.setAttribute('opacity', f(clamp(v / 0.3, 0, 1)));
    C.bag.style.display = v >= 0.5 ? '' : 'none';
    const T = this._tape61(), run = clamp((v - 0.5) / 0.45, 0, 1);
    C.line.style.display = v >= 0.5 && T && run > 0.02 ? '' : 'none';
    if (C.line.style.display === 'none') return;
    // Dây: từ đáy bầu nhỏ giọt, võng xuống qua thân, tới chỗ dán — vẽ tới `run` của quãng (bezier bậc hai, cắt bằng de Casteljau).
    const P = this._pole61(), a = { x: P.x + 6, y: P.top + 4 + BAG_H61 + 7 }, ctl = { x: pha(a.x, T.x, 0.55), y: Math.max(a.y, T.y) + 18 }, b = T;
    const q = (u) => ({ x: (1 - u) * (1 - u) * a.x + 2 * (1 - u) * u * ctl.x + u * u * b.x, y: (1 - u) * (1 - u) * a.y + 2 * (1 - u) * u * ctl.y + u * u * b.y });
    const c1 = { x: pha(a.x, ctl.x, run), y: pha(a.y, ctl.y, run) }, end = q(run);
    const d = `M ${f(a.x)} ${f(a.y)} Q ${f(c1.x)} ${f(c1.y)} ${f(end.x)} ${f(end.y)}`;
    C.line.querySelector('[data-tube61]').setAttribute('d', d); C.line.querySelector('[data-tube61edge]').setAttribute('d', d);
    const tape = C.line.querySelector('[data-tape61]');
    tape.style.display = v >= 0.99 ? '' : 'none';
    if (v >= 0.99) { const { J, ban } = this._legNear, g = Math.atan2(ban.y - J.y, ban.x - J.x) * 180 / Math.PI; tape.setAttribute('x', f(-5.5)); tape.setAttribute('y', f(-3)); tape.setAttribute('transform', `translate(${f(T.x)} ${f(T.y)}) rotate(${f(g - 90)})`); }
  }

  /** Số đo cho tools/acting_check.py (đợt 61, `set.careProbe` → `c61`): cây, túi, dây, băng keo, mức; đầu, mõm, chân. */
  ward61Probe() {
    const C = this._w61 || {}, L = this._ward61Levels() || { drip: 0, suck: 0 }, on = (el) => (el && el.style.display !== 'none' && (!el.parentNode || !el.parentNode.style || el.parentNode.style.display !== 'none') ? el : null), r3 = (x) => +(+x || 0).toFixed(3);
    const P = this._pole61(), m = this.el.lan && this.el.lan.getScreenCTM && this.el.lan.getScreenCTM(), q = m ? new DOMPoint(P.x, P.top).matrixTransform(m) : null;
    return { hook: C.pole && C.pole.style.display !== 'none' && q ? { x: q.x, y: q.y, px: true } : null, pole: on(C.pole), bag: C.pole && C.pole.style.display !== 'none' ? on(C.bag) : null, line: on(C.line), tape: C.line && C.line.style.display !== 'none' ? on(C.line.querySelector('[data-tape61]')) : null,
             dripLevel: r3(L.drip), suck: r3(L.suck), head: this.el.dau, lips: this.el.moi, leg: this.el.tn };
  }
});
