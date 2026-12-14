// runtime/pet/party87.js — đợt 87: a pet wears a BIRTHDAY PARTY HAT — `wear('partyHat')` (scene "wears": "partyHat"): a striped paper cone with
// a pompom, tilted on top of the head, between the ears; it follows the head through every action.
// Methods of `RigThu`, installed by runtime/rig-thu.js: `this` is the rig, `RigThu` its class.

import { mix } from './shared.js';

export const PARTY_HAT87 = (r, k) => `<g data-partyhat87="1" style="display:none"><g transform="translate(${(r * 0.12).toFixed(2)} ${(-r * 0.78).toFixed(2)}) rotate(14) scale(${k.toFixed(3)})">
    <path d="M -11 0 L 0 -34 L 11 0 Q 0 4 -11 0 Z" fill="#3fa9f5" stroke="#1d5f8c" stroke-width="1.3" stroke-linejoin="round"/>
    <path d="M -8.4 -8 L 7.6 -11 M -5.8 -16 L 5 -19 M -3.3 -24 L 2.5 -26" stroke="#ffd23f" stroke-width="2.6" stroke-linecap="round"/>
    <path d="M -11 0 Q 0 4 11 0" stroke="#ff5fa2" stroke-width="2.6" fill="none" stroke-linecap="round"/>
    <circle cx="0" cy="-35" r="4.4" fill="#ff5fa2" stroke="#a3245c" stroke-width="1"/>
  </g></g>`;

export default (RigThu) => mix(RigThu, class {
  // Vẽ (cạnh `_veMusic86`): mũ trong nhóm đầu (tâm đầu ở 0, 0) — dựng lần đầu đội.
  _veParty87() {
    const on = this.wearing && this.wearing.has('partyHat'), e = this.el;
    if (!on && !this._h87) return;
    if (!this._h87 && e.dau) {
      const r = this.nv.dau.r;
      e.dau.insertAdjacentHTML('beforeend', PARTY_HAT87(r, Math.max(0.8, r / 30)));
      this._h87 = e.dau.lastElementChild;
    }
    if (this._h87) this._h87.style.display = on ? '' : 'none';
  }

  /** Số đo (đợt 87 — tools/acting_check.py qua `set.careProbe()` → `c87`): mũ sinh nhật (khi đang đội), đầu. */
  party87Probe() {
    const h = this._h87 && this._h87.style.display !== 'none' ? this._h87 : null;
    return { hat: h, face: this.el.dau || null };
  }
});
