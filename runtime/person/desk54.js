// runtime/person/desk54.js — đợt 54: the front desk and the software screen — show a tablet screen and point at it (`showScreen`), sign a form on a
// clipboard / tablet (`signForm`), print and tear off a receipt (`printReceipt`), show the vaccination booklet and the next date (`vaccineCard`).
// Methods of `RigSVG`, installed by runtime/rig-svg.js: `this` is the rig, `RigSVG` its class.
//
// ĐỢT 54 — QUẦY LỄ TÂN & MÀN HÌNH PHẦN MỀM.
// • KHOE MÀN HÌNH / SỔ TIÊM (`_present54`): món đồ (máy tính bảng / sổ tiêm — runtime/desk54-items.js) đưa lên trước ngực, phóng to cho đọc được,
//   người hơi quay về người nghe; NGÓN TRỎ tay kia chỉ TRÚNG điểm `data-spot54` trên món đồ (đo bằng hình thật lúc dựng — `_deskSpot`), chạm hai nhịp,
//   mắt nhìn sang người nghe rồi về màn hình. Sổ tiêm mở ra (kênh `open54L/R`: bìa → hai trang) trước khi chỉ, gập lại lúc xong.
// • KÝ TÊN (`signForm`): bìa kẹp / máy tính bảng trước ngực, BÚT (dụng cụ 54 — dựng vào markup lần đầu dùng) trong tay kia đi dọc ô ký, nét chữ ký
//   hiện dần (kênh `sign54L/R` 0…1 → stroke-dashoffset của `data-sign54`; nét ấy được thêm vào bìa kẹp lần đầu ký). Chữ ký GIỮ sau động tác.
// • IN HOÁ ĐƠN (`printReceipt`): tờ giấy trồi lên từ khe máy in (đạo cụ `printer` — `prop.slot`; không có thì người này tự vẽ một máy in nhỏ trên
//   quầy, chỉ trong lúc in), tay nắm mép trên, giật nhẹ để xé — tờ giấy thành món đồ trong tay (`receipt`, rig tự cho nếu tay ấy chưa có), đưa lên liếc
//   qua rồi giữ (sẵn cho `handOver`). Tờ giấy đang trồi và máy in tự vẽ nằm ở lớp trên cùng của SVG người này (hệ gốc, như thẻ số đo).

import { HONG, DOI_Y, clamp, mix } from './shared.js';
import { receipt54, vaccineCard54, signature54, KIT54 } from '../desk54-items.js';

const POINT_GAP54 = 80;          // đợt 58: điểm chỉ cách vai tay chỉ (theo chiều ngang, về phía món đồ) ít nhất chừng ấy (× coThan)
const SHOW_ZOOM54 = 2;              // máy tính bảng / sổ tiêm phóng to lúc khoe (chữ đọc được ở góc trung)
const SIGN_ZOOM54 = 1.6;            // bìa kẹp / máy tính bảng lúc ký (to hơn thì che tới cằm)
const RECEIPT_ZOOM54 = 1.45;        // tờ hoá đơn lúc liếc qua
const FINGER54 = 27;                // ngón trỏ duỗi (`tay` 'chi' — rig-svg.js: ngón tới y 38 của bàn tay): đầu ngón cách lòng bàn tay (y 10) chừng ấy đơn vị bàn tay
const PEN_TIP54 = 30;               // bút (dụng cụ 54): ngòi cách cổ tay chừng ấy đơn vị bàn tay theo +y
const FEED54 = 34;                  // tờ hoá đơn trồi lên khỏi khe chừng ấy đơn vị khung (× coThan) khi in xong
const PRINT_SECONDS54 = 1.15;       // giây máy in đẩy giấy ra
const TEAR54 = 1.75;                // giây (từ đầu bước) xé tờ giấy

// BÚT (hệ cổ tay: lòng bàn tay ở (0, 10), bút chĩa theo +y): thân xanh đậm trong nắm tay, kẹp bút, ngòi bạc ở mũi.
const PEN54 = `<g data-gadget="54"><rect x="-2.2" y="-6" width="4.4" height="${PEN_TIP54 - 6}" rx="2" fill="#24407a" stroke="#14254a" stroke-width=".9"/>
        <rect x="1.6" y="-4" width="1.6" height="10" rx=".8" fill="#c9ced6"/>
        <path d="M -2.2 ${PEN_TIP54 - 6} L 2.2 ${PEN_TIP54 - 6} L 0 ${PEN_TIP54} Z" fill="#c9ced6" stroke="#5b6470" stroke-width=".7" stroke-linejoin="round"/>
        <circle data-tip54="1" cx="0" cy="${PEN_TIP54}" r=".5" fill="#1f3f9a"/></g>`;

// MÁY IN TỰ VẼ (khi không có đạo cụ `printer`): tâm khe ra giấy ở (0, 0) — như đạo cụ, nhỏ hơn.
const OWN_PRINTER54 = `<g data-own54="1"><rect x="-24" y="23" width="48" height="4" rx="2" fill="#9aa3ad" opacity=".5"/>
      <path d="M -22 25 L -20 4 Q -20 0 -16 0 H 16 Q 20 0 20 4 L 22 25 Z" fill="#e9edf2" stroke="#5b6470" stroke-width="1.2" stroke-linejoin="round"/>
      <path d="M -18 0 H 18 L 16 7 H -16 Z" fill="#a9b2bc" stroke="#5b6470" stroke-width=".9" stroke-linejoin="round"/>
      <rect x="-13" y="-1" width="26" height="2.2" rx="1" fill="#1d2128"/><circle cx="14" cy="15" r="1.8" fill="#38c172"/></g>`;

export default (RigSVG) => mix(RigSVG, class {
  // ── VẼ (gọi trong `_drawHeldItems`): bút trong tay; nét chữ ký; mặt sổ tiêm (bìa / trang mở); tờ hoá đơn đang trồi + máy in tự vẽ.
  _drawDesk54() {
    const e = this.el, s = this.s, n2 = (v) => v.toFixed(2);
    for (const side of ['L', 'R']) {
      const box = e['gadget' + side], kind = Math.round(s['gadget' + side]);
      if (box && kind === 54 && ![...box.children].some((child) => +child.getAttribute('data-gadget') === 54)) {
        box.insertAdjacentHTML('beforeend', PEN54);
        box.lastElementChild.style.display = '';
      }
      const item = this.holds[side] && e['item' + side];
      if (!item) continue;
      const kit = item.querySelector('[data-deskkit54]');
      if (kit) {
        const want = KIT54[clamp(Math.round(+s['kit54' + side] || 0), 0, 2)];
        for (const part of kit.children) { const hide = part.getAttribute('data-kit54') !== want; if ((part.style.display === 'none') !== hide) part.style.display = hide ? 'none' : ''; }
      }
      const sign = item.querySelector('[data-sign54]');
      if (sign) {
        const k = clamp(+s['sign54' + side] || 0, 0, 1), on = k > 0.001;
        if ((sign.style.display === 'none') === on) sign.style.display = on ? '' : 'none';
        if (on) sign.setAttribute('stroke-dashoffset', n2(100 * (1 - k)));
      }
      const card = item.querySelector('[data-desk54="card"]');
      if (card) {
        const open = (+s['open54' + side] || 0) >= 0.5;
        for (const face of card.querySelectorAll('[data-face54]')) {
          const hide = (face.getAttribute('data-face54') === 'open') !== open;
          if ((face.style.display === 'none') !== hide) face.style.display = hide ? 'none' : '';
        }
      }
    }
    // TỜ HOÁ ĐƠN ĐANG TRỒI LÊN (hệ gốc của SVG, chỗ khe `this.print54`) và máy in tự vẽ.
    const p = this.print54, feed = clamp(+s.feed54 || 0, 0, 1), own = clamp(+s.printer54 || 0, 0, 1);
    let layer = e.print54;
    if (!layer && p && (feed > 0.001 || own > 0.001) && e.readout && e.readout.parentNode) {
      e.readout.parentNode.insertAdjacentHTML('beforeend', `<g data-print54="1" data-in-frame><g data-ownwrap54="1">${OWN_PRINTER54}</g>
        <g data-strip54="1"><path data-paper54="1" fill="#fffdf6" stroke="#5b6470" stroke-width=".8" stroke-linejoin="round"/><path data-ink54="1" stroke="#8a98a6" stroke-width="1.1" stroke-linecap="round" fill="none"/></g></g>`);
      layer = e.print54 = e.readout.parentNode.lastElementChild;
    }
    if (!layer) return;
    if (!p || (feed <= 0.001 && own <= 0.001)) { if (layer.style.display !== 'none') layer.style.display = 'none'; return; }
    layer.style.display = '';
    layer.setAttribute('transform', `translate(${n2(p.x)} ${n2(p.y)}) scale(${n2(p.scale)})`);
    const wrap = layer.querySelector('[data-ownwrap54]');
    wrap.style.display = p.own && own > 0.001 ? '' : 'none';
    if (p.own) wrap.style.opacity = Math.min(1, own * 1.5).toFixed(2);
    const strip = layer.querySelector('[data-strip54]'), L = FEED54 * feed;
    strip.style.display = L > 0.5 ? '' : 'none';
    if (L > 0.5) {
      // Tờ giấy hơi cong về phía trước ở mép trên; các dòng chữ hiện theo phần đã ra khỏi khe.
      const curl = Math.min(3, L * 0.08);
      strip.querySelector('[data-paper54]').setAttribute('d', `M -10 0 L -10 ${n2(-L + curl)} Q -10 ${n2(-L)} -7 ${n2(-L - curl * 0.4)} L 10 ${n2(-L - curl * 0.4)} L 10 0 Z`);
      let ink = '';
      for (let y = -5; y > -L + 4; y -= 4.5) ink += `M -6.5 ${n2(y)} h ${(y / 4.5) % 2 ? 9 : 12} `;
      strip.querySelector('[data-ink54]').setAttribute('d', ink);
    }
  }

  /** Số đo (đợt 54 — tools/check.html, tools/acting_check.py qua `set.careProbe()` → `c54`): món đồ trong tay, điểm chỉ, đầu ngón trỏ, bút, chữ ký, tờ in. */
  desk54Probe() {
    const e = this.el, s = this.s;
    const at = (el, x, y) => { const m = el && el.getScreenCTM && el.getScreenCTM(); if (!m) return null; const q = new DOMPoint(x, y).matrixTransform(m); return { x: q.x, y: q.y, px: true }; };
    const shown = (k) => this.holds[k] && s['item' + k] > 0.5 && e['item' + k];
    const visible = (k) => shown(k) ? [...e['item' + k].querySelectorAll('[data-desk54], [data-clipboard]')].find((el) => !el.closest('[data-kit54]') || el.closest('[data-kit54]').style.display !== 'none') || null : null;
    const side = ['L', 'R'].find((k) => visible(k)) || null;
    const item = side ? visible(side) : null;
    const kind = item ? item.getAttribute('data-desk54') || 'clipboard' : null;
    const spotEl = item ? [...item.querySelectorAll('[data-spot54]')].find((el) => el.closest('[data-face54]') ? el.closest('[data-face54]').style.display !== 'none' : true) : null;
    const o = side === 'L' ? 'R' : 'L', pen = side ? Math.round(s['gadget' + o]) === 54 : false;
    const penEl = pen ? [...e['gadget' + o].children].find((child) => +child.getAttribute('data-gadget') === 54) : null;
    const sign = item ? item.querySelector('[data-sign54]') : null;
    const strip = e.print54 && e.print54.style.display !== 'none' ? e.print54.querySelector('[data-strip54]') : null;
    return { item, kind, side, spot: spotEl ? at(spotEl, +spotEl.getAttribute('cx'), +spotEl.getAttribute('cy')) : null,
             // đầu ngón trỏ của tay kia (`tay` 'chi'): FINGER54 đơn vị bàn tay quá lòng bàn tay, dọc bàn tay
             tip: side && s['tay' + o] === 'chi' ? at(e['coTay' + o], 0, 10 + FINGER54) : null, pointSide: side && s['tay' + o] === 'chi' ? o : null,
             pen: penEl ? at(penEl.querySelector('[data-tip54]'), 0, PEN_TIP54) : null, sign: sign && sign.style.display !== 'none' ? sign : null,
             signed: +clamp(+s['sign54' + (side || 'R')] || 0, 0, 1).toFixed(3), open: side ? (+s['open54' + side] || 0) >= 0.5 : false,
             strip: strip && strip.style.display !== 'none' ? strip : null, feed: +clamp(+s.feed54 || 0, 0, 1).toFixed(3), slot: this.print54 ? { x: this.print54.x, y: this.print54.y, root: true } : null,
             hand: side ? at(e['coTay' + side], 0, 10) : null, handR: at(e.coTayR, 0, 10), handL: at(e.coTayL, 0, 10) };
  }

  // Tay đang cầm món đồ `kind` của đợt 54 ('tablet', 'card', 'receipt') hay bìa kẹp ('clipboard'): đang hiện trước, rồi đang cất (`stowed`).
  _desk54Hand(kinds, side = 'auto', stowed = true) {
    const has = (k) => this.holds[k] && this.el['item' + k] && kinds.some((kind) => this.el['item' + k].querySelector(kind === 'clipboard' ? '[data-clipboard]' : `[data-desk54="${kind}"]`));
    if (side === 'L' || side === 'R') return has(side) && (stowed || this.s['item' + side] > 0.5) ? side : null;
    return ['R', 'L'].find((k) => has(k) && this.s['item' + k] > 0.5) || (stowed ? ['R', 'L'].find((k) => has(k)) : null) || null;
  }

  // `take` (basic.js): người đưa `source` có tờ hoá đơn / sổ tiêm (món riêng hay trong bộ quầy — xét theo món CÓ, không theo trạng thái lúc dựng: trong
  // `together` / combo, người đưa có thể đã dựng xong bước của mình) mà mình đang cất đúng món ấy ở một trong các tay `stored` — tay ấy, hay null.
  _takeMatch54(source, stored) {
    const from = source && source.live ? source.live : source;
    if (!(from instanceof RigSVG) || typeof from._deskEl54 !== 'function') return null;
    for (const kind of ['receipt', 'card']) {
      if (!['L', 'R'].some((h) => from.holds[h] && from._deskEl54(h, kind))) continue;
      const k = stored.find((h) => { const el = this._deskEl54(h, kind); return el && !el.closest('[data-kit54]'); });
      if (k) return k;
    }
    return null;
  }

  // Phần tử món `kind` ('tablet', 'card', 'receipt', 'clipboard') trong tay `k` — món riêng, hay món ấy trong bộ quầy.
  _deskEl54(k, kind) {
    const item = this.el['item' + k];
    return item ? item.querySelector(kind === 'clipboard' ? '[data-clipboard]' : `[data-desk54="${kind}"]`) : null;
  }
  // Bộ quầy trong tay `k`: chọn món `kind` từ đầu động tác. Trả bản vá trạng thái ({} nếu không phải bộ quầy) — các phép đo lúc dựng (`_deskSpot`) đặt
  // nó tạm lên trạng thái; KHÔNG gán thẳng (`sequence()` dựng mỗi bước hai lần — gán thẳng thì lần dựng thật thấy món của lần nháp).
  _useKit54(t, k, kind, at = 0) {
    if (!(this.el['item' + k] && this.el['item' + k].querySelector('[data-deskkit54]'))) return {};
    const n = KIT54.indexOf(kind), key = 'kit54' + k;
    t.set(this.s, { [key]: n }, at);
    return { [key]: n };
  }

  // Cho tay `k` món đồ `draw` (đang cất) nếu tay ấy chưa có — giữ nguyên dáng (như `_giveGoods50b`).
  _give54(k, draw, kind) {
    const s = this.s, keepArms = Object.fromEntries(['batL', 'cangL', 'tayL', 'batR', 'cangR', 'tayR', 'itemL', 'itemR'].map((key) => [key, s[key]]));
    this.setItem(k, draw, { shown: false });
    Object.assign(this.s, keepArms); this.apDung();
    this.autoItem54 = { ...(this.autoItem54 || {}), [k]: kind };
  }
  _auto54(k, kind) { return !!(this.autoItem54 && this.autoItem54[k] === kind && this._desk54Hand([kind], k)); }

  // Dáng tay CHỈ: lòng bàn tay tay `o` lùi khỏi điểm `spot` (hệ `_aimOf`) chừng `reach` đơn vị bàn tay theo hướng vai → điểm — rồi ĐO đầu ngón trỏ / ngòi
  // bút thật (`_deskSpot` với dáng ấy và `patch` của động tác) và dời đích theo chỗ lệch, ba lượt: cẳng tay không thẳng hàng với hướng vai → điểm.
  _pointPose54(o, spot, geo, reach = FINGER54, patch = null) {
    const sh = geo[o], hs = this._handScale50b(o), solve = (p) => { const dx = p.x - sh.x, dy = p.y - sh.y, len = Math.hypot(dx, dy) || 1; return this._palmTo(o, { x: p.x - dx / len * reach * hs, y: p.y - dy / len * reach * hs }, geo, true); };
    let aim = spot, pose = solve(aim);
    if (!patch) return pose;
    const miss = (q) => { const tip = this._deskSpot({ ...patch, ['aim' + o]: 1, ['carry' + o]: 0, ['bat' + o]: q.bat, ['cang' + o]: q.cang }, this.el['coTay' + o], [0, 10 + reach]); return tip ? { dx: spot.x - tip.x, dy: spot.y - tip.y, d: Math.hypot(spot.x - tip.x, spot.y - tip.y) } : null; };
    let err = miss(pose);
    // Chỉ nhận lượt dời làm chỗ lệch NHỎ ĐI, mỗi lượt dời ≤ 12 đơn vị khung, và dáng mới không gập khác hẳn (cẳng tay đổi ≤ 40°): một lời giải
    // khác của khớp khuỷu làm bút / ngón nhảy giữa hai dáng khi tween nội suy.
    for (let n = 0; n < 3 && err && err.d >= 0.6; n++) {
      const k = Math.min(1, 12 / err.d), next = { x: aim.x + err.dx * k, y: aim.y + err.dy * k }, q = solve(next), e = miss(q);
      if (!e || e.d >= err.d || Math.abs(q.cang - pose.cang) > 40 || Math.abs(q.bat - pose.bat) > 40) break;
      aim = next; pose = q; err = e;
    }
    return pose;
  }

  // KHOE + CHỈ (máy tính bảng / sổ tiêm): xem đầu tệp. Trả { t, end } — người gọi khép.
  _present54(k, target, hold, zoom, { open = false } = {}) {
    const s = this.s, N = this.NGHI, c = this.nv.coThan || 1, o = k === 'L' ? 'R' : 'L', m = k === 'L' ? -1 : 1;
    if (s.om >= 0.5) throw new Error('[character] the character is carrying a pet — putDown() first (one hand holds the screen, the other points)');
    const t = this.tl(), stowed = s['item' + k] <= 0.5, stash = this.holds[o] && s['item' + o] > 0.5, kit = this._useKit54(t, k, open ? 'card' : 'tablet');
    // Quay nhẹ về người nghe CHỈ KHI tay chỉ là tay GẦN ở hướng ấy (quay phải → tay trái gần): tay chỉ thành tay xa thì nó vẽ sau thân — đứng thẳng.
    const toward = target ? this._towards(target, k) : m, near = toward > 0 ? 'L' : 'R', huong = target && o === near ? clamp(toward * 0.12, -0.12, 0.12) : 0;
    const geo = this._poseGeo({ huong }), sy = this._shoulderY();
    // Món đồ trước ngực phía tay cầm, ngang ngực trên — tay kia vươn qua chỉ vào nó.
    let pk = this._palmTo(k, { x: HONG.x + m * 30 * c, y: sy + 46 * c }, geo, true);
    const patchOf = (q) => ({ huong, ...kit, ['aim' + k]: 1, ['carry' + k]: 0, ['item' + k]: 1, ['bat' + k]: q.bat, ['cang' + k]: q.cang, ['itemZoom' + k]: zoom, ['itemTilt' + k]: 0, ...(open ? { ['open54' + k]: 1 } : {}) });
    let patch = patchOf(pk);
    const spotEl = () => { const host = this._deskEl54(k, open ? 'card' : 'tablet'), all = host ? [...host.querySelectorAll('[data-spot54]')] : []; return open ? all.find((el) => el.closest('[data-face54="open"]')) : all[0]; };
    const el = spotEl(), spotOf = () => el && this._deskSpot(patch, el, [+el.getAttribute('cx'), +el.getAttribute('cy')]);
    let spot = spotOf();
    // Đợt 58: điểm chỉ lệch về một phía món đồ (dòng hẹn ở trang PHẢI sổ tiêm): cầm bằng tay TRÁI thì điểm rơi ngay trước vai phải — tay chỉ không gập
    // tới được (đầu ngón dừng trên điểm). Dời món đồ ra phía tay cầm cho điểm cách vai tay chỉ chừng như khi cầm tay phải.
    const gap = spot ? -m * (geo[o].x - spot.x) : Infinity;
    if (gap < POINT_GAP54 * c) {
      pk = this._palmTo(k, { x: HONG.x + m * 30 * c + m * (POINT_GAP54 * c - gap), y: sy + 46 * c }, geo, true);
      patch = patchOf(pk); spot = spotOf();
    }
    spot = spot || { x: HONG.x + m * 26 * c, y: sy + 10 * c };
    const po = this._pointPose54(o, spot, geo, FINGER54, patch);
    if (stash) t.to(s, { ['item' + o]: 0, ['carry' + o]: 0, duration: 0.15 }, 0);
    if (stowed) { t.set(s, { ['tay' + k]: 'nam' }, 0); t.to(s, { ['item' + k]: 1, duration: 0.15 }, 0); }
    this._stage(t, [k, o]);
    t.set(s, { front54: 1 }, 0.1);
    // 1. Đưa món đồ lên trước ngực, phóng to; hơi quay về người nghe; mắt xuống món đồ.
    t.to(s, { huong, ['carry' + k]: 0, ['bat' + k]: pk.bat, ['cang' + k]: pk.cang, ['itemZoom' + k]: zoom, ['itemTilt' + k]: 0, cuoi: 0.6, mayL: 0.35, mayR: 0.35, duration: 0.5, ease: 'power2.inOut' }, 0);
    this._lookTo(t, spot, 0.1, { d: 0.4, huong });
    // 2. Sổ tiêm: mở ra (bìa → hai trang) với một cái lắc nhẹ.
    let P = 0.55;
    if (open) {
      t.to(s, { ['itemTilt' + k]: -m * 8, duration: 0.15, ease: 'sine.out' }, 0.5);
      t.to(s, { ['open54' + k]: 1, duration: 0.02 }, 0.62);
      t.to(s, { ['itemTilt' + k]: 0, duration: 0.2, ease: 'sine.inOut' }, 0.66);
      P = 0.8;
    }
    // 3. Ngón trỏ tay kia chỉ trúng điểm, chạm hai nhịp; mắt sang người nghe giữa hai nhịp rồi về món đồ.
    t.set(s, { ['tay' + o]: 'chi', ['carry' + o]: 0 }, P);
    t.to(s, { ['bat' + o]: po.bat, ['cang' + o]: po.cang, duration: 0.4, ease: 'power2.out' }, P);
    const T1 = P + 0.45, T2 = T1 + Math.max(0.55, hold * 0.5), end = T1 + hold;
    for (const a of [T1, T2]) t.to(s, { ['cang' + o]: po.cang + (o === 'R' ? 2.5 : -2.5), duration: 0.1, ease: 'power2.out', yoyo: true, repeat: 1 }, a);          // chạm nhẹ: ngón không trượt khỏi điểm
    t.to(s, { cuoi: 0.9, mayL: 0.55, mayR: 0.55, mieng: 0.15, duration: 0.3 }, T1 + 0.2);
    const face = target ? this._lookPoint(target) : null;
    if (face) { this._lookTo(t, face, T1 + 0.3, { d: 0.35, huong }); this._lookTo(t, spot, T2 - 0.35, { d: 0.3, huong }); this._lookTo(t, face, end - 0.25, { d: 0.3, huong }); }
    this._chop(t, T1 + 0.75);
    // 4. Tay chỉ hạ xuống; sổ tiêm gập lại.
    t.to(s, { ['bat' + o]: N['bat' + o], ['cang' + o]: N['cang' + o], mieng: 0, duration: 0.35, ease: 'power2.inOut' }, end);
    t.set(s, { ['tay' + o]: 'mo' }, end + 0.2);
    if (open) t.to(s, { ['open54' + k]: 0, duration: 0.02 }, end + 0.15);
    if (stash) t.set(s, { ['tay' + o]: 'nam' }, end + 0.35);
    t.set(s, { front54: 0 }, end + 0.5);
    return { t, end: end + 0.25, stowed, stash, o, face, kit };
  }

  /**
   * KHOE MÀN HÌNH máy tính bảng đang cầm (`items: { L: 'tablet' }` — hay { kind: 'tablet', screen: 'record' | 'calendar' | 'xray' | 'sign', image }):
   * đưa lên trước ngực, phóng to, hơi quay về người nghe `target` (rig, phần tử, 'left' / 'right' — hay bỏ trống), NGÓN TRỎ tay kia chỉ trúng chỗ
   * cần xem trên màn hình (dòng tô vàng của hồ sơ, ngày hẹn, chỗ khoanh trên phim), chạm hai nhịp, nhìn sang người nghe rồi về màn hình; `hold`
   * giây chỉ. Đang cất máy (`itemsHidden`) thì lấy ra rồi cất lại; tay kia đang cầm đồ thì cất tạm.
   */
  showScreen(target = null, { hold = 2, side = 'auto', zoom = SHOW_ZOOM54 } = {}) {
    if (!(Number.isFinite(hold) && hold >= 0.5 && hold <= 8)) throw new Error(`[character] showScreen: hold must be 0.5…8 seconds, got ${JSON.stringify(hold)}`);
    if (!(Number.isFinite(zoom) && zoom >= 1 && zoom <= 3)) throw new Error(`[character] showScreen: zoom must be 1…3, got ${JSON.stringify(zoom)}`);
    if (side !== 'auto' && side !== 'L' && side !== 'R') throw new Error(`[character] showScreen: side must be 'auto', 'L' or 'R' (the hand with the tablet), got ${JSON.stringify(side)}`);
    const k = this._desk54Hand(['tablet'], side);
    if (!k) throw new Error('[character] showScreen: the character is not holding a tablet' + (side === 'auto' ? '' : ` in hand ${side}`) + ' — give it one: createCharacter(host, { id, items: { L: "tablet" } }) (or { kind: "tablet", screen: "calendar" })');
    const { t, end, stowed, stash, o, kit } = this._present54(k, target, hold, zoom);
    this._khep(t, 0.5, end, { ...kit, ...(stowed ? { ['item' + k]: 0 } : {}), ...(stash ? { ['item' + o]: 1 } : {}) });
    return t;
  }

  /**
   * SỔ TIÊM PHÒNG: lấy sổ ra (tay chưa có thì rig tự cho một cuốn — đang cất), đưa lên trước ngực, MỞ ra, ngón trỏ tay kia chỉ vào dòng HẸN TIÊM
   * NHẮC tô vàng (`next`, ngày giả — mặc định "15/12"), nhìn sang người nghe `target`, gập sổ lại và GIỮ nó trong tay (sẵn cho `handOver`) —
   * `keep: false` (đợt 58): gập sổ rồi CẤT đi (tay rảnh cho việc sau, như combo `appointmentReminder`).
   */
  vaccineCard(target = null, { hold = 2, next = null, side = 'auto', keep = true } = {}) {
    if (!(Number.isFinite(hold) && hold >= 0.5 && hold <= 8)) throw new Error(`[character] vaccineCard: hold must be 0.5…8 seconds, got ${JSON.stringify(hold)}`);
    if (next !== null && !(typeof next === 'string' && /^\d{1,2}\/\d{1,2}$/.test(next))) throw new Error(`[character] vaccineCard: next must be a short date such as '15/12', got ${JSON.stringify(next)}`);
    if (side !== 'auto' && side !== 'L' && side !== 'R') throw new Error(`[character] vaccineCard: side must be 'auto', 'L' or 'R' (the hand with the booklet), got ${JSON.stringify(side)}`);
    if (typeof keep !== 'boolean') throw new Error(`[character] vaccineCard: keep must be true (the booklet stays in hand) or false (put away), got ${JSON.stringify(keep)}`);
    let k = this._desk54Hand(['card'], side);
    if (!k) {
      // Tay cầm sổ: tay phía người nghe (đưa sổ cho họ sau đó) nếu rảnh, không thì tay kia.
      const toward = target ? this._towards(target, 'R') : 1, near = toward > 0 ? 'R' : 'L', far = near === 'R' ? 'L' : 'R';
      k = side !== 'auto' ? side : !this.holds[near] ? near : !this.holds[far] ? far : null;
      if (!k || this.holds[k]) throw new Error('[character] vaccineCard: both hands already hold something — put an item away (hideItem) or give the character items: { R: "vaccineCard" }');
      this._give54(k, (p, colours) => vaccineCard54(colours, next ? { next } : {}), 'card');
    }
    const { t, end, stash, o, kit } = this._present54(k, target, hold, SHOW_ZOOM54, { open: true });
    this._khep(t, 0.5, end, { ...kit, ['item' + k]: keep ? 1 : 0, ['open54' + k]: 0, ...(stash ? { ['item' + o]: 1 } : {}) });
    return t;
  }

  /**
   * KÝ TÊN: bìa kẹp hồ sơ (`items: { R: 'clipboard' }`) hay máy tính bảng đang cầm (màn hình 'sign' có sẵn ô ký) đưa lên trước ngực, đầu cúi xuống;
   * BÚT hiện trong tay kia, đi dọc ô ký — nét chữ ký hiện dần trong `hold` giây (0,6…4) —, nhấc bút, ngẩng lên nhìn người đưa giấy `from` (rig —
   * hay bỏ trống) và gật đầu. Chữ ký còn lại trên tờ giấy. Đang cất bìa thì lấy ra rồi cất lại.
   */
  signForm(from = null, { hold = 1.4, side = 'auto' } = {}) {
    if (!(Number.isFinite(hold) && hold >= 0.6 && hold <= 4)) throw new Error(`[character] signForm: hold must be 0.6…4 seconds, got ${JSON.stringify(hold)}`);
    if (side !== 'auto' && side !== 'L' && side !== 'R') throw new Error(`[character] signForm: side must be 'auto', 'L' or 'R' (the hand with the clipboard / tablet), got ${JSON.stringify(side)}`);
    const s = this.s, N = this.NGHI, c = this.nv.coThan || 1;
    if (s.om >= 0.5) throw new Error('[character] signForm: the character is carrying a pet — putDown() first');
    const k = this._desk54Hand(['clipboard'], side) || this._desk54Hand(['tablet'], side);          // bìa kẹp trước, rồi máy tính bảng (cả trong bộ quầy)
    if (!k) throw new Error('[character] signForm: the character is not holding a clipboard or a tablet' + (side === 'auto' ? '' : ` in hand ${side}`) + ' — give it one: createCharacter(host, { id, items: { L: "clipboard" } })');
    const o = k === 'L' ? 'R' : 'L', m = k === 'L' ? -1 : 1, t = this.tl(), kit = this._useKit54(t, k, 'tablet'), item = this._deskEl54(k, 'clipboard') || this._deskEl54(k, 'tablet');
    // Ô ký: nét chữ ký có sẵn (phiếu 'sign' của máy tính bảng), không thì THÊM vào tờ giấy (lần đầu ký) — một đường kẻ và nét chữ ký ẩn.
    let sign = item.querySelector('[data-sign54]');
    if (!sign) {
      const board = item, clip = item.hasAttribute('data-clipboard');
      const [x0, y0, w] = clip ? [-9, -8, 18] : [-10, -3.5, 20];          // bìa kẹp: giữa tờ giấy (mép dưới là chỗ ngón cái — bút khuất)
      board.insertAdjacentHTML('beforeend', `<path d="M ${x0 - 1} ${y0 + 1} h ${w + 2}" stroke="#9aa9b6" stroke-width=".7"/>${signature54(x0, y0, w)}`);
      sign = board.querySelector('[data-sign54]');
      sign.setAttribute('data-sign54-box', `${x0} ${y0} ${w}`);
    }
    const box = (sign.getAttribute('data-sign54-box') || '').split(' ').map(Number);
    const [x0, y0, w] = box.length === 3 && box.every(Number.isFinite) ? box : [-9.5, -6.5, 19];
    const was = s.huong, stowed = s['item' + k] <= 0.5, stash = this.holds[o] && s['item' + o] > 0.5;
    const huong = clamp(s.huong, -0.08, 0.08), geo = this._poseGeo({ huong }), sy = this._shoulderY();
    const pk = this._palmTo(k, { x: HONG.x + m * 22 * c, y: sy + 66 * c }, geo, true);          // bìa trước ngực dưới: mặt không bị che
    const patch = { huong, ...kit, ['aim' + k]: 1, ['carry' + k]: 0, ['item' + k]: 1, ['bat' + k]: pk.bat, ['cang' + k]: pk.cang, ['itemZoom' + k]: SIGN_ZOOM54, ['itemTilt' + k]: 0 };
    const a = this._deskSpot(patch, sign, [x0, y0 - 2]) || { x: HONG.x + m * 8 * c, y: sy + 40 * c };
    const b = this._deskSpot(patch, sign, [x0 + w, y0 - 2]) || { x: a.x + 14 * c, y: a.y };
    // Bút chĩa dọc bàn tay (dụng cụ không xoay): ngòi chạm điểm khi lòng bàn tay lùi lại PEN_TIP54 − 10 đơn vị bàn tay theo hướng vai → điểm.
    const along = (f) => this._pointPose54(o, { x: a.x + (b.x - a.x) * f, y: a.y + (b.y - a.y) * f + (f * 10 % 2 < 1 ? -1.2 : 1.2) * c }, geo, PEN_TIP54 - 10, patch);
    if (stash) t.to(s, { ['item' + o]: 0, ['carry' + o]: 0, duration: 0.15 }, 0);
    if (stowed) { t.set(s, { ['tay' + k]: 'nam' }, 0); t.to(s, { ['item' + k]: 1, duration: 0.15 }, 0); }
    this._stage(t, [k, o]);
    t.set(s, { front54: 1 }, 0.1);
    // 1. Bìa lên trước ngực, đầu cúi xuống ô ký; bút hiện trong tay kia.
    t.to(s, { huong, ['carry' + k]: 0, ['bat' + k]: pk.bat, ['cang' + k]: pk.cang, ['itemZoom' + k]: SIGN_ZOOM54, ['itemTilt' + k]: 0, cuoi: 0.3, duration: 0.5, ease: 'power2.inOut' }, 0);
    this._lookTo(t, a, 0.1, { d: 0.4, huong });
    const p0 = along(0);
    t.set(s, { ['gadget' + o]: 54, ['gadgetTurn' + o]: 0, ['tay' + o]: 'nam', ['carry' + o]: 0 }, 0.3);
    t.to(s, { ['bat' + o]: p0.bat, ['cang' + o]: p0.cang, duration: 0.4, ease: 'power2.out' }, 0.3);
    // 2. KÝ: bút đi từ đầu tới cuối ô ký, nhấp nhô theo nét; nét chữ ký hiện dần.
    const S0 = 0.75, steps = Math.max(4, Math.round(hold / 0.2));
    for (let i = 1; i <= steps; i++) { const q = along(i / steps); t.to(s, { ['bat' + o]: q.bat, ['cang' + o]: q.cang, duration: hold / steps, ease: 'sine.inOut' }, S0 + (i - 1) * hold / steps); }
    t.fromTo(s, { ['sign54' + k]: 0 }, { ['sign54' + k]: 1, duration: hold, ease: 'none', immediateRender: false }, S0);
    this._lookTo(t, b, S0 + hold * 0.5, { d: hold * 0.5, huong });
    // 3. Nhấc bút, ngẩng lên nhìn người đưa giấy, cười, gật.
    const U = S0 + hold + 0.1;
    t.to(s, { ['bat' + o]: N['bat' + o], ['cang' + o]: N['cang' + o], duration: 0.4, ease: 'power2.inOut' }, U);
    t.set(s, { ['gadget' + o]: 0, ['tay' + o]: stash ? 'nam' : 'mo' }, U + 0.3);
    const face = from ? this._lookPoint(from) : null;
    this._lookTo(t, face, U, { d: 0.35, huong });
    t.to(s, { cuoi: 0.9, mayL: 0.55, mayR: 0.55, duration: 0.3 }, U + 0.1);
    t.to(s, { headPitch: s.headPitch + 0.3, duration: 0.25, ease: 'sine.inOut', yoyo: true, repeat: 1 }, U + 0.45);
    const end = U + 1.05;
    t.set(s, { front54: 0 }, end + 0.3);
    this._khep(t, 0.5, end, { ...kit, ['sign54' + k]: 1, huong: was, ...(stowed ? { ['item' + k]: 0 } : {}), ...(stash ? { ['item' + o]: 1 } : {}) });
    return t;
  }

  /**
   * IN HOÁ ĐƠN cho người nhận `to` (rig, mỏ neo — hay bỏ trống): tờ giấy trồi lên từ khe máy in `printer` (`createProp(host, 'printer').slot`,
   * `set.targetPoint(…)`, { x, y } trong khung 400 × 470 — bỏ trống: một máy in nhỏ tự vẽ trên quầy cạnh người, chỉ trong lúc in), người nhìn xuống
   * chờ; tay nắm mép trên tờ giấy, giật nhẹ để xé, đưa lên liếc qua (dòng tổng `total`, giá giả), nhìn sang người nhận, rồi GIỮ tờ hoá đơn (sẵn cho
   * `handOver(to)`). Tay chưa có tờ hoá đơn thì rig tự cho (đang cất) — tay phía người nhận. `top`: mặt quầy (như `giveChange`) cho máy in tự vẽ.
   */
  printReceipt(to = null, { printer = null, total = null, top = null, side = 'auto' } = {}) {
    if (total !== null && !(typeof total === 'string' && total.trim() && total.length <= 14)) throw new Error(`[character] printReceipt: total must be a short text (up to 14 characters) such as '350.000đ', got ${JSON.stringify(total)}`);
    if (side !== 'auto' && side !== 'L' && side !== 'R') throw new Error(`[character] printReceipt: side must be 'auto', 'L' or 'R', got ${JSON.stringify(side)}`);
    const s = this.s, N = this.NGHI, c = this.nv.coThan || 1;
    if (s.om >= 0.5) throw new Error('[character] printReceipt: the character is carrying a pet — putDown() first');
    if (to && to.live) to = to.live;
    if (to !== null && !(typeof to === 'object' && (typeof to.centerX === 'function' || to.getBoundingClientRect))) throw new Error(`[character] printReceipt(to): to is the person who gets the receipt — a rig (or leave it out), got ${JSON.stringify(to)}`);
    if (s.seat > 0.5 || s.lie42e > 0.5 || s.floor42e > 0.5) throw new Error('[character] printReceipt: stand up first (standUp) — the receipt is torn off standing at the counter');
    // Tay xé: tay đang có tờ hoá đơn (cất), không thì tay rảnh phía người nhận (đưa cho họ sau đó) — rig cho nó tờ hoá đơn.
    let k = this._desk54Hand(['receipt'], side);
    const inKit = (h) => !!(this._deskEl54(h, 'receipt') && this._deskEl54(h, 'receipt').closest('[data-kit54]'));
    if (k && s['item' + k] > 0.5 && !this._auto54(k, 'receipt') && (!inKit(k) || Math.round(+s['kit54' + k] || 0) === 2)) throw new Error('[character] printReceipt: the character already holds a receipt in hand ' + k + ' — hand it over first');
    if (!k) {
      const toward = to ? this._towards(to, 'R') : 1, near = toward > 0 ? 'R' : 'L', far = near === 'R' ? 'L' : 'R';
      const free = (h) => !this.holds[h];
      k = side !== 'auto' ? side : free(near) ? near : free(far) ? far : null;
      if (!k || this.holds[k]) throw new Error('[character] printReceipt: no free hand to take the receipt — put an item away first, or give the character items: { R: "receipt" }, itemsHidden: ["R"]');
      this._give54(k, (p, colours) => receipt54(colours, total ? { total } : {}), 'receipt');
    }
    const m = k === 'L' ? -1 : 1, own = printer === null || printer === undefined;
    let slot = own ? null : this._lookPoint(printer);
    if (!own && !slot) throw new Error('[character] printReceipt: { printer } must be the slot of a printer prop (createProp(host, "printer").slot), set.targetPoint(…), { x, y } in the 400 × 470 frame, or null');
    if (own) {
      const counter = top ? this._lookPoint(top) : null;
      slot = { x: HONG.x + m * 62 * c, y: (counter ? counter.y : HONG.y + 4 * c) - 27 * c };
    }
    // Chỗ khe trong hệ gốc của SVG (vẽ tờ giấy) — như thẻ số đo.
    this.print54 = { x: slot.x + (s.x || 0), y: slot.y + (s.y || 0) + DOI_Y, own, scale: c };
    const t = this.tl(), kit = this._useKit54(t, k, 'receipt', TEAR54 + 0.04), was = s.huong,          // tờ hoá đơn chỉ hiện lúc xé — chọn món ngay trước đó (ở mốc 0 thì trạng thái đầu bước đã là "cầm hoá đơn")
    dir = slot.x >= HONG.x ? 1 : -1, huong = clamp(dir * 0.18, -0.18, 0.18), geo = this._poseGeo({ huong });
    if ((this._auto54(k, 'receipt') || inKit(k)) && s['item' + k] > 0.5) t.to(s, { ['item' + k]: 0, duration: 0.01 }, 0);          // món rig tự cho / món khác của bộ quầy đang hiện: cất đi
    this._stage(t, [k]);
    // 1. Quay nhẹ về máy in, nhìn xuống khe; máy in tự vẽ hiện ra; giấy trồi lên.
    t.to(s, { huong, ['carry' + k]: 0, cuoi: 0.45, duration: 0.35, ease: 'sine.inOut' }, 0);
    this._lookTo(t, { x: slot.x, y: slot.y - FEED54 * c * 0.5 }, 0.05, { d: 0.4, huong });
    if (own) t.to(s, { printer54: 1, duration: 0.25 }, 0);
    t.fromTo(s, { feed54: 0 }, { feed54: 1, duration: PRINT_SECONDS54, ease: 'none', immediateRender: false }, 0.3);
    // 2. Tay tới chờ cạnh tờ giấy, rồi nắm mép trên khi in xong.
    const topOf = { x: slot.x, y: slot.y - FEED54 * c + 4 * c };
    const ready = this._palmTo(k, { x: topOf.x - dir * 14 * c, y: topOf.y - 6 * c }, geo, true), grab = this._palmTo(k, topOf, geo, true);
    t.set(s, { ['tay' + k]: 'mo' }, 0.6);
    t.to(s, { ['bat' + k]: ready.bat, ['cang' + k]: ready.cang, duration: 0.45, ease: 'power2.out' }, 0.6);
    t.to(s, { ['bat' + k]: grab.bat, ['cang' + k]: grab.cang, duration: 0.25, ease: 'power2.out' }, PRINT_SECONDS54 + 0.3);
    t.set(s, { ['tay' + k]: 'nam' }, TEAR54 - 0.1);
    // 3. XÉ: giật nhẹ lên và nghiêng; tờ giấy rời khe thành tờ hoá đơn trong tay.
    const yank = this._palmTo(k, { x: topOf.x + dir * 6 * c, y: topOf.y - 9 * c }, geo, true);
    t.to(s, { ['bat' + k]: yank.bat, ['cang' + k]: yank.cang, duration: 0.14, ease: 'power3.out' }, TEAR54);
    t.to(s, { feed54: 0, duration: 0.02 }, TEAR54 + 0.06);
    t.to(s, { ['item' + k]: 1, duration: 0.04 }, TEAR54 + 0.06);
    // 4. Đưa tờ hoá đơn lên trước ngực, liếc qua, gật nhẹ; máy in tự vẽ ẩn đi.
    const B = TEAR54 + 0.3, front = this._poseGeo({ huong: huong * 0.5 }), rd = this._palmTo(k, { x: HONG.x + m * 30 * c, y: this._shoulderY() + 14 * c }, front, true);
    t.to(s, { huong: huong * 0.5, ['bat' + k]: rd.bat, ['cang' + k]: rd.cang, ['itemZoom' + k]: RECEIPT_ZOOM54, duration: 0.5, ease: 'power2.inOut' }, B);
    this._lookTo(t, { x: HONG.x + m * 30 * c, y: this._shoulderY() + 40 * c }, B + 0.1, { d: 0.4, huong: huong * 0.5 });
    t.to(s, { headPitch: s.headPitch + 0.3, cuoi: 0.85, mayL: 0.5, mayR: 0.5, duration: 0.22, ease: 'sine.inOut', yoyo: true, repeat: 1 }, B + 0.7);
    if (own) t.to(s, { printer54: 0, duration: 0.3 }, B + 0.4);
    const face = to ? this._lookPoint(to) : null;
    if (face) this._lookTo(t, face, B + 1.15, { d: 0.35, huong: was });
    const end = B + 1.3;
    this._khep(t, 0.5, end, { ...kit, ['item' + k]: 1, huong: was, feed54: 0, printer54: 0, ...(face ? this._lookAngles(face, { huong: was }) : {}) });
    return t;
  }
}, {
  keep: ['sign54L', 'sign54R', 'kit54L', 'kit54R'],      // đợt 54: chữ ký đã ký còn trên tờ giấy; món đang hiện của bộ quầy
  lists: { EXCHANGE: ['printReceipt', 'vaccineCard'], WITH_ITEM: ['showScreen', 'signForm'] },      // đợt 54 — kết thúc với tờ hoá đơn / sổ tiêm trong tay; cần máy tính bảng / bìa kẹp
});
