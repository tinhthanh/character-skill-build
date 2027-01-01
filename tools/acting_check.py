#!/usr/bin/env python3
"""SOÁT DIỄN XUẤT BẰNG SỐ ĐO — không cần người / máy chấm nhìn ảnh.

    python3 tools/acting_check.py cảnh-1/ cảnh-2/ …          → in từng phép đo, đạt / hỏng; mã thoát 1 nếu có hỏng
    python3 tools/acting_check.py cảnh/ --json acting.json   → ghi thêm số đo ra tệp

Mỗi thư mục cảnh là thư mục tools/scene.py vừa dựng cho một bối cảnh 3D (index.html + moments.json). moments.json có
các mục `check` (đợt 28): động tác chạm (vuốt ve, khám, cho ăn, chải lông, nghe tim, tiêm — tay tới đầu / thân con vật;
đưa đồ, bắt tay — tay gặp tay) và dáng đi. Công cụ mở cảnh trong Chrome, tua tới các lúc ghi trong `check`, gọi
`window.__set.actingProbe()` (runtime/set3d.js) và xét:

  • TAY TỚI ĐÍCH: khoảng cách gần nhất từ lòng bàn tay của người làm tới khung mặt / thân con vật (hay tới bàn tay người
    kia), ở LÚC GIỮA trong ba lúc đo — lúc moments.json hỏi người chấm (đợt 29) —, không quá 6 % chiều cao người ấy;
  • CHÂN CHẠM SÀN: đáy bàn chân của mọi người đang đứng lệch khỏi đường sàn dưới chân họ không quá 3 % chiều cao người —
    cao hơn là lơ lửng, thấp hơn là lún;
  • ĐI: chân người đang đi chạm sàn ở cả ba lúc đo.
  • BẾ (đợt 29): ở lúc giữa (lúc được hỏi) và lúc cuối con vật nằm trong vòng tay — hình nó trong hình người bế, giữa thân
    nó ở 60 % trên của khung thân người (trước ngực) — người ngồi: trên đường mặt ghế (trên lòng);
  • NGỒI (đợt 29): người ngồi trên một hộp (sofa, ghế đá) — đường mặt ghế của rig lệch mặt trên hộp không quá 3 % chiều cao
    (cao hơn là lơ lửng, thấp hơn là lún); chân họ vẫn phải chạm sàn.
  • CON VẬT THẤY ĐƯỢC (đợt 30): tay đo tới đầu / thân THẤY ĐƯỢC của con vật (lưới điểm trong khung hình vẽ đầu, thân — bỏ phần
    bị chân người đứng trước che), không tới khung chụp; người ngồi: tay gần nó nhất không được nằm trên đùi / gối mình.
  • ĐẶT XUỐNG (đợt 30): sau `putDown` con vật ở sát người đặt (≤ 12 % chiều cao, theo bề ngang) và đứng yên (≤ 1,5 %).
  • CON VẬT KHÔNG BỊ CHE (đợt 31): ở lúc được hỏi của mỗi động tác chạm con vật (vuốt, khám, cho ăn…), phần hình con vật
    THẤY ĐƯỢC — không bị người / đồ đạc che — ≥ 70 % hình nó, và đầu nó thấy ≥ 60 %. Đo bằng pixel: chụp cảnh như thường, cảnh
    ẩn con vật, cảnh đưa con vật lên lớp trên cùng (vẽ đè mọi thứ). Hình con vật = chỗ ảnh "trên cùng" khác ảnh "ẩn"; phần
    thấy được = chỗ ảnh thường khác ảnh "ẩn". (Bà ngồi sofa cúi 40° qua đầu gối vuốt mèo, mèo đứng nửa sau ống chân bà.)
  • ĐỒ ĐẠC TRONG KHUNG (đợt 30): ở mọi khoảnh khắc của moments.json, không món đồ đạc nào (hộp: sofa, bàn, kệ; tấm: TV, bàn,
    quầy, ghế) bị mép trái / phải cắt dở hay chạm mép (`set.propFraming()`); vật ở tiền cảnh thì thôi. Đợt 31: đồ đạc PHỤ (không
    phải TV, không ai ngồi / đứng trên nó) được lẹm mép, trừ ở khoảnh khắc mở cảnh. Đợt 100: khoảnh khắc chỉ chấm nét mặt (`face72`)
    trong góc cận của chính người ấy — mọi đồ đạc sau lưng (cả TV) được lẹm mép (`face100`).
  • TAY VUỐT (đợt 32): ở mọi mốc mỗi 0,1 s suốt các lần vuốt, bàn tay sát con vật (≥ 5 % trong 3 px quanh hình nó) và không
    lún qua viền nó quá 25 % — không chỉ ở lúc được hỏi.
  • TAY TRONG KHUNG (đợt 33): ở lúc được hỏi của mỗi động tác tay (vẫy, chỉ, giơ ngón, reo…), hai bàn tay của người làm nằm
    trọn trong khung — không lẹm mép trái / phải / trên (góc trung khung dọc theo đầu + thân áo để tay ra ngoài mép).
  • PHẢN ỨNG CON VẬT (đợt 33): lượt của con vật (sợ, giật mình…) — nó nằm trong khung ở lúc giữa lượt; theo ngay sau góc chèn con
    vật (sau góc đơn người làm) thì góc chèn giữ tới hết lượt ấy.
  • CHIỀU SÂU CON VẬT (đợt 33, lượt hai; đợt 49 A: lúc nó nằm trên tay người — host của nó trống — không tính): con vật dời sang mặt phẳng người khác với tới (`set.depthLog`) — không khung nào nó đổi
    chiều sâu khi đứng yên trong khung hình mà không có lần cắt cảnh (dời lúc cắt, hay trong bước đi của chính nó).
  • GÓC TRUNG (đợt 31): góc trung máy tự đặt hẹp hơn 85 % bề rộng góc toàn của cùng chủ thể (`set.shotLog`). Đợt 32: góc trung
    bị giữ thành góc toàn cũng là hỏng; dòng cuối đếm số góc như thế.
  • HAI NGƯỜI (đợt 38 C, `pair`): ở MỌI lúc đo — đập tay: hai lòng bàn tay chạm nhau, giơ lên; ôm: bốn bàn tay trên thân người kia, hai đầu
    kề nhau; vỗ vai: bàn tay trên vai / cánh tay người kia; thì thầm: miệng sát đầu người nghe, bàn tay khum cạnh miệng; đưa túi thuốc: hai
    người cùng cầm túi, túi sang tay mà không nhảy (mỗi 1/30 s). `pairLook`: người kia quay đầu nhìn lại (tia nhìn, như `lookAt`).
"""
import argparse, json, math, os, re, socket, subprocess, sys, time

HERE = os.path.dirname(os.path.abspath(__file__))
if HERE not in sys.path: sys.path.insert(0, HERE)
# Các nhóm động tác dùng chung với tools/scene.py (một bảng: tools/scenelib/actions.py).
from scenelib.actions import CARE_ACTIONS, CAT_RABBIT_ACTS, CLINIC_PET_ACTS, DESK_PAY, DOG_ACTS, EVERYDAY_GESTURES  # noqa: E402
from scenelib.notes import MEDIUM_WIDE  # noqa: E402 — góc trung ≥ 85 % bề rộng góc toàn: cắt sang gần như cùng khung (đợt 31)
KEEP = None            # --keep: giữ ảnh chụp của phép đo con vật thấy được
REACH = 0.06            # tay cách đích ≤ 6 % chiều cao người
DEPTH_REACH144 = 150    # đợt 144: người với tay và đích cách nhau ≤ 150 đơn vị chiều sâu (bàn tay chỉ vươn trong mặt phẳng của người)
COUNTER_REACH144 = 320  # … qua QUẦY (một người đứng sau quầy — `counter44b`, người kia trước quầy): đưa túi thuốc qua mặt quầy
FEET = 0.03             # chân lệch sàn ≤ 3 % chiều cao người


# CON VẬT DỜI CHIỀU SÂU (đợt 33, lượt hai): mỗi lần dời trong `set.depthLog`, tua từng khung (1/30 s) quanh nó; khung nào z của nó
# đổi mà giữa hai khung không có lần cắt cảnh (`set.cutLog`), nó không đi (`s.x` đứng yên) và nó đang trong khung hình — là nó
# TRƯỢT trên hình. Bộ dựng cũ không có `depthLog` thì null.
DEPTH_JS = """(tl) => { const set = window.__set; if (!set.depthLog) return null; const cuts = set.cutLog || [], step = 1 / 30, out = [];
  const W = window.innerWidth, H = window.innerHeight;
  for (const move of set.depthLog) {
    const start = move.tween.startTime(), end = start + move.tween.duration(), rig = move.rig, host = rig.host || rig.svg.parentNode;
    const look = (t) => { tl.seek(t, false); set.update(); const r = rig.svg.getBoundingClientRect(), b = rig.el && rig.el.than ? rig.el.than.getBoundingClientRect() : r;
      return { z: set.depthLog.length && move.tween.targets()[0].z, y: move.tween.targets()[0].y || 0, x: rig.s.x || 0, seen: host.contains(rig.svg) && host.style.display !== 'none' && b.right > 0 && b.left < W && b.bottom > 0 && b.top < H }; };
    let slid = 0, seenAny = false, prev = look(Math.max(0, start - step)), prevT = Math.max(0, start - step);
    for (let t = start; t <= end + step + 1e-6; t += step) {
      const now = look(t), cut = cuts.some((c) => c > prevT + 1e-4 && c <= t + 1e-4);
      if (Math.abs(now.z - prev.z) > 0.5 && !cut && Math.abs(now.x - prev.x) < 0.05 && Math.abs(now.y - prev.y) < 0.05 && now.seen && prev.seen) slid++;          // đợt 75: đang bay lên / xuống hộp (y đổi) — không phải trượt
      if (now.seen) seenAny = true;
      prev = now; prevT = t;
    }
    out.push({ name: move.name, z: move.z, how: move.how || 'tween', at: +start.toFixed(2), duration: +(end - start).toFixed(2), slid });
  }
  tl.seek(0, false); set.update(); return out; }"""
DEPTHS = None
SCALES = {}            # đợt 35: { lúc: [bệ cân trên màn hình] }, { ('paws', lúc): {con vật: đáy chân} }
SPOTS = {}             # đợt 35: chỗ các điểm chỉ trên phim X-quang (`data-xray-spot`) ở từng lúc đo, px trong khung


def check_depths(folder):
    """CON VẬT KHÔNG TRƯỢT CHIỀU SÂU TRÊN HÌNH (đợt 33, lượt hai): mỗi lần dời chiều sâu, không khung nào nó đổi z khi đứng yên trong
    khung hình mà không có lần cắt cảnh."""
    return [{'scene': folder, 'what': f'{d["name"]} moves to depth {d["z"]:g} unseen', 'ok': d['slid'] == 0,
             'note': (f'on the cut at {d["at"]:g} s' if d['how'] == 'cut' else f'during its own walk, {d["at"]:g}–{d["at"] + d["duration"]:g} s' if d['how'] == 'walk' else f'{d["at"]:g}–{d["at"] + d["duration"]:g} s')
                     + (f' — slides in view, standing still, for {d["slid"]} frame{"" if d["slid"] == 1 else "s"}' if d['slid'] else '')} for d in (DEPTHS or [])]


PAGE = {}            # đợt 45: Chrome đang mở cảnh đang soát — {'folder', 'server', 'page'}; mọi lượt đo (probe, pixel) dùng chung một trang (đợt 46)


def scene_page(folder, scale=1):
    """ĐỢT 45 — MỘT CHROME CHO CẢ LƯỢT SOÁT: trả về trang của cảnh `folder` ở tỉ lệ điểm ảnh `scale`. Lần đầu khởi động Chrome
    (tools/chrome_run.py `Page45`) và mở cảnh; các lượt sau (`probe`, `pet_pixels`, `person_pixels`) dùng lại ĐÚNG trang ấy.
    ĐỢT 46: không mở lại trang trước mỗi lượt nữa — khung hình giờ chỉ phụ thuộc thời điểm, không phụ thuộc những lần tua trước nó
    (đợt 45 phải mở lại: trang đã tua qua `probe` xếp đuôi con mèo đè lên tay bác sĩ — tools/ci/w46.py giữ điều ấy). Đổi tỉ lệ điểm ảnh
    thì chỉ đổi cỡ vẽ, không mở lại. `close_page()` đóng Chrome (check_scene, khi xong cảnh)."""
    if PAGE.get('folder') == folder:
        page = PAGE['page']
        if page.scale != scale: page.set_scale(scale)
        return page
    close_page()
    sys.path.insert(0, HERE)
    from chrome_run import Page45
    html = open(os.path.join(folder, 'index.html'), encoding='utf-8').read()
    size = re.search(r'data-width="(\d+)" data-height="(\d+)"', html)
    chrome = subprocess.run(['sh', os.path.join(HERE, 'chrome.sh')], capture_output=True, text=True).stdout.strip()
    if not chrome: sys.exit('acting_check: no Chrome found (tools/chrome.sh)')
    with socket.socket() as probe_socket:
        probe_socket.bind(('127.0.0.1', 0)); port = probe_socket.getsockname()[1]
    server = subprocess.Popen([sys.executable, os.path.join(HERE, 'serve.py'), str(port), f'--mount={os.path.abspath(folder)}'], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    try:
        url = f'http://127.0.0.1:{port}/__project/index.html'
        for _ in range(50):
            if subprocess.run(['curl', '-s', '-o', os.devnull, url]).returncode == 0: break
            time.sleep(0.1)
        page = Page45(url, chrome, (int(size.group(1)), int(size.group(2))) if size else (1920, 1080), 'window.__sceneTimings', 90, scale).__enter__()
    except BaseException:
        server.terminate()
        raise
    PAGE.update(folder=folder, server=server, page=page)
    return page


def close_page():
    if not PAGE: return
    try: PAGE['page'].__exit__(None, None, None)
    finally:
        PAGE['server'].terminate()
        PAGE.clear()


def probe(folder, times):
    """Mở cảnh, tua tới từng lúc trong `times`, trả về {lúc: [số đo của từng nhân vật]}."""
    html = open(os.path.join(folder, 'index.html'), encoding='utf-8').read()
    found = re.search(r'data-composition-id="([^"]+)"', html)
    if not found: sys.exit(f'acting_check: {folder}/index.html has no data-composition-id')
    if 'window.__set = set' not in html: sys.exit(f'acting_check: {folder} was built before tools/scene.py exposed the set — build it again')
    # Mỗi lúc: số đo diễn xuất (`actingProbe`) và đồ vật bị mép khung cắt (`propFraming`, đợt 30 — bộ dựng cũ không có thì []).
    script = ("(() => { const tl = window.__timelines[%s], out = {}; for (const t of %s) { tl.seek(t, false); out[t] = window.__set.actingProbe(); "
              "out['props@' + t] = window.__set.propFraming ? window.__set.propFraming() : null; "
              "out['scales@' + t] = (() => { const v = window.__set.view.getBoundingClientRect(); return [...window.__set.view.querySelectorAll('svg[data-prop=\\'scale\\']')].map((g) => { const r = g.getBoundingClientRect(); return { x0: r.left - v.left, x1: r.right - v.left, top: r.top - v.top + r.height * 441 / 470 }; }); })(); "
              "if (window.__set.paws) out['paws@' + t] = window.__set.paws(); if (window.__set.careProbe) out['care@' + t] = window.__set.careProbe(); out['spots@' + t] = window.__set.spotProbe ? window.__set.spotProbe() : []; } out.shots = window.__set.shotLog ? window.__set.shotLog.concat(window.__set.closeLog || []) : null;      /* đợt 97: cả các nhịp cận */ out.depths = (%s)(tl); return out; })()"
              % (json.dumps(found.group(1)), json.dumps(sorted(set(times))), DEPTH_JS))
    try: found = scene_page(folder).evaluate(script)
    except RuntimeError as error: sys.exit(f'acting_check: could not probe {folder}:\n{str(error)[-500:]}')
    if not isinstance(found, dict): sys.exit(f'acting_check: could not probe {folder}:\nthe probe returned nothing')
    shots = found.pop('shots', None)
    global DEPTHS
    DEPTHS = found.pop('depths', None)
    global SCALES, SPOTS
    SCALES = {float(k[7:]): v for k, v in found.items() if k.startswith('scales@')}
    SCALES.update({('paws', float(k[5:])): v for k, v in found.items() if k.startswith('paws@')})
    SCALES.update({('care', float(k[5:])): v for k, v in found.items() if k.startswith('care@')})
    SPOTS = {float(k[6:]): v for k, v in found.items() if k.startswith('spots@')}
    return {float(k): v for k, v in found.items() if '@' not in k}, {float(k[6:]): v for k, v in found.items() if k.startswith('props@')}, shots


def gap(point, box):
    """Khoảng cách từ một điểm tới một khung (0 nếu ở trong)."""
    dx = max(box['x0'] - point['x'], 0, point['x'] - box['x1']); dy = max(box['y0'] - point['y'], 0, point['y'] - box['y1'])
    return (dx * dx + dy * dy) ** 0.5


def segment_gap(point, a, b):
    """Khoảng cách từ một điểm tới đoạn thẳng ab."""
    vx, vy = b['x'] - a['x'], b['y'] - a['y']
    k = max(0, min(1, ((point['x'] - a['x']) * vx + (point['y'] - a['y']) * vy) / ((vx * vx + vy * vy) or 1)))
    return ((point['x'] - a['x'] - k * vx) ** 2 + (point['y'] - a['y'] - k * vy) ** 2) ** 0.5


def visible_points(pet, frame, steps=8):
    """Những điểm THẤY ĐƯỢC trên đầu và thân con vật (đợt 30): lưới điểm trong khung hình vẽ của đầu / thân, bỏ những điểm
    bị chân một người đứng TRƯỚC nó (lớp vẽ cao hơn) che. Không có `parts` (cảnh dựng trước đợt 30) thì trả None."""
    parts = pet.get('parts')
    if not parts: return None
    covers = [leg for other in frame.values() if other is not pet and other.get('person') and other.get('layer', 0) > pet.get('layer', 0) for leg in other.get('legs') or []]
    points = []
    for box in parts.values():
        for i in range(steps + 1):
            for j in range(steps + 1):
                p = {'x': box['x0'] + (box['x1'] - box['x0']) * i / steps, 'y': box['y0'] + (box['y1'] - box['y0']) * j / steps}
                if not any(segment_gap(p, leg['a'], leg['b']) <= leg['r'] for leg in covers): points.append(p)
    return points


def on_lap(hand, who, pet=None, seen=None):
    """Bàn tay nằm trên ĐÙI / GỐI của chính người ấy (trong "viên thuốc" của đùi, nới thêm nửa bán kính). Con vật đứng TRƯỚC
    người ấy (lớp vẽ trên, đợt 31) mà bàn tay nằm trên phần thấy được của nó: tay đang trên con vật, che khuất cái gối sau nó."""
    if pet is not None and seen and pet.get('layer', 0) > who.get('layer', 0):
        step = max(max(b['x1'] - b['x0'], b['y1'] - b['y0']) for b in (pet.get('parts') or {}).values()) / 8 if pet.get('parts') else 0
        if min(((hand['x'] - p['x']) ** 2 + (hand['y'] - p['y']) ** 2) ** 0.5 for p in seen) <= step: return False
    return any(segment_gap(hand, leg['a'], leg['b']) <= leg['r'] * 1.5 for leg in who.get('legs') or [] if leg['part'] == 'thigh')


SEATED_LEAN = 25      # người ngồi cúi tới con vật dưới sàn ≤ 25° (đợt 31; RigSVG.SEATED_LEAN)
HAND_SHOWN = 0.7       # bàn tay chạm con vật thấy ≥ 70 % — con vật vẽ trước người thì tay dễ khuất sau nó (0.71.0: 50 %)
CONTACT = 0.05         # … và ≥ 5 % bàn tay sát hình con vật (≤ 3 px): đặt lên nó, không lơ lửng
SEEN = 0.70            # con vật được chạm: thấy ≥ 70 % hình nó (đợt 31)
SEEN_HEAD = 0.60       # … và ≥ 60 % cái đầu


def diff_mask(p, q, limit):
    """Ảnh 'L' 255 ở chỗ hai ảnh RGB khác nhau quá `limit` ở một kênh màu nào đó (max |p − q| > limit), 0 chỗ khác — phép so điểm ảnh
    của `pet_pixels` làm bằng Pillow (C) thay vì vòng lặp Python từng điểm (đợt 45)."""
    from PIL import ImageChops
    r, g, b = ImageChops.difference(p, q).split()
    return ImageChops.lighter(ImageChops.lighter(r, g), b).point(lambda v: 255 if v > limit else 0)


def count_pixels(mask, box=None):
    """Số điểm 255 của ảnh 'L' (trong `box` = (x0, y0, x1, y1), x1 / y1 không tính; ngoài ảnh là 0)."""
    if box is not None:
        if box[2] <= box[0] or box[3] <= box[1]: return 0
        mask = mask.crop(box)
    return mask.histogram()[255]


def clip_region(region, zoom, W, H):
    """Vùng chụp (px CSS nguyên, trong khung W × H px CSS) phủ `region` = (x0, y0, x1, y1) điểm ảnh ở tỉ lệ `zoom`; None nếu rỗng."""
    import math
    x0, y0 = max(0, math.floor(region[0] / zoom)), max(0, math.floor(region[1] / zoom))
    x1, y1 = min(W, math.ceil(region[2] / zoom)), min(H, math.ceil(region[3] / zoom))
    return (x0, y0, x1 - x0, y1 - y0) if x1 > x0 and y1 > y0 else None


def shot_region(page, clip, keep=None):
    """Chụp vùng `clip` (px CSS) của trang, trả về ảnh RGB (gốc ảnh = góc trên trái của vùng, ở tỉ lệ điểm ảnh của trang). `keep`: ghi PNG ra đó."""
    import io
    from PIL import Image
    data = page.capture(clip)
    if keep:
        with open(keep, 'wb') as f: f.write(data)
    return Image.open(io.BytesIO(data)).convert('RGB')


def pet_pixels(folder, jobs, keep=None, scale=None):
    """CON VẬT THẤY ĐƯỢC BAO NHIÊU (đợt 31), đo bằng pixel. `jobs`: [(lúc, tên con vật, tên người chạm)]. Ở mỗi lúc chụp năm
    ảnh: a — như thường; b — ẩn host con vật; c — host con vật lên lớp trên cùng (z-index; nhân vật nằm trên các lớp phẳng
    xếp theo z-index, set3d.js); d — host người chạm lên lớp trên cùng; e — như d, hai bàn tay tô hồng sẫm. Trả về {(lúc, tên): {'all',
    'head', 'hand'}}: tỉ lệ điểm ảnh của hình con vật (c khác b) mà ảnh thường cũng thấy (a khác b) — trong khung hình vẽ đầu
    + thân (`parts` của actingProbe) để bóng dưới sàn không lẫn vào; `hand`: trong khung hình vẽ của bàn tay gần con vật nhất,
    tỉ lệ điểm ảnh của bàn tay (d khác e) mà ảnh thường vẫn thấy như ở d (a giống d: không bị gì che).
    Đợt 45: chụp trong Chrome chung của cảnh (`scene_page`; đợt 46: cùng trang với các lượt khác, không mở lại), chỉ VÙNG được đo (khung đầu + thân con vật, khung bàn
    tay nới thêm dải tìm khe 80 px), không ghi ra đĩa, so điểm ảnh bằng Pillow (C); d, e chỉ chụp khi có bàn tay để đo. Ảnh một vùng có thể
    lệch 1–2 mức màu so với cùng chỗ trên ảnh cả khung (Chrome vẽ theo ô khác) — mọi số đo trên 69 cảnh CI vẫn như trước."""
    try:
        from PIL import Image, ImageChops
    except ImportError:
        return None
    html = open(os.path.join(folder, 'index.html'), encoding='utf-8').read()
    comp = re.search(r'data-composition-id="([^"]+)"', html).group(1)
    if keep: os.makedirs(keep, exist_ok=True)
    zoom = float(scale or 1)
    z = int(scale or 1)
    try: page = scene_page(folder, z)
    except RuntimeError as error: sys.exit(f'acting_check: could not capture {folder}:\n{str(error)[-500:]}')
    VW, VH = page.size
    W, H = VW * z, VH * z
    tl = f'window.__timelines[{json.dumps(comp)}]'
    # Ảnh chụp ở tỉ lệ zoom (đợt 34): mọi toạ độ của actingProbe (px CSS) nhân zoom; ngưỡng tính bằng px (dải sát 3 px, tìm khe 80 px,
    # tối thiểu 30 điểm) cũng tính theo px CSS.
    def grow(value, key=None):
        if isinstance(value, dict): return {name: grow(item, name) for name, item in value.items()}
        if isinstance(value, list): return [grow(item, key) for item in value]
        return value * zoom if isinstance(value, (int, float)) and not isinstance(value, bool) and key in ('x', 'y', 'x0', 'x1', 'y0', 'y1', 'tall') else value
    band, reach, stride = round(3 * zoom), int(80 * zoom), max(2, int(2 * zoom))

    def measure(n, t, name, toucher):
        """Số đo của một lúc: dict (có thể rỗng), hay None khi con vật không có / không có khung hình vẽ (không ghi vào kết quả)."""
        import math
        host = f"document.querySelector('[data-set3d][data-name=\"' + {json.dumps(name)} + '\"]')"
        person = f"document.querySelector('[data-set3d][data-name=\"' + {json.dumps(toucher)} + '\"]')"
        base = keep and os.path.join(keep, f'{os.path.basename(os.path.normpath(folder))}-pet{n}')
        probe = page.evaluate(f'(() => {{ {tl}.seek({t}, false); window.__set.update(); return window.__set.actingProbe(); }})()')
        probe = [grow(actor) for actor in probe] if isinstance(probe, list) else probe
        pet = next((a for a in probe if a['name'] == name), None)
        if not pet or not pet.get('parts'): return None
        boxes = pet['parts']
        x0, y0 = max(0, int(min(r['x0'] for r in boxes.values()))), max(0, int(min(r['y0'] for r in boxes.values())))
        x1, y1 = min(W, int(max(r['x1'] for r in boxes.values())) + 1), min(H, int(max(r['y1'] for r in boxes.values())) + 1)
        if x1 <= x0 or y1 <= y0: return {}
        # Bàn tay sẽ đo (nếu con vật đủ lớn): bàn tay của người chạm gần giữa các khung hình vẽ con vật nhất.
        who = next((a for a in probe if a['name'] == toucher), None)
        hb = None
        if who and who.get('hands') and who.get('tall'):
            centre = lambda bx: ((bx['x0'] + bx['x1']) / 2, (bx['y0'] + bx['y1']) / 2)
            spots = [centre(bx) for bx in boxes.values()]
            hand = min(who['hands'], key=lambda h: min((h['x'] - x) ** 2 + (h['y'] - y) ** 2 for x, y in spots))
            # Trong khung hình vẽ của bàn tay (cổ tay trở ra), không phải một vòng quanh lòng bàn tay: vòng ấy lấy cả đầu gối
            # người ngồi ngay sau con vật.
            hb = hand.get('box') or {'x0': hand['x'] - who['tall'] * 0.03, 'x1': hand['x'] + who['tall'] * 0.03, 'y0': hand['y'] - who['tall'] * 0.03, 'y1': hand['y'] + who['tall'] * 0.03}
        # Vùng chụp: khung con vật, và khung bàn tay nới rộng bằng dải tìm khe (80 px) + dải sát (3 px) — mọi điểm ảnh phép đo đọc tới.
        region = [x0, y0, x1, y1]
        if hb:
            margin = reach + band + 2
            region = [min(region[0], int(hb['x0']) - margin), min(region[1], int(hb['y0']) - margin), max(region[2], int(hb['x1']) + margin + 1), max(region[3], int(hb['y1']) + margin + 1)]
        clip = clip_region(region, zoom, VW, VH)
        ox, oy = clip[0] * z, clip[1] * z
        at = lambda bx: (bx[0] - ox, bx[1] - oy, bx[2] - ox, bx[3] - oy)          # khung điểm ảnh trong ảnh → trong vùng chụp
        a = shot_region(page, clip, base and base + '-a.png')
        page.evaluate(f"(() => {{ const h = {host}; if (h) h.style.visibility = 'hidden'; return 0; }})()")
        b = shot_region(page, clip, base and base + '-b.png')
        page.evaluate(f"(() => {{ const h = {host}; if (h) {{ h.style.visibility = ''; h.dataset.z = h.style.zIndex; h.style.zIndex = 99999; }} return 0; }})()")
        c = shot_region(page, clip, base and base + '-c.png')
        pet_mask = diff_mask(c, b, 12)                                   # hình con vật
        seen_mask = ImageChops.darker(pet_mask, diff_mask(a, b, 12))     # … mà ảnh thường cũng thấy
        counts = {}
        # 'all': điểm trong một khung hình vẽ nào đó; mỗi khung: điểm trong nó (x0 ≤ x ≤ x1, trong vùng [x0, x1) của mọi khung).
        rects = {k: (max(x0, math.ceil(r['x0'])), max(y0, math.ceil(r['y0'])), min(x1, math.floor(r['x1']) + 1), min(y1, math.floor(r['y1']) + 1)) for k, r in boxes.items()}
        union = Image.new('L', pet_mask.size, 0)
        for rect in rects.values():
            if rect[2] > rect[0] and rect[3] > rect[1]: union.paste(255, at(rect))
        total = count_pixels(ImageChops.darker(pet_mask, union), at((x0, y0, x1, y1)))
        if total: counts['all'] = (total, count_pixels(ImageChops.darker(seen_mask, union), at((x0, y0, x1, y1))))
        for k, rect in rects.items():
            total = count_pixels(pet_mask, at(rect))
            if total: counts[k] = (total, count_pixels(seen_mask, at(rect)))
        out = {part: shown / total for part, (total, shown) in counts.items() if total >= 30 * zoom * zoom}
        if not (hb and 'all' in out):
            page.evaluate(f"(() => {{ const h = {host}; if (h) h.style.zIndex = h.dataset.z; return 0; }})()")
            return out
        # d: người chạm ở lớp trên cùng; e: như d, hai bàn tay (nhóm `-coTayL/R`) tô một màu hồng sẫm — chỗ d khác e là
        # đúng hình bàn tay. (Ẩn cả người chỉ để hiện bàn tay thì không được: cánh tay trước thân bị mask theo hình thân.)
        page.evaluate(f"(() => {{ const h = {host}, p = {person}; if (h) h.style.zIndex = h.dataset.z; if (p) {{ p.dataset.z = p.style.zIndex; p.style.zIndex = 99999; }} return 0; }})()")
        d = shot_region(page, clip, base and base + '-d.png')
        page.evaluate(f"(() => {{ const p = {person}; if (p) for (const g of p.querySelectorAll('[id$=\"-coTayL\"] *, [id$=\"-coTayR\"] *')) {{ g.dataset.fill = g.style.fill; g.style.fill = '#ff00ff'; }} return 0; }})()")
        e = shot_region(page, clip, base and base + '-e.png')
        page.evaluate(f"(() => {{ const p = {person}; if (p) {{ p.style.zIndex = p.dataset.z; for (const g of p.querySelectorAll('[id$=\"-coTayL\"] *, [id$=\"-coTayR\"] *')) g.style.fill = g.dataset.fill || ''; }} return 0; }})()")
        hx0, hy0 = max(0, int(hb['x0'])), max(0, int(hb['y0']))
        hx1, hy1 = min(W, int(hb['x1']) + 1), min(H, int(hb['y1']) + 1)
        if hx1 <= hx0 or hy1 <= hy0: return out
        hand_box = at((hx0, hy0, hx1, hy1))
        mine_mask = diff_mask(d.crop(hand_box), e.crop(hand_box), 12)                 # điểm của bàn tay
        # BÀN TAY THẤY ĐƯỢC (đợt 35): ảnh thường khác ảnh "người trên cùng" quá HAZE mới là bị che. Lớp nắng / sương mờ của bối cảnh
        # (vệt nắng cửa sổ phòng khám) phủ cả bàn tay lẫn con vật, đổi màu đều 17–22 — bàn tay vẽ trên con vật vẫn rõ mà đếm là
        # "khuất" (băng chân corgi trên bàn khám: 5 % thấy được). Thân con vật / vành loa che thì khác xa hơn nhiều.
        veiled = diff_mask(a.crop(hand_box), d.crop(hand_box), HAZE)
        mine = count_pixels(mine_mask)
        if mine < 30 * zoom * zoom: return out
        shown = count_pixels(ImageChops.darker(mine_mask, ImageChops.invert(veiled)))
        # TIẾP XÚC (đợt 31): phần bàn tay nằm sát (≤ 3 px) hình con vật — đè lên nó hay chạm mép (chín điểm: dời ±3 px mỗi chiều). Tay
        # thấy trọn mà không sát hình con vật là tay lơ lửng trên đầu nó. Ngoài vùng chụp là ngoài ảnh (vùng chụp phủ mọi chỗ khác).
        near_mask = None
        for dx in (-band, 0, band):
            for dy in (-band, 0, band):
                moved = pet_mask.crop((hand_box[0] + dx, hand_box[1] + dy, hand_box[2] + dx, hand_box[3] + dy))
                near_mask = moved if near_mask is None else ImageChops.lighter(near_mask, moved)
        near = count_pixels(ImageChops.darker(mine_mask, near_mask))
        # KHUẤT SAU con vật (đợt 32): điểm của bàn tay nằm trong hình nó mà ảnh thường không thấy — tay lún qua viền đầu /
        # lưng (con vật vẽ trước người), không phải đặt lên đó.
        sunk = count_pixels(ImageChops.darker(ImageChops.darker(mine_mask, veiled), pet_mask.crop(hand_box)))
        out['px'] = mine / (zoom * zoom)
        out['hand'] = shown / mine; out['contact'] = near / mine; out['sunk'] = sunk / mine
        # KHE HỞ (đợt 32): tay không sát con vật thì cách nó bao nhiêu px (tìm tới 80 px quanh khung bàn tay, mỗi `stride` px).
        gap_px = 0.0
        if not near:
            hw = hx1 - hx0
            hand_px = [(hx0 + i % hw, hy0 + i // hw) for i, v in enumerate(mine_mask.tobytes()) if v]
            sx0, sy0 = max(0, int(hb['x0']) - reach), max(0, int(hb['y0']) - reach)
            sx1, sy1 = min(W, int(hb['x1']) + reach + 1), min(H, int(hb['y1']) + reach + 1)
            rows = {}
            if sx1 > sx0 and sy1 > sy0:
                area = pet_mask.crop(at((sx0, sy0, sx1, sy1))).tobytes()
                sw = sx1 - sx0
                for y in range(sy0, sy1, stride):
                    row = area[(y - sy0) * sw:(y - sy0 + 1) * sw:stride]
                    xs = [sx0 + i * stride for i, v in enumerate(row) if v]
                    if xs: rows[y] = xs
            if rows:
                # Khoảng cách nhỏ nhất (chính xác như so từng cặp): mỗi hàng điểm con vật, điểm gần nhất theo chiều ngang (bisect).
                import bisect
                best = None
                for hx, hy in hand_px[::max(3, int(3 * zoom * zoom))]:
                    for y, xs in rows.items():
                        dy2 = (hy - y) ** 2
                        if best is not None and dy2 >= best: continue
                        i = bisect.bisect_left(xs, hx)
                        for x in xs[max(0, i - 1):i + 1]:
                            d2 = (hx - x) ** 2 + dy2
                            if best is None or d2 < best: best = d2
                gap_px = best ** 0.5 if best is not None else 81.0 * zoom
            else: gap_px = 81.0 * zoom
        out['gap'] = gap_px / who['tall']
        return out

    result = {}
    for n, (t, name, toucher) in enumerate(jobs):
        try: found = measure(n, t, name, toucher)
        except RuntimeError as error: sys.exit(f'acting_check: could not capture {folder}:\n{str(error)[-500:]}')
        if found is not None: result[(t, name)] = found
    return result


def person_pixels(folder, jobs):
    """ĐỢT 44 B — NGƯỜI SAU QUẦY THẤY ĐƯỢC BAO NHIÊU, đo bằng pixel (như `pet_pixels`). `jobs`: [(lúc, tên, khung đầu, khung ngực)]. Ở mỗi lúc
    chụp ba ảnh: a — như thường; b — ẩn host người ấy; c — host người ấy lên lớp trên cùng. Trong mỗi khung: phần điểm ảnh của hình người ấy
    (c khác b) mà ảnh thường cũng thấy (a khác b) — mặt quầy, máy tính, màn hình trước họ che thì không thấy. Trả về {(lúc, tên): (đầu, ngực)}.
    Đợt 45: trong Chrome chung của cảnh (đợt 46: cùng trang, không mở lại), chỉ chụp vùng hai khung, so bằng Pillow (C)."""
    try:
        from PIL import ImageChops
    except ImportError:
        return None
    html = open(os.path.join(folder, 'index.html'), encoding='utf-8').read()
    comp = re.search(r'data-composition-id="([^"]+)"', html).group(1)
    try: page = scene_page(folder)
    except RuntimeError: return None
    W, H = page.size
    tl = f'window.__timelines[{json.dumps(comp)}]'
    result = {}
    try:
        for t, name, head, chest in jobs:
            host = f"document.querySelector('[data-set3d][data-name=\"' + {json.dumps(name)} + '\"]')"
            # Người / con vật KHÁC ẩn đi ở cả ba ảnh: chỉ đo quầy và đồ trên quầy che (khách đứng trước quầy che mặt dược sĩ là chuyện dàn cảnh).
            others = f"window.__set.actingProbe().map((a) => a.name).filter((other) => other !== {json.dumps(name)}).map((other) => document.querySelector('[data-set3d][data-name=\"' + other + '\"]')).filter(Boolean)"
            spans = [(max(0, int(box['x0'])), max(0, int(box['y0'])), min(W, int(box['x1']) + 1), min(H, int(box['y1']) + 1)) for box in (head, chest)]
            spans = [s if s[2] > s[0] and s[3] > s[1] else None for s in spans]
            live = [s for s in spans if s]
            if not live:
                result[(t, name)] = (None, None); continue
            clip = clip_region((min(s[0] for s in live), min(s[1] for s in live), max(s[2] for s in live), max(s[3] for s in live)), 1, W, H)
            page.evaluate(f'(() => {{ {tl}.seek({t}, false); window.__set.update(); for (const h of {others}) h.style.visibility = "hidden"; return 0; }})()')
            a = shot_region(page, clip)
            page.evaluate(f"(() => {{ const h = {host}; if (h) h.style.visibility = 'hidden'; return 0; }})()")
            b = shot_region(page, clip)
            page.evaluate(f"(() => {{ const h = {host}; if (h) {{ h.style.visibility = ''; h.dataset.z = h.style.zIndex; h.style.zIndex = 99999; }} return 0; }})()")
            c = shot_region(page, clip)
            page.evaluate(f"(() => {{ const h = {host}; if (h) h.style.zIndex = h.dataset.z; for (const o of document.querySelectorAll('[data-set3d][data-name]')) o.style.visibility = ''; return 0; }})()")
            body = diff_mask(c, b, 12)
            seen = ImageChops.darker(body, diff_mask(a, b, 12))
            def share(span):
                # Mỗi 2 px mỗi chiều, từ góc trên trái của khung.
                if not span: return None
                box = (span[0] - clip[0], span[1] - clip[1], span[2] - clip[0], span[3] - clip[1])
                w = box[2] - box[0]
                grid = lambda m: sum(row.count(255) for row in (lambda data: (data[r * w:(r + 1) * w:2] for r in range(0, box[3] - box[1], 2)))(m.crop(box).tobytes()))
                total = grid(body)
                return grid(seen) / total if total >= 20 else None
            result[(t, name)] = (share(spans[0]), share(spans[1]))
    except RuntimeError:
        return None
    return result


CLERK_HEAD, CLERK_CHEST = 0.85, 0.5      # đợt 44 B: người sau quầy — thấy ≥ 85 % đầu (mặt), ≥ 50 % ngực (dải dưới cằm)


def check_clerk(folder, moments, shots):
    """ĐỢT 44 B — NGƯỜI SAU QUẦY THẤY ĐƯỢC (lễ tân, dược sĩ): ở mỗi khoảnh khắc của moments.json người ấy trong khung (đầu trong khung), thấy
    ≥ 85 % hình đầu và ≥ 50 % dải ngực ngay dưới cằm (bề ngang bằng đầu, cao 18 % chiều cao người) — mặt quầy, máy tính trên quầy không che
    (0.82.0: máy tính đứng chắn ngực người ngồi quầy; CI chỉ soát chỗ đặt máy tính). Chỉ ở góc mở đầu và các lúc chính người ấy diễn (góc cận
    con vật dưới sàn thì người sau quầy khuất sau mặt quầy là đúng); người / con vật khác đứng trước không tính."""
    W, H = frame_size(folder)
    jobs = []
    for m in moments:
        if not isinstance(m.get('t'), (int, float)): continue
        what = str(m.get('what', ''))
        for a in shots.get(float(m['t']), []):
            hb = a.get('headBox')
            if not a.get('person') or not a.get('counter44b') or not hb or not a.get('tall'): continue
            if what != 'opening' and what.split(' ')[0] != a['name']: continue
            if (hb['x0'] + hb['x1']) / 2 < 0 or (hb['x0'] + hb['x1']) / 2 > W or hb['y1'] < 0 or hb['y0'] > H: continue
            cx, hw = (hb['x0'] + hb['x1']) / 2, (hb['x1'] - hb['x0']) / 2
            jobs.append((float(m['t']), a['name'], hb, {'x0': cx - hw, 'x1': cx + hw, 'y0': hb['y1'], 'y1': hb['y1'] + 0.18 * a['tall']}))
    seen = {}
    for job in jobs: seen.setdefault((job[0], job[1]), job)
    jobs = list(seen.values())
    if not jobs: return []
    found = person_pixels(folder, jobs)
    if found is None: return [{'scene': folder, 'what': 'the person behind the counter is seen', 'ok': None, 'note': 'not measured (no PIL or no capture)'}]
    out = []
    for t, name, _, _ in jobs:
        head, chest = found.get((t, name), (None, None))
        if head is None: continue
        ok = head >= CLERK_HEAD and (chest is None or chest >= CLERK_CHEST)
        out.append({'scene': folder, 'what': f'{name} behind the counter — face and chest seen at {t:g} s', 'ok': ok,
                    'note': f'{head * 100:.0f} % of the head (least {CLERK_HEAD * 100:g} %), ' + (f'{chest * 100:.0f} % of the chest (least {CLERK_CHEST * 100:g} %)' if chest is not None else 'chest out of the frame') + ' not hidden by the counter or what stands on it'})
    return out


TORSO_CHECK = False      # đợt 44 B: `--torso44b` — chấm cả "thân không đầu" (xem check_torso)


def check_torso(folder, moments, shots):
    """ĐỢT 44 B — THÂN KHÔNG ĐẦU: ở mỗi khoảnh khắc của moments.json, không người nào bị mép TRÊN khung cắt quá 15 % chiều cao đầu mà thân áo (dải
    30 % chiều cao người ngay dưới cằm) vẫn thấy ≥ 6 % chiều cao khung và ≥ 30 % bề ngang thân (≈ bề ngang đầu) trong khung (góc cận con vật 42 C: bé đứng ngay
    sau con mèo — thấy cái áo, mất đầu). Chỉ chạy với `--torso44b`: góc `alone` (cố ý bỏ qua người khác) vẫn để lẹm như cũ."""
    W, H = frame_size(folder)
    out = []
    for m in moments:
        if not isinstance(m.get('t'), (int, float)): continue
        bad = []
        for a in shots.get(float(m['t']), []):
            hb, b = a.get('headBox'), a.get('body')
            if not a.get('person') or not hb or not b or not a.get('tall') or b['x1'] <= b['x0']: continue
            head = hb['y1'] - hb['y0']
            if head <= 0 or hb['y0'] >= -0.15 * head: continue
            # Bề ngang thân áo ≈ bề ngang đầu (người chibi) — khung chụp `body` rộng hơn nhiều: mép váy / khuỷu tay ở mép khung không phải là thân.
            x0, x1 = hb['x0'] + 0.1 * (hb['x1'] - hb['x0']), hb['x1'] - 0.1 * (hb['x1'] - hb['x0'])
            across = max(0, min(x1, W) - max(x0, 0)) / (x1 - x0)
            torso = min(H, hb['y1'] + 0.3 * a['tall']) - max(0, hb['y1'])
            if across > 0.3 and torso > 0.06 * H: bad.append(f'{a["name"]} — {min(1, -hb["y0"] / head) * 100:.0f} % of the head above the frame, {torso / H * 100:.0f} % of the frame height of body below it')
        out.append({'scene': folder, 'what': f'no headless body at {m["t"]:g} s ({m.get("what", "")})', 'ok': not bad, 'note': '; '.join(bad) or 'every head in the frame (or the whole body out)'})
    return out


HAZE = 30             # đợt 35: một lớp mờ của bối cảnh đổi màu bàn tay ≤ 30 — vẫn là thấy được (xem pet_pixels)
SMALL_HAND = 1000      # bàn tay < 1000 px (CSS) trong ảnh — cỡ 30 × 30 — thì đo lại ở 2× (đợt 34)


def pet_pixels_sharp(folder, jobs, keep=None):
    """Như `pet_pixels`, nhưng lúc nào bàn tay chỉ vài trăm px (góc rất rộng, máy đứng yên) thì chụp lại lúc ấy ở tỉ lệ 2 (đợt 34).
    Viền bàn tay khử răng cưa — một hai px — là phần lớn của một bàn tay nhỏ: ở 1× tay bà đặt trên đầu mèo (cảnh máy đứng yên,
    tay 459 px) "lún" tới 12,4 % (8–12 % qua 13 mốc); cùng các mốc ấy ở 2× tối đa 6,2 %, ở 3× 7,2 % — ảnh phóng to cho thấy bàn tay
    nằm trên đỉnh đầu mèo, chỉ có phép đo đổi. Ở góc trung (tay lớn hơn nhiều) hai tỉ lệ gần nhau (tối đa 3,4 % / 2,3 %)."""
    found = pet_pixels(folder, jobs, keep)
    if not found: return found
    small = [job for job in jobs if (found.get((job[0], job[1])) or {}).get('px', SMALL_HAND) < SMALL_HAND]
    if small:
        sharp = pet_pixels(folder, small, keep and os.path.join(keep, 'x2'), 2) or {}
        for t, name, _ in small:
            if (t, name) in sharp: found[(t, name)] = dict(sharp[(t, name)], zoom=2)
    return found


def check_seen(folder, checks, keep=None):
    """CON VẬT KHÔNG BỊ CHE (đợt 31): ở lúc được hỏi của mỗi động tác tay chạm con vật (không tính bế: trong vòng tay thì
    tay che là đúng), con vật thấy ≥ 70 % hình và ≥ 60 % đầu."""
    probe_jobs = {(c['times'][len(c['times']) // 2], c['target']) for c in checks if c['kind'] == 'takeTemp'}
    jobs = [(c['times'][len(c['times']) // 2], c['target'], c['who']) for c in checks if c['kind'] not in ('walk', 'putDown', 'carry', 'gesture', 'reaction', 'weigh', 'look', 'pill', 'worn', 'readChart', 'showXray', 'petAct', 'home57', 'care38', 'prep', 'pair', 'pairLook', 'talk39', 'motion42d', 'cage49a', 'micro50a', 'feed50c', 'carrier50c', 'shop50b', 'desk54', 'desk58') and c.get('to') != 'hands']
    if not jobs: return []
    found = pet_pixels_sharp(folder, jobs, keep)
    if found is None: return [{'scene': folder, 'what': 'pets in view', 'ok': None, 'note': 'needs Pillow (pip install Pillow)'}]
    results = []
    for t, name, toucher in jobs:
        part = found.get((t, name))
        if not part or 'all' not in part: continue      # con vật không trong khung (hay đang là một tấm nhỏ xíu): không đo
        head = part.get('head')
        ok = part['all'] >= SEEN and (head is None or head >= SEEN_HEAD)
        results.append({'scene': folder, 'what': f'{name} in view at {t:g} s', 'ok': ok, 'seen': round(part['all'], 3), 'head': None if head is None else round(head, 3),
                        'note': f'{part["all"] * 100:.0f} % of {name} shows' + (f', head {head * 100:.0f} %' if head is not None else '') + f' (least {SEEN * 100:g} %, head {SEEN_HEAD * 100:g} %)'})
        # Đo nhiệt (lượt bốn): cái chạm thân là ĐẦU ĐO — bàn tay cách thân cả chiều dài nhiệt kế; đo riêng ("the thermometer touches it").
        if part.get('hand') is not None and (t, name) not in probe_jobs:
            results.append({'scene': folder, 'what': f'{toucher}\'s hand on {name} in view at {t:g} s', 'ok': part['hand'] >= HAND_SHOWN, 'hand': round(part['hand'], 3),
                            'note': f'{part["hand"] * 100:.0f} % of the hand shows (least {HAND_SHOWN * 100:g} %)'})
            results.append({'scene': folder, 'what': f'{toucher}\'s hand rests on {name} at {t:g} s', 'ok': part['contact'] >= CONTACT, 'contact': round(part['contact'], 3),
                            'note': f'{part["contact"] * 100:.0f} % of the hand is on or against {name} (least {CONTACT * 100:g} %; less is a hand hovering over it)'})
    return results


TRACK_SUNK = 0.10      # lúc vuốt: tối đa 10 % bàn tay lún qua viền con vật (khuất sau nó) ở bất kỳ mốc nào (đợt 32) — chặt hơn
                       # HAND_SHOWN ở lúc được hỏi (≤ 30 % khuất); 0.71.0: 64 % (bà, mèo), 40 % (ông, chó); 0.72.0 lượt đầu: 16–21 %
TRACK_CONTACT = 0.15   # … và ≥ 15 % bàn tay sát hình con vật ở MỌI mốc (đợt 32, lượt hai — 0.72.0 lượt đầu: thấp nhất 5–7 %)


def check_track(folder, checks, keep=None):
    """TAY VUỐT SUỐT ĐỘNG TÁC (đợt 32): ở mọi mốc của dải `track` (mỗi 0,1 s suốt các lần vuốt), bàn tay vẫn SÁT con vật
    (≥ 15 % bàn tay trong 3 px quanh hình nó — tay nhấc khỏi đầu, hay chỉ chạm một mép, là hỏng) và không lún qua viền nó quá
    10 % (con vật vẽ trước người: phần lún vào là phần khuất sau đầu / lưng nó). Đợt 31 chỉ đo ở lúc được hỏi: bà vuốt mèo — tay
    nhấc khỏi đầu giữa hai lần vuốt."""
    tracks = [c for c in checks if c.get('track')]
    jobs = [(t, c['target'], c['who']) for c in tracks for t in c['track']]
    if not jobs: return []
    found = pet_pixels_sharp(folder, jobs, keep)
    if found is None: return []
    results = []
    for c in tracks:
        verb = {'bandage': 'bandages', 'putCone': 'puts the cone on', 'restrain': 'holds'}.get(c['kind'], 'strokes')          # đợt 35: băng chân, đeo loa cũng có dải mốc
        rows = [(t, found.get((t, c['target'])) or {}) for t in c['track']]
        rows = [(t, r) for t, r in rows if 'contact' in r]
        if not rows: results.append({'scene': folder, 'what': f'{c["who"]} {verb} {c["target"]} — hand on it throughout', 'ok': None, 'note': 'hand not measured'}); continue
        off = [(t, r) for t, r in rows if r['contact'] < TRACK_CONTACT]
        worst_gap = max(rows, key=lambda tr: tr[1].get('gap', 0))
        least = min(rows, key=lambda tr: tr[1]['contact'])
        results.append({'scene': folder, 'what': f'{c["who"]} {verb} {c["target"]} — hand on it throughout ({len(rows)} moments)', 'ok': not off,
                        'contact': [round(r['contact'], 3) for _, r in rows], 'gap': [round(r.get('gap', 0), 4) for _, r in rows],
                        'note': f'{len(off)} of {len(rows)} moments with less than {TRACK_CONTACT * 100:g} % of the hand on it' + (f' (at {", ".join(f"{t:g}" for t, _ in off)} s)' if off else '')
                                + f'; least contact {least[1]["contact"] * 100:.0f} % at {least[0]:g} s; widest gap {worst_gap[1].get("gap", 0) * 100:.1f} % of height at {worst_gap[0]:g} s'})
        deep = max(rows, key=lambda tr: tr[1].get('sunk', 0))
        results.append({'scene': folder, 'what': f'{c["who"]} {verb} {c["target"]} — hand not sunk past its outline', 'ok': deep[1].get('sunk', 0) <= TRACK_SUNK,
                        'sunk': [round(r.get('sunk', 0), 3) for _, r in rows],
                        'note': f'at most {deep[1].get("sunk", 0) * 100:.0f} % of the hand behind {c["target"]}\'s outline, at {deep[0]:g} s (limit {TRACK_SUNK * 100:g} %)'
                                + (f'; measured at 2× — the hand is {deep[1].get("px", 0):.0f} px' if deep[1].get('zoom') else '')})
    return results


PUT_NEAR = 0.12         # con vật đặt xuống cách thân người đặt ≤ 12 % chiều cao người (theo bề ngang)
PUT_STILL = 0.015       # … và không trượt quá 1,5 % chiều cao người giữa các lúc đo


def check_put_down(folder, c, frames):
    """ĐẶT XUỐNG (đợt 30): ở cả ba lúc (tay vừa thả, bước xong, 0,8 s sau) con vật ở trên sàn SÁT người đặt — khoảng ngang giữa
    phần thấy được của nó và khung thân người ấy — và không trượt. Người nhận đặt xuống thì nó trượt về chỗ được bế lần đầu."""
    spots = []
    for t, frame in zip(c['times'], frames):
        who, pet = frame.get(c['who']), frame.get(c['target'])
        if not who or not pet or not who['tall'] or not who.get('body') or pet.get('carried'): continue
        boxes = list((pet.get('parts') or {}).values()) or [pet['body']]
        x0, x1 = min(b['x0'] for b in boxes), max(b['x1'] for b in boxes)
        body = who['body']
        apart = max(body['x0'] - x1, 0, x0 - body['x1']) / who['tall']
        # Chỗ con vật SO VỚI người đặt (chia chiều cao người): máy cắt sang góc khác giữa các lúc đo thì vị trí trên màn hình đổi
        # mà con vật không hề đi (đợt 30: "trượt 39,6 %" khi máy cắt sang góc bé vuốt con chó).
        spots.append((t, apart, ((x0 + x1) / 2 - (body['x0'] + body['x1']) / 2) / who['tall']))
    if not spots: return [{'scene': folder, 'what': f'{c["who"]} puts {c["target"]} down', 'ok': None, 'note': 'not both in the frame (or still carried)'}]
    worst = max(spots, key=lambda s: s[1])
    slide = max(s[2] for s in spots) - min(s[2] for s in spots)
    return [{'scene': folder, 'what': f'{c["who"]} puts {c["target"]} down — next to the feet', 'ok': worst[1] <= PUT_NEAR,
             'note': f'{worst[1] * 100:.1f} % of height from {c["who"]} at {worst[0]:g} s (limit {PUT_NEAR * 100:g} %)'},
            {'scene': folder, 'what': f'{c["who"]} puts {c["target"]} down — stays put', 'ok': slide <= PUT_STILL and len(spots) > 1,
             'note': f'moves {slide * 100:.1f} % of height between {spots[0][0]:g} and {spots[-1][0]:g} s (limit {PUT_STILL * 100:g} %)' if len(spots) > 1 else 'measured at one moment only'}]


def face100(m, log):
    """ĐỢT 100: khoảnh khắc chỉ chấm NÉT MẶT (`face72` — tự đắc, sợ, ghê tởm, mê mẩn) rơi trong GÓC CẬN của chính người ấy (how `close`:
    nhịp cận `closeLog`, hay góc cận 3c thay góc trung `shotLog`) còn hẹp hơn hẳn góc toàn: người chấm nhìn cái mặt, đồ đạc sau lưng (cả cái
    TV) lẹm mép như ở mọi góc cận — không phải giữ trọn."""
    check = m.get('check') or {}
    if check.get('kind') != 'face72' or not check.get('who'): return False
    return any(s.get('how') == 'close' and s.get('subjects') == [check['who']] and s.get('final', s.get('ratio') or 1) < MEDIUM_WIDE
               and s['t'] - 0.05 <= m['t'] <= s['end'] + 0.05 for s in log or [])


def check_props(folder, moments, cuts, log=None):
    """ĐỒ ĐẠC TRONG KHUNG (đợt 30): ở mỗi khoảnh khắc của moments.json (lúc người chấm nhìn), không món đồ đạc nào (sofa, bàn,
    kệ, TV, quầy) bị mép trái / phải khung cắt dở hay chạm mép — trọn trong khung phải cách mép 3 % nửa khung. Vật ở tiền
    cảnh thì thôi. (TV ở mép phải góc mở đầu phòng khách, kệ TV chạm mép khung dọc — người chấm thấy, máy không báo.)
    Đợt 100: trừ khoảnh khắc nét mặt trong góc cận của chính người ấy (`face100`)."""
    results = []
    for m in moments:
        found = cuts.get(float(m['t'])) if isinstance(m.get('t'), (int, float)) else None
        if found is None: continue
        # Đồ đạc PHỤ (`minor`: không phải TV, không ai ngồi / đứng trên nó — đợt 31) được lẹm mép ở góc trung, không ở khoảnh khắc
        # mở cảnh (góc toàn; người chấm được hỏi về đồ đạc ở đó).
        face = face100(m, log)
        bad = [c for c in found if not c.get('front') and not face and not (c.get('minor') and (m.get('what') != 'opening' or m.get('close')))]      # đợt 63: `close` — mở bằng góc cận
        minor = [c for c in found if not c.get('front') and c not in bad]
        results.append({'scene': folder, 'what': f'furniture inside the frame at {m["t"]:g} s ({m.get("what", "")})', 'ok': not bad,
                        'note': ('; '.join(f'{c["name"]} cut by the {c["edge"]} edge ({c["shown"] * 100:.0f} % shown)' for c in bad) or 'none cut by the left / right edge')
                                + (' (allowed: ' + '; '.join(f'{c["name"]} {c["shown"] * 100:.0f} % at the {c["edge"]} edge' for c in minor) + (' — behind a face in its close shot' if face else ' — not in use') + ')' if minor else '')})
    return results




def check_shots(folder, log):
    """GÓC TRUNG KHÁC GÓC TOÀN (đợt 31): mỗi góc trung máy tự đặt (`set.shotLog`, ghi lúc `direct` dựng cảnh) hẹp hơn 85 % bề
    rộng góc toàn của cùng chủ thể. Góc trung đã đổi thành góc toàn (hai chủ thể đứng quá xa) thì ghi lại, không chấm."""
    results = []
    for shot in log or []:
        if not shot.get('ratio'): continue
        who = ', '.join(shot['subjects'])
        kind = 'close' if shot.get('size') == 'close' else 'medium'      # đợt 97: nhịp cận (`closeLog`)
        # Đợt 32: góc trung bị GIỮ thành góc toàn là hỏng — máy phải dựng được một góc trung thật (dựng lại, đúng lúc động tác,
        # góc đơn của người làm). Đợt 31 chỉ ghi lại: 5 góc như thế trong cảnh thử (khung dọc — góc toàn dọc quá chặt; đồ đạc
        # "lẹm" theo ước lượng phẳng mà hình thật không lẹm).
        # GÓC TOÀN CHO ĐỘNG TÁC TAY (đợt 33, lượt hai): lượt có động tác hai tay rộng (bé reo) mà góc trung nào cũng không chứa nổi
        # hai bàn tay — `direct` chọn hẳn góc toàn có cả hai tay. Không phải góc trung bị giữ thành góc toàn: chấm tay trong khung.
        if shot.get('how') == 'gesture':
            results.append({'scene': folder, 'what': f'{kind} shot of {who} at {shot["t"]:g} s — full shot chosen for the gesture', 'ok': True,
                            'note': f'no medium shot holds both hands (it would be {shot["first"] * 100:.0f} % as wide as the full shot); the full shot with the hands is {shot["ratio"] * 100:.0f} %'})
            continue
        # ĐỢT 90: góc VÁI CHÚC TẾT — góc trung nào cũng cắt dở người đứng bên (dời máy tới 240, nhích gần / xa): máy giữ góc toàn như đợt 89.
        if shot.get('how') in ('bow90', 'held93'):      # đợt 93: cả nhịp cầm đồ trước ngực
            results.append({'scene': folder, 'what': f'{kind} shot of {who} at {shot["t"]:g} s — full shot kept for the ' + ('bow' if shot['how'] == 'bow90' else 'thing held'), 'ok': True,
                            'note': f'every medium shot cuts the person standing beside (it would be {shot["first"] * 100:.0f} % as wide as the full shot)'})
            continue
        # ĐỢT 95: góc trung dùng được, chỉ là món đồ quan trọng (TV, đồ đang dùng) ở mép thì máy phải lùi tới ≥ 85 % góc toàn mới trọn nó — góc toàn.
        if shot.get('how') in ('furniture95', 'furniture97'):
            results.append({'scene': folder, 'what': f'{kind} shot of {who} at {shot["t"]:g} s — full shot kept for the furniture', 'ok': True,
                            'note': f'the {kind} shot ({shot.get("first", shot["ratio"]) * 100:.0f} % as wide as the full shot) cuts the TV or furniture in use; framed whole it is ≥ {MEDIUM_WIDE * 100:g} %'})
            continue
        # ĐỢT 125: không chỗ đặt góc trung nào giữ trọn / đẩy hẳn món đồ quan trọng (TV, sofa có người ngồi) ra mà chủ thể còn trọn — góc toàn.
        if shot.get('how') == 'furniture125':
            results.append({'scene': folder, 'what': f'{kind} shot of {who} at {shot["t"]:g} s — full shot: no medium shot clears the furniture', 'ok': True,
                            'note': f'every medium shot ({shot.get("first", shot["ratio"]) * 100:.0f} % as wide as the full shot, moved and widened) leaves the TV or furniture in use cut at the edge, or cuts the subject'})
            continue
        # ĐỢT 131: người khác đứng sát chủ thể — không góc trung nào đẩy hẳn họ ra hay lấy trọn họ: khung lấy cả họ, rộng như góc toàn.
        if shot.get('how') in ('others131', 'others135'):          # đợt 135: góc toàn lấy cả họ (góc trung lấy họ vẫn lẹm chủ thể)
            results.append({'scene': folder, 'what': f'{kind} shot of {who} at {shot["t"]:g} s — full shot that takes in the person beside', 'ok': True,
                            'note': f'every medium shot ({shot.get("first", shot["ratio"]) * 100:.0f} % as wide as the full shot, moved and widened) cuts a person standing beside the subjects at the edge'})
            continue
        # ĐỢT 151: người NGỒI + con vật DƯỚI SÀN — góc trung nào cũng từ đỉnh đầu người ngồi xuống tới sàn, cao như góc toàn, mà không lẹm gì.
        if shot.get('how') == 'seatpet151':
            results.append({'scene': folder, 'what': f'{kind} shot of {who} at {shot["t"]:g} s — full shot: a seated person with a pet on the floor', 'ok': True,
                            'note': f'every medium shot ({shot.get("first", shot["ratio"]) * 100:.0f} % as wide as the full shot, nothing cut) runs from the seated head down to the floor, as tall as the full shot'})
            continue
        # ĐỢT 166: người QUỲ cạnh con vật DƯỚI SÀN — như đợt 151: góc trung nào cũng xuống tới sàn, cao như góc toàn.
        if shot.get('how') == 'kneelpet166':
            results.append({'scene': folder, 'what': f'{kind} shot of {who} at {shot["t"]:g} s — full shot: a kneeling person with a pet on the floor', 'ok': True,
                            'note': f'every medium shot ({shot.get("first", shot["ratio"]) * 100:.0f} % as wide as the full shot, nothing cut) runs from the kneeling head down to the floor, as tall as the full shot'})
            continue
        # ĐỢT 109: nhịp NGHỈ của đợt 103 (câu thứ ba sau hai góc cận) mà góc trung lẹm đồ đạc — góc toàn, không quay về góc cận (3c).
        if shot.get('how') == 'rest109':
            results.append({'scene': folder, 'what': f'{kind} shot of {who} at {shot["t"]:g} s — full shot for the rest after two close shots', 'ok': True,
                            'note': 'the medium shot cuts the TV or furniture, and a close shot would be the third in a row'})
            continue
        if shot.get('how') == 'full':
            tried = '; '.join(f'{name} {t["ratio"] * 100:.0f} %' + (f' cutting {", ".join(t["cut"])}' if t.get('cut') else '') + ('' if t.get('whole', True) else ', a pet cut')
                              for name, t in (shot.get('tries') or {}).items() if isinstance(t, dict) and 'ratio' in t)
            results.append({'scene': folder, 'what': f'{kind} shot of {who} at {shot["t"]:g} s not kept as the full shot', 'ok': False, 'kept': True,
                            'note': f'kept the full shot — the medium one was {shot["first"] * 100:.0f} % as wide' + (f' (tried: {tried})' if tried else '')})
            continue
        # ĐỢT 95: tỉ lệ của máy THẬT — sau lần nhích cuối cho đồ đạc ở mép (`final`); góc cận 3c từng được ghi 0,83 mà máy lùi tới 1,2.
        real = shot.get('final', shot['ratio'])
        results.append({'scene': folder, 'what': f'{kind} shot of {who} at {shot["t"]:g} s narrower than the full shot', 'ok': real < MEDIUM_WIDE, 'ratio': real,
                        'note': f'{real * 100:.0f} % as wide as the full shot (limit {MEDIUM_WIDE * 100:g} %)'
                                + (f'; {shot["ratio"] * 100:.0f} % before the last nudge for furniture at the edges' if real != shot['ratio'] else '') + (f'; {shot["first"] * 100:.0f} % before furniture at the edges was let go' if shot.get('how') == 'loose' else '')
                                + (f'; {shot["first"] * 100:.0f} % framed over the whole beat, now at the moment of the action' if shot.get('how') == 'moment' else '')
                                + (f'; {shot["first"] * 100:.0f} % for both, now {who.split(", ")[0]} alone' if shot.get('how') == 'single' else '')})
    return results


HAND_IN = 0.05        # bàn tay đang làm động tác: cách mép trái / phải / trên của khung ít nhất 5 % bề rộng bàn tay (đợt 33)


def frame_size(folder):
    """Bề ngang, bề cao của khung (data-width / data-height của cảnh)."""
    html = open(os.path.join(folder, 'index.html'), encoding='utf-8').read()
    size = re.search(r'data-width="(\d+)" data-height="(\d+)"', html)
    return (int(size.group(1)), int(size.group(2))) if size else (1920, 1080)


def check_gesture(folder, c, frames):
    """ĐỘNG TÁC TAY (đợt 33): ở lúc được hỏi (lúc giữa), hai bàn tay của người đang vẫy / chỉ / giơ ngón nằm trọn trong khung, cách
    mép trái, phải, trên ít nhất 5 % bề rộng bàn tay (lượt hai: có dư, không sát mép). Bàn tay ở dưới mép dưới (góc trung cắt ngang
    hông, tay buông) thì thôi."""
    W, H = frame_size(folder)
    t = c['times'][len(c['times']) // 2]
    who = frames[len(c['times']) // 2].get(c['who'])
    what = f'{c["who"]} {c["name"]} — hands in the frame'
    if not who or not who.get('hands'): return [{'scene': folder, 'what': what, 'ok': None, 'note': 'not in the frame'}]
    worst = None
    for hand in who['hands']:
        box = hand.get('box')
        if not box or box['y0'] >= H: continue
        width = max(1, box['x1'] - box['x0'])
        for edge, gap in (('left', box['x0']), ('right', W - box['x1']), ('top', box['y0'])):
            if worst is None or gap / width < worst[0]: worst = (gap / width, edge, hand['side'])
    if worst is None: return [{'scene': folder, 'what': what, 'ok': True, 'note': f'both hands below the frame at {t:g} s'}]
    margin, edge, side = worst
    hand = 'left' if side == 'L' else 'right'
    note = (f'the {hand} hand is {margin * 100:.0f} % of its width inside the {edge} edge at {t:g} s, the moment asked about (least {HAND_IN * 100:g} %)' if margin >= 0
            else f'the {hand} hand reaches {-margin * 100:.0f} % of its width past the {edge} edge at {t:g} s, the moment asked about')
    return [{'scene': folder, 'what': what, 'ok': margin >= HAND_IN, 'margin': round(margin, 3), 'note': note}]


# ĐỢT 39 B — sáu cử chỉ thường ngày: cái làm nên chữ "đọc được" của từng cử chỉ, đo từ `g39` (`rig.gesture39Probe()` qua `set.careProbe()`).
# Mọi khoảng cách tính theo chiều cao KHUÔN MẶT trên khung (bé đầu to, người ngồi, góc cận / toàn đều cùng thước).
SHUSH_LIPS = 0.38        # suỵt: đầu ngón trỏ cách tâm miệng ≤ 38 % chiều cao mặt
FACEPALM_PALM = 0.75        # ôm trán: đầu ngón / bàn tay cách giữa hai mắt ≤ 75 % chiều cao mặt, và đầu đã gục (headPitch ≥ 0,3)
SALUTE_BROW = 0.55        # chào: đầu ngón tay cách chân mày bên ấy ≤ 55 % chiều cao mặt (bàn tay ở trán, không ở má / tai)
OK_RING = (0.45, 1.9)   # OK: tâm vòng tròn cách tâm mặt theo bề ngang trong 0,45–1,9 bề ngang mặt, lệch chiều dọc so với mắt ≤ 0,9 chiều cao mặt
WIPE_EYE = 0.7          # lau nước mắt: bàn tay cách MỘT mắt ≤ 70 % chiều cao mặt (một trong ba lúc đo), nước mắt đã chảy trước đó
LAUGH_SWAY = 3.0         # cười lớn: kênh đầu / vai dao động ≥ 3 đơn vị giữa các lúc đo (đầu ngả, vai rung), mắt híp ≥ 0,6, miệng ≥ 0,5


def check_everyday_gesture(folder, c, scales):
    """ĐỢT 39 B: ngón trỏ chặn môi (suỵt), lòng bàn tay úp lên mắt + đầu gục (ôm trán), bàn tay ở chân mày (chào), vòng OK cạnh mặt
    ngang mắt, bàn tay chạm mắt (lau nước mắt), đầu + vai chuyển động + mắt híp, miệng há (cười lớn)."""
    name, who_n = c['name'], c['who']
    g = lambda t: ((scales.get(('care', float(t))) or {}).get(who_n) or {}).get('g39') or {}
    mid = c['times'][len(c['times']) // 2]
    out = []
    row = lambda text, ok, note: out.append({'scene': folder, 'what': f'{who_n} {name} — {text}', 'ok': ok, 'note': note})
    dist = lambda a, b: ((a['x'] - b['x']) ** 2 + (a['y'] - b['y']) ** 2) ** 0.5
    face = lambda p: (p.get('face') or {}).get('h') or 0
    if not g(mid).get('face'):
        return [{'scene': folder, 'what': f'{who_n} {name} — measured', 'ok': None, 'note': 'no probe data at the moment asked (character not in the frame)'}]
    if name == 'shush':
        p = g(mid)
        tips = [p.get('tip' + k) for k in 'LR' if p.get('tip' + k)]
        d = min((dist(t, p['mouth']) / face(p) for t in tips), default=None) if p.get('mouth') else None
        row('the index finger at the lips', d is not None and d <= SHUSH_LIPS, f'fingertip {d * 100:.0f} % of the face height from the mouth at {mid:g} s (most {SHUSH_LIPS * 100:g} %)' if d is not None else 'no finger shape shown')
    elif name == 'facepalm':
        p = g(mid)
        tips = [p.get('hand' + k) for k in 'LR' if p.get('hand' + k) and p.get('chao' + k)]
        eyes = {'x': (p['eyeL']['x'] + p['eyeR']['x']) / 2, 'y': (p['eyeL']['y'] + p['eyeR']['y']) / 2} if p.get('eyeL') and p.get('eyeR') else None
        d = min((dist(t, eyes) / face(p) for t in tips), default=None) if eyes else None
        row('the palm over the eyes', d is not None and d <= FACEPALM_PALM, f'palm {d * 100:.0f} % of the face height from the eyes at {mid:g} s (most {FACEPALM_PALM * 100:g} %)' if d is not None else 'no flat hand shown')
        row('the head dropped into the hand', p.get('pitch', 0) >= 0.3, f'head pitch {p.get("pitch", 0):g} at {mid:g} s (at least 0.3)')
    elif name == 'salute':
        p = g(mid)
        best = min(((dist(p['tip' + k], p['brow' + k]) / face(p), k) for k in 'LR' if p.get('tip' + k) and p.get('chao' + k) and p.get('brow' + k)), default=None)
        row('the flat hand at the brow', best is not None and best[0] <= SALUTE_BROW, f'fingertip {best[0] * 100:.0f} % of the face height from the brow at {mid:g} s (most {SALUTE_BROW * 100:g} %)' if best else 'no flat hand shown')
    elif name == 'okSign':
        p = g(mid)
        tips = [p.get('tip' + k) for k in 'LR' if p.get('tip' + k)]
        if not tips or not p.get('face'): row('the OK circle beside the face', False, 'no OK hand shown')
        else:
            t = tips[0]
            dx, dy = abs(t['x'] - p['face']['x']) / p['face']['w'], abs(t['y'] - (p['eyeL']['y'] + p['eyeR']['y']) / 2) / face(p)
            row('the OK circle beside the face', OK_RING[0] <= dx <= OK_RING[1] and dy <= 0.9, f'circle {dx:.2f} face widths out, {dy * 100:.0f} % of the face height off eye level at {mid:g} s')
    elif name == 'wipeTears':
        best = None
        for t in c['times']:
            p = g(t)
            for k in 'LR':
                if p.get('hand' + k) and p.get('ov' + k, 0) > 0.5 and p.get('eyeL') and p.get('eyeR'):
                    d = min(dist(p['hand' + k], p['eyeL']), dist(p['hand' + k], p['eyeR'])) / face(p)
                    if best is None or d < best: best = d
        row('the hand at the eye', best is not None and best <= WIPE_EYE, f'hand {best * 100:.0f} % of the face height from an eye (most {WIPE_EYE * 100:g} %)' if best is not None else 'no hand raised to the face at the times asked')
    elif name == 'laugh':
        ps = [g(t) for t in c['times']]
        sway = max(max(p.get(key, 0) for p in ps) - min(p.get(key, 0) for p in ps) for key in ('tilt', 'drop', 'shoulders', 'pitch'))
        pitch = max(p.get('pitch', 0) for p in ps) - min(p.get('pitch', 0) for p in ps)
        row('eyes squeezed, mouth wide open', max(p.get('eyesShut', 0) for p in ps) >= 0.6 and max(p.get('mouthOpen', 0) for p in ps) >= 0.5,
            f'eyes shut {max(p.get("eyesShut", 0) for p in ps):g}, mouth {max(p.get("mouthOpen", 0) for p in ps):g}')
        row('head and shoulders move with the laugh', sway >= LAUGH_SWAY or pitch >= 0.5, f'channels move {sway:g} (shoulders / head), pitch {pitch:g}')
    return out


PAW_FLOOR = 0.04       # động tác thú (đợt 35): bàn chân thấp nhất (lăn ngửa: lưng) lệch đường sàn ≤ 4 % chiều cao con vật
HIDE_HEAD = 0.60       # nấp: đầu thấy ≥ 60 % …
HIDE_BODY = 0.90       # … mà con vật thấy ≤ 90 % — có phần khuất sau người ấy
LICK_GAP = 0.06        # liếm (đợt 35): mõm cách bàn tay chìa ra / mặt người bế ≤ 6 % chiều cao người ấy
TONGUE_GAP = 0.025     # … và (lượt hai) ĐẦU LƯỠI cách bàn tay / đầu người ấy ≤ 2,5 % chiều cao người — lưỡi chạm tới, không chỉ cái đầu ở gần
SPIN_FLIPS = 4         # đuổi đuôi: đổi hướng trái ↔ phải ≥ 4 lần (2 vòng) trong quãng chạy vòng
SPIN_TRAVEL = 1.0      # … và (lượt ba) đi ngang ≥ 1 thân con chó (đường kính vòng chạy ≥ một thân)
SPIN_TURN = 1.2        # … mỗi vòng ≥ 1,2 s — người chấm xem thưa (~1 khung / giây)
KNEAD_LIFT = 0.2       # nhào (lượt ba: 15 %; đợt 36: 20 % — chân giơ chéo lên trước, đo được 28 %): mỗi bàn chân trước lên xuống ≥ 20 % chiều cao HÌNH con vật
KNEAD_BEAT = 0.5       # … mỗi lần ấn ≥ 0,5 s
PET_SHARE_WIDE = 0.45  # đợt 66: khung dọc — hay đầu + thân con vật (không tính đuôi) rộng ≥ 45 % bề ngang khung
PET_SHARE = 0.35       # (lượt ba) lượt động tác riêng của thú: hình con vật cao ≥ 35 % khung ở lúc được hỏi — ở góc toàn nó chỉ ~1/12 khung
TONGUE_LONG = 0.25     # lưỡi lúc chạm đích dài ≥ 1/4 chiều cao đầu
CLOSE_ACTS = ('rollOver', 'chaseTail', 'knead', 'eatCarrot', 'lick', 'bark')
CLOSE_ACTS += ('playBow', 'howl', 'dig', 'carryToy', 'tugOfWar')       # đợt 40 A
CLOSE_ACTS += ('shiverAtVet', 'struggle', 'groggy', 'pawAtCone')       # đợt 40 C
PET_JUMP = 0.05            # (lượt bốn) giữa hai khung liền nhau (1/30 s) con vật được bế / bàn tay chìa cho liếm dời ≤ 5 % chiều cao người, ĐO SO VỚI
                       # NGƯỜI ẤY (máy quay lia / đổi cỡ thì cả hai cùng dời) — nhấc lên ngực trong 0,6 s nhanh nhất ~4 %; dịch tức thời thì hơn nhiều
HAND_ON_FACE = 0.15    # … bàn tay chìa cho liếm che ≤ 15 % khung đầu con vật (không đè lên mặt nó)

def biggest_jump(track, pick):
    """Bước dời lớn nhất của một điểm giữa hai mốc liền nhau của `track` (danh sách (lúc, khung)); `pick(khung)` → (x, y) | None."""
    best, prev = None, None
    for t, f in track:
        p = pick(f)
        if p and prev and prev[1]:
            d = ((p[0] - prev[1][0]) ** 2 + (p[1] - prev[1][1]) ** 2) ** 0.5
            if best is None or d > best[1]: best = (t, d)
        prev = (t, p)
    return best

THROUGH = 0.03         # nấp: chạy ngang qua chân người mà đường sàn dưới chân hai bên lệch < 3 % chiều cao người — là đi XUYÊN qua chân họ
                       # (đợt 35, lượt hai: con shiba xa hơn cô bé 30 đơn vị — 1,6 %, Gemini thấy đi xuyên; xa hơn 100 — 5,3 %)


# ĐỢT 40 B — mèo & thỏ: các phép đo riêng (xem check_dog_act). Người chấm xem thưa (~1 khung / giây): dáng chính phải GIỮ ≥ 1 s.
CLOSE_ACTS += ('groomFace', 'loaf', 'slowBlink', 'batToy', 'archBack', 'sitInBox', 'binky', 'flop', 'periscope', 'noseTwitch')      # đợt 40 B
AIRBORNE_ACTS = ('binky', 'sitInBox')       # đợt 40 B: động tác có cú nhảy — bàn chân rời sàn là đúng
CLOSE_ACTS += ('knockOff', 'catchMouse', 'bringGift', 'scratchPost')      # đợt 66 (`startledJump`: góc rộng hơn — cú nhảy cao)
AIRBORNE_ACTS += ('startledJump', 'catchMouse')
AIRBORNE_ACTS += ('jumpOnto', 'jumpDown')       # đợt 75: nhảy lên / xuống đồ đạc — đo riêng (`check_perch75`)       # đợt 66: bật thẳng lên khi thấy quả dưa leo; cú vồ chuột
PET_POSE_HOLD = 1.0          # dáng giữ ≥ 1 s
LOAF_FLAT = 0.6        # nằm ổ bánh mì / nằm vật: đỉnh lưng cách sàn ≤ 60 % lúc đầu (đo theo chiều cao thân người xem thấy — máy quay có thể đổi cỡ giữa chừng)
BLINK_SHUT = 0.3       # chớp mắt chậm: mắt nhắm khi cao ≤ 30 % lúc mở, nhắm liền ≥ 0,6 s
ARCH_BIG = 1.25        # cong lưng: đỉnh lưng (cả lông dựng) cao ≥ 1,25 lần lúc đầu, giữ ≥ 1 s
TOY_AWAY = 0.12        # vờn: cuộn len đi xa dần ≥ 12 % chiều cao con vật
BOX_OVER = 0.25        # chui hộp: đầu chìm xuống dưới miệng hộp ≤ 25 % chiều cao đầu
HOP_LIFT = 0.12         # nhảy vui: bàn chân thấp nhất cách sàn ≥ 12 % chiều cao con vật (`tall`); đứng hai chân: bàn chân trước cách sàn ≥ 8 %
TWITCH_N = 4           # giật mũi: mũi đổi chiều (phình / xẹp) ≥ 4 lần, biên độ ≥ 15 % bề ngang mũi


def check_cat_rabbit_act(folder, c, track, what):      # đợt 40 B (tên riêng: `check_dog_act` là của đợt 40 A)
    """Phép đo riêng cho mười động tác đợt 40 B (track = các khung mỗi 0,1 s suốt bước)."""
    name, who, times = c['name'], c['who'], c.get('samples', [])
    fr = [f[who] for f in track if f.get(who)]
    if not fr or len(fr) != len(times) or not all(f.get('parts') for f in fr): return []
    h = lambda b: b['y1'] - b['y0']
    drawn = lambda a: max(b['y1'] for b in a['parts'].values()) - min(b['y0'] for b in a['parts'].values())
    span = [drawn(a) for a in fr]
    def run(flags):          # đoạn liền dài nhất (giây) mà điều kiện đúng
        best = cur = 0.0
        for k, ok in enumerate(flags):
            cur = cur + (times[k] - times[k - 1] if k else 0.1) if ok else 0.0
            best = max(best, cur)
        return best
    ok_ = lambda label, ok, note: [{'scene': folder, 'what': f'{what} — {label}', 'ok': bool(ok), 'note': note}]
    if name == 'groomFace':
        head = [a['parts'].get('head') for a in fr]
        pw = [a.get('gpaw') for a in fr]
        inside = [bool(p and hd and hd['x0'] <= (p['x0'] + p['x1']) / 2 <= hd['x1'] and hd['y0'] <= (p['y0'] + p['y1']) / 2 <= hd['y1']) for p, hd in zip(pw, head)]
        ys = [(p['y0'] + p['y1']) / 2 for p, ins in zip(pw, inside) if p and ins]      # chỉ lúc chân đã trên mặt: nhấc chân từ sàn lên không tính là một cú quệt
        mid = (max(ys) + min(ys)) / 2 if ys else 0
        passes = sum(1 for a, b in zip(ys, ys[1:]) if a > mid >= b)
        travel = (max(ys) - min(ys)) / max(span) if ys else 0      # biên độ quệt so với cả hình con vật
        return ok_('the paw wipes over the face, stroke after stroke', sum(inside) >= 5 and passes >= 2 and travel >= 0.08,
                   f'the paw is over the head in {sum(inside)} of {len(fr)} frames (least 5), {passes} strokes up (least 2), travels {travel * 100:.0f} % of the cat (least 8 %)')
    top = [(a['ground'] - a['parts']['back']['y0']) / (a.get('tall') or 1) if a['parts'].get('back') else 0 for a in fr]      # đỉnh lưng cách sàn, theo `tall`
    if name in ('loaf', 'flop'):
        got = run([v <= LOAF_FLAT * top[0] for v in top])
        return ok_('a low, compact shape, held', got >= PET_POSE_HOLD, f'the top of the back is ≤ {LOAF_FLAT * 100:.0f} % of its first height for {got:.1f} s running (least {PET_POSE_HOLD:g} s; lowest {min(top) / top[0] * 100:.0f} %)')
    if name == 'slowBlink':
        eye = [h(a['eye']) if a.get('eye') else None for a in fr]
        if None in eye: return []
        top = max(eye)
        got = run([v <= BLINK_SHUT * top for v in eye])
        return ok_('eyes close slowly and stay shut', got >= 0.6 and eye[0] > 0.7 * top, f'eyes shut ({BLINK_SHUT * 100:.0f} % of open) for {got:.1f} s running (least 0.6 s); open at the start: {eye[0] > 0.7 * top}')
    if name == 'batToy':
        toy = [a.get('toy') for a in fr]
        xs = [(b['x0'] + b['x1']) / 2 * (1 if a.get('facing', 1) >= 0 else -1) for a, b in zip(fr, toy) if b]
        ys = [(b['y0'] + b['y1']) / 2 for b in toy if b]
        if len(xs) < 5: return ok_('the toy rolls away', False, f'the yarn ball is drawn in only {len(xs)} frames')
        away = (max(xs) - xs[0]) / max(span)
        hop = (max(ys) - min(ys)) / max(span)
        return ok_('the toy bounces away', away >= TOY_AWAY and hop >= 0.05, f'the ball moves {away * 100:.0f} % of the cat\'s height away (least {TOY_AWAY * 100:g} %), bounces {hop * 100:.0f} % high (least 5 %) over {len(xs)} frames')
    if name == 'archBack':
        got = run([v >= ARCH_BIG * top[0] for v in top])
        return ok_('back arched, fur puffed up, held', got >= PET_POSE_HOLD, f'the top of the back is ≥ {ARCH_BIG:g} × its resting height for {got:.1f} s running (least {PET_POSE_HOLD:g}); highest {max(top) / top[0]:.2f} ×')
    if name == 'sitInBox':
        flags = []
        for a in fr:
            hd, bx = a['parts'].get('head'), a.get('box')
            flags.append(bool(hd and bx and (hd['x0'] + hd['x1']) / 2 >= bx['x0'] and (hd['x0'] + hd['x1']) / 2 <= bx['x1'] and (hd['y1'] - bx['y0']) <= BOX_OVER * h(hd) and hd['y0'] < bx['y0'] - 0.5 * h(hd)))
        got = run(flags)
        return ok_('head and ears out of the box, held', got >= PET_POSE_HOLD, f'the head sits above the box rim, inside its width, for {got:.1f} s running (least {PET_POSE_HOLD:g})')
    if name == 'binky':
        lift = max((a['ground'] - max(p['y1'] for p in a['paws'])) / (a.get('tall') or 1) for a in fr if a.get('paws')) if any(a.get('paws') for a in fr) else 0
        widths = [a['parts']['back']['x1'] - a['parts']['back']['x0'] for a in fr if a['parts'].get('back')]
        twist = min(widths) / max(widths) if widths else 1
        return ok_('jumps clear of the floor with a twist', lift >= HOP_LIFT and twist <= 0.85, f'highest lift {lift * 100:.0f} % of its height (least {HOP_LIFT * 100:g} %), body width narrows to {twist * 100:.0f} % in the twist (at most 85 %)')
    if name == 'periscope':
        flags = [bool(a.get('front') and all((a['ground'] - p['y1']) / (a.get('tall') or 1) >= 0.08 for p in a['front'].values()) and v >= 1.1 * top[0]) for a, v in zip(fr, top)]
        got = run(flags)
        return ok_('stands up on the hind legs, front paws off the floor, held', got >= PET_POSE_HOLD, f'front paws ≥ 8 % of its height off the floor and the back ≥ 1.1 × higher for {got:.1f} s running (least {PET_POSE_HOLD:g})')
    if name == 'noseTwitch':
        w = [a['nose']['x1'] - a['nose']['x0'] for a in fr if a.get('nose')]
        if len(w) < 8: return ok_('the nose twitches', False, f'the nose is measured in only {len(w)} frames')
        mean = sum(w) / len(w)
        d = [b - a for a, b in zip(w, w[1:]) if abs(b - a) > 0.02 * mean]
        flips = sum(1 for a, b in zip(d, d[1:]) if (a > 0) != (b > 0))
        amp = (max(w) - min(w)) / mean
        return ok_('the nose twitches fast', flips >= TWITCH_N and amp >= 0.15, f'the nose swells and shrinks {flips} times (least {TWITCH_N}), by {amp * 100:.0f} % of its width (least 15 %) over {len(w)} frames')
    return []
# ĐỢT 40 C — thú ở phòng khám: tư thế đạt được và GIỮ ≥ 1 s (người chấm xem ~1 khung / giây), đủ lớn trong khung, đo bằng khung hình vẽ.
SHIVER_CROUCH = 0.4        # sợ run: bốn chân gập — khoảng đáy lưng → đáy bàn chân ngắn đi ≥ 40 % so với lúc đứng …
PET_POSE_HOLD = 1.0          # … và giữ tư thế ≥ 1 s liền
SHIVER_SHAKES = 10          # sợ run: thân đổi chiều lắc ≥ 10 lần
SHIVER_AMP = 0.008   # … mỗi lần lệch ≥ 0,8 % bề ngang thân
GROGGY_DROOP = 0.08        # lừ đừ: đầu thấp hơn lúc đứng ≥ 8 % chiều cao khung lưng (trên bàn chân), giữ ≥ 1 s
STRUGGLE_TURNS = 6          # vùng vẫy: đầu đổi chiều ≥ 6 lần
STRUGGLE_AMP = 0.04   # … mỗi lần ≥ 4 % bề ngang đầu
STRUGGLE_ARMS = 0.45         # vùng vẫy trong tay: đầu con vật cách bàn tay gần nhất ≤ 45 % chiều cao người bế ở MỌI khung
STRUGGLE_HANDS = 0.008       # … và hai bàn tay lắc theo (khoảng dịch ≥ 0,8 % chiều cao người)
CONE_RING = (0.8, 1.45)    # cào loa: tâm bàn chân trước nằm ở 0,8–1,45 lần bán kính elip nội tiếp khung loa (sát mép vành)
CONE_TOUCHES = 3      # … ở ≥ 3 mốc đo
LICK_SIZE = 0.075   # liếm (đợt 40 C): lưỡi dài nhất ≥ 7,5 % (bản cũ: mèo 6,2 %) chiều cao KHUNG HÌNH (đọc được ở cỡ cảnh)
LICK_HOLD = 0.3     # … và nằm trên bàn tay / má ≥ 0,3 s liền
# ĐỢT 156: con vật liếm TAY một người, góc HAI NGƯỜI (người được liếm trọn trong khung): góc cận riêng con vật cắt đôi mặt người quỳ ngay cạnh
# (bé trai 32 % ở mép phải). Ở góc hai người con vật nhỏ hơn mà cái liếm vẫn đọc được — có cả bàn tay chìa ra lẫn người đang cười: corgi
# 42 % bề ngang khung dọc, lưỡi 6,2 % chiều cao khung (công viên đợt 154).
LICK_TWO156 = {'wide': 0.38, 'tongue': 0.055}
CARROT_BIG = 0.1    # cà rốt (đợt 40 C): củ nguyên dài ≥ 10 % chiều cao khung hình
CARROT_HOLD = 0.6   # … mỗi độ dài giữ ≥ 0,6 s (bậc nào cũng thấy ở ~1 khung / giây)


def run_length(flags, dt):
    """Đoạn LIỀN dài nhất (giây) của các mốc đúng trong `flags`, cách nhau `dt` giây."""
    best = cur = 0
    for f in flags:
        cur = cur + 1 if f else 0
        best = max(best, cur)
    return best * dt


def reversals(values, least):
    """Số lần đổi chiều của dãy mà mỗi đoạn đi ≥ `least` (bỏ mọi dao động nhỏ hơn)."""
    turns, last, direction = 0, None, 0
    for v in values:
        if v is None: continue
        if last is None: last = v; continue
        d = v - last
        if abs(d) >= least:
            sign = 1 if d > 0 else -1
            if direction and sign != direction: turns += 1
            direction, last = sign, v
        elif (direction > 0 and v > last) or (direction < 0 and v < last): last = v
    return turns


def check_clinic_pet(folder, c, frames, track):
    """ĐỘNG TÁC THÚ Ở PHÒNG KHÁM (đợt 40 C): sợ run — thụp thấp (≥ 8 %) giữ ≥ 1 s, thân rung ≥ 10 nhịp; vùng vẫy — đầu quay qua lại, con vật
    GIỮ NGUYÊN trong tay người bế (đầu cách bàn tay ≤ 45 % chiều cao người), hai tay lắc theo; lừ đừ — đầu rũ thấp hơn lưng ≥ 5 % giữ ≥ 1 s,
    thân đung đưa; cào loa — bàn chân trước chạm vành loa ≥ 3 mốc, rồi ngồi xuống."""
    who, name, out = c['who'], c['name'], []
    what = f'{who} {name}'
    seq = [(t, f.get(who)) for t, f in zip(c.get('samples', []), track or [])]
    seq = [(t, a) for t, a in seq if a and a.get('parts')]
    if len(seq) < 5: return [{'scene': folder, 'what': f'{what} — measured', 'ok': False, 'note': f'only {len(seq)} frames of {who} measured'}]
    dt = (seq[-1][0] - seq[0][0]) / (len(seq) - 1)
    span = lambda a: (min(b['y0'] for b in a['parts'].values()), max(b['y1'] for b in a['parts'].values()))
    height = lambda a: span(a)[1] - span(a)[0]
    norm = lambda a: (a['ground'] - span(a)[0]) / (a.get('tall') or 1)        # ĐỈNH ĐẦU cao bao nhiêu trên sàn, theo chiều cao con vật trên màn hình (máy quay zoom thì số điểm ảnh đổi; thân hạ xuống thì cả đầu lẫn lưng cùng hạ nên không đo bằng khung đầu + lưng)
    cx = lambda b: (b['x0'] + b['x1']) / 2
    cy = lambda b: (b['y0'] + b['y1']) / 2
    start = seq[0][1]
    # BỐN CHÂN CÒN DUỖI BAO NHIÊU: khoảng từ đáy lưng tới đáy bàn chân, theo chiều cao khung lưng — không phụ thuộc máy quay (cắt cảnh / zoom giữa chừng); thụp / ngồi thì chân gập, khoảng ấy ngắn lại
    leg = lambda a: ((max(p['y1'] for p in a['paws']) - a['parts']['back']['y1']) / max(1, a['parts']['back']['y1'] - a['parts']['back']['y0'])) if a.get('paws') and (a.get('parts') or {}).get('back') else 0
    if name == 'shiverAtVet':
        base = leg(start)
        low = [(base - leg(a)) / base >= SHIVER_CROUCH if base else False for t, a in seq]
        best = max((base - leg(a)) / base for t, a in seq) if base else 0
        held = run_length(low, dt)
        out.append({'scene': folder, 'what': f'{what} — crouches low and holds it', 'ok': held >= PET_POSE_HOLD,
                    'note': f'{who} has its legs folded {best * 100:.0f} % shorter than standing (back to paws; least {SHIVER_CROUCH * 100:g} %), kept {held:.1f} s (least {PET_POSE_HOLD:g} s)'})
        xs = [cx(a['parts']['head']) for t, a in seq if a['parts'].get('head')]          # đầu lệch nhiều nhất khi cả người rung
        wide = max((a['parts']['back']['x1'] - a['parts']['back']['x0'] for t, a in seq if a['parts'].get('back')), default=1)
        turns = reversals(xs, SHIVER_AMP * wide)
        out.append({'scene': folder, 'what': f'{what} — the whole body shivers', 'ok': turns >= SHIVER_SHAKES,
                    'note': f'the body changes direction {turns} times by at least {SHIVER_AMP * 100:g} % of its width (least {SHIVER_SHAKES}) over {len(xs)} frames'})
    elif name == 'groggy':
        # ĐẦU CAO BAO NHIÊU trên bàn chân (tâm khung đầu → đáy bàn chân) theo chiều cao khung lưng — đầu rũ thì con số này nhỏ đi
        lift = lambda a: ((max(p['y1'] for p in a['paws']) - cy(a['parts']['head'])) / max(1, a['parts']['back']['y1'] - a['parts']['back']['y0'])) if a.get('paws') and a['parts'].get('head') and a['parts'].get('back') else None
        rel = [lift(a) for t, a in seq]
        ok_rel = [r for r in rel if r is not None]
        if ok_rel:
            first = sum(ok_rel[:3]) / min(3, len(ok_rel))
            drooped = [r is not None and first - r >= GROGGY_DROOP for r in rel]
            held = run_length(drooped, dt)
            out.append({'scene': folder, 'what': f'{what} — the head droops and stays down', 'ok': held >= PET_POSE_HOLD,
                        'note': f'the head hangs up to {(first - min(ok_rel)) * 100:.0f} % of the body height lower above the paws than at the start (least {GROGGY_DROOP * 100:g} %), kept {held:.1f} s (least {PET_POSE_HOLD:g} s)'})
        xs = [cx(a['parts']['back']) for t, a in seq if a['parts'].get('back')]
        wide = max((a['parts']['back']['x1'] - a['parts']['back']['x0'] for t, a in seq if a['parts'].get('back')), default=1)
        sway = (max(xs) - min(xs)) / wide if xs else 0
        out.append({'scene': folder, 'what': f'{what} — sways', 'ok': sway >= 0.01, 'note': f'the body sways {sway * 100:.1f} % of its width (least 1 %)'})
    elif name == 'struggle':
        heads = [cx(a['parts']['head']) for t, a in seq if a['parts'].get('head')]
        hwide = max((a['parts']['head']['x1'] - a['parts']['head']['x0'] for t, a in seq if a['parts'].get('head')), default=1)
        turns = reversals(heads, STRUGGLE_AMP * hwide)
        out.append({'scene': folder, 'what': f'{what} — writhes, the head turns from side to side', 'ok': turns >= STRUGGLE_TURNS,
                    'note': f'the head changes direction {turns} times by at least {STRUGGLE_AMP * 100:g} % of its width (least {STRUGGLE_TURNS}) over {len(heads)} frames'})
        if c.get('carried'):
            carrier = next((n for n, a in (track[0] or {}).items() if a.get('person') and n != who and any(h.get('box') for h in a.get('hands') or [])), None)
            worst, hand_x = None, []
            for t, f in zip(c.get('samples', []), track):
                a, q = f.get(who), f.get(carrier) if carrier else None
                if not a or not q or not q.get('tall') or not (a.get('parts') or {}).get('head') or not q.get('hands'): continue
                h = a['parts']['head']
                d = min(((cx(h) - g['x']) ** 2 + (cy(h) - g['y']) ** 2) ** 0.5 for g in q['hands']) / q['tall']
                if worst is None or d > worst[1]: worst = (t, d)
                hand_x.append(sum(g['x'] for g in q['hands']) / len(q['hands']) / q['tall'])
            if worst: out.append({'scene': folder, 'what': f'{what} — stays in {carrier}\'s arms', 'ok': worst[1] <= STRUGGLE_ARMS,
                                  'note': f'the head is at most {worst[1] * 100:.0f} % of {carrier}\'s height from a hand (at {worst[0]:g} s; limit {STRUGGLE_ARMS * 100:g} %)'})
            if hand_x: out.append({'scene': folder, 'what': f'{what} — {carrier} holds on, the hands shake with it', 'ok': max(hand_x) - min(hand_x) >= STRUGGLE_HANDS,
                                   'note': f'the hands move {(max(hand_x) - min(hand_x)) * 100:.1f} % of {carrier}\'s height (least {STRUGGLE_HANDS * 100:g} %)'})
    elif name == 'pawAtCone':
        touches, last_height, worn = 0, None, 0
        for t, a in seq:
            cone = (a.get('worn') or {}).get('cone')
            if not cone: continue
            worn += 1
            ex, ey, rx, ry = cx(cone), cy(cone), (cone['x1'] - cone['x0']) / 2, (cone['y1'] - cone['y0']) / 2
            near = [((cx(b) - ex) / rx) ** 2 + ((cy(b) - ey) / ry) ** 2 for b in (a.get('front') or {}).values()]
            if any(CONE_RING[0] ** 2 <= r <= CONE_RING[1] ** 2 for r in near): touches += 1
        out.append({'scene': folder, 'what': f'{what} — a front paw at the cone edge', 'ok': worn > 0 and touches >= CONE_TOUCHES,
                    'note': f'the cone is drawn at {worn} of {len(seq)} frames; a front paw is on its rim ({CONE_RING[0]:g}–{CONE_RING[1]:g} of the radius) at {touches} (least {CONE_TOUCHES})'})
        base, tail = max(leg(a) for t, a in seq[:8]), [leg(a) for t, a in seq[-int(1.8 / dt):-int(0.4 / dt)]]
        out.append({'scene': folder, 'what': f'{what} — gives up and sits', 'ok': bool(tail) and base > 0 and max(tail) <= base * 0.75,
                    'note': f'while it sits (the last 1.8 s) its legs are at most {max(tail) / base * 100 if tail and base else 0:.0f} % of the standing length, back to paws (limit 75 %)'})
    return out


def two_shot156(folder, c, frame):
    """Đợt 156: con vật liếm TAY (không phải má người bế) và người ấy TRỌN bề ngang khung — góc hai người, chấm cỡ theo LICK_TWO156."""
    if c['name'] != 'lick' or not c.get('target') or c.get('carried'): return False
    b = (frame.get(c['target']) or {}).get('body')
    if not b or b['x1'] <= b['x0']: return False
    W = frame_size(folder)[0]
    return (min(b['x1'], W) - max(b['x0'], 0)) / (b['x1'] - b['x0']) >= 0.97


def check_pet_act(folder, c, frames, seen=None, track=None):
    """ĐỘNG TÁC THÚ (đợt 35) ở lúc được hỏi: (1) ≥ 70 % khung thân con vật trong khung hình; (2) bàn chân thấp nhất trên sàn (± 4 %
    chiều cao con vật) — lăn ngửa: LƯNG trên sàn và cả bốn bàn chân cao hơn giữa thân (chổng trời); đang được bế thì thôi; (3) nấp: đầu
    thấy ≥ 60 %, cả con ≤ 90 % (khuất sau người ấy một phần — đo bằng pixel); (4) liếm: khung mặt con vật cách bàn tay người ấy (hay mặt
    người bế) ≤ 6 % chiều cao người."""
    W, H = frame_size(folder)
    mid = len(c['times']) // 2
    t, frame = c['times'][mid], frames[mid]
    pet, what = frame.get(c['who']), f'{c["who"]} {c["name"]}'
    if not pet: return [{'scene': folder, 'what': what, 'ok': False, 'note': f'{c["who"]} not drawn at {t:g} s'}]
    out = []
    box = pet.get('body') or pet.get('face')
    if box:
        area = max(1, (box['x1'] - box['x0']) * (box['y1'] - box['y0']))
        shown = max(0, min(box['x1'], W) - max(box['x0'], 0)) * max(0, min(box['y1'], H) - max(box['y0'], 0)) / area
        out.append({'scene': folder, 'what': f'{what} — in the frame', 'ok': shown >= 0.7, 'note': f'{shown * 100:.0f} % of {c["who"]} in the frame at {t:g} s (least 70 %)'})
    tall = pet.get('tall') or 1
    paws, back = pet.get('paws') or [], (pet.get('parts') or {}).get('back')
    if not pet.get('carried') and paws:
        if c['name'] in ('rollOver', 'playDead') and back:          # đợt 70: giả chết cũng nằm ngửa
            off = (back['y1'] - pet['ground']) / tall
            up = all((p['y0'] + p['y1']) / 2 < (back['y0'] + back['y1']) / 2 for p in paws)
            out.append({'scene': folder, 'what': f'{what} — back on the floor, paws up', 'ok': abs(off) <= PAW_FLOOR + 0.02 and up,
                        'note': f'the back {off * 100:+.1f} % of its height off the floor (limit ±{(PAW_FLOOR + 0.02) * 100:g} %), ' + ('all four paws above the middle of the body' if up else 'a paw below the middle of the body') + f' at {t:g} s'})
        elif c['name'] not in AIRBORNE_ACTS:
            worst = None
            for k, f in enumerate(frames):
                a = f.get(c['who'])
                if not a or not a.get('paws'): continue
                off = (max(p['y1'] for p in a['paws']) - a['ground']) / (a.get('tall') or 1)
                if worst is None or abs(off) > abs(worst[1]): worst = (c['times'][k], off)
            if worst: out.append({'scene': folder, 'what': f'{what} — paws on the floor', 'ok': abs(worst[1]) <= PAW_FLOOR,
                                  'note': f'lowest paw {worst[1] * 100:+.1f} % of its height off the floor at {worst[0]:g} s (limit ±{PAW_FLOOR * 100:g} %)'})
    if c['name'] == 'hide' and seen is not None:
        part = seen.get((t, c['who'])) or {}
        if 'all' in part:
            head = part.get('head', 0)
            out.append({'scene': folder, 'what': f'{what} — hides, head peeking out', 'ok': head >= HIDE_HEAD and part['all'] <= HIDE_BODY,
                        'note': f'{part["all"] * 100:.0f} % of {c["who"]} shows (at most {HIDE_BODY * 100:g} % — part of it behind {c["target"]}), head {head * 100:.0f} % (least {HIDE_HEAD * 100:g} %) at {t:g} s'})
    track = [f for f in (track or []) if f.get(c['who'])]
    drawn = lambda a: (lambda r: (r[0], r[1]))((min(b['y0'] for b in a['parts'].values()), max(b['y1'] for b in a['parts'].values()))) if a.get('parts') else None
    if c['name'] in CLOSE_ACTS:
        W, H = frame_size(folder)
        span = drawn(pet)
        share = (span[1] - span[0]) / H if span else 0
        # ĐỢT 66 — KHUNG DỌC: con vật nằm ngang (mèo dài hơn cao) không cao tới 35 % khung dọc mà không bị cắt — đầu + thân (không đuôi) chiếm ≥ 45 % BỀ NGANG khung cũng là góc cận.
        wide = (max(b['x1'] for b in pet['parts'].values()) - min(b['x0'] for b in pet['parts'].values())) / W if H > W * 1.2 and pet.get('parts') else 0
        two = two_shot156(folder, c, frame)
        if two and not wide: wide = (max(b['x1'] for b in pet['parts'].values()) - min(b['x0'] for b in pet['parts'].values())) / W if pet.get('parts') else 0
        need = LICK_TWO156['wide'] if two else PET_SHARE_WIDE
        out.append({'scene': folder, 'what': f'{what} — big enough in the frame', 'ok': share >= PET_SHARE or wide >= need,
                    'note': f'{c["who"]} is {share * 100:.0f} % of the frame height at {t:g} s (least {PET_SHARE * 100:g} %)' + (f', {wide * 100:.0f} % of its width ({"two-shot with " + c["target"] + ", whole" if two else "vertical frame"}: or least {need * 100:g} %)' if wide else '')})
    if c['name'] in CAT_RABBIT_ACTS and track: out.extend(check_cat_rabbit_act(folder, c, track, what))       # đợt 40 B
    if c['name'] in CLINIC_PET_ACTS and track: out.extend(check_clinic_pet(folder, c, frames, [f for f in (track or [])]))      # đợt 40 C
    if c['name'] == 'chaseTail' and track:
        sides = [1 if f[c['who']]['facing'] >= 0 else -1 for f in track if f[c['who']].get('facing') is not None]
        flips = sum(1 for a, b in zip(sides, sides[1:]) if a != b)
        xs = [(f[c['who']]['body']['x0'] + f[c['who']]['body']['x1']) / 2 for f in track if f[c['who']].get('body')]
        # một THÂN: bề ngang lớn nhất của khung hình vẽ thân (lúc con chó quay ngang)
        body = max([f[c['who']]['parts']['back']['x1'] - f[c['who']]['parts']['back']['x0'] for f in track if (f[c['who']].get('parts') or {}).get('back')], default=1)
        travel = (max(xs) - min(xs)) / body if xs else 0
        times = c.get('samples', [])[:len(track)]
        at_flip = [times[i + 1] for i in range(len(sides) - 1) if sides[i] != sides[i + 1]] if len(times) == len(track) else []
        turn = 2 * (at_flip[-1] - at_flip[0]) / (len(at_flip) - 1) if len(at_flip) > 1 else 0
        out.append({'scene': folder, 'what': f'{what} — runs round, turn after turn', 'ok': flips >= SPIN_FLIPS and travel >= SPIN_TRAVEL and turn >= SPIN_TURN,
                    'note': f'{flips} changes of side (≈ {flips / 2:g} turns; least {SPIN_FLIPS}), {turn:.2f} s a turn (least {SPIN_TURN:g}), across {travel:.2f} body lengths on the floor (least {SPIN_TRAVEL:g}) over {len(track)} frames'})
    if c['name'] == 'knead' and track:
        lifts, presses = [], 0
        tall = max([(lambda r: r[1] - r[0])(drawn(f[c['who']])) for f in track if drawn(f[c['who']])], default=1)
        for key in ('tnBan', 'txBan'):
            ys = [f[c['who']]['front'][key]['y1'] for f in track if (f[c['who']].get('front') or {}).get(key)]
            if not ys: continue
            lifts.append((max(ys) - min(ys)) / tall)
            mid = (max(ys) + min(ys)) / 2
            presses += sum(1 for a, b in zip(ys, ys[1:]) if a < mid <= b)          # bàn chân từ trên cao ấn xuống qua giữa quãng
        times = c.get('samples', [])
        beat = (times[-1] - times[0]) / presses if presses and len(times) > 1 else 0
        if lifts:
            out.append({'scene': folder, 'what': f'{what} — both front paws press up and down', 'ok': min(lifts) >= KNEAD_LIFT and beat >= KNEAD_BEAT,
                        'note': 'front paws travel ' + ' / '.join(f'{v * 100:.0f} %' for v in lifts) + f' of the drawn cat (least {KNEAD_LIFT * 100:g} % each), {presses} presses, {beat:.2f} s each (least {KNEAD_BEAT:g})'})
    if c['name'] == 'eatCarrot' and track:
        # CÀ RỐT NGẮN DẦN (đợt 35, lượt ba — lượt hai trượt: "cà rốt giữ nguyên rồi biến mất"): độ dài khung hình củ cà rốt qua các mốc;
        # đếm số BẬC ngắn đi (mỗi bậc ≥ 10 % độ dài lúc đầu) — ít nhất 3 bậc trước khi hết.
        lens = [((f[c['who']]['carrot']['x1'] - f[c['who']]['carrot']['x0']) ** 2 + (f[c['who']]['carrot']['y1'] - f[c['who']]['carrot']['y0']) ** 2) ** 0.5
                if f[c['who']].get('carrot') else 0 for f in track]
        full = max(lens, default=0)
        steps, level = 0, None
        for v in lens:
            if not v: continue
            if level is None or v >= level: level = v if level is None else level
            if v < level - 0.1 * full: steps += 1; level = v
        out.append({'scene': folder, 'what': f'{what} — the carrot gets shorter bite by bite', 'ok': full > 0 and steps >= 3,
                    'note': f'{steps} steps shorter (least 3), from {full:.0f} px to {min([v for v in lens if v], default=0):.0f} px over {len(track)} frames'})
    if c['name'] == 'eatCarrot' and track:
        # đợt 40 C — "củ cà rốt biến mất": (1) củ nguyên to ≥ 10 % chiều cao khung hình, (2) mỗi độ dài ĐỨNG yên ≥ 0,6 s (ở ~1 khung / giây khung nào cũng
        # thuộc một bậc), (3) đoạn cuối còn lại một lúc rồi mới hết — không biến mất từ độ dài lớn.
        H = frame_size(folder)[1]
        seq = [(t, f[c['who']].get('carrot')) for t, f in zip(c.get('samples', []), track) if f.get(c['who'])]
        lens = [(((b['x1'] - b['x0']) ** 2 + (b['y1'] - b['y0']) ** 2) ** 0.5 if b else 0) for t, b in seq]
        full = max(lens, default=0)
        out.append({'scene': folder, 'what': f'{what} — a big carrot', 'ok': full / H >= CARROT_BIG, 'note': f'the whole carrot is {full / H * 100:.1f} % of the frame height (least {CARROT_BIG * 100:g} %)'})
        dt = (seq[1][0] - seq[0][0]) if len(seq) > 1 else 0.2
        runs, cur = [], 0
        for i, v in enumerate(lens):
            if i and v and abs(v - lens[i - 1]) <= 0.04 * max(full, 1): cur += 1
            else:
                if cur: runs.append(cur)
                cur = 1 if v else 0
        if cur: runs.append(cur)
        longest_run = max(runs, default=0) * dt
        shown = [v for v in lens if v]
        stub = [v for v in shown if v <= 0.45 * full]
        # `steady`: mọi bậc (trừ lúc đổi) giữ ≥ 0,6 s — đo bằng bậc NGẮN NHẤT còn giữ được
        steady = min([r for r in runs if r >= 2], default=0) * dt if len(runs) > 1 else longest_run
        # đoạn cuối: mức dài còn lại ≤ 50 % củ nguyên, giữ ≥ 0,8 s, rồi THỤT dần (≥ 2 mốc ngắn hơn nữa) tới hết — không biến mất từ độ dài ấy
        small = [v <= 0.5 * full and v > 0 for v in lens]
        # mức cuối = mức của đoạn đứng yên (≥ 3 mốc liền bằng nhau) CUỐI CÙNG; `shrink` = số mốc SAU nó mà củ còn nhưng ngắn hơn nó
        stable_end, stable_val = -1, 0
        for i in range(len(lens)):
            j = i
            while j + 1 < len(lens) and lens[j + 1] and abs(lens[j + 1] - lens[i]) <= 0.012 * max(full, 1): j += 1
            if lens[i] and j - i >= 2: stable_end, stable_val = j, lens[i]
        shrink = sum(1 for i in range(stable_end + 1, len(lens)) if 0 < lens[i] < 0.98 * stable_val) if stable_end >= 0 else 0
        last_hold = run_length([v <= 0.5 * full and v > 0 and abs(v - stable_val) <= 0.012 * full for v in lens], dt)
        out.append({'scene': folder, 'what': f'{what} — every bite stays visible, the last bit is held then eaten', 'ok': steady >= CARROT_HOLD and last_hold >= 0.8 and shrink >= 2 and lens and lens[-1] == 0,
                    'note': f'{len(runs)} lengths seen, the shortest held {steady:.1f} s (least {CARROT_HOLD:g} s); the last bit (under half of the carrot) shows {last_hold:.1f} s (least 0.8 s) and then shrinks over {shrink} measured frames (least 2) before it is gone ({"gone at the end" if lens and lens[-1] == 0 else "still drawn at the end"})'})
    if c['name'] == 'hide' and track:
        # (lượt bốn) bàn tay người đứng trước không đè lên cái đầu đang ló ra
        worst = None
        for t2, f in zip(c.get('samples', []), track):
            if t2 < c['times'][0] - 1e-3: continue          # chỉ lúc đã nấp và ló đầu (lúc chạy ngang sau lưng người thì khuất là đúng)
            a = f[c['who']]; head = (a.get('parts') or {}).get('head')
            if not head: continue
            for name, other in f.items():
                if not other.get('person'): continue
                for h in other.get('hands') or []:
                    b = h.get('box')
                    if not b: continue
                    cover = max(0, min(b['x1'], head['x1']) - max(b['x0'], head['x0'])) * max(0, min(b['y1'], head['y1']) - max(b['y0'], head['y0'])) / max(1, (head['x1'] - head['x0']) * (head['y1'] - head['y0']))
                    if worst is None or cover > worst[1]: worst = (t2, cover, name)
        if worst: out.append({'scene': folder, 'what': f'{what} — no hand over the peeking head', 'ok': worst[1] <= HAND_ON_FACE,
                              'note': f'a hand of {worst[2]} covers at most {worst[1] * 100:.0f} % of {c["who"]}\'s head (at {worst[0]:g} s; limit {HAND_ON_FACE * 100:g} %)'})
        through = []
        for t, f in zip(c.get('samples', []), track):
            a, box = f[c['who']], f[c['who']].get('body')
            for name, other in f.items():
                if not other.get('person') or not other.get('legs') or not box or not other.get('tall'): continue
                lx = [q[k]['x'] for q in other['legs'] for k in ('a', 'b')]
                cx = (box['x0'] + box['x1']) / 2
                if min(lx) - (box['x1'] - box['x0']) / 2 <= cx <= max(lx) + (box['x1'] - box['x0']) / 2: through.append((t, name, abs(a['ground'] - other['ground']) / other['tall']))
        worst = min(through, key=lambda item: item[2]) if through else None
        out.append({'scene': folder, 'what': f'{what} — goes behind, not through, anyone', 'ok': not worst or worst[2] >= THROUGH,
                    'note': (f'crosses {worst[1]}\'s legs with the floor lines {worst[2] * 100:.1f} % of height apart at {worst[0]:g} s (least {THROUGH * 100:g} % — less reads as walking through the legs; stand it further back)' if worst
                             else f'never crosses a person\'s legs over {len(track)} frames')})
    if c['name'] == 'lick' and c.get('target'):
        person, face = frame.get(c['target']), (pet.get('parts') or {}).get('head') or pet.get('face')
        if person and face and person.get('tall'):
            spots = [person['face']] if c.get('carried') and person.get('face') else [{'x0': h['x'], 'x1': h['x'], 'y0': h['y'], 'y1': h['y']} for h in person.get('hands') or []]
            d = min(((max(0, a['x0'] - face['x1'], face['x0'] - a['x1'])) ** 2 + (max(0, a['y0'] - face['y1'], face['y0'] - a['y1'])) ** 2) ** 0.5 for a in spots) if spots else None
            if d is not None:
                out.append({'scene': folder, 'what': f'{what} {c["target"]} — muzzle at the {"face" if c.get("carried") else "hand"}', 'ok': d / person['tall'] <= LICK_GAP,
                            'note': f'{d / person["tall"] * 100:.1f} % of {c["target"]}\'s height between {c["who"]}\'s face and {c["target"]}\'s {"face" if c.get("carried") else "nearest hand"} at {t:g} s (limit {LICK_GAP * 100:g} %)'})
            # LƯỠI TỚI ĐÍCH VÀI NHỊP (đợt 35, lượt hai): mỗi 0,05 s suốt bước, khoảng cách từ khung lưỡi tới bàn tay gần nhất (dưới sàn) / đầu
            # người bế; đếm số lần lưỡi CHẠM tới (≤ 2,5 % chiều cao người) — ít nhất 3 nhịp liếm.
            gap_of = lambda a, b: ((max(0, a['x0'] - b['x1'], b['x0'] - a['x1'])) ** 2 + (max(0, a['y0'] - b['y1'], b['y0'] - a['y1'])) ** 2) ** 0.5
            def tongue_gap(f):
                p, q = f.get(c['who']), f.get(c['target'])
                if not p or not q or not p.get('tongue') or not q.get('tall'): return None
                goal = [q['headBox']] if c.get('carried') and q.get('headBox') else [{'x0': h['x'], 'x1': h['x'], 'y0': h['y'], 'y1': h['y']} for h in q.get('hands') or []]
                return min(gap_of(a, p['tongue']) for a in goal) / q['tall'] if goal else None
            frames_l = track or [frame]
            gaps = [tongue_gap(f) for f in frames_l]
            # Một NHỊP LIẾM = lưỡi thè dài nhất (đỉnh độ dài khung lưỡi) mà đầu lưỡi đang ở đích — lưỡi cứ nằm trên má người bế suốt cũng đếm
            # đủ từng nhịp, không chỉ lần chạm đầu.
            size = [((f[c['who']]['tongue']['x1'] - f[c['who']]['tongue']['x0']) ** 2 + (f[c['who']]['tongue']['y1'] - f[c['who']]['tongue']['y0']) ** 2) ** 0.5
                    if f.get(c['who']) and f[c['who']].get('tongue') else 0 for f in frames_l]
            heads = [(f[c['who']]['parts']['head']['y1'] - f[c['who']]['parts']['head']['y0']) if f.get(c['who']) and (f[c['who']].get('parts') or {}).get('head') else 0 for f in frames_l]
            # … lưỡi dài ≥ 1/4 chiều cao đầu (lượt ba: lưỡi chỉ vài điểm ảnh thì người chấm không thấy)
            touches = sum(1 for i in range(len(size)) if gaps[i] is not None and gaps[i] <= TONGUE_GAP and size[i] > 0 and size[i] >= TONGUE_LONG * heads[i]
                          and size[i] >= (size[i - 1] if i else 0) and size[i] > (size[i + 1] if i + 1 < len(size) else 0))
            near = min([g for g in gaps if g is not None], default=None)
            out.append({'scene': folder, 'what': f'{what} {c["target"]} — tongue reaches the {"face" if c.get("carried") else "hand"}, lick after lick', 'ok': touches >= 3,
                        'note': (f'the tongue touches {c["target"]}\'s {"head" if c.get("carried") else "hand"} {touches} times (least 3; touch = tip within {TONGUE_GAP * 100:g} % of height, tongue ≥ {TONGUE_LONG * 100:g} % of the head, longest {max([a / b for a, b in zip(size, heads) if b], default=0) * 100:.0f} %; closest {near * 100:.1f} %) over {len(gaps)} frames' if near is not None
                                 else 'no tongue out')})
            # đợt 40 C — người chấm bảo liếm "đọc nhỏ": (1) lưỡi dài nhất ≥ 5,5 % chiều cao KHUNG HÌNH (không chỉ so với đầu con vật), (2) lưỡi NẰM
            # trên bàn tay / má ≥ 0,3 s liền (một khoảnh khắc giữ — ở ~1 khung / giây vẫn bắt được).
            frame_h = frame_size(folder)[1]
            longest = max(size, default=0) / frame_h
            step = (c['samples'][1] - c['samples'][0]) if len(c.get('samples', [])) > 1 else 1 / 30
            on_target = [g is not None and g <= TONGUE_GAP and size[i] >= TONGUE_LONG * heads[i] for i, g in enumerate(gaps)]
            held_on = run_length(on_target, step)
            need = LICK_TWO156['tongue'] if two_shot156(folder, c, frame) else LICK_SIZE
            out.append({'scene': folder, 'what': f'{what} {c["target"]} — the tongue is big on screen and rests on the {"cheek" if c.get("carried") else "hand"}', 'ok': longest >= need and held_on >= LICK_HOLD,
                        'note': f'longest tongue {longest * 100:.1f} % of the frame height (least {need * 100:g} %{", two-shot with " + c["target"] + " whole" if need != LICK_SIZE else ""}), rests on the target {held_on:.2f} s at a stretch (least {LICK_HOLD:g} s)'})
            if not c.get('carried'):
                # (lượt bốn) con vật ĐỨNG trên sàn — cả hai bàn chân trước, không chồm lên lơ lửng; bàn tay không đè lên mặt nó; bàn tay
                # không bật nhảy giữa hai khung lúc nó đang liếm.
                front = pet.get('front') or {}
                if front:
                    lift = max(abs(b['y1'] - pet['ground']) for b in front.values()) / (pet.get('tall') or 1)
                    out.append({'scene': folder, 'what': f'{what} — stands on all fours, front paws on the floor', 'ok': lift <= PAW_FLOOR,
                                'note': f'front paws {lift * 100:.1f} % of its height off the floor at {t:g} s (limit {PAW_FLOOR * 100:g} %)'})
                head = (pet.get('parts') or {}).get('head')
                # MẶT = 65 % trên của khung đầu (mắt, trán, tai) — bàn tay ở MÕM là đúng chỗ (đang liếm), đè lên mắt mới là che mặt.
                head = dict(head, y1=head['y0'] + 0.65 * (head['y1'] - head['y0'])) if head else None
                if head and person.get('hands'):
                    area = max(1, (head['x1'] - head['x0']) * (head['y1'] - head['y0']))
                    cover = max(max(0, min(h['box']['x1'], head['x1']) - max(h['box']['x0'], head['x0'])) * max(0, min(h['box']['y1'], head['y1']) - max(h['box']['y0'], head['y0'])) / area
                                for h in person['hands'] if h.get('box'))
                    out.append({'scene': folder, 'what': f'{c["target"]}\'s hand stays off {c["who"]}\'s face', 'ok': cover <= HAND_ON_FACE,
                                'note': f'the hand covers {cover * 100:.0f} % of {c["who"]}\'s face (upper 65 % of the head) at {t:g} s (limit {HAND_ON_FACE * 100:g} %)'})
                hop = biggest_jump(list(zip(c.get('samples', []), track)), lambda f: (lambda q: min(((h['x'], h['y']) for h in q['hands']), key=lambda h: abs(h[0] - (pet['x'] if pet.get('x') else 0))) if q and q.get('hands') else None)(f.get(c['target'])))
                if hop: out.append({'scene': folder, 'what': f'{c["target"]}\'s hand holds steady while {c["who"]} licks', 'ok': hop[1] / person['tall'] <= PET_JUMP,
                                    'note': f'the hand moves at most {hop[1] / person["tall"] * 100:.1f} % of height between two frames (at {hop[0]:g} s; limit {PET_JUMP * 100:g} %)'})
                # Người chìa tay đứng trên sàn — hay QUỲ: hai đầu gối chạm sàn (lượt bốn; lượt hai cấm quỳ vì ở góc toàn ống chân rút ngắn
                # trông như lún, ở góc cận con vật đầu gối thấy rõ chạm sàn).
                if person.get('kneel'):
                    knees = [leg['b']['y'] + leg['r'] for leg in person.get('legs') or [] if leg['part'] == 'thigh']      # mép dưới đầu gối
                    off = (max(knees) - person['ground']) / person['tall'] if knees else None
                    out.append({'scene': folder, 'what': f'{c["target"]} kneels to hold out a hand — knees on the floor', 'ok': off is not None and abs(off) <= FEET,
                                'note': f'knees {off * 100:+.1f} % of height off the floor at {t:g} s (limit ±{FEET * 100:g} %)' if off is not None else 'knees not seen'})
                else:
                    off = (person['feet'] - person['ground']) / person['tall'] if person.get('feet') is not None else None
                    out.append({'scene': folder, 'what': f'{c["target"]} holds out a hand standing — feet on the floor', 'ok': off is not None and abs(off) <= FEET,
                                'note': f'feet {off * 100:+.1f} % of height off the floor at {t:g} s (limit ±{FEET * 100:g} %)' if off is not None else 'feet not seen'})
    return out



# ĐỢT 40 A — sáu động tác của chó (số đo từ `set.careProbe()` → `p40` của con vật và của người kéo, cùng `actingProbe` — hình thể).
DOG_TARGETS = set()              # người là đích của một động tác chó đợt 40 A trong cảnh (góc cận con vật cắt họ ở mép)
BOW_CHEST, BOW_RUMP = 20, 6      # chổng mông: vai hạ ≥ 20 đơn vị, hông nhổm ≥ 6 đơn vị so với lúc đứng
HOLD_POSE = 1.0                  # … và giữ dáng ≥ 1 s (người chấm xem thưa ~1 khung / giây)
HOWL_HEAD = 25                   # tru: đầu ngửa ≥ 25°
DIG_TRAVEL = 0.12                # đào: mỗi bàn chân trước cào lùi / đưa tới ≥ 12 % chiều cao con vật; ≥ 3 lượt mỗi chân (đợt 40 A: 4 lượt mặc định)
LEAN_GAP = 0.025                 # dựa chân: thân / đầu con chó cách ống chân người ≤ 2,5 % chiều cao người (chạm — không hở)
ROPE_END = 0.025                 # kéo co: đầu dây cách mõm / bàn tay ≤ 2,5 % chiều cao người
ROPE_LEN = (0.08, 0.6)           # … và dây dài 8 – 60 % chiều cao người (không ngắn cũn, không rùng rình thành sợi dây dắt)
ROPE_STEADY = 0.3                # … dài không đổi quá 30 % giữa các mốc (căng: không chùng rồi giật)
FOOT_SLIDE = 0.04                # kéo co / dựa chân: bàn chân (khung hình) dời ≤ 4 % chiều cao con vật trong lúc giằng co — chân không trượt


def check_dog_act(folder, c, frames, track):
    """ĐỢT 40 A: cái làm nên chữ "đọc được" của từng động tác chó — dáng chổng mông / ngửa đầu tru / bới đất / đồ chơi trong mõm / ngực áp chân người /
    dây kéo co căng giữa mõm và tay người — ở lúc được hỏi và suốt các mốc dày (`samples`)."""
    name, who_n, to_n = c['name'], c['who'], c.get('target')
    care = lambda t: SCALES.get(('care', float(t))) or {}
    pet_at = lambda t: (care(t).get(who_n) or {}).get('p40') or {}
    t_mid = c['times'][len(c['times']) // 2]
    what = lambda text: f'{who_n} {name}' + (f' {to_n}' if to_n else '') + f' — {text}'
    samples = [float(t) for t in c.get('samples', [])] or [float(t) for t in c['times']]
    out = []
    state = lambda t, key: (pet_at(t).get('s') or {}).get(key)
    def held_for(test, lo=None):
        """Quãng dài nhất (giây) các mốc liên tiếp thoả `test(t)`."""
        best, run, start = 0, 0, None
        for t in samples:
            if test(t):
                start = t if start is None else start; run = t - start
                best = max(best, run)
            else: start = None
        return best
    hold_need = min(HOLD_POSE, max(0.4, (samples[-1] - samples[0]) * 0.6)) if len(samples) > 1 else 0
    if name == 'playBow':
        t = t_mid
        chest, rump = state(t, 'truocY'), -(state(t, 'sauY') or 0)
        out.append({'scene': folder, 'what': what('chest low, rump up'), 'ok': chest is not None and chest >= BOW_CHEST and rump >= BOW_RUMP,
                    'note': f'shoulders down {chest} (least {BOW_CHEST}), hips up {rump:g} (least {BOW_RUMP}) at {t:g} s'})
        held = held_for(lambda u: (state(u, 'truocY') or 0) >= BOW_CHEST and -(state(u, 'sauY') or 0) >= BOW_RUMP)
        out.append({'scene': folder, 'what': what('pose held'), 'ok': held >= hold_need, 'note': f'the bow is held {held:.2f} s over the samples (least {hold_need:.2f} s)'})
    if name == 'howl':
        t = t_mid
        s = lambda k: state(t, k) or 0
        pet = care(t).get(who_n) or {}
        out.append({'scene': folder, 'what': what('sitting, head back, mouth an O, eyes shut'), 'ok': s('ngoi') >= 0.5 and -s('dau') >= HOWL_HEAD and max(s('gape'), s('mieng')) >= 0.4 and s('matY') >= 0.9,
                    'note': f'sitting {s("ngoi"):.1f}, head back {-s("dau"):.0f}° (least {HOWL_HEAD}), mouth {max(s("gape"), s("mieng")):.2f}, eyes shut {s("matY"):.2f} at {t:g} s'})
        out.append({'scene': folder, 'what': what('sound lines rising'), 'ok': bool(pet_at(t).get('howl')), 'note': 'wavy howl lines drawn' if pet_at(t).get('howl') else 'no howl lines at the moment asked about'})
        held = held_for(lambda u: -(state(u, 'dau') or 0) >= HOWL_HEAD and bool(pet_at(u).get('howl')))
        out.append({'scene': folder, 'what': what('howl held'), 'ok': held >= hold_need, 'note': f'head back with the lines drawn for {held:.2f} s (least {hold_need:.2f} s)'})
    if name == 'dig' and track:
        for key in ('tnBan', 'txBan'):
            xs = [(f[who_n]['front'][key]['x0'] + f[who_n]['front'][key]['x1']) / 2 for f in track if f.get(who_n) and (f[who_n].get('front') or {}).get(key)]
            talls = [(lambda r: r[1] - r[0])((min(b['y0'] for b in f[who_n]['parts'].values()), max(b['y1'] for b in f[who_n]['parts'].values()))) for f in track if f.get(who_n) and f[who_n].get('parts')]
            tall = max(talls, default=1)
            if not xs: continue
            mean = (max(xs) + min(xs)) / 2
            sweeps = sum(1 for a, b in zip(xs, xs[1:]) if (a < mean) != (b < mean)) // 2
            out.append({'scene': folder, 'what': what(f'{key[:2]} paw scrapes'), 'ok': (max(xs) - min(xs)) / tall >= DIG_TRAVEL and sweeps >= 3,
                        'note': f'travels {(max(xs) - min(xs)) / tall * 100:.0f} % of the dog (least {DIG_TRAVEL * 100:g} %), {sweeps} scrapes (least 3) over {len(xs)} frames'})
        n = len((pet_at(t_mid).get('dirt') or []))
        out.append({'scene': folder, 'what': what('dirt flying'), 'ok': n >= 2 and (state(t_mid, 'dauY') or 0) >= 14, 'note': f'{n} clods in the air (least 2), nose down {state(t_mid, "dauY")} (least 14) at {t_mid:g} s'})
    if name == 'carryToy':
        # lúc ngậm đồ chơi (mốc dày hoặc lúc được hỏi): có hình đồ chơi nằm trong khung đầu con vật, đầu ngẩng cao
        carrying = [u for u in sorted(set(samples + [float(x) for x in c['times']])) if pet_at(u).get('toy')]
        t = carrying[len(carrying) // 2] if carrying else t_mid
        out.append({'scene': folder, 'what': what('toy in its mouth'), 'ok': bool(carrying), 'note': f'the toy is in the mouth at {len(carrying)} moments (e.g. {t:g} s)' if carrying else 'no toy in the mouth at any moment'})
        trot = [u for u in carrying if (state(u, 'toy') or 0) >= 0.5 and (state(u, 'dauY') or 0) <= -3]
        out.append({'scene': folder, 'what': what('head high, proud'), 'ok': bool(trot), 'note': f'head raised (offset ≤ −3) with the toy at {len(trot)} of {len(carrying)} moments'})
        if to_n and frames[-1].get(to_n):
            end_t = float(c['times'][-1])
            floor = None
            for u in samples:
                f = pet_at(u).get('floor')
                if f: floor = (u, f)
            person = frames[-1][to_n]
            if floor and person.get('tall'):
                d = abs(floor[1]['x'] - (person['body']['x0'] + person['body']['x1']) / 2) / person['tall'] if person.get('body') else None
                out.append({'scene': folder, 'what': what('toy dropped at their feet'), 'ok': d is not None and d <= 0.45, 'note': f'the toy lies {d * 100:.0f} % of {to_n}\'s height from them (most 45 %)' if d is not None else 'person not measured'})
            else:
                out.append({'scene': folder, 'what': what('toy dropped at their feet'), 'ok': False, 'note': 'no toy seen on the floor'})
    if name == 'leanOnLeg':
        person_f = lambda f: f.get(to_n)
        best = None
        for u, f in zip(samples, track or []):
            a, q = f.get(who_n), f.get(to_n)
            if not a or not q or not q.get('tall') or not q.get('legs'): continue
            boxes = [b for b in ((a.get('parts') or {}).get('back'), (a.get('parts') or {}).get('head')) if b]
            d = None
            for leg in q['legs']:
                for b in boxes:
                    # khung ↔ đoạn thẳng (đùi / ống chân, bán kính r): khoảng cách từ tâm đoạn tới hộp, trừ bán kính
                    pts = [(leg['a']['x'] + (leg['b']['x'] - leg['a']['x']) * k / 8, leg['a']['y'] + (leg['b']['y'] - leg['a']['y']) * k / 8) for k in range(9)]
                    g = min(max(0, b['x0'] - px, px - b['x1']) ** 2 + max(0, b['y0'] - py, py - b['y1']) ** 2 for px, py in pts) ** 0.5 - leg['r']
                    d = g if d is None or g < d else d
            if d is not None and (best is None or d / q['tall'] < best[1]): best = (u, d / q['tall'])
        out.append({'scene': folder, 'what': what('side against the leg'), 'ok': best is not None and best[1] <= LEAN_GAP,
                    'note': f'{best[1] * 100:.1f} % of {to_n}\'s height between the dog and their leg at {best[0]:g} s (limit {LEAN_GAP * 100:g} %)' if best else 'leg not measured'})
        leaning = [u for u in samples if (state(u, 'truocX') or 0) >= 8]
        tm = leaning[len(leaning) // 2] if leaning else t_mid
        s = lambda k: state(tm, k) or 0
        H_ = frame_size(folder)[1]
        shares = []
        for u, f in zip(samples, track or []):
            a = f.get(who_n)
            if a and a.get('parts') and (state(u, 'truocX') or 0) >= 8: shares.append((max(b['y1'] for b in a['parts'].values()) - min(b['y0'] for b in a['parts'].values())) / H_)
        out.append({'scene': folder, 'what': what('big enough in the frame'), 'ok': bool(shares) and max(shares) >= PET_SHARE, 'note': f'{who_n} is up to {max(shares, default=0) * 100:.0f} % of the frame height while leaning (least {PET_SHARE * 100:g} %) over {len(shares)} frames'})
        out.append({'scene': folder, 'what': what('leaning, looking up, eyes half shut'), 'ok': s('truocX') >= 8 and -s('dau') >= 8 and 0.3 <= s('matY') <= 0.9 and held_for(lambda u: (state(u, 'truocX') or 0) >= 8) >= hold_need,
                    'note': f'leans {s("truocX"):g} (least 8), head up {-s("dau"):g}° (least 8), eyes {s("matY"):.2f} shut (0.3–0.9) at {tm:g} s, held {held_for(lambda u: (state(u, "truocX") or 0) >= 8):.2f} s (least {hold_need:.2f})'})
    if name == 'tugOfWar':
        ropes, lens, hands, mouths = [], [], [], []
        for u in samples:
            q = (care(u).get(to_n) or {}).get('p40') or {}
            e = pet_at(u).get('end')
            fr = {a['name']: a for a in []}
            ropes.append((u, q, e))
        tall = (frames[len(c['times']) // 2].get(to_n) or {}).get('tall') or 1
        shown = [(u, q, e) for u, q, e in ropes if q.get('rope') and q.get('to') and q.get('from') and e]
        out.append({'scene': folder, 'what': what('rope drawn'), 'ok': len(shown) >= max(1, len(ropes) * 0.5), 'note': f'the rope is drawn in {len(shown)} of {len(ropes)} samples'})
        if shown:
            worst_m = max(((q['to']['x'] - e['x']) ** 2 + (q['to']['y'] - e['y']) ** 2) ** 0.5 for u, q, e in shown) / tall
            worst_h = max(((q['hand']['x'] - q['from']['x']) ** 2 + (q['hand']['y'] - q['from']['y']) ** 2) ** 0.5 for u, q, e in shown if q.get('hand')) / tall
            out.append({'scene': folder, 'what': what('rope ends at the mouth'), 'ok': worst_m <= ROPE_END, 'note': f'the rope ends at most {worst_m * 100:.1f} % of {to_n}\'s height from the dog\'s mouth (limit {ROPE_END * 100:g} %)'})
            out.append({'scene': folder, 'what': what('rope starts at the hand'), 'ok': worst_h <= 0.03 + 9 * 0.0, 'note': f'the rope starts at most {worst_h * 100:.1f} % of height from the gripping hand (limit 3 %)'})
            lens = [((q['to']['x'] - q['from']['x']) ** 2 + (q['to']['y'] - q['from']['y']) ** 2) ** 0.5 / tall for u, q, e in shown]
            out.append({'scene': folder, 'what': what('rope taut, a sensible length'), 'ok': ROPE_LEN[0] <= min(lens) and max(lens) <= ROPE_LEN[1] and (max(lens) - min(lens)) / max(lens) <= ROPE_STEADY,
                        'note': f'rope {min(lens) * 100:.0f}–{max(lens) * 100:.0f} % of height (allowed {ROPE_LEN[0] * 100:g}–{ROPE_LEN[1] * 100:g} %), varying {(max(lens) - min(lens)) / max(lens) * 100:.0f} % (limit {ROPE_STEADY * 100:g} %)'})
        toy = pet_at(t_mid).get('toy')
        out.append({'scene': folder, 'what': what('rope held in the mouth'), 'ok': bool(toy), 'note': 'the rope toy is in the mouth' if toy else 'no toy in the mouth'})
        xs = [state(u, 'truocX') for u in samples if state(u, 'truocX') is not None]
        swing = (max(xs) - min(xs)) if xs else 0
        out.append({'scene': folder, 'what': what('pulls back, gets dragged forward'), 'ok': swing >= 10, 'note': f'the dog\'s shoulders swing {swing:.0f} units between pulling back and being dragged (least 10)'})
        shakes = [state(u, 'dau') for u in samples if state(u, 'dau') is not None]
        mean = sum(shakes) / len(shakes) if shakes else 0
        flips = sum(1 for a, b in zip(shakes, shakes[1:]) if (a < mean) != (b < mean))
        out.append({'scene': folder, 'what': what('shakes its head'), 'ok': flips >= 4, 'note': f'{flips} head swings over {len(shakes)} samples (least 4)'})
    if name in ('tugOfWar', 'leanOnLeg') and track:
        # chân không trượt: bàn chân (khung hình, theo bốn chân) giữ yên trong lúc giằng co / đứng dựa
        lo = hi = None
        slide = 0
        for key in ('tnBan', 'txBan'):
            xs = [(f[who_n]['front'][key]['x0'] + f[who_n]['front'][key]['x1']) / 2 for u, f in zip(samples, track) if (state(u, 'truocX') or 0) >= 8 and f.get(who_n) and (f[who_n].get('front') or {}).get(key)] if name == 'leanOnLeg' else [(f[who_n]['front'][key]['x0'] + f[who_n]['front'][key]['x1']) / 2 for u, f in zip(samples, track) if (state(u, 'toy') or 0) >= 0.5 and f.get(who_n) and (f[who_n].get('front') or {}).get(key)]
            tallv = max([(lambda r: r[1] - r[0])((min(b['y0'] for b in f[who_n]['parts'].values()), max(b['y1'] for b in f[who_n]['parts'].values()))) for f in track if f.get(who_n) and f[who_n].get('parts')], default=1)
            if xs: slide = max(slide, (max(xs) - min(xs)) / tallv)
        out.append({'scene': folder, 'what': what('feet planted'), 'ok': slide <= FOOT_SLIDE, 'note': f'the front paws move at most {slide * 100:.1f} % of the dog\'s height while it holds (limit {FOOT_SLIDE * 100:g} %)'})
    return out


INSERT_GAP = 3.0      # phản ứng bắt đầu trong 3 s sau lúc cắt sang góc chèn con vật: là phản ứng với động tác vừa rồi (đợt 33)


def check_reaction(folder, c, frames, log):
    """PHẢN ỨNG CỦA CON VẬT (đợt 33): (1) ở lúc giữa lượt của nó, ≥ 70 % khung thân nó nằm trong khung hình; (2) lượt ấy theo ngay
    sau một góc CHÈN con vật (`shotLog[…].then` — góc đơn người làm rồi cắt sang con vật): góc chèn giữ tới hết lượt (`until`), không
    cắt sang góc khác giữa chừng."""
    W, H = frame_size(folder)
    out, t = [], c['times'][len(c['times']) // 2]
    pet = frames[len(c['times']) // 2].get(c['who'])
    box = pet and (pet.get('body') or pet.get('face'))
    if box:
        area = max(1, (box['x1'] - box['x0']) * (box['y1'] - box['y0']))
        seen = max(0, min(box['x1'], W) - max(box['x0'], 0)) * max(0, min(box['y1'], H) - max(box['y0'], 0)) / area
        out.append({'scene': folder, 'what': f'{c["who"]} reacts in the frame', 'ok': seen >= 0.7, 'note': f'{seen * 100:.0f} % of {c["who"]} in the frame at {t:g} s, the moment asked about (least 70 %)'})
    else:
        out.append({'scene': folder, 'what': f'{c["who"]} reacts in the frame', 'ok': False, 'note': f'{c["who"]} not drawn at {t:g} s'})
    for shot in log or []:
        then = shot.get('then')
        if not then or c['who'] not in then.get('subjects', []) or not (then['t'] <= c['start'] <= then['t'] + INSERT_GAP): continue
        until = then.get('until')
        held = until is not None and until >= c['end'] - 0.1
        out.append({'scene': folder, 'what': f'{c["who"]} reacts within the insert of {c["who"]} at {then["t"]:g} s', 'ok': held,
                    'note': f'the insert holds to {until:g} s, the reaction ends at {c["end"]:g} s' if until is not None else f'the insert ends at the end of the beat — the reaction ({c["start"]:g}–{c["end"]:g} s) plays in the next shot'})
    return out


ON_SCALE = 0.03       # cân (đợt 35): chân con vật cách mặt bệ cân ≤ 3 % chiều cao người cân


def check_weigh(folder, c, frames, scales):
    """CÂN (đợt 35): ở ba lúc đọc số, con vật (đang nằm trong hình người cân) đứng TRÊN BỆ CÂN — đáy chân nó cách mặt bệ ≤ 3 %
    chiều cao người, giữa thân nó trong bề ngang cân — và ≥ 70 % khung thân nó nằm trong khung hình."""
    W, H = frame_size(folder)
    out, worst, seen_least = [], None, None
    for t, frame in zip(c['times'], frames):
        who, pet = frame.get(c['who']), frame.get(c['target'])
        paws = (scales.get(('paws', float(t))) or {}).get(c['target'])
        box = pet and pet.get('body')
        if not who or not who.get('tall') or not box or paws is None: continue
        cx = (box['x0'] + box['x1']) / 2
        under = [s for s in scales.get(float(t)) or [] if s['x0'] <= cx <= s['x1']]
        off = min((abs(paws - s['top']) for s in under), default=None)
        off = None if off is None else off / who['tall']
        if worst is None or off is None or (worst[1] is not None and off > worst[1]): worst = (t, off)
        area = max(1, (box['x1'] - box['x0']) * (box['y1'] - box['y0']))
        seen = max(0, min(box['x1'], W) - max(box['x0'], 0)) * max(0, min(box['y1'], H) - max(box['y0'], 0)) / area
        if seen_least is None or seen < seen_least[1]: seen_least = (t, seen)
    if worst is None: return [{'scene': folder, 'what': f'{c["who"]} weighs {c["target"]}', 'ok': None, 'note': 'not in the frame'}]
    out.append({'scene': folder, 'what': f'{c["who"]} weighs {c["target"]} — {c["target"]} on the scale', 'ok': worst[1] is not None and worst[1] <= ON_SCALE,
                'note': (f'paws {worst[1] * 100:.1f} % of height off the top of the scale at {worst[0]:g} s (limit {ON_SCALE * 100:g} %)' if worst[1] is not None else f'{c["target"]} is not over a scale at {worst[0]:g} s')})
    out.append({'scene': folder, 'what': f'{c["who"]} weighs {c["target"]} — {c["target"]} in the frame', 'ok': seen_least[1] >= 0.7,
                'note': f'{seen_least[1] * 100:.0f} % of {c["target"]} in the frame at {seen_least[0]:g} s (least 70 %)'})
    # MÀN HÌNH CÂN (đợt 35, lượt ba): số cân khi con vật đứng trên bệ, số 0 trước khi đặt lên và sau khi bế ra.
    if c.get('reading') and c.get('empty'):
        texts = lambda t: (scales.get(('care', float(t))) or {}).get('@scales') or []
        shown = [t for t in c['times'] if c['reading'] in texts(t)]
        zero = [t for t in c['empty'] if texts(t) and all(not any(ch in text for ch in '123456789') for text in texts(t))]
        ok = len(shown) == len(c['times']) and len(zero) == len(c['empty'])
        out.append({'scene': folder, 'what': f'{c["who"]} weighs {c["target"]} — the scale shows the weight only while {c["target"]} is on it', 'ok': ok,
                    'note': f'"{c["reading"]}" at {len(shown)} of {len(c["times"])} moments on the scale; 0 at {len(zero)} of {len(c["empty"])} moments off it'
                            + ('' if ok else f' (display: {", ".join(f"{t:g} s {texts(t)}" for t in c["times"] + c["empty"])})')})
    return out


JUMP = 0.015          # con vật dời > 1,5 % chiều cao người trong một khung (1/30 s) …
FREE = 0.02           # … khi không bàn tay nào của người làm cách hình nó (đầu, thân) ≤ 2 % chiều cao: nó tự nhảy chỗ (đợt 35)


def check_jumps(folder, c, frames):
    """CON VẬT KHÔNG NHẢY CHỖ (đợt 35, cân): theo từng khung (1/30 s) của bước `weigh`, con vật dời bao nhiêu so với BÀN TAY GẦN NÓ
    NHẤT của người cân (cùng bàn tay ở hai khung) — cả hai tính so với chỗ đứng của người, theo chiều cao người, nên máy cắt / đẩy
    không thành "nhảy". Nó dời > 1,5 % một khung, lệch khỏi bàn tay ấy > 1,5 %, mà bàn tay ấy không chạm hình nó (đầu, thân; ≤ 2 %) là nó tự bay — bản đầu:
    từ bệ cân về trước bụng trong 0,6 s, hai tay buông bên hông (10 / 13 khung, tới 7 % một khung)."""
    worst, jumps, prev = None, 0, None
    for t, frame in zip(c['frames'], frames):
        who, pet = frame.get(c['who']), frame.get(c['target'])
        box = pet and pet.get('body')
        if not who or not who.get('tall') or not box or not who.get('hands'): prev = None; continue
        # So với CHỖ ĐỨNG của người cân (điểm sàn dưới chân, không theo thân — người quỳ / đứng dậy thì thân dời).
        rel = lambda x, y: ((x - who['x']) / who['tall'], (y - who['ground']) / who['tall'])
        centre = rel((box['x0'] + box['x1']) / 2, (box['y0'] + box['y1']) / 2)
        drawn = list((pet.get('parts') or {}).values()) or [box]
        hands = {h['side']: (rel(h['x'], h['y']), min(gap(h, b) for b in drawn) / who['tall']) for h in who['hands']}
        if prev:
            side = min(prev['hands'], key=lambda k: prev['hands'][k][1])
            if side in hands:
                moved = (centre[0] - prev['centre'][0] - (hands[side][0][0] - prev['hands'][side][0][0]), centre[1] - prev['centre'][1] - (hands[side][0][1] - prev['hands'][side][0][1]))
                step, near = (moved[0] ** 2 + moved[1] ** 2) ** 0.5, min(hands[side][1], prev['hands'][side][1])
                own = ((centre[0] - prev['centre'][0]) ** 2 + (centre[1] - prev['centre'][1]) ** 2) ** 0.5     # con vật TỰ dời (tay rời đi thì không tính)
                # Khung con vật vào / rời vòng tay (`carried` đổi): hình nó đổi dáng (cuộn trong tay ↔ đứng), khung thân đổi — không phải dời chỗ.
                if own > JUMP and step > JUMP and near > FREE and bool(pet.get('carried')) == prev['carried']:
                    jumps += 1
                    if worst is None or step > worst[1]: worst = (t, step, near)
        prev = {'centre': centre, 'hands': hands, 'carried': bool(pet.get('carried'))}
    note = (f'{jumps} frame{"" if jumps == 1 else "s"} where {c["target"]} moves away from the hand nearest it, which is not on it — {worst[1] * 100:.1f} % of height in one frame at {worst[0]:g} s, the hand {worst[2] * 100:.0f} % away'
            if jumps else f'{c["target"]} moves only with a hand, {len(c["frames"])} frames (limit {JUMP * 100:g} % a frame apart from the nearest hand when it is more than {FREE * 100:g} % off)')
    return [{'scene': folder, 'what': f'{c["who"]} {"restrains" if c["kind"] == "restrain" else "weighs"} {c["target"]} — {c["target"]} never jumps', 'ok': jumps == 0, 'note': note}]


LOOK = 50             # đọc nhiệt kế: hướng con ngươi lệch hướng từ mắt tới nhiệt kế ≤ 50° …
LOOK_SHIFT = 0.1      # … và con ngươi lệch khỏi giữa tròng ≥ 10 % bề ngang mắt (không nhìn thẳng ra trước)


def check_look(folder, c, scales):
    """NHÌN VÀO DỤNG CỤ (đợt 35, đọc nhiệt kế): ở ba lúc đọc, con ngươi hai mắt lệch về phía dụng cụ đang giơ (`gadget`) — góc giữa hướng
    lệch và hướng mắt → dụng cụ ≤ 50°, lệch ≥ 10 % bề ngang mắt."""
    import math
    worst = None
    for t in c['times']:
        who = (scales.get(('care', float(t))) or {}).get(c['who'])
        tool = next((g for g in (who or {}).get('gadgets', []) if g['kind'] == c['gadget']), None)
        if not who or not tool or not who.get('eyes'): continue
        for eye in who['eyes']:
            ox, oy = eye['pupil']['x'] - eye['eye']['x'], eye['pupil']['y'] - eye['eye']['y']
            tx, ty = tool['x'] - eye['eye']['x'], tool['y'] - eye['eye']['y']
            shift = (ox * ox + oy * oy) ** 0.5 / max(1, eye['eye']['w'])
            angle = abs(math.degrees(math.atan2(ox * ty - oy * tx, ox * tx + oy * ty))) if shift > 0 else 180
            bad = angle > LOOK or shift < LOOK_SHIFT
            if worst is None or (bad and not worst[3]) or (bad == worst[3] and angle > worst[1]): worst = (t, angle, shift, bad)
    if worst is None: return [{'scene': folder, 'what': f'{c["who"]} looks at the thermometer', 'ok': None, 'note': 'no thermometer in the hand at the moments asked'}]
    out = [{'scene': folder, 'what': f'{c["who"]} looks at the thermometer', 'ok': not worst[3],
            'note': f'pupils turned {worst[1]:.0f}° off the thermometer, shifted {worst[2] * 100:.0f} % of the eye width at {worst[0]:g} s (limit {LOOK}°, least {LOOK_SHIFT * 100:g} %)'}]
    # Lượt ba: QUAY mặt về phía nhiệt kế (|huong| ≥ 0,3, cùng phía) và nhiệt kế SÁT MẶT (tâm nó cách tâm đầu ≤ 0,8 bề ngang đầu), ở cả
    # ba lúc — trải ≥ 1,2 s.
    bad, seen, placed = [], [], []
    for t in c['times']:
        who = (scales.get(('care', float(t))) or {}).get(c['who']) or {}
        tool = next((g for g in who.get('gadgets', []) if g['kind'] == c['gadget']), None)
        head = who.get('head')
        if not tool or not head: bad.append(f'{t:g} s: no thermometer'); continue
        side = 1 if tool['x'] > head['x'] else -1
        near = ((tool['x'] - head['x']) ** 2 + (tool['y'] - head['y']) ** 2) ** 0.5 / max(1, head['w'])
        tilt, drop = who.get('tilt', 0) * side, who.get('drop', 0)
        H = (scales.get(('care', float(t))) or {}).get('@H') or frame_size(folder)[1]
        face, tool_px = head['w'] / H, max(tool.get('w', 0), tool.get('h', 0)) / H
        seen.append((near, tilt, drop, face, tool_px))
        if face < FACE_FRAME or tool_px < TOOL_FRAME: bad.append(f'{t:g} s: face {face * 100:.0f} % and thermometer {tool_px * 100:.0f} % of the frame height')
        if who.get('turn', 0) * side < TURN_TO: bad.append(f'{t:g} s: turned {who.get("turn", 0):+.2f}')
        if near > NEAR_FACE: bad.append(f'{t:g} s: thermometer {near:.2f} head widths from the face')
        if tilt < HEAD_TILT or drop < HEAD_DROP: bad.append(f'{t:g} s: head tilted {tilt:+.0f}°, lowered {drop:+.1f} toward it')
        # Lượt bốn: NGANG MẮT (tâm nhiệt kế ± 10 % chiều cao đầu quanh tầm mắt), LỆCH SANG BÊN (≥ 0,5 bề ngang đầu từ tâm mặt) và KHÔNG
        # CHỒNG LÊN MIỆNG (khung nhiệt kế không chạm khung miệng) — lượt ba giơ sát cằm, nhìn như ngậm nhiệt kế.
        eyes = who.get('eyes') or []
        if eyes and head.get('h'):
            eye_y = sum(e['eye']['y'] for e in eyes) / len(eyes)
            level, aside = abs(tool['y'] - eye_y) / head['h'], abs(tool['x'] - head['x']) / max(1, head['w'])
            mouth = who.get('mouthP')
            over = bool(mouth) and abs(tool['x'] - mouth['x']) < (tool.get('w', 0) + mouth.get('w', 0)) / 2 and abs(tool['y'] - mouth['y']) < (tool.get('h', 0) + mouth.get('h', 0)) / 2
            placed.append((level, aside, over))
            if level > EYE_LEVEL or aside < ASIDE or over: bad.append(f'{t:g} s: thermometer {level * 100:.0f} % of the head height off eye level, {aside:.2f} head widths aside' + (', over the mouth' if over else ''))
    span = c['times'][-1] - c['times'][0]
    out.append({'scene': folder, 'what': f'{c["who"]} turns to the thermometer held by the face', 'ok': not bad and span >= READ_HOLD - 1e-6,
                'note': ('; '.join(bad) if bad else f'face turned and head bent to it, the thermometer by the face at all {len(c["times"])} moments') + f' over {span:.1f} s'
                        + (f' — farthest {max(x[0] for x in seen):.2f} head widths, least tilt {min(x[1] for x in seen):+.0f}°, least lowering {min(x[2] for x in seen):+.1f}, face ≥ {min(x[3] for x in seen) * 100:.0f} %, thermometer ≥ {min(x[4] for x in seen) * 100:.1f} % of the frame height' if seen else '')
                        + (f'; eye level within {max(x[0] for x in placed) * 100:.0f} % of the head height, ≥ {min(x[1] for x in placed):.2f} head widths aside, over the mouth {sum(x[2] for x in placed)} times' if placed else '')
                        + f' (least {READ_HOLD:g} s; turn ≥ {TURN_TO:g}, within {NEAR_FACE:g} head widths, tilt ≥ {HEAD_TILT:g}°, lowered ≥ {HEAD_DROP:g}, face ≥ {FACE_FRAME * 100:g} %, thermometer ≥ {TOOL_FRAME * 100:g} %, eye level ±{EYE_LEVEL * 100:g} %, aside ≥ {ASIDE:g})'})
    return out


TURN_TO = 0.3         # đọc nhiệt kế: người quay 3/4 về phía nó (`huong`)
NEAR_FACE = 0.8       # … nhiệt kế cách tâm đầu ≤ 0,8 bề ngang đầu
READ_HOLD = 1.2       # … giữ ≥ 1,2 s
EYE_LEVEL = 0.10      # lượt bốn: tâm nhiệt kế cao ngang mắt ± 10 % chiều cao đầu
ASIDE = 0.5           # … cách tâm mặt ≥ 0,5 bề ngang đầu (sang bên), không chồng lên miệng
HEAD_TILT = 0         # … đầu không nghiêng ra xa nó (lượt bốn: nghiêng 8° về phía nhiệt kế kéo tâm đầu sang đó — nhiệt kế hết lệch sang bên)
HEAD_DROP = 2         # … và cúi xuống ≥ 2 đơn vị khung (`dauY`) — lượt bốn: nhiệt kế ngang mắt, nhìn ngang sang nó (lượt ba: cúi 10, nhiệt kế ở cằm)
FACE_FRAME = 0.36     # … góc cận: mặt người (bề ngang đầu) ≥ 36 % chiều cao khung (lượt bốn: góc cận giữ trọn bàn khám — 38 %; lượt ba đặt 44 % theo số đo)
TOOL_FRAME = 0.085    # … và nhiệt kế (cạnh dài) ≥ 8,5 % chiều cao khung — lượt hai: 7,2 % / 8,2 %


TOUCH = 0.01          # lượt bốn: bàn tay cách khung hình đầu con vật ≤ 1 % chiều cao người (khung bao — lỏng, xem Known)
TIP_TOUCH = 0.004     # … đầu đo nhiệt kế cách khung hình thân con vật ≤ 0,4 % (lượt ba: mèo 0,5 % — lơ lửng sau đuôi)
PILL_AT = 0.02        # viên thuốc (mép gần nhất) cách môi con vật ≤ 2 % chiều cao người …
MOUTH_OPEN = 0.5      # … và miệng con vật há ≥ 0,5 lúc viên thuốc ở môi


def check_pill(folder, c, scales):
    """VIÊN THUỐC VÀO MÕM (đợt 35): ở lúc giữa viên thuốc (dụng cụ 7) cách môi con vật ≤ 5 % chiều cao người; ở cả ba lúc miệng con vật
    há ≥ 0,5 (bản đầu: nó chỉ há lúc viên thuốc đã mất)."""
    out, mid = [], c['times'][len(c['times']) // 2]
    care = scales.get(('care', float(mid))) or {}
    who, pet = care.get(c['who']), care.get(c['target'])
    pill = next((g for g in (who or {}).get('gadgets', []) if g['kind'] == 7), None)
    if who and pet and pill and pet.get('lips'):
        # Tới HÌNH viên nang (mép gần nhất), không tới tâm nó: lượt ba viên nang dừng ở mép môi để không che cái miệng đang há.
        half_w, half_h = pill.get('w', 0) / 2, pill.get('h', 0) / 2
        dx, dy = max(0, abs(pill['x'] - pet['lips']['x']) - half_w), max(0, abs(pill['y'] - pet['lips']['y']) - half_h)
        d = (dx * dx + dy * dy) ** 0.5 / max(1, who['tall'])
        out.append({'scene': folder, 'what': f'{c["who"]} givePill {c["target"]} — pill at the mouth', 'ok': d <= PILL_AT, 'note': f'the pill is {d * 100:.1f} % of height from the lips at {mid:g} s (limit {PILL_AT * 100:g} %)'})
    else:
        out.append({'scene': folder, 'what': f'{c["who"]} givePill {c["target"]} — pill at the mouth', 'ok': False, 'note': f'no pill in the hand (or no lips) at {mid:g} s'})
    opens = [((scales.get(('care', float(t))) or {}).get(c['target']) or {}).get('mouth', 0) for t in c['times']]
    out.append({'scene': folder, 'what': f'{c["who"]} givePill {c["target"]} — mouth open for the pill', 'ok': min(opens) >= MOUTH_OPEN and c['times'][-1] - c['times'][0] >= 0.8 - 1e-6,
                'note': f'mouth open {min(opens):.2f} at least over {c["times"][0]:g}–{c["times"][-1]:g} s (least {MOUTH_OPEN:g}, over ≥ 0.8 s)'})
    # Lượt ba — CỠ TRÊN KHUNG ở lúc được hỏi: mặt con vật ≥ 15 % chiều cao khung, viên thuốc (cạnh dài) ≥ 1/3 bề ngang mõm (nét môi),
    # hàm há ≥ 12 % chiều cao đầu nó.
    H = care.get('@H') or frame_size(folder)[1]
    if pet and pill:
        face, lips, jaw, size = pet.get('face', 0), pet.get('lipsW', 0), pet.get('jaw', 0), max(pill.get('w', 0), pill.get('h', 0))
        ok = face / H >= FACE_SHARE and lips > 0 and size >= lips / 3 and face > 0 and jaw / face >= JAW_OPEN
        out.append({'scene': folder, 'what': f'{c["who"]} givePill {c["target"]} — big enough on screen', 'ok': ok,
                    'note': f'at {mid:g} s: {c["target"]}\'s face {face / H * 100:.0f} % of the frame height (least {FACE_SHARE * 100:g} %), pill {size:.0f} px vs mouth {lips:.0f} px (least 1/3), jaw open {jaw:.0f} px = {jaw / max(1, face) * 100:.0f} % of its head (least {JAW_OPEN * 100:g} %)'})
    return out


GAPE_MIN = 0.25       # (đợt 36) lúc viên thuốc ở môi: khoang miệng (`ham`) cao ≥ 25 % bầu đầu con vật — hình học trong khung đầu
CHEW_OPEN = 0.15      # … nhai: một nhịp = há ≥ 15 % bầu đầu rồi khép ≤ 5 %
CHEW_SHUT = 0.05
CHEW_BEATS = 2        # … ≥ 2 nhịp, mỗi nhịp ≥ 0,35 s (người chấm xem thưa ~1 khung / giây)
CHEW_BEAT = 0.35


def check_gape(folder, c, scales):
    """HÁ MIỆNG LỚN VÀ NHAI THẤY ĐƯỢC (đợt 36, cho thuốc): (1) ở cả ba lúc viên thuốc tới môi, khoang miệng cao ≥ 25 % bầu đầu
    (`jawRatio` của careProbe — không tính tai, không theo cỡ cảnh); (2) quãng sau đó (`chew`, mỗi 0,1 s): ≥ 2 nhịp há ≥ 15 % rồi
    khép ≤ 5 %, mỗi nhịp ≥ 0,35 s."""
    out, pick = [], lambda t: ((scales.get(('care', float(t))) or {}).get(c['target']) or {}).get('jawRatio')
    ratios = [pick(t) for t in c['times']]
    if any(r is None for r in ratios): return out          # bộ dựng cũ: không có số đo hình học
    out.append({'scene': folder, 'what': f'{c["who"]} givePill {c["target"]} — mouth wide open', 'ok': min(ratios) >= GAPE_MIN,
                'note': 'jaw open ' + ' / '.join(f'{r * 100:.0f} %' for r in ratios) + f' of {c["target"]}\'s head at {c["times"][0]:g} / {c["times"][1]:g} / {c["times"][2]:g} s (least {GAPE_MIN * 100:g} % each)'})
    series = [(t, pick(t)) for t in c.get('chew') or []]
    series = [(t, r) for t, r in series if r is not None]
    if series:
        # ĐỢT 176: chuỗi mẫu bắt đầu GIỮA lúc hàm đang há (mẫu đầu ≥ CHEW_SHUT) — chưa thấy lúc nó há ra: đợi khép hẳn rồi mới đếm. Không thì
        # nhịp đầu ghi lúc há là mẫu đầu tiên, khoảng tới nhịp sau ngắn đi (thỏ nhai đều 0,45 s, đo ra 0,30 s — demo phòng khám đợt 174).
        beats, state, opened = [], 'shut' if series[0][1] <= CHEW_SHUT else 'wait', None
        for t, r in series:
            if state == 'wait':
                if r <= CHEW_SHUT: state = 'shut'
                continue
            if state == 'shut' and r >= CHEW_OPEN: state, opened = 'open', t
            elif state == 'open' and r <= CHEW_SHUT: state = 'shut'; beats.append(opened)
        gaps = [b - a for a, b in zip(beats, beats[1:])]
        beat = min(gaps) if gaps else 0
        out.append({'scene': folder, 'what': f'{c["who"]} givePill {c["target"]} — chews visibly', 'ok': len(beats) >= CHEW_BEATS and beat >= CHEW_BEAT - 1e-6,
                    'note': f'{len(beats)} open–shut beats (least {CHEW_BEATS}; open ≥ {CHEW_OPEN * 100:g} %, shut ≤ {CHEW_SHUT * 100:g} % of the head), shortest beat {beat:.2f} s (least {CHEW_BEAT:g}) over {series[0][0]:g}–{series[-1][0]:g} s, widest {max(r for _, r in series) * 100:.0f} %'})
    return out


CHIN_HOLD = 0.02      # (đợt 36, lượt hai) TAY ĐỠ (tay không cầm thuốc): từ lúc viên thuốc ở môi tới hết hai nhịp vuốt cằm (bước + 0,6 …
                      # 2,6 s) cách khung đầu con vật ≤ 2 % chiều cao người, và giữa bàn tay không thấp hơn đáy đầu (cằm) quá 2 % — Gemini:
                      # "tay kia buông" (miệng đã khép mà tay còn ở chỗ cằm há, dưới ngực con vật). Đo: bản lượt một 2,5 % (30,77 s),
                      # bản này 1,4 % (lúc há — tay dưới hàm hạ)


def check_chin_hold(folder, c, shots, scales):
    start = c['times'][0] - 0.6
    # TAY ĐỠ = tay KHÔNG cầm viên thuốc (dụng cụ 7) ở lúc đầu — không tính tay thuốc đang rụt về gần đầu con vật.
    pill = next((g for g in ((scales.get(('care', float(c['times'][0]))) or {}).get(c['who']) or {}).get('gadgets', []) if g['kind'] == 7), None)
    if not pill: return []
    holder = 'L' if pill['side'] == 'R' else 'R'
    times = [t for t in list(c['times']) + list(c.get('chew') or []) if t <= start + 2.6 + 1e-6]
    worst = None
    for t in times:
        frame = {a['name']: a for a in shots.get(float(t), [])}
        who, pet = frame.get(c['who']), frame.get(c['target'])
        head = ((pet or {}).get('parts') or {}).get('head')
        if not who or not head or not who.get('tall'): continue
        best = None
        for h in who.get('hands') or []:
            b = h.get('box')
            if not b or h.get('side') != holder: continue
            gap = max(0, head['x0'] - b['x1'], b['x0'] - head['x1'], head['y0'] - b['y1'], b['y0'] - head['y1']) / who['tall']
            below = (h['y'] - head['y1']) / who['tall']            # > 0: GIỮA bàn tay nằm dưới đáy đầu (cằm) — không đỡ, buông dưới ngực
            score = max(gap, below + 1e-9 if below > 0 else 0)
            if best is None or score < best: best = score
        if best is not None and (worst is None or best > worst[1]): worst = (t, best)
    if worst is None: return []
    return [{'scene': folder, 'what': f'{c["who"]} givePill {c["target"]} — the other hand holds the chin throughout', 'ok': worst[1] <= CHIN_HOLD,
             'note': f'the holding hand ({holder}) is at most {worst[1] * 100:.1f} % of height off {c["target"]}\'s head (or below its chin) at {worst[0]:g} s, over {times[0]:g}–{times[-1]:g} s (limit {CHIN_HOLD * 100:g} %)'}]


FACE_SHARE = 0.15     # cho thuốc: mặt con vật ≥ 15 % chiều cao khung (góc cận)
JAW_OPEN = 0.12       # … hàm há ≥ 12 % chiều cao đầu nó


WORN_TALL = 0.02      # đồ con vật đeo (băng, loa): đường chéo khung ≥ 2 % chiều cao người đeo cho nó — thấy được, không phải một chấm (đợt 35)
WORN_IN = 0.8         # … và ≥ 80 % khung của nó nằm trong khung hình
CHART_UP = 0.6        # bìa hồ sơ đang đọc: giữa bìa ở 60 % trên của khung thân người (trước ngực, không buông bên hông)
POINT_AIM = 12        # chỉ phim: hướng vai → bàn tay lệch hướng vai → điểm trên phim ≤ 12°
POINT_NEAR = 0.25     # … và bàn tay cách điểm ấy ≤ 25 % chiều cao người (tay chibi ngắn: chỉ về phía phim, không chạm)


def in_frame(box, W, H):
    """Phần diện tích của khung `box` nằm trong khung hình W × H."""
    area = max(1e-6, (box['x1'] - box['x0']) * (box['y1'] - box['y0']))
    return max(0, min(box['x1'], W) - max(box['x0'], 0)) * max(0, min(box['y1'], H) - max(box['y0'], 0)) / area


def check_worn(folder, c, frames):
    """ĐỒ ĐEO CÒN LẠI (đợt 35): sau `bandage` / `putCone`, ở cả hai lúc đo băng / loa vẫn vẽ trên con vật, đủ lớn và trong khung."""
    W, H = frame_size(folder)
    out = []
    for t, frame in zip(c['times'], frames):
        pet, by = frame.get(c['who']), frame.get(c.get('by'))
        tall = (by or {}).get('tall') or max(((a.get('tall') or 0) for a in frame.values() if a.get('person')), default=0)
        box = pet and (pet.get('worn') or {}).get(c['item'])
        what = f'{c["who"]} still wears the {c["item"]} at {t:g} s'
        if not pet: out.append({'scene': folder, 'what': what, 'ok': None, 'note': f'{c["who"]} not in the frame'}); continue
        if not box: out.append({'scene': folder, 'what': what, 'ok': False, 'note': f'no {c["item"]} drawn on {c["who"]}'}); continue
        high, seen = ((box['x1'] - box['x0']) ** 2 + (box['y1'] - box['y0']) ** 2) ** 0.5 / (tall or 1), in_frame(box, W, H)
        out.append({'scene': folder, 'what': what, 'ok': high >= WORN_TALL and seen >= WORN_IN,
                    'note': f'{c["item"]} {high * 100:.1f} % of the person\'s height across (least {WORN_TALL * 100:g} %), {seen * 100:.0f} % in the frame (least {WORN_IN * 100:g} %)'})
    return out


def check_chart(folder, c, frames):
    """ĐỌC BỆNH ÁN (đợt 35): ở lúc được hỏi, bìa hồ sơ trọn trong khung, giữa nó ở 60 % trên của khung thân người đọc."""
    W, H = frame_size(folder)
    t, who = c['times'][len(c['times']) // 2], frames[len(c['times']) // 2].get(c['who'])
    what = f'{c["who"]} readChart — clipboard up in front of the chest'
    if not who: return [{'scene': folder, 'what': what, 'ok': None, 'note': 'not in the frame'}]
    board = next((item for item in who.get('items') or [] if item['kind'] == 'clipboard'), None)
    if not board: return [{'scene': folder, 'what': what, 'ok': False, 'note': f'no clipboard in hand at {t:g} s'}]
    b, body = board['box'], who.get('body')
    cy, seen = (b['y0'] + b['y1']) / 2, in_frame(b, W, H)
    line = body['y0'] + (body['y1'] - body['y0']) * CHART_UP if body else H
    return [{'scene': folder, 'what': what, 'ok': seen >= 0.95 and cy <= line,
             'note': f'{seen * 100:.0f} % of the clipboard in the frame (least 95 %), its middle {(cy - line) / (who.get("tall") or 1) * 100:+.1f} % of height from the chest line at {t:g} s (≤ 0)'}]


# ĐỢT 39 C — NGƯỜI DẪN: giơ bảng, ra dấu kích thước, chụp ảnh tự sướng, ngáp vươn vai.
SIGN_TEXT = 0.03       # giơ bảng: chữ trên bảng cao ≥ 3 % chiều cao khung hình (người xem đọc được ở cỡ góc máy tự chọn)
SIGN_HAND = 0.35       # … hai bàn tay cách mép bảng ≤ 35 % bề ngang bảng (cầm bảng, không bảng trôi giữa không trung)
SIZE_LOW, SIZE_HIGH = 0.55, 1.35    # ra dấu kích thước: khe giữa hai lòng bàn tay = 55 … 135 % số đo ghi trong rig (tay ngắn của trẻ con: tính theo cỡ người)
SELFIE_LOW = 0.15      # … và không thấp hơn đường mắt quá 15 % chiều cao khuôn mặt (tay chibi ngắn: máy ngang thái dương, không tới trên đỉnh đầu)
SELFIE_SIDE = 0.12     # tự sướng: máy cách đường giữa thân ≥ 12 % chiều cao người (giơ ra, không áp vào mặt) …
STRETCH_UP = 0.1       # ngáp vươn vai: hai bàn tay cao hơn giữa mặt ≥ 10 % chiều cao khuôn mặt (ngang trán trở lên)


def check_presenter(folder, c, frames):
    """NGƯỜI DẪN (đợt 39 C): đo ở ba lúc (tự sướng: thêm lúc chớp sáng) — xem `light_moments` (tools/scene.py)."""
    W, H = frame_size(folder)
    name, out = c['name'], []
    def row(text, ok, note): out.append({'scene': folder, 'what': f'{c["who"]} {name} — {text}', 'ok': ok, 'note': note})
    shown = [(t, frame.get(c['who'])) for t, frame in zip(c['times'], frames)]
    shown = [(t, who) for t, who in shown if who and who.get('gaze') and who.get('hands')]      # `gaze`: tâm và cao khung KHUÔN MẶT (không phải khung chụp)
    if not shown: return [{'scene': folder, 'what': f'{c["who"]} {name}', 'ok': None, 'note': 'not in the frame'}]
    if name == 'holdSign':
        worst = None
        for t, who in shown[:3]:
            sign = next((g for g in who.get('gadgets') or [] if g['kind'] == 28), None)
            if not sign: row('a sign in the hands', False, f'no sign at {t:g} s'); return out
            b, body, face = sign['box'], who.get('body'), who['gaze']
            w, cy = b['x1'] - b['x0'], (b['y0'] + b['y1']) / 2
            seen, text = in_frame(b, W, H), (sign.get('textH') or 0) / H
            line = (body['y0'] + (body['y1'] - body['y0']) * 0.75) if body else H
            near = max(min(abs(h['x'] - b['x0']), abs(h['x'] - b['x1']), abs(h['x'] - (b['x0'] + b['x1']) / 2)) / max(w, 1) for h in who['hands'])
            score = (min(seen / 0.95, text / SIGN_TEXT), t, seen, text, cy, face, line, near)
            if worst is None or score[0] < worst[0]: worst = score
        _, t, seen, text, cy, face, line, near = worst
        row('the sign, whole in the frame, text big enough', seen >= 0.95 and text >= SIGN_TEXT,
            f'{seen * 100:.0f} % of the sign in the frame (least 95 %), its text {text * 100:.1f} % of the frame height (least {SIGN_TEXT * 100:g} %) at {t:g} s')
        chin = face['y'] + face['h'] / 2
        row('the sign in front of the chest, held in both hands', chin - face['h'] * 0.2 < cy <= line and near <= SIGN_HAND,
            f'the sign\'s middle {(cy - chin) / (who.get("tall") or 1) * 100:+.1f} % of height from the chin (≥ 0, a little overlap allowed), above the belt line {(line - cy) / (who.get("tall") or 1) * 100:+.1f} %; hands {near * 100:.0f} % of its width from it (≤ {SIGN_HAND * 100:g} %) at {t:g} s')
    elif name == 'showSize':
        t, who = shown[len(shown) // 2]
        hands = sorted(who['hands'], key=lambda h: h['x'])
        if len(hands) < 2: row('two hands apart', False, f'only {len(hands)} hand measured at {t:g} s'); return out
        gap, tall = hands[-1]['x'] - hands[0]['x'], who.get('tall') or 1
        size = c.get('size') or 130
        if H > W * 1.2: size = min(size, 150)           # khung dọc: khe hẹp (`narrow`, runtime/rig-svg.js `showSize`)
        want = size / 470 * tall
        row('two hands apart by the size', want * SIZE_LOW <= gap or c.get('size') is None, f'the hands {gap / tall * 100:.0f} % of height apart, the size asked is {want / tall * 100:.0f} % (least {SIZE_LOW * 100:g} % of it — a child\'s short arms may stop short) at {t:g} s')
        row('the hands at chest height, level with each other', abs(hands[0]['y'] - hands[-1]['y']) <= 0.12 * tall and who['gaze']['y'] + who['gaze']['h'] / 2 < min(h['y'] for h in hands),
            f'hands {abs(hands[0]["y"] - hands[-1]["y"]) / tall * 100:.0f} % of height apart vertically (≤ 12 %), below the chin at {t:g} s')
    elif name == 'takeSelfie':
        t, who = shown[min(1, len(shown) - 1)]            # lúc giữa dáng giơ máy (không phải lúc máy bắt đầu hạ)
        tall, face = who.get('tall') or 1, who['gaze']
        phone = next((i for i in who.get('items') or [] if i['kind'] == 'item'), None)
        if not phone: row('the phone up', False, f'no phone in hand at {t:g} s'); return out
        b = phone['box']; cx, cy = (b['x0'] + b['x1']) / 2, (b['y0'] + b['y1']) / 2
        row('the phone up high at arm\'s length', cy <= face['y'] + SELFIE_LOW * face['h'] and abs(cx - face['x']) >= SELFIE_SIDE * tall,
            f'the phone {(face["y"] - cy) / face["h"] * 100:+.0f} % of the face height above the eye line (≥ -{SELFIE_LOW * 100:g} % — chibi arms are short: level with the eyes, not above the head), {abs(cx - face["x"]) / tall * 100:.0f} % of height off the face (≥ {SELFIE_SIDE * 100:g} %) at {t:g} s')
        row('the phone in the frame', in_frame(b, W, H) >= 0.95, f'{in_frame(b, W, H) * 100:.0f} % of the phone in the frame (least 95 %)')
        ft, fwho = shown[-1] if shown[-1][0] == c['times'][-1] else (None, None)
        if fwho is not None: row('the flash at the shot', any(g['kind'] == 29 for g in fwho.get('gadgets') or []), f'flash {"seen" if any(g["kind"] == 29 for g in fwho.get("gadgets") or []) else "NOT seen"} at {ft:g} s')
        if c.get('with'):
            frame = frames[1]
            mate = frame.get(c['with'])
            if not mate or not mate.get('face'): row(f'{c["with"]} in the shot', False, f'{c["with"]} is not in the frame at {t:g} s'); return out
            box = mate.get('body') or mate['face']
            near = abs((mate['gaze']['x'] if mate.get('gaze') else (box['x0'] + box['x1']) / 2) - face['x'])
            row(f'{c["with"]} in the shot beside them', in_frame(box, W, H) >= 0.9 and near <= 1.1 * tall,
                f'{in_frame(box, W, H) * 100:.0f} % of {c["with"]} in the frame (least 90 %), the two faces {near / tall * 100:.0f} % of height apart (≤ 110 %) at {t:g} s')
    else:
        t, who = shown[len(shown) // 2]
        # ĐỢT 138: đang BẾ con vật — hai tay ôm nó, không giơ: chỉ ngáp (miệng há to), con vật vẫn trong vòng tay.
        if who.get('cuddles'):
            held = any(a.get('carried') for t2, frame in zip(c['times'], frames) if t2 == t for a in frame.values())
            row('yawns with the pet still in the arms', (who.get('yawn') or 0) >= 0.6 and held, f'mouth {who.get("yawn") or 0:.2f} open (≥ 0.6), the pet {"still" if held else "NOT"} in the arms at {t:g} s')
            return out
        face = who['gaze']; top = face['y'] - face['h'] * STRETCH_UP
        high = [h for h in who['hands'] if h['y'] <= top]
        row('both arms up over the head', len(high) == 2, f'{len(high)} of {len(who["hands"])} hands above the line {STRETCH_UP * 100:g} % of the face height over its middle (the forehead) at {t:g} s')
    return out


def check_xray(folder, c, frames):
    """CHỈ PHIM (đợt 35): ở lúc được hỏi, điểm trên phim trong khung, bàn tay chỉ trong khung, hướng vai → bàn tay lệch hướng vai →
    điểm ≤ 12° và bàn tay cách điểm ≤ 25 % chiều cao người."""
    import math
    W, H = frame_size(folder)
    n = len(c['times']) // 2
    t, who = c['times'][n], frames[n].get(c['who'])
    what = f'{c["who"]} showXray — points at the spot on the film'
    spots = SPOTS.get(float(t)) or []
    if not who or not who.get('hands') or not spots: return [{'scene': folder, 'what': what, 'ok': None, 'note': 'not in the frame' if not who else 'no X-ray viewer drawn'}]
    best = None
    for hand in who['hands']:
        shoulder = next((p for p in who.get('shoulders') or [] if p['side'] == hand['side']), None)
        if not shoulder: continue
        for spot in spots:
            a = math.atan2(hand['y'] - shoulder['y'], hand['x'] - shoulder['x']); b = math.atan2(spot['y'] - shoulder['y'], spot['x'] - shoulder['x'])
            off = abs((math.degrees(a - b) + 180) % 360 - 180)
            far = math.hypot(hand['x'] - spot['x'], hand['y'] - spot['y']) / (who.get('tall') or 1)
            if best is None or off < best[0]: best = (off, far, hand, spot)
    if best is None: return [{'scene': folder, 'what': what, 'ok': None, 'note': 'no shoulder measured'}]
    off, far, hand, spot = best
    inside = 0 <= spot['x'] <= W and 0 <= spot['y'] <= H and (not hand.get('box') or in_frame(hand['box'], W, H) >= 0.95)
    return [{'scene': folder, 'what': what, 'ok': off <= POINT_AIM and far <= POINT_NEAR and inside,
             'note': f'the arm points {off:.1f}° off the spot (limit {POINT_AIM:g}°), the hand {far * 100:.1f} % of height from it (limit {POINT_NEAR * 100:g} %), '
                     + ('spot and hand in the frame' if inside else 'the spot or the hand is out of the frame') + f' at {t:g} s'}]


CARE_NEAR = 0.06      # đợt 35, lượt hai: ở MỌI mốc của dải `track`, HAI tay ≤ 6 % chiều cao người từ phần thấy được của con vật
APPEAR_NEAR = 0.05    # … đồ (loa, băng) hiện / dài thêm trên con vật: bàn tay gần nhất ≤ 5 % chiều cao từ khung của nó
HELD_BEFORE = 3       # … loa: thấy trong tay ở ≥ 3 mốc (0,3 s) trước khi chuyển sang con vật, và lúc chuyển thì vành ôm quanh đầu nó
FACE_TURN = 0.3       # chỉ phim xong: |huong| ≥ 0,3, về phía người nghe
CARE_FRONT = 0.4      # băng chân: mọi bàn tay ở ≥ 40 % trục đuôi → đầu của con vật (lượt ba — không gần đuôi)
CONE_NEAR = 0.5       # đeo loa: mọi bàn tay cách khung đầu ≤ 0,5 × bề ngang đầu (ở cổ, không phía đuôi — lượt ba)


def near_pet(hand, pet, frame):
    """Khoảng cách từ một bàn tay tới phần THẤY ĐƯỢC của con vật (lưới điểm đầu + thân), hay tới khung thân nếu không có."""
    seen = visible_points(pet, frame)
    if seen: return min(((hand['x'] - p['x']) ** 2 + (hand['y'] - p['y']) ** 2) ** 0.5 for p in seen)
    return gap(hand, pet['body']) if pet.get('body') else float('inf')


def check_care(folder, c, shots):
    """ĐEO ĐỒ CHO CON VẬT (đợt 35, lượt hai — Gemini: "băng tự hiện", "vòng tự bay lên đầu mèo, hai tay vẫn chắp ở bụng"):
    (1) ở mọi mốc của dải `track`, CẢ HAI bàn tay của người làm ≤ 6 % chiều cao từ con vật; (2) đồ hiện / dài thêm trên con vật chỉ
    khi một bàn tay ở sát nó (≤ 5 %); (3) loa: thấy trong tay ở ≥ 3 mốc trước khi chuyển, và ngay trước lúc chuyển vành trong tay
    ôm quanh đầu con vật (tâm đầu nằm trong khung vành)."""
    out, item = [], 'bandage' if c['kind'] == 'bandage' else 'cone'
    frame = lambda t: {a['name']: a for a in shots.get(float(t), [])}
    far = []
    for t in c['track']:
        f = frame(t); who, pet = f.get(c['who']), f.get(c['target'])
        if not who or not pet or len(who.get('hands') or []) < 2 or not who.get('tall'): continue
        # Băng: đo tới CHÍNH CHỖ BĂNG (khung băng trên chân, nới 4 % chiều cao) khi nó đã hiện — tay giữ ở bụng con chó vẫn "gần
        # con vật" mà không phải đang giữ chân (đợt 35, lượt hai).
        band = (pet.get('worn') or {}).get('bandage') if c['kind'] == 'bandage' else None
        worst = max(max(0, gap(h, band) - 0.04 * who['tall']) if band else near_pet(h, pet, f) for h in who['hands']) / who['tall']
        far.append((t, worst))
    if not far: out.append({'scene': folder, 'what': f'{c["who"]} {c["kind"]} {c["target"]} — both hands on it throughout', 'ok': None, 'note': 'not measured'})
    else:
        bad = [(t, d) for t, d in far if d > CARE_NEAR]; top = max(far, key=lambda x: x[1])
        out.append({'scene': folder, 'what': f'{c["who"]} {c["kind"]} {c["target"]} — both hands on it throughout ({len(far)} moments)', 'ok': not bad,
                    'note': f'the farther hand at most {top[1] * 100:.1f} % of height from {c["target"]} (at {top[0]:g} s; limit {CARE_NEAR * 100:g} %)' + (f'; {len(bad)} moments over' if bad else '')})
    # (1b) Lượt ba (Gemini 00:41: "tay chạm gần đuôi mèo"): ở mọi mốc `track`, mọi bàn tay ở PHÍA ĐẦU con vật — theo trục đuôi → đầu
    # của khung thân, bàn tay ở ≥ 40 % (0 = mép đuôi, 1 = mép đầu).
    toward = []
    for t in c['track']:
        f = frame(t); who, pet = f.get(c['who']), f.get(c['target'])
        parts = (pet or {}).get('parts') or {}
        if not who or not who.get('hands') or 'head' not in parts or not pet.get('body'): continue
        hb, bb = parts['head'], pet['body']
        head_right = (hb['x0'] + hb['x1']) / 2 > (bb['x0'] + bb['x1']) / 2
        tail, nose = (bb['x0'], bb['x1']) if head_right else (bb['x1'], bb['x0'])
        if c['kind'] == 'putCone':
            # Loa: bàn tay ở CỔ / ĐẦU — khoảng cách tới khung đầu ≤ nửa bề ngang đầu (mèo ngồi: đuôi vắt dài làm trục thân lệch hẳn).
            toward.append((t, max(gap(h, hb) for h in who['hands']) / ((hb['x1'] - hb['x0']) or 1)))
        else: toward.append((t, min((h['x'] - tail) / ((nose - tail) or 1) for h in who['hands'])))
    if toward and c['kind'] == 'putCone':
        far = max(toward, key=lambda r: r[1])
        out.append({'scene': folder, 'what': f'{c["who"]} {c["kind"]} {c["target"]} — hands at the neck, away from the tail', 'ok': far[1] <= CONE_NEAR,
                    'note': f'the farther hand {far[1] * 100:.0f} % of a head width from {c["target"]}\'s head (at {far[0]:g} s; limit {CONE_NEAR * 100:g} %)'})
    elif toward:
        low = min(toward, key=lambda r: r[1])
        out.append({'scene': folder, 'what': f'{c["who"]} {c["kind"]} {c["target"]} — hands at the head end, away from the tail', 'ok': low[1] >= CARE_FRONT,
                    'note': f'the hand nearest the tail at {low[1] * 100:.0f} % of the way from tail to head (at {low[0]:g} s; least {CARE_FRONT * 100:g} %)'})
    # (2) + (3): theo dải `appear` (mỗi 0,1 s suốt bước).
    prev, held, moved, unheld = None, 0, [], []
    for t in c.get('appear', []):
        f = frame(t); who, pet = f.get(c['who']), f.get(c['target'])
        if not who or not pet: prev = None; continue
        box = (pet.get('worn') or {}).get(item)
        size = (box['y1'] - box['y0']) * (box['x1'] - box['x0']) if box else 0
        ring = next((g for g in who.get('gadgets') or [] if g['kind'] == 9), None)
        if item == 'cone' and not box and ring: held += 1
        grew = box and (prev is None or size > prev[0] * 1.02 + 1)
        if grew and prev is not None:
            d = min(gap(h, box) for h in who['hands']) / (who.get('tall') or 1) if who.get('hands') else 1
            moved.append((t, d))
            if item == 'cone' and prev[0] == 0 and prev[1] is not None:
                r, face = prev[1]['box'], pet.get('face')
                if face: unheld.append((t, r['x0'] <= (face['x0'] + face['x1']) / 2 <= r['x1'] and r['y0'] <= (face['y0'] + face['y1']) / 2 <= r['y1']))
        prev = (size, ring)
    if moved:
        top = max(moved, key=lambda x: x[1])
        out.append({'scene': folder, 'what': f'{c["target"]}\'s {item} appears / grows only under a hand', 'ok': top[1] <= APPEAR_NEAR,
                    'note': f'{len(moved)} moments it appears or grows; the nearest hand at most {top[1] * 100:.1f} % of height from it (at {top[0]:g} s; limit {APPEAR_NEAR * 100:g} %)'})
    else: out.append({'scene': folder, 'what': f'{c["target"]}\'s {item} appears / grows only under a hand', 'ok': False, 'note': f'the {item} never appeared on {c["target"]} during the step'})
    if item == 'cone':
        around = unheld[0][1] if unheld else False
        out.append({'scene': folder, 'what': f'{c["who"]} holds the cone before it goes on {c["target"]}', 'ok': held >= HELD_BEFORE and around,
                    'note': f'the cone seen in the hand at {held} moments before it passes (least {HELD_BEFORE}); ' + ('just before, the cone in the hand rings the pet\'s head' if around else 'just before, the cone in the hand is NOT round the pet\'s head')})
    return out


HOLD_COVER = 0.3      # đợt 38 B, giữ con vật: tay người giữ che ≤ 30 % bàn tay người làm cùng lúc …
HEAD_COVER = 0.25     # … và ≤ 25 % MẶT con vật (giữa khung đầu: mắt, mũi)


def overlap(a, b):
    """Phần diện tích khung `a` bị khung `b` phủ (0…1)."""
    w = max(0, min(a['x1'], b['x1']) - max(a['x0'], b['x0'])); h = max(0, min(a['y1'], b['y1']) - max(a['y0'], b['y0']))
    return w * h / max(1e-6, (a['x1'] - a['x0']) * (a['y1'] - a['y0']))


def check_restrain(folder, c, shots):
    """GIỮ CON VẬT (đợt 38 B): ở mọi mốc của dải `track` (lúc giữ và vuốt dỗ) — (1) CẢ HAI bàn tay người giữ ≤ 6 % chiều cao từ phần thấy
    được của con vật; (2) tay người giữ không che tay người làm cùng lúc (`partner`: tiêm, khám — mỗi bàn tay của họ bị phủ ≤ 30 %);
    (3) tay người giữ không che mặt con vật (≤ 25 % phần giữa khung đầu: mắt, mũi)."""
    frame = lambda t: {a['name']: a for a in shots.get(float(t), [])}
    far, covered, head = [], [], []
    for t in c['track']:
        f = frame(t); who, pet = f.get(c['who']), f.get(c['target'])
        if not who or not pet or len(who.get('hands') or []) < 2 or not who.get('tall'): continue
        far.append((t, max(near_pet(h, pet, f) for h in who['hands']) / who['tall']))
        boxes = [h['box'] for h in who['hands'] if h.get('box')]
        mate = f.get(c.get('partner')) if c.get('partner') else None
        if mate and mate.get('hands'):
            covered.append((t, max((sum(overlap(h['box'], b) for b in boxes) for h in mate['hands'] if h.get('box')), default=0)))
        hb = ((pet.get('parts') or {}).get('head'))
        # MẶT con vật (mắt, mũi): giữa khung đầu — bỏ hai tai trên và cằm dưới (tay đỡ ngực ngay dưới cằm là đúng chỗ giữ, nhất là khi
        # nó cúi đầu xuống tay người giữ).
        if hb:
            w, h = hb['x1'] - hb['x0'], hb['y1'] - hb['y0']
            core = {'x0': hb['x0'] + 0.2 * w, 'x1': hb['x1'] - 0.2 * w, 'y0': hb['y0'] + 0.3 * h, 'y1': hb['y0'] + 0.72 * h}
            head.append((t, min(1, sum(overlap(core, b) for b in boxes))))
    out = []
    what = f'{c["who"]} restrains {c["target"]}'
    if not far: return [{'scene': folder, 'what': f'{what} — both hands on it throughout', 'ok': None, 'note': 'not measured'}]
    top = max(far, key=lambda x: x[1]); bad = [r for r in far if r[1] > CARE_NEAR]
    out.append({'scene': folder, 'what': f'{what} — both hands on it throughout ({len(far)} moments)', 'ok': not bad,
                'note': f'the farther hand at most {top[1] * 100:.1f} % of height from {c["target"]} (at {top[0]:g} s; limit {CARE_NEAR * 100:g} %)' + (f'; {len(bad)} moments over' if bad else '')})
    if covered:
        top = max(covered, key=lambda x: x[1])
        out.append({'scene': folder, 'what': f'{what} — {c["partner"]}\'s hands not covered', 'ok': top[1] <= HOLD_COVER,
                    'note': f'at most {top[1] * 100:.0f} % of a hand of {c["partner"]} under {c["who"]}\'s hands (at {top[0]:g} s; limit {HOLD_COVER * 100:g} %)'})
    if head:
        top = max(head, key=lambda x: x[1])
        out.append({'scene': folder, 'what': f'{what} — hands off its face', 'ok': top[1] <= HEAD_COVER,
                    'note': f'{c["who"]}\'s hands cover at most {top[1] * 100:.0f} % of {c["target"]}\'s face — eyes and nose, the middle of its head (at {top[0]:g} s; limit {HEAD_COVER * 100:g} %)'})
    return out


GLOVE_NEAR = 0.06     # đợt 38 B: găng hiện / mất trên một bàn tay chỉ khi bàn tay kia cách nó ≤ 6 % chiều cao người
FOAM_MIN = 0.12       # … bọt quanh mỗi bàn tay rộng ≥ 12 % chiều cao người lúc xoa (thấy được ở góc trung)


def check_prep(folder, c, shots):
    """RỬA TAY, ĐEO / THÁO GĂNG (đợt 38 B). Rửa tay: ở ba lúc xoa có BỌT (dụng cụ 14) quanh cả hai bàn tay, đủ to; vẩy xong thì hết bọt.
    Găng: ở mỗi mốc 0,1 s, bàn tay nào vừa thành có găng (đeo) / hết găng (tháo) thì bàn tay kia đang sát nó — găng không tự hiện; xong
    bước thì đủ hai găng (đeo) / không còn găng (tháo). Cả hai: hai bàn tay trong khung ở lúc được hỏi."""
    frame = lambda t: {a['name']: a for a in shots.get(float(t), [])}
    out, what = [], f'{c["who"]} {c["name"]}'
    out += check_gesture(folder, dict(c, name=c['name']), [frame(t) for t in c['times']])
    if c.get('gaze'): out += check_gaze_dir(folder, dict(c, kind=c['name']), shots)
    if c['name'] == 'washHands':
        rows = []
        for t in c['times']:
            who = frame(t).get(c['who'])
            if not who or not who.get('tall'): continue
            foam = [g for g in who.get('gadgets') or [] if g['kind'] == 14]
            rows.append((t, len(foam), min([(g['box']['x1'] - g['box']['x0']) / who['tall'] for g in foam], default=0)))
        if not rows: out.append({'scene': folder, 'what': f'{what} — foam round both hands', 'ok': None, 'note': 'not in the frame'})
        else:
            worst = min(rows, key=lambda r: (r[1], r[2]))
            out.append({'scene': folder, 'what': f'{what} — foam round both hands ({len(rows)} moments)', 'ok': all(r[1] == 2 and r[2] >= FOAM_MIN for r in rows),
                        'note': f'least: {worst[1]} hand{"" if worst[1] == 1 else "s"} with foam, {worst[2] * 100:.0f} % of height wide (at {worst[0]:g} s; both hands, ≥ {FOAM_MIN * 100:g} %)'})
        left = [t for t in c.get('after', []) if any(g['kind'] == 14 for g in (frame(t).get(c['who']) or {}).get('gadgets') or [])]
        out.append({'scene': folder, 'what': f'{what} — foam gone after shaking dry', 'ok': not left, 'note': f'foam still on the hands at {", ".join(f"{t:g}" for t in left)} s' if left else 'no foam once the hands are shaken dry'})
        return out
    on = c['name'] == 'putOnGloves'
    prev, changes, far = None, 0, []
    for t in c.get('samples', []):
        who = frame(t).get(c['who'])
        if not who or len(who.get('hands') or []) < 2 or not who.get('tall'): prev = None; continue
        now = set(who.get('gloves') or [])
        if prev is not None:
            for side in (now - prev) if on else (prev - now):
                hand = next(h for h in who['hands'] if h['side'] == side); other = next(h for h in who['hands'] if h['side'] != side)
                gap = max(0, ((hand['x'] - other['x']) ** 2 + (hand['y'] - other['y']) ** 2) ** 0.5 - 0.5 * max(hand['box']['x1'] - hand['box']['x0'], hand['box']['y1'] - hand['box']['y0'])) / who['tall']
                changes += 1; far.append((t, side, gap))
            if (prev - now) if on else (now - prev): far.append((t, 'wrong way', 1.0))
        prev = now
    if not changes: out.append({'scene': folder, 'what': f'{what} — each glove {"goes on" if on else "comes off"} under the other hand', 'ok': False, 'note': 'no glove changed during the step'})
    else:
        top = max(far, key=lambda r: r[2])
        out.append({'scene': folder, 'what': f'{what} — each glove {"goes on" if on else "comes off"} under the other hand ({changes} changes)', 'ok': top[2] <= GLOVE_NEAR,
                    'note': f'the other hand at most {top[2] * 100:.1f} % of height from the glove as it {"appears" if on else "goes"} (at {top[0]:g} s; limit {GLOVE_NEAR * 100:g} %)' if top[1] != 'wrong way' else f'a glove {"disappeared" if on else "appeared"} at {top[0]:g} s'})
    for t in c.get('after', []):
        who = frame(t).get(c['who'])
        if not who: continue
        have = sorted(who.get('gloves') or [])
        out.append({'scene': folder, 'what': f'{what} — {"both gloves on" if on else "no gloves left"} after the step', 'ok': have == (['L', 'R'] if on else []),
                    'note': f'gloves on {", ".join(have) or "no hand"} at {t:g} s'})
    return out


def check_gaze(folder, c, shots):
    """CHỈ PHIM XONG QUAY VỀ NGƯỜI NGHE (đợt 35, lượt hai — Gemini: "quay ra nhìn máy quay thay vì quay về phía bà"). Lượt ba: ở MỌI
    mốc của `after` (≥ 1 s: 0,9 s và 0,4 s trước khi bước xong, 0,3 s sau) — đầu / người quay về phía người nghe ≥ FACE_TURN, đo trên
    màn hình (`facing` đã trừ phần máy quay lệch)."""
    rows, what = [], f'{c["who"]} turns to {c["listener"]} after showXray, held'
    for t in c['after']:
        f = {a['name']: a for a in shots.get(float(t), [])}
        who, other = f.get(c['who']), f.get(c['listener'])
        if not who or who.get('facing') is None or not other: continue
        want = 1 if other['x'] > who['x'] else -1
        rows.append((t, who['facing'] * want))
    if not rows: return [{'scene': folder, 'what': what, 'ok': None, 'note': 'not both in the frame'}]
    least = min(rows, key=lambda r: r[1])
    return [{'scene': folder, 'what': what + f' ({len(rows)} moments)', 'ok': least[1] >= FACE_TURN and len(rows) >= 2,
             'note': f'turned toward {c["listener"]} by at least {least[1]:+.2f} (at {least[0]:g} s; want ≥ {FACE_TURN:g} at every moment, {rows[0][0]:g}–{rows[-1][0]:g} s)'}]


READ_TILT = 12        # đọc bệnh án: đầu nghiêng ≥ 12° …
READ_DOWN = 8         # … và hạ ≥ 8 đơn vị ở mọi mốc đọc (lượt ba — Gemini 1 khung / giây: "nhìn thẳng ra trước")
NOD_BEND = 12        # đợt 36: gật — đầu cúi ≥ 12° ở đáy
NOD_DEEP = 14         # gật: đáy hai lần gật hạ đầu ≥ 14; giữa hai lần và lúc ngẩng ≤ 4


def check_reading(folder, c, shots):
    """ĐỌC BỆNH ÁN (lượt ba): (1) đầu CÚI — nghiêng ≥ 12°, hạ ≥ 8 — ở cả bốn mốc của hai lúc đọc (trước, sau khi lật); (2) NGẨNG
    lên trước khi gật; (3) hai lần gật rõ (đáy ≥ 14, giữa ≤ 4). Gemini lượt hai: "nhìn thẳng ra trước", "không ngẩng lên, không gật"."""
    head = lambda t: (({a['name']: a for a in shots.get(float(t), [])}.get(c['who']) or {}).get('head'))
    rows = [(t, head(t)) for t in c['reading']]; rows = [(t, h) for t, h in rows if h]
    out = []
    if not rows: return [{'scene': folder, 'what': f'{c["who"]} reads the chart — head bent down', 'ok': None, 'note': 'not measured'}]
    least = min(rows, key=lambda r: abs(r[1]['tilt']))
    shallow = min(rows, key=lambda r: r[1]['down'])
    out.append({'scene': folder, 'what': f'{c["who"]} reads the chart — head bent down ({len(rows)} moments)', 'ok': abs(least[1]['tilt']) >= READ_TILT and shallow[1]['down'] >= READ_DOWN,
                'note': f'head tilted at least {abs(least[1]["tilt"]):.1f}° (at {least[0]:g} s; least {READ_TILT}°), lowered at least {shallow[1]["down"]:.1f} (at {shallow[0]:g} s; least {READ_DOWN})'})
    raised = [h for h in (head(t) for t in c.get('raised', [])) if h]
    nods = [head(t) for t in c.get('nods', [])]
    if raised and all(nods):
        up_ok = all(abs(h['tilt']) <= 3 and h['down'] <= 4 for h in raised)
        nod_ok = nods[0]['down'] >= NOD_DEEP and nods[2]['down'] >= NOD_DEEP and nods[1]['down'] <= 4
        # Đợt 36: ĐẦU CÚI THẬT ở đáy hai lần gật (`headPitch` × 32° ≥ NOD_BEND°), ngẩng ở giữa (Gemini: "ngẩng lên có, nhưng không gật").
        # Đợt 37: tính từ chỗ đầu đang nhìn người nghe (lúc vừa ngẩng) — người nghe thấp thì đầu đã cúi sẵn chừng ấy.
        base = max(0, raised[0].get('pitch', 0)) * 32
        bend = [h.get('pitch', 0) * 32 - base for h in nods]
        nod_ok = nod_ok and bend[0] >= NOD_BEND and bend[2] >= NOD_BEND and bend[1] <= NOD_BEND / 2
        out.append({'scene': folder, 'what': f'{c["who"]} looks up from the chart, then nods twice', 'ok': up_ok and nod_ok,
                    'note': f'raised: tilt {raised[0]["tilt"]:.1f}°, down {raised[0]["down"]:.1f}, head bent {base:.0f}° to the listener; nods: {nods[0]["down"]:.1f} / {nods[1]["down"]:.1f} / {nods[2]["down"]:.1f} (want ≥ {NOD_DEEP} / ≤ 4 / ≥ {NOD_DEEP}), head bent further {bend[0]:.0f}° / {bend[1]:.0f}° / {bend[2]:.0f}° (want ≥ {NOD_BEND}° / ≤ {NOD_BEND / 2:g}° / ≥ {NOD_BEND}°)'})
    else: out.append({'scene': folder, 'what': f'{c["who"]} looks up from the chart, then nods twice', 'ok': None, 'note': 'not measured'})
    return out


HEAD_SLIVER = (-3, 0.97)    # đợt 84: khung dọc — mẩu đầu người ló ở mép mà thân < 20 %: đợt 92 — tính theo px (trước: 3 % bề ngang đầu), cả NÉT VIỀN ~4 px vẽ ngoài khung hình học: mép đầu chưa ra ngoài mép khung quá 3 px
PERSON_CUT = (0.2, 0.8)    # người bị mép trái / phải khung CẮT DỞ: thấy 20…80 % bề ngang khung thân (đợt 35, lượt hai — Gemini: bác sĩ lẹm mép)


def check_people_framed(folder, moments, shots):
    """NGƯỜI TRONG KHUNG (đợt 35, lượt hai): ở mọi khoảnh khắc của moments.json, không người nào bị mép trái / phải cắt dở — thấy
    20…80 % bề ngang khung thân (ít hơn là ra ngoài khung, nhiều hơn là chỉ lẹm mép tay áo / khuỷu tay). Cảnh thử lượt một:
    bác sĩ 76 % ở góc mở đầu — Gemini thấy lẹm."""
    W, H = frame_size(folder)
    out, tall = [], H > W * 1.2
    for m in moments:
        if not isinstance(m.get('t'), (int, float)): continue
        cut = []
        for a in shots.get(float(m['t']), []):
            b = a.get('body')
            if not a.get('person') or not b or b['x1'] <= b['x0']: continue
            # Người làm NỀN trong góc cận riêng con vật (đợt 35 · s3: chó lăn ngửa, đuổi đuôi — góc cận được cắt người khác): đầu đã
            # ra ngoài mép trên thì người ấy không phải chủ thể của khung — không tính là "lẹm mép" (gộp đợt 35).
            if a.get('headBox') and a['headBox']['y1'] <= 0: continue
            if a['name'] in DOG_TARGETS and (str(m.get('what', '')).endswith(' ' + a['name']) or str(m.get('what', '')).endswith(' reacts')): continue      # đợt 40 A: người là ĐÍCH của dựa chân / kéo co / tha đồ chơi — góc cận con vật cắt họ ở mép (chân, bàn tay cầm dây vẫn trong khung)
            seen = (min(b['x1'], W) - max(b['x0'], 0)) / (b['x1'] - b['x0'])
            if PERSON_CUT[0] <= seen <= PERSON_CUT[1]: cut.append(f'{a["name"]} {seen * 100:.0f} % ({"left" if b["x0"] < 0 else "right"} edge)')
            elif tall and seen < PERSON_CUT[0] and (hb := a.get('headBox')) and hb['x1'] > hb['x0']:
                # Đợt 84: khung dọc — MẨU ĐẦU người ló ở mép (thân thấy < 20 %, đầu thấy tới 97 % — đợt 92: từ −3 px, xem HEAD_SLIVER): góc cận chó nhảy còn nửa cái tai, mái tóc của bé.
                hs = (min(hb['x1'], W) - max(hb['x0'], 0)) / (hb['x1'] - hb['x0'])
                if HEAD_SLIVER[0] < hs * (hb['x1'] - hb['x0']) and hs < HEAD_SLIVER[1]: cut.append(f'a piece of {a["name"]}\'s head peeks in at the {"left" if hb["x0"] < 0 else "right"} edge ({hs * 100:.0f} % of the head, {hs * (hb["x1"] - hb["x0"]):.0f} px — its outline draws ~4 px past that)')
        out.append({'scene': folder, 'what': f'people inside the frame at {m["t"]:g} s ({m.get("what", "")})', 'ok': not cut, 'note': '; '.join(cut) or 'nobody cut by the left / right edge'})
    return out


GAZE_RAY = 0.5        # đợt 36: tia nhìn (từ giữa mặt theo hướng đầu) đi qua đích trong ± 50 % chiều cao mặt …
GAZE_TURNED = 0.25    # … và đầu thật sự quay / cúi: |hướng đầu trên màn hình| ≥ 0,25 (≈ 15°) — trừ khi đích ở ngay trước mặt
GAZE_NEAR = 0.5       # đích cách giữa mặt dưới 0,5 chiều cao mặt: coi như trước mặt


def gaze_target(c, g, f, t):
    """Tâm đích nhìn (px) ở lúc `t`: dụng cụ trong tay, bìa hồ sơ, đầu một người, đầu con vật, điểm chỉ trên phim."""
    who = f.get(c['who']) or {}
    centre = lambda b: ((b['x0'] + b['x1']) / 2, (b['y0'] + b['y1']) / 2) if b else None
    if g['aim'] == 'gadget':
        box = next((x['box'] for x in who.get('gadgets') or [] if x['kind'] == g.get('gadget')), None); return centre(box)
    if g['aim'] == 'readout': return centre(who.get('readout'))
    if g['aim'] == 'clipboard':
        box = next((x['box'] for x in who.get('items') or [] if x['kind'] == 'clipboard'), None); return centre(box)
    other = f.get(g.get('on')) or {}
    if g['aim'] == 'person': return centre(other.get('headBox') or other.get('face'))
    if g['aim'] == 'pet': return centre((other.get('parts') or {}).get('head') or other.get('face'))
    if g['aim'] == 'spot':
        spots, gz = SPOTS.get(float(t)) or [], who.get('gaze')
        if not spots or not gz: return None
        p = min(spots, key=lambda q: (q['x'] - gz['x']) ** 2 + (q['y'] - gz['y']) ** 2); return (p['x'], p['y'])
    return None


def check_gaze_dir(folder, c, shots):
    """HƯỚNG ĐẦU TỚI ĐÍCH (đợt 36, `lookAt`): ở mỗi mốc, dựng tia từ giữa khuôn mặt theo hướng đầu trên màn hình — quay θ = hướng × 90°
    (thân + đầu, đã gồm phần bù góc máy), cúi φ = `headPitch` × LOOK_PITCH_DEG: (sin θ · cos φ, sin φ). Đạt khi đích ở phía trước tia,
    cách tia ≤ GAZE_RAY chiều cao mặt, và tia đủ dài (≥ GAZE_TURNED — đầu quay / cúi thật, không nhìn thẳng ra máy quay); đích ở ngay
    trước mặt (< GAZE_NEAR) thì chỉ cần cách mặt. Gemini đợt 35: "nhìn thẳng ra máy quay" khi chỉ con ngươi liếc."""
    import math
    out = []
    for g in c.get('gaze') or []:
        what, rows = f'{c["who"]} {c.get("name", c["kind"])} — head turned to {g["what"]}', []
        for t in g['times']:
            f = {a['name']: a for a in shots.get(float(t), [])}
            gz = (f.get(c['who']) or {}).get('gaze'); aim = gaze_target(c, g, f, t)
            if not gz or not aim or not gz['h']: continue
            th, ph = gz['yaw'] * math.pi / 2, gz['pitch'] * gz['pitchDeg'] * math.pi / 180
            vx, vy = math.sin(th) * math.cos(ph), math.sin(ph)
            ux, uy = (aim[0] - gz['x']) / gz['h'], (aim[1] - gz['y']) / gz['h']
            length, dist = math.hypot(vx, vy), math.hypot(ux, uy)
            if dist < GAZE_NEAR: off, ok = dist, True
            else:
                along = (ux * vx + uy * vy) / max(length, 1e-6)
                off = abs(ux * vy - uy * vx) / max(length, 1e-6) if along > 0 else dist
                ok = along > 0 and off <= GAZE_RAY and length >= GAZE_TURNED
            rows.append((t, off, length, ok, math.degrees(th), math.degrees(ph)))
        if not rows: out.append({'scene': folder, 'what': what, 'ok': None, 'note': 'not measured (no face or target in the frame)'}); continue
        worst = max(rows, key=lambda r: (not r[3], r[1]))
        out.append({'scene': folder, 'what': what + f' ({len(rows)} moments)', 'ok': all(r[3] for r in rows),
                    'note': f'ray from the face misses the target by at most {worst[1] * 100:.0f} % of the face height (at {worst[0]:g} s: head turned {worst[4]:+.0f}°, bent {worst[5]:+.0f}°, ray length {worst[2]:.2f}; limit {GAZE_RAY * 100:g} %, length ≥ {GAZE_TURNED:g})'})
    return out


# ĐỢT 38 A — cắt móng, nhỏ mắt, vệ sinh tai, quét chip (số đo từ `set.careProbe()` → `c38` của người và con vật).
TOOL_AT = 0.012       # dụng cụ (khung hình) cách bàn chân / khung đầu / phần thấy được của con vật ≤ 1,2 % chiều cao người
HOLD_AT = 0.02        # tay giữ (tay không cầm dụng cụ) cách bàn chân / khung đầu / lưng con vật ≤ 2 % chiều cao người
PAW_UP = 0.025        # chân trước nhấc cao hơn lúc đứng ≥ 2,5 % chiều cao người (thấy là "nhấc chân lên")
TOOL_SEEN = 0.05      # dụng cụ (cạnh dài) ≥ 5 % chiều cao khung ở lúc được hỏi — góc cận
DROP_SEEN = 0.012     # giọt thuốc ≥ 1,2 % chiều cao khung
BLINK = 0.9           # mắt con vật nhắm ≥ 90 % suốt 0,6 s sau khi giọt thuốc rơi vào
SHAKE_DEG = 10        # lắc đầu: xoay ≥ 10° mỗi bên, ≥ 4 lần đổi chiều
SWEEP = 0.02          # máy quét rà qua lại ≥ 2 % chiều cao người (bề ngang tâm máy giữa các mốc)
CARD_TEXT = 0.03      # mã chip: chữ cao ≥ 3 % chiều cao khung
CARD_OVER = 0.15      # thẻ che khung đầu con vật ≤ 15 %


def box_of(c):
    return {'x0': c['x'] - c['w'] / 2, 'x1': c['x'] + c['w'] / 2, 'y0': c['y'] - c['h'] / 2, 'y1': c['y'] + c['h'] / 2}


def box_gap(a, b):
    return (max(0, a['x0'] - b['x1'], b['x0'] - a['x1']) ** 2 + max(0, a['y0'] - b['y1'], b['y0'] - a['y1']) ** 2) ** 0.5


def check_care_tools(folder, c, shots, scales):
    """ĐỢT 38 A: dụng cụ ở đúng chỗ trên con vật, tay kia giữ nó, và cái thấy được của từng động tác — kìm khép / mở nhiều lần, chân nhấc
    lên rồi hạ; giọt thuốc đọng ở đầu vòi, rơi vào mắt, mắt nhắm; bông lau ở gốc tai, con vật lắc đầu khi đã buông tay; máy quét rà trên
    gáy, thẻ mã chip đọc được, không che đầu con vật."""
    name, who_n, pet_n = c['name'], c['who'], c['target']
    care = lambda t: scales.get(('care', float(t))) or {}
    person = lambda t: (care(t).get(who_n) or {}).get('c38') or {}
    pet = lambda t: (care(t).get(pet_n) or {}).get('c38') or {}
    frame = lambda t: {a['name']: a for a in shots.get(float(t), [])}
    H = lambda t: care(t).get('@H') or frame_size(folder)[1]
    tall = lambda t: (frame(t).get(who_n) or {}).get('tall') or 0
    what = lambda text: f'{who_n} {name} {pet_n} — {text}'
    out = []

    def holder_gap(t, target):
        """Tay KHÔNG cầm dụng cụ: cách `target` (khung) bao nhiêu chiều cao người."""
        a, side = frame(t).get(who_n), person(t).get('side')
        hands = [h for h in (a or {}).get('hands') or [] if h.get('box') and h.get('side') != side]
        if not hands or not tall(t) or not target: return None
        return min(box_gap(h['box'], target) for h in hands) / tall(t)

    def head_box(t): return ((frame(t).get(pet_n) or {}).get('parts') or {}).get('head')

    def tool_size(t):
        tool = person(t).get('tool')
        return max(tool['w'], tool['h']) / H(t) if tool else 0

    def row(text, ok, note): out.append({'scene': folder, 'what': what(text), 'ok': ok, 'note': note})

    mid = c['times'][len(c['times']) // 2]
    if name == 'clipNails':
        # (1) kìm tới bàn chân lúc khép, (2) khép ≥ 0,9 lúc cắt, mở ≤ 0,1 giữa hai lần, (3) chân nhấc suốt quãng cắt, tay đỡ dưới nó, hạ xuống sau.
        gaps, snips, opens = [], [], []
        for t in c['closed']:
            tool, paw = person(t).get('tool'), pet(t).get('paw')
            if tool and paw and tall(t): gaps.append((t, box_gap(box_of(tool), box_of(paw)) / tall(t)))
            snips.append(person(t).get('snip', 0))
        opens = [person(t).get('snip', 1) for t in c['open']]
        worst = max(gaps, key=lambda g: g[1]) if gaps else None
        row('the clipper at the paw', bool(worst) and worst[1] <= TOOL_AT and len(gaps) == len(c['closed']),
            f'the clipper is at most {worst[1] * 100:.1f} % of height from the paw at the {len(gaps)} cuts (at {worst[0]:g} s; limit {TOOL_AT * 100:g} %)' if worst else 'no clipper or paw at the cuts')
        row(f'the clipper closes and opens, {len(c["closed"])} cuts', min(snips) >= 0.9 and max(opens) <= 0.1 and len(snips) >= 2,
            f'closed {min(snips):.2f} at least at the cuts, open {max(opens):.2f} at most between them (want ≥ 0.9 / ≤ 0.1)')
        # Bàn chân so với ĐẦU con vật trong cùng khung (máy có thể cắt cảnh giữa lúc đứng và lúc nhấc), theo chiều cao đầu.
        rel = lambda t: (lambda paw, head: (paw['y'] - head['y']) / max(1, head['h']) if paw and head else None)(pet(t).get('paw'), pet(t).get('head'))
        rest = [rel(t) for t in c['down'] if rel(t) is not None]
        lifted, held = [], []
        for t in c['lifted']:
            paw, head, now = pet(t).get('paw'), pet(t).get('head'), rel(t)
            if now is None or not rest or not tall(t): continue
            lifted.append(((min(rest) - now) * head['h'] / tall(t), pet(t).get('lift', 0)))
            g = holder_gap(t, box_of(paw))
            if g is not None: held.append((t, g))
        low = min(lifted, key=lambda x: x[0]) if lifted else None
        down = [pet(t).get('lift', 1) for t in c['down']]
        row('the paw is held up while cut, put down after', bool(low) and low[0] >= PAW_UP and max(down) <= 0.01,
            (f'the paw at least {low[0] * 100:.1f} % of height above where it stands over {len(lifted)} moments (least {PAW_UP * 100:g} %); lifted {max(down):.2f} before and after' if low else 'paw not measured'))
        far = max(held, key=lambda x: x[1]) if held else None
        row('the other hand holds the paw', bool(far) and far[1] <= HOLD_AT,
            f'the holding hand is at most {far[1] * 100:.1f} % of height from the paw over {len(held)} moments (at {far[0]:g} s; limit {HOLD_AT * 100:g} %)' if far else 'not measured')
        size = tool_size(mid)
        row('the clipper big enough on screen', size >= TOOL_SEEN, f'the clipper is {size * 100:.1f} % of the frame height at {mid:g} s (least {TOOL_SEEN * 100:g} %)')
    elif name == 'eyeDrops':
        # (1) lọ ngay trên mắt (tâm lọ trong ±1,5 bề ngang mắt, đáy lọ trên mắt), (2) giọt đọng rồi rơi vào mắt, (3) cằm nâng, tay đỡ ở đầu, (4) mắt nhắm.
        def eye_near(t, x):
            eyes = [e for e in pet(t).get('eyes') or [] if e]
            return min(eyes, key=lambda e: abs(e['x'] - x)) if eyes else None
        above = []
        for t in c['times']:
            tool = person(t).get('tool')
            eye = tool and eye_near(t, tool['x'])
            if tool and eye: above.append((t, abs(tool['x'] - eye['x']) / max(1, eye['w']), (eye['y'] - (tool['y'] + tool['h'] / 2)) / max(1, eye['h'])))
        bad = [a for a in above if a[1] > 1.5 or a[2] < 0]
        row('the dropper right above the eye', len(above) == len(c['times']) and not bad,
            '; '.join(f'{a[0]:g} s: {a[1]:.1f} eye widths aside, {a[2]:.1f} eye heights above' for a in (bad or above[:1])) if above else 'no dropper or eye')
        hanging = [t for t in c['hanging'] if person(t).get('drop')]
        falls = [(t, person(t).get('drop')) for t in c['falling']]
        last = falls[-1][1] if falls and falls[-1][1] else None
        eye = last and eye_near(c['falling'][-1], last['x'])
        into = bool(eye) and abs(last['x'] - eye['x']) <= eye['w'] and last['y'] < eye['y'] + eye['h'] / 2
        gone = not person(c['hit'] + 0.05).get('drop')
        row('a drop hangs at the tip, then falls into the eye', len(hanging) >= 3 and all(f for _, f in falls) and into,
            f'drop seen at {len(hanging)} of {len(c["hanging"])} moments at the tip (least 3), falling at {sum(1 for _, f in falls if f)} of {len(falls)}; '
            + (f'last seen {abs(last["x"] - eye["x"]) / max(1, eye["w"]):.1f} eye widths aside, {(eye["y"] - last["y"]) / max(1, eye["h"]):.1f} eye heights above the eye' if eye else 'not over an eye') + ('' if gone else '; still there after it hit'))
        size = (last['h'] / H(c['falling'][-1])) if last else 0
        row('the drop and the dropper big enough on screen', size >= DROP_SEEN and tool_size(mid) >= TOOL_SEEN,
            f'drop {size * 100:.1f} % (least {DROP_SEEN * 100:g} %), dropper {tool_size(mid) * 100:.1f} % of the frame height (least {TOOL_SEEN * 100:g} %)')
        chin = [pet(t).get('chin', 0) for t in c['chin']]
        held = [g for g in (holder_gap(t, head_box(t)) for t in c['chin']) if g is not None]
        row('the chin held up by the other hand', min(chin) >= 0.95 and held and max(held) <= HOLD_AT,
            f'chin raised {min(chin):.2f} at least (want 1), the holding hand at most ' + (f'{max(held) * 100:.1f} %' if held else '—') + f' of height from the head (limit {HOLD_AT * 100:g} %)')
        blinks = [pet(t).get('blink', 0) for t in c['blink']]
        row('the eyes shut after the drop', min(blinks) >= BLINK, f'eyes shut {min(blinks):.2f} at least over {c["blink"][0]:g}–{c["blink"][-1]:g} s (least {BLINK:g})')
    elif name == 'cleanEars':
        spots, held = [], []
        for t in c['wipe']:
            tool, head = person(t).get('tool'), head_box(t)
            if not tool or not head or not tall(t): continue
            upper = tool['y'] <= head['y0'] + (head['y1'] - head['y0']) * 0.55
            spots.append((t, box_gap(box_of(tool), head) / tall(t), upper, tool['x'], tool['y']))
            g = holder_gap(t, head)
            if g is not None: held.append(g)
        bad = [x for x in spots if x[1] > TOOL_AT or not x[2]]
        move = (max(x[3] for x in spots) - min(x[3] for x in spots) + max(x[4] for x in spots) - min(x[4] for x in spots)) if spots else 0
        row('the cotton pad wipes at the ear', len(spots) == len(c['wipe']) and not bad and move >= 3,
            (f'pad on the upper half of the head at {len(spots) - len(bad)} of {len(c["wipe"])} moments, moving {move:.0f} px' + (f'; {bad[0][0]:g} s: {bad[0][1] * 100:.1f} % off the head' if bad else '')) if spots else 'no pad or head')
        row('the other hand holds the head', bool(held) and max(held) <= HOLD_AT, f'the holding hand at most {max(held) * 100:.1f} % of height from the head (limit {HOLD_AT * 100:g} %)' if held else 'not measured')
        turns = [pet(t).get('shake', 0) for t in c['shake']]
        flips = sum(1 for a, b in zip(turns, turns[1:]) if a * b < 0)
        # Tay đã BUÔNG: tâm mọi bàn tay cách tâm đầu con vật ≥ 0,7 chiều cao đầu (khung đầu rộng hơn hình — đo theo tâm).
        def off_head(t):
            head, hands = head_box(t), [h['box'] for h in (frame(t).get(who_n) or {}).get('hands') or [] if h.get('box')]
            if not head or not hands: return None
            hx, hy, hh = (head['x0'] + head['x1']) / 2, (head['y0'] + head['y1']) / 2, head['y1'] - head['y0']
            return min((((b['x0'] + b['x1']) / 2 - hx) ** 2 + ((b['y0'] + b['y1']) / 2 - hy) ** 2) ** 0.5 for b in hands) / max(1, hh)
        free = [g for g in (off_head(t) for t in c['free']) if g is not None]
        row('then it shakes its head, hands off', max(map(abs, turns)) >= SHAKE_DEG and flips >= 4 and bool(free) and min(free) >= 0.7,
            f'head turned up to {max(map(abs, turns)):.0f}°, {flips} changes of direction (least {SHAKE_DEG}°, 4)' + (f'; the hands {min(free):.2f} head heights from the middle of its head (least 0.7)' if free else ''))
    else:
        xs, near, held = [], [], []
        for t in c['scan']:
            tool, f = person(t).get('tool'), frame(t).get(pet_n) or {}
            parts = list((f.get('parts') or {}).values())
            if not tool or not parts or not tall(t): continue
            xs.append(tool['x'] / tall(t))
            near.append((t, min(box_gap(box_of(tool), b) for b in parts) / tall(t)))
            back = (f.get('parts') or {}).get('back')
            g = holder_gap(t, back)
            if g is not None: held.append(g)
        worst = max(near, key=lambda x: x[1]) if near else None
        sweep = (max(xs) - min(xs)) if xs else 0
        row('the scanner passes over the neck and shoulders', bool(worst) and worst[1] <= 0.03 and sweep >= SWEEP,
            f'the scanner at most {worst[1] * 100:.1f} % of height off the pet (limit 3 %), sweeping {sweep * 100:.1f} % of height (least {SWEEP * 100:g} %)' if worst else 'no scanner')
        row('the other hand on its back', bool(held) and max(held) <= HOLD_AT, f'the holding hand at most {max(held) * 100:.1f} % of height from its back (limit {HOLD_AT * 100:g} %)' if held else 'not measured')
        texts, over, big, inside, over_face = [], [], [], [], []
        W, Hf = frame_size(folder)
        for t in c['card']:
            p = person(t)
            texts.append(p.get('text'))
            card, text, head = p.get('card'), p.get('cardText'), head_box(t)
            face = (frame(t).get(who_n) or {}).get('headBox')
            if card and face:
                b, area = box_of(card), max(1, (face['x1'] - face['x0']) * (face['y1'] - face['y0']))
                over_face.append(max(0, min(b['x1'], face['x1']) - max(b['x0'], face['x0'])) * max(0, min(b['y1'], face['y1']) - max(b['y0'], face['y0'])) / area)
            if card and head:
                b, area = box_of(card), max(1, (head['x1'] - head['x0']) * (head['y1'] - head['y0']))
                over.append(max(0, min(b['x1'], head['x1']) - max(b['x0'], head['x0'])) * max(0, min(b['y1'], head['y1']) - max(b['y0'], head['y0'])) / area)
                inside.append(in_frame(b, W, Hf))
            if text: big.append(text['h'] / H(t))
        ok = all(x == c['id'] for x in texts) and big and min(big) >= CARD_TEXT and over and max(over) <= CARD_OVER and min(inside) >= 0.95 and max(over_face or [0]) <= CARD_OVER
        row('the chip number shown on a big card', bool(ok),
            f'"{c["id"]}" shown at {sum(1 for x in texts if x == c["id"])} of {len(texts)} moments; text ' + (f'{min(big) * 100:.1f} %' if big else '—') + f' of the frame height (least {CARD_TEXT * 100:g} %); covers '
            + (f'{max(over) * 100:.0f} %' if over else '—') + f' of {pet_n}\'s head and {max(over_face or [0]) * 100:.0f} % of {who_n}\'s face (limit {CARD_OVER * 100:g} % each); ' + (f'{min(inside) * 100:.0f} % in the frame' if inside else ''))
    return out


# ĐỢT 42 F — tắm, đánh răng, lau khô (số đo từ `set.careProbe()` → `c42` của người và con vật, `@tub42f` vành các chậu tắm).
ON_PET = 0.025    # bàn tay (khung) cách thân / đầu / khăn của con vật ≤ 2,5 % chiều cao người
SPRAY_HIT = 0.03  # cuối tia nước cách lưng con vật (mép trên khung thân) ≤ 3 % chiều cao người
OFF_PET = 0.02    # lúc con vật rũ nước: mọi bàn tay cách khung thân nó ≥ 2 % chiều cao người (đã buông, đã lùi ra)


def check_grooming(folder, c, shots, scales):
    """ĐỢT 42 F: tắm — tia nước rơi trên lưng, bọt nổi trên lưng khi hai tay xoa, xả sạch bọt, lông ướt, tai cụp, con vật trong chậu (đường cắt
    trùng vành chậu), rũ nước khi tay đã buông; đánh răng — đầu bàn chải ở miệng đang hé, chải qua lại, tay kia giữ mõm, liếm mép khi đã buông;
    lau khô — khăn trong tay rồi quấn quanh thân, hai tay chà trên khăn, lông khô bông lên, khăn về tay, con vật vui."""
    name, who_n, pet_n = c['name'], c['who'], c['target']
    care = lambda t: scales.get(('care', float(t))) or {}
    person = lambda t: (care(t).get(who_n) or {}).get('c42') or {}
    pet = lambda t: (care(t).get(pet_n) or {}).get('c42') or {}
    frame = lambda t: {a['name']: a for a in shots.get(float(t), [])}
    H = lambda t: care(t).get('@H') or frame_size(folder)[1]
    tall = lambda t: (frame(t).get(who_n) or {}).get('tall') or 0
    out = []

    def row(text, ok, note): out.append({'scene': folder, 'what': f'{who_n} {name} {pet_n} — {text}', 'ok': ok, 'note': note})

    def hands(t): return [h['box'] for h in (frame(t).get(who_n) or {}).get('hands') or [] if h.get('box')]

    def body(t):
        b = pet(t).get('body')
        return box_of(b) if b else None

    def hand_gaps(t, target):
        if not target or not tall(t): return []
        return [box_gap(h, target) / tall(t) for h in hands(t)]

    def tool_size(t):
        tool = person(t).get('tool')
        return max(tool['w'], tool['h']) / H(t) if tool else 0

    mid = c['times'][len(c['times']) // 2]
    if name == 'bathPet':
        hits = []
        for t in c['spray']:
            p, b = person(t), body(t)
            if not p.get('spray') or not p.get('sprayEnd') or not b or not tall(t) or p.get('sprayLevel', 0) < 0.5: hits.append((t, None)); continue
            end = p['sprayEnd']['y']           # cuối tia nước (theo trục vòi sen)
            inside = b['x0'] - 0.01 * tall(t) <= p['sprayEnd']['x'] <= b['x1'] + 0.01 * tall(t)
            hits.append((t, (max(0, b['y0'] - end, end - (b['y0'] + b['y1']) / 2) / tall(t)) if inside else 1))
        good = [h for h in hits if h[1] is not None and h[1] <= SPRAY_HIT]
        worst = max((h for h in hits if h[1] is not None), key=lambda h: h[1], default=None)
        row(f'the water spray lands on its back ({len(hits)} moments)', len(good) == len(hits) and len(hits) >= 4,
            f'spray seen at {sum(1 for h in hits if h[1] is not None)} of {len(hits)} moments, ending on the back at {len(good)}' + (f'; worst {worst[1] * 100:.1f} % of height off the back at {worst[0]:g} s (limit {SPRAY_HIT * 100:g} %)' if worst else ''))
        levels = [pet(t).get('foamLevel', 0) for t in c['foamUp']]
        foam_on = []
        for t in c['lather']:
            f, b = pet(t).get('foam'), body(t)
            if f and b: foam_on.append(box_of(f)['y1'] <= (b['y0'] + b['y1']) / 2 + 0.01 * tall(t) and box_of(f)['y0'] < b['y0'] + 0.01 * tall(t))
        row('foam builds up on its back', levels[0] < levels[-1] and levels[-1] >= 0.9 and foam_on and all(foam_on),
            f'foam {levels[0]:.2f} → {levels[-1]:.2f}; on the upper half of the body at {sum(foam_on)} of {len(c["lather"])} moments')
        far = []
        for t in c['lather']:
            g = hand_gaps(t, body(t))
            if len(g) >= 2: far.append((t, max(g), person(t).get('foamHands', 0)))
        worst = max(far, key=lambda x: x[1]) if far else None
        row('both hands lather on it, foam on the hands', bool(worst) and worst[1] <= ON_PET and all(x[2] == 2 for x in far) and len(far) == len(c['lather']),
            f'the farther hand at most {worst[1] * 100:.1f} % of height from the body over {len(far)} moments (limit {ON_PET * 100:g} %), foam on {min(x[2] for x in far)}–{max(x[2] for x in far)} hands' if worst else 'hands not measured')
        rinsed = [pet(t).get('foamLevel', 1) for t in c['rinsed']]
        wet = [pet(t).get('wet', 0) for t in c['wet']]
        row('rinsed: the foam is gone, the fur stays wet (darker)', max(rinsed) <= 0.05 and min(wet) >= 0.9, f'foam {max(rinsed):.2f} after rinsing; wet {min(wet):.2f} at least after the spray until the shake (want ≥ 0.9)')
        ears = [pet(t).get('ears', 0) for t in c['lather']]
        row('unhappy while bathed: ears back', max(ears) <= -0.5, f'ears at most {max(ears):+.2f} while lathered (want ≤ −0.5; 0 = rest)')
        tubs = []
        for t in c['rimAt']:
            rim, b, lips = pet(t).get('rim'), body(t), care(t).get('@tub42f') or []
            if not rim or not b or not lips: tubs.append((t, None)); continue
            lip = min((box_of(l) for l in lips), key=lambda l: abs((l['x0'] + l['x1']) / 2 - rim['x']))
            off = max(0, lip['y0'] - 2 - rim['y'], rim['y'] - lip['y1'] - 2) / max(1, tall(t))
            tubs.append((t, off if lip['x0'] <= (b['x0'] + b['x1']) / 2 <= lip['x1'] else 1))
        bad = [x for x in tubs if x[1] is None or x[1] > 0.005]
        row('it stands inside the tub, the rim in front of its legs', not bad, ('; '.join(f'{x[0]:g} s: ' + ('no tub or rim' if x[1] is None else f'cut {x[1] * 100:.1f} % of height off the rim, or outside the tub') for x in bad))
            or f'the pet is cut at the tub\'s front rim and centred in the tub at {len(tubs)} moments')
        shaken = [pet(t).get('nuoc', 0) for t in c['shake']]
        free = [min(g) for g in (hand_gaps(t, body(t)) for t in c['free']) if g]
        row('it shakes off water after the person steps back', max(shaken) >= 0.3 and bool(free) and min(free) >= OFF_PET,
            f'droplets {max(shaken):.2f} (least 0.3)' + (f'; the nearest hand {min(free) * 100:.1f} % of height from its body (least {OFF_PET * 100:g} %)' if free else '; hands not measured'))
    elif name == 'brushTeeth':
        at, xs = [], []
        for t in c['brush']:
            p, q = person(t), pet(t)
            head, mouth = p.get('head'), q.get('mouth')
            if not head or not mouth or not tall(t): at.append((t, None, 0)); continue
            at.append((t, box_gap(box_of(head), box_of(mouth)) / tall(t), q.get('gape', 0))); xs.append((head['x'] - mouth['x']) / tall(t))      # so với môi: không đổi theo cỡ cảnh
        seen = [a for a in at if a[1] is not None]
        worst = max(seen, key=lambda a: a[1]) if seen else None
        jaws = [(care(t).get(pet_n) or {}).get('jawRatio', 0) for t in c['brush']]
        row('the toothbrush at the mouth, the mouth open', len(seen) == len(at) and worst[1] <= 0.02 and min(a[2] for a in seen) >= 0.35,
            (f'brush head at most {worst[1] * 100:.1f} % of height from the lips (limit 2 %), mouth opened {min(a[2] for a in seen):.2f} (least 0.35), jaw {min(jaws) * 100:.0f}–{max(jaws) * 100:.0f} % of the skull' if worst else 'no brush or mouth'))
        turns = sum(1 for a, b, d in zip(xs, xs[1:], xs[2:]) if (b - a) * (d - b) < 0)
        row('short brushing strokes', len(xs) >= 4 and max(xs) - min(xs) >= 0.006 and turns >= 3, f'the brush moves {(max(xs) - min(xs)) * 100 if xs else 0:.1f} % of height across the teeth, {turns} changes of direction (least 0.6 %, 3)')
        held = []
        for t in c['brush']:
            h, head = person(t).get('head'), ((frame(t).get(pet_n) or {}).get('parts') or {}).get('head')
            g = [box_gap(b, head) / tall(t) for b in hands(t)] if head and tall(t) else []
            if len(g) >= 2: held.append(max(g))
        row('the other hand holds the muzzle', bool(held) and max(held) <= ON_PET, f'both hands at most {max(held) * 100:.1f} % of height from its head (limit {ON_PET * 100:g} %)' if held else 'not measured')
        licks = [pet(t).get('lick', 0) for t in c['lick']]
        free = []
        for t in c['free']:
            head = ((frame(t).get(pet_n) or {}).get('parts') or {}).get('head')
            if head and hands(t): free.append(min(box_gap(b, head) for b in hands(t)) / max(1, tall(t)))
        row('then it licks its lips, hands off', max(licks) >= 0.9 and bool(free) and min(free) >= OFF_PET, f'tongue out {max(licks):.2f}' + (f', the nearest hand {min(free) * 100:.1f} % of height from its head (least {OFF_PET * 100:g} %)' if free else ''))
    else:
        carried = [person(t).get('kind') == 42 for t in c['carry']]
        wrapped, rubbed, xs = [], [], []
        for t in c['rub']:
            q, b = pet(t), body(t)
            tw = q.get('towel')
            if not tw or not b: wrapped.append(False); continue
            tb = box_of(tw)
            wrapped.append(tb['x0'] <= (b['x0'] + b['x1']) / 2 <= tb['x1'] and person(t).get('kind') != 42)
            g = hand_gaps(t, tb)
            if len(g) >= 2: rubbed.append(max(g))
            xs.append(q.get('rub', 0))
        row('the towel comes in the hand, then wraps round it', all(carried) and wrapped and all(wrapped), f'towel in the hand at {sum(carried)} of {len(carried)} moments before, round its body at {sum(wrapped)} of {len(wrapped)} moments while rubbed')
        row('both hands rub on the towel, the towel moves', bool(rubbed) and max(rubbed) <= ON_PET and max(xs) - min(xs) >= 1.2,
            f'the farther hand at most {max(rubbed) * 100:.1f} % of height from the towel (limit {ON_PET * 100:g} %), towel shifts {min(xs):+.2f}…{max(xs):+.2f}' if rubbed else 'not measured')
        first, last = pet(c['rub'][0]), pet(c['after'][-1])
        fl, b = last.get('fluff'), body(c['after'][-1])
        puffed = bool(fl and b) and box_of(fl)['y0'] < b['y0'] - 1
        row('the fur goes from wet to fluffy', first.get('dry', 1) <= 0.3 and last.get('dry', 0) >= 0.95 and last.get('wet', 1) <= 0.05 and puffed,
            f'dry {first.get("dry", 0):.2f} → {last.get("dry", 0):.2f}, wet {first.get("wet", 0):.2f} → {last.get("wet", 0):.2f}, ' + ('a puffed outline above the body' if puffed else 'NO puffed outline'))
        back = [pet(t).get('towel') is None for t in c['after']]
        row('the towel goes back to the hand', all(back) and person(c['after'][0]).get('kind') == 42, f'towel off the pet at {sum(back)} of {len(back)} moments, in the hand at {c["after"][0]:g} s: {person(c["after"][0]).get("kind") == 42}')
        moods = [pet(t).get('mood', 0) for t in c['happy']]
        row('it looks happy after', min(moods) >= 0.8, f'mood {min(moods):+.2f} at least (want ≥ 0.8)')
    when = c['carry'][-1] if name == 'towelDry' else c['times'][0]
    size = tool_size(when)
    row('the tool big enough on screen', size >= TOOL_SEEN, f'the {"shower head" if name == "bathPet" else "toothbrush" if name == "brushTeeth" else "towel"} is {size * 100:.1f} % of the frame height at {when:g} s (least {TOOL_SEEN * 100:g} %)')
    return out


# ĐỢT 49 B — sấy lông, tỉa lông (số đo từ `set.careProbe()` → `c49b` của người và con vật; tâm trạng con vật ở `c42`).
AIR_HIT = 0.035   # cuối luồng gió cách lưng con vật (mép trên khung thân … giữa thân) ≤ 3,5 % chiều cao người
TIP_ON = 0.03     # mũi kéo / lưỡi tông-đơ cách khung thân con vật ≤ 3 % chiều cao người
FACE_COVER = 0.3  # một bàn tay / dụng cụ che ≥ 30 % khung đầu con vật là "che mặt" — cho phép ở ≤ 25 % các lúc đo


def check_groom49b(folder, c, shots, scales):
    """ĐỢT 49 B: sấy — luồng gió từ vòi sấy tới lưng con vật, lông gợn / rạp theo gió, tai rạp và mắt nheo, tay kia vò lông, lông khô bông, vui; tỉa —
    mũi kéo / lưỡi tông-đơ ở lông, kéo mở khép nhiều nhát / tông-đơ rung, túm lông dài trước khi tỉa, túm lông rụng từ lưng xuống mặt đứng, lưng gọn
    sau đó, tay kia giữ, con vật bình thản. Cả hai: không bàn tay / dụng cụ nào che mặt nó lâu, dụng cụ đủ lớn trên khung."""
    name, who_n, pet_n = c['name'], c['who'], c['target']
    care = lambda t: scales.get(('care', float(t))) or {}
    person = lambda t: (care(t).get(who_n) or {}).get('c49b') or {}
    pet = lambda t: (care(t).get(pet_n) or {}).get('c49b') or {}
    mood = lambda t: ((care(t).get(pet_n) or {}).get('c42') or {}).get('mood', 0)
    frame = lambda t: {a['name']: a for a in shots.get(float(t), [])}
    H = lambda t: care(t).get('@H') or frame_size(folder)[1]
    tall = lambda t: (frame(t).get(who_n) or {}).get('tall') or 0
    out = []

    def row(text, ok, note): out.append({'scene': folder, 'what': f'{who_n} {name} {pet_n} — {text}', 'ok': ok, 'note': note})

    def hands(t): return [h['box'] for h in (frame(t).get(who_n) or {}).get('hands') or [] if h.get('box')]

    def body(t):
        b = pet(t).get('body')
        return box_of(b) if b else None

    def point_gap(p, b): return (max(0, b['x0'] - p['x'], p['x'] - b['x1']) ** 2 + max(0, b['y0'] - p['y'], p['y'] - b['y1']) ** 2) ** 0.5

    def overlap(a, b): return max(0, min(a['x1'], b['x1']) - max(a['x0'], b['x0'])) * max(0, min(a['y1'], b['y1']) - max(a['y0'], b['y0']))

    def covered(t):
        # MẶT con vật: hai mắt và miệng (`c38` / `c42` của nó), nới ra 35 % khoảng hai mắt. Bàn tay: ô vuông 6 % chiều cao người quanh tâm bàn tay (khung
        # bàn tay của máy đo gồm cả dụng cụ cầm trong tay). Dụng cụ: phần đặc (máy sấy: tay cầm + vòi; luồng gió trong mờ, ống gió mảnh không tính).
        q, head = care(t).get(pet_n) or {}, pet(t).get('head')
        eyes = [e for e in ((q.get('c38') or {}).get('eyes') or []) if e]
        mouth = (q.get('c42') or {}).get('mouth')
        if not head or not eyes or not mouth or not tall(t): return None
        pad = max(0.35 * (abs(eyes[0]['x'] - eyes[-1]['x']) if len(eyes) > 1 else 0), 0.05 * head['w'])      # mắt, mũi, miệng — không tính sau đầu, tai
        xs = [e['x'] for e in eyes] + [mouth['x']]; ys = [e['y'] for e in eyes] + [mouth['y']]
        fb = {'x0': min(xs) - pad, 'x1': max(xs) + pad, 'y0': min(ys) - pad, 'y1': max(ys) + pad}
        area = max(1, (fb['x1'] - fb['x0']) * (fb['y1'] - fb['y0']))
        r = 0.03 * tall(t)
        boxes = [{'x0': h['x'] - r, 'x1': h['x'] + r, 'y0': h['y'] - r, 'y1': h['y'] + r} for h in (frame(t).get(who_n) or {}).get('hands') or [] if 'x' in h]
        tip, grip = person(t).get('tip'), next((h for h in (frame(t).get(who_n) or {}).get('hands') or [] if h.get('side') == person(t).get('side') and 'x' in h), None)
        if tip and grip:          # kéo / tông-đơ chéo: khung chữ nhật của nó rộng hơn hình nhiều — lấy dọc trục bàn tay → mũi
            boxes += [{'x0': grip['x'] + (tip['x'] - grip['x']) * f - r / 2, 'x1': grip['x'] + (tip['x'] - grip['x']) * f + r / 2,
                       'y0': grip['y'] + (tip['y'] - grip['y']) * f - r / 2, 'y1': grip['y'] + (tip['y'] - grip['y']) * f + r / 2} for f in (0.25, 0.5, 0.75, 1.0)]
        else:
            tool = person(t).get('solid') or person(t).get('tool')
            if tool: boxes.append(box_of(tool))
        return max([overlap(b, fb) / area for b in boxes] or [0])

    work = c['air'] if name == 'blowDry' else c['cut']
    if name == 'blowDry':
        hits = []
        for t in c['air']:
            p, b = person(t), body(t)
            if not p.get('air') or not p.get('airEnd') or not b or not tall(t) or p.get('airLevel', 0) < 0.5: hits.append((t, None)); continue
            e = p['airEnd']
            inside = b['x0'] - 0.01 * tall(t) <= e['x'] <= b['x1'] + 0.01 * tall(t)
            hits.append((t, max(0, b['y0'] - e['y'], e['y'] - (b['y0'] + b['y1']) / 2) / tall(t) if inside else 1))
        seen = [h for h in hits if h[1] is not None]
        good = [h for h in seen if h[1] <= AIR_HIT]
        worst = max(seen, key=lambda h: h[1], default=None)
        row(f'the airflow from the dryer reaches its coat ({len(hits)} moments)', len(hits) >= 4 and len(good) >= 0.85 * len(hits),
            f'air seen at {len(seen)} of {len(hits)} moments, ending on the back at {len(good)}' + (f'; worst {worst[1] * 100:.1f} % of height off the back at {worst[0]:g} s (limit {AIR_HIT * 100:g} %)' if worst else ''))
        tufts = [pet(t).get('tufts', 0) for t in c['air']]
        leans = [pet(t).get('lean', 0) for t in c['ripple']]
        row('the fur is blown about in the airflow', min(tufts) >= 4 and max(leans) - min(leans) >= 0.12 and min(leans) < -0.4,
            f'{min(tufts)}–{max(tufts)} tufts standing up on the coat; tuft lean {min(leans):+.2f}…{max(leans):+.2f} rad (want a swing ≥ 0.12, leaning back with the air)')
        ears = [pet(t).get('ears', 0) for t in c['air']]; eyes = [pet(t).get('eyes', 0) for t in c['air']]
        row('ears flutter back, eyes squint in the air', max(ears) <= -0.4 and min(eyes) >= 0.45, f'ears at most {max(ears):+.2f} (want ≤ −0.4), eyes shut at least {min(eyes):.2f} (want ≥ 0.45)')
        on = []
        for t in c['air']:
            b = body(t)
            if b and tall(t) and hands(t): on.append(min(box_gap(h, b) for h in hands(t)) / tall(t))
        row('the other hand fluffs the fur', bool(on) and sum(1 for g in on if g <= ON_PET) >= 0.8 * len(on), f'a hand on the coat at {sum(1 for g in on if g <= ON_PET)} of {len(on)} moments (within {ON_PET * 100:g} % of height)' if on else 'hands not measured')
        first, last = pet(c['before'][0]), pet(c['after'][-1])
        fl, b = last.get('fluff'), body(c['after'][-1])
        puffed = bool(fl and b) and box_of(fl)['y0'] < b['y0'] - 1
        row('the coat dries and turns fluffy', last.get('dry', 0) >= 0.95 and last.get('wet', 1) <= 0.05 and puffed,
            f'dry {first.get("dry", 0):.2f} → {last.get("dry", 0):.2f}, wet {first.get("wet", 0):.2f} → {last.get("wet", 0):.2f}, ' + ('a puffed outline above the body' if puffed else 'NO puffed outline'))
        moods = [mood(t) for t in c['happy']]
        row('it looks happy after', min(moods) >= 0.8, f'mood {min(moods):+.2f} at least (want ≥ 0.8)')
    else:
        tips = []
        for t in c['cut']:
            p, b, coat = person(t), body(t), pet(t).get('coat')
            if b and coat:                  # lông dài dựng trên lưng (chưa tỉa) cũng là lông
                cb = box_of(coat); b = {'x0': min(b['x0'], cb['x0']), 'x1': max(b['x1'], cb['x1']), 'y0': min(b['y0'], cb['y0']), 'y1': max(b['y1'], cb['y1'])}
            if not p.get('tip') or not b or not tall(t): tips.append((t, None)); continue
            tips.append((t, point_gap(p['tip'], b) / tall(t)))
        seen = [x for x in tips if x[1] is not None]
        good = [x for x in seen if x[1] <= TIP_ON]
        worst = max(seen, key=lambda x: x[1], default=None)
        what = 'scissors' if c.get('trimTool') != 'clipper' else 'clipper'
        row(f'the {what} at its coat ({len(tips)} moments)', len(good) >= 0.85 * len(tips) and len(tips) >= 4,
            f'tool tip within {TIP_ON * 100:g} % of height of its body (and long coat) at {len(good)} of {len(tips)} moments' + (f'; worst {worst[1] * 100:.1f} % at {worst[0]:g} s' if worst else ''))
        if what == 'scissors':
            snips = [person(t).get('snip', 0) for t in c['cut']]
            turns = sum(1 for a, b2, d in zip(snips, snips[1:], snips[2:]) if (b2 - a) * (d - b2) < 0)
            row('the scissors snip open and shut', max(snips) >= 0.6 and min(snips) <= 0.25 and turns >= 4, f'blades open {min(snips):.2f}…{max(snips):.2f}, {turns} changes (want ≥ 4)')
        else:
            buzz = [person(t).get('buzz', 0) for t in c['cut']]
            row('the clipper runs (buzz lines)', min(buzz) >= 0.9, f'buzz {min(buzz):.2f} at least while clipping (want ≥ 0.9)')
        before = pet(c['shag'][0])
        falls = [(t, pet(t)) for t in c['fall']]
        n_fall = sum(1 for _, q in falls if q.get('falling', 0) > 0)
        high = any(q.get('fallHigh') and body(t) and q['fallHigh']['y'] < (body(t)['y0'] + body(t)['y1']) / 2 for t, q in falls)
        low = any(q.get('fallLow') and body(t) and q['fallLow']['y'] > body(t)['y1'] - 0.15 * (body(t)['y1'] - body(t)['y0']) for t, q in falls)
        row('long tufts on the coat, tufts fall from it as it is trimmed', before.get('tufts', 0) >= 8 and n_fall >= 0.4 * len(falls) and high and low,
            f'{before.get("tufts", 0)} long tufts before; tufts falling at {n_fall} of {len(falls)} moments, ' + ('from the coat' if high else 'NOT from the coat') + ', ' + ('down to its feet' if low else 'NOT down to its feet'))
        after, neat = pet(c['after'][-1]), pet((c.get('neat') or c['after'])[0])          # viền lông so ở cùng dáng đứng (con vật ngồi lại sau đó)
        fa, fb = neat.get('fluff'), before.get('fluff')
        slimmer = not (fa and fb) or fa['h'] < fb['h'] - 0.5
        row('the coat ends neater', after.get('tufts', 1) == 0 and neat.get('tufts', 1) == 0 and after.get('trim', 0) >= 0.99 and after.get('falling', 1) == 0 and slimmer,
            f'{before.get("tufts", 0)} → {after.get("tufts", 0)} long tufts, trimmed {after.get("trim", 0):.2f}, {after.get("falling", 0)} tufts still falling' + (f', fluffy outline {fb["h"]:.1f} → {fa["h"]:.1f} px tall' if fa and fb else ''))
        held = []
        for t in c['cut']:
            b = body(t)
            g = sorted(box_gap(h, b) / tall(t) for h in hands(t)) if b and tall(t) else []
            if len(g) >= 2: held.append(g[1])
        row('the other hand steadies it', bool(held) and sum(1 for g in held if g <= ON_PET) >= 0.8 * len(held), f'both hands on it at {sum(1 for g in held if g <= ON_PET)} of {len(held)} moments (within {ON_PET * 100:g} % of height)' if held else 'hands not measured')
        moods = [mood(t) for t in c['cut']]
        row('it stays calm', min(moods) >= 0, f'mood {min(moods):+.2f} at least while trimmed (want ≥ 0)')
    cov = [x for x in (covered(t) for t in work) if x is not None]
    row('nothing covers its face for long', bool(cov) and sum(1 for x in cov if x >= FACE_COVER) <= 0.25 * len(cov), f'a hand or the tool covers ≥ {FACE_COVER * 100:g} % of its face at {sum(1 for x in cov if x >= FACE_COVER)} of {len(cov)} moments (at most 25 %; most {max(cov) * 100:.0f} %)' if cov else 'head not measured')
    when = c['times'][0]
    tool = person(when).get('tool')
    size = max(tool['w'], tool['h']) / H(when) if tool else 0
    row('the tool big enough on screen', size >= TOOL_SEEN, f'the {"dryer" if name == "blowDry" else c.get("trimTool") or "scissors"} is {size * 100:.1f} % of the frame height at {when:g} s (least {TOOL_SEEN * 100:g} %)')
    return out


PAIR_HANDS = 0.04     # đợt 38 C — đập tay / đưa túi: hai lòng bàn tay cách nhau ≤ 4 % chiều cao người thấp hơn ở MỌI lúc đo
PAIR_ON = 0.06        # vỗ vai: lòng bàn tay cách điểm vai gần của người kia ≤ 6 %; thì thầm: miệng cách đầu người nghe ≤ 6 %
PAIR_HEADS = 0.04     # ôm: hai cái đầu cách nhau ≤ 4 % (kề nhau)
PAIR_JUMP = 0.03      # đưa túi: túi dời ≤ 3 % chiều cao giữa hai khung liền nhau (sang tay, không nhảy)


def check_pair(folder, c, shots, scales):
    """HAI NGƯỜI VỚI NHAU (đợt 38 C), đo ở mọi lúc trong `times`, không một lúc:
      • đập tay — hai lòng bàn tay chạm nhau (≤ PAIR_HANDS), trên vai người thấp hơn (giơ tay, không phải bắt tay);
      • ôm — cả hai bàn tay của MỖI người nằm trong bề ngang thân người kia, ngang thân (vai … hông), hai đầu kề nhau;
      • vỗ vai — bàn tay gần nhất trên vai gần của người kia (≤ PAIR_ON);
      • thì thầm — miệng người nói sát đầu người nghe (≤ PAIR_ON), một bàn tay khum cạnh miệng (≤ 8 %);
      • đưa túi — trước lúc sang tay túi trong tay người đưa, sau đó trong tay người nhận, lúc nào cũng ĐÚNG MỘT túi, hai người cùng có
        tay trên túi lúc trao, túi không nhảy giữa hai khung (`samples`, mỗi 1/30 s)."""
    name, who, other = c['name'], c['who'], c['target']
    what = f'{who} {name} {other}'
    frames = [(t, {a['name']: a for a in shots.get(float(t), [])}) for t in c['times']]
    dist = lambda p, q: ((p['x'] - q['x']) ** 2 + (p['y'] - q['y']) ** 2) ** 0.5
    rows, out = [], []
    for t, f in frames:
        a, b = f.get(who), f.get(other)
        if not a or not b or not a.get('tall') or not b.get('tall'): continue
        tall = min(a['tall'], b['tall'])
        if name == 'highFive':
            if not a['hands'] or not b['hands']: continue
            h, g = min(((h, g) for h in a['hands'] for g in b['hands']), key=lambda pair: dist(*pair))
            low = max([s['y'] for s in (a.get('shoulders') or [])] + [s['y'] for s in (b.get('shoulders') or [])] or [h['y']])
            # Giơ tay: trên đường vai THẤP hơn (đứa bé chibi tay ngắn hơn bán kính đầu — chỉ giơ tới ngang vai nó), dung sai 3 %.
            raised = max(h['y'], g['y']) < low + 0.03 * tall
            rows.append((t, dist(h, g) / tall, raised and dist(h, g) / tall <= PAIR_HANDS, f'palms {dist(h, g) / tall * 100:.1f} %' + ('' if raised else ', hands below the shoulders')))
        elif name == 'hug':
            worst, why = 0, ''
            for p, q in ((a, b), (b, a)):
                body, head = q.get('body'), q.get('headBox')
                if not body or not head or len(p.get('hands') or []) < 2: worst, why = 1, 'not measured'; continue
                x0, x1 = body['x0'] - 0.03 * tall, body['x1'] + 0.03 * tall
                # Đợt 44 A: đáy đầu = đáy KHUÔN MẶT (`gaze`), không đáy khung đầu — tóc dài (`owner_woman`) buông quá vai làm khung đầu
                # dài xuống ngực, bàn tay ôm ngang bả vai (trên lớp tóc ấy) bị tính là "trên đầu".
                chin = q['gaze']['y'] + q['gaze']['h'] / 2 if q.get('gaze') else head['y1']
                top, bottom = min(head['y1'], chin) - 0.06 * tall, body['y0'] + (body['y1'] - body['y0']) * 0.7
                for hand in p['hands']:
                    off = max(0, x0 - hand['x'], hand['x'] - x1, top - hand['y'], hand['y'] - bottom) / tall
                    if off > worst: worst, why = off, f'{p["name"]}\'s {hand["side"]} hand {off * 100:.1f} % outside {q["name"]}\'s body'
            ha, hb = a.get('headBox'), b.get('headBox')
            heads = max(0, ha['x0'] - hb['x1'], hb['x0'] - ha['x1'], ha['y0'] - hb['y1'], hb['y0'] - ha['y1']) / tall if ha and hb else 1
            rows.append((t, max(worst, heads - PAIR_HEADS + 0.0), worst <= 0.0 and heads <= PAIR_HEADS, (why or 'all four hands on the other\'s body') + f', heads {heads * 100:.1f} % apart'))
        elif name == 'patShoulder':
            near = [s for s in b.get('shoulders') or []]
            if not near or not a['hands']: continue
            sh = min(near, key=lambda s: abs(s['x'] - a['x']))
            # Vai hay CÁNH TAY (trẻ con vỗ về người lớn: tay đặt lên cánh tay họ, ngang vai mình): đoạn từ điểm vai xuống 30 % chiều cao họ.
            elbow = {'x': sh['x'], 'y': sh['y'] + 0.3 * b['tall']}
            d = min(segment_gap(h, sh, elbow) for h in a['hands']) / a['tall']
            rows.append((t, d, d <= PAIR_ON, f'hand {d * 100:.1f} % from {other}\'s shoulder / arm'))
        elif name == 'whisper':
            care = (scales.get(('care', float(t))) or {}).get(who) or {}
            mouth, head = care.get('mouthP'), b.get('headBox')
            if not mouth or not head or not a['hands']: continue
            gap = max(0, head['x0'] - mouth['x'], mouth['x'] - head['x1'], head['y0'] - mouth['y'], mouth['y'] - head['y1']) / a['tall']
            cup = min(dist(h, mouth) for h in a['hands']) / a['tall']
            rows.append((t, gap, gap <= PAIR_ON and cup <= 0.08, f'mouth {gap * 100:.1f} % from {other}\'s head, hand {cup * 100:.1f} % from the mouth'))
        elif name == 'handOverBag':
            bags = [(p, item) for p in (a, b) for item in p.get('items') or [] if item.get('kind') == 'bag']      # đợt 58: điện thoại / sổ tiêm trong tay kia không phải túi
            if len(bags) != 1: rows.append((t, 1, False, f'{len(bags)} bags drawn')); continue
            holder, bag = bags[0]
            box = bag['box']
            near = lambda p: min((max(0, box['x0'] - h['x'], h['x'] - box['x1'], box['y0'] - h['y'], h['y'] - box['y1']) for h in p['hands']), default=9) / tall
            d = max(near(a), near(b))
            rows.append((t, d, d <= PAIR_ON, f'bag in {holder["name"]}\'s hand, the farther person\'s hand {d * 100:.1f} % from it'))
    if not rows: return [{'scene': folder, 'what': what, 'ok': None, 'note': 'not both in the frame'}]
    bad = [r for r in rows if not r[2]]
    worst = max(rows, key=lambda r: (not r[2], r[1]))
    label = {'highFive': 'the hands meet, raised', 'hug': 'arms round each other, heads together', 'patShoulder': 'hand on the shoulder',
             'whisper': 'mouth at the ear, hand cupped', 'handOverBag': 'both hold the bag'}[name]
    out.append({'scene': folder, 'what': f'{what} — {label} ({len(rows)} moments)', 'ok': not bad and len(rows) >= 2,
                'note': f'{worst[3]} at {worst[0]:g} s' + (f' ({len(bad)} of {len(rows)} moments fail)' if bad else '') + (' — measured at fewer than 2 moments' if len(rows) < 2 else '')})
    if name == 'handOverBag' and c.get('samples'):
        seq, prev, jump, owners = [], None, (0, None), []
        for t in c['samples']:
            f = {x['name']: x for x in shots.get(float(t), [])}
            a, b = f.get(who), f.get(other)
            if not a or not b: continue
            bags = [(p['name'], item['box']) for p in (a, b) for item in p.get('items') or [] if item.get('kind') == 'bag']      # đợt 58: chỉ túi thuốc
            owners.append((t, [n for n, _ in bags]))
            if len(bags) != 1: continue
            box = bags[0][1]; centre = ((box['x0'] + box['x1']) / 2, (box['y0'] + box['y1']) / 2)
            if prev:
                step = ((centre[0] - prev[0]) ** 2 + (centre[1] - prev[1]) ** 2) ** 0.5 / min(a['tall'], b['tall'])
                if step > jump[0]: jump = (step, t)
            prev = centre
        both = [t for t, names in owners if len(names) != 1]
        passed = owners and owners[0][1] == [who] and owners[-1][1] == [other]
        out.append({'scene': folder, 'what': f'{what} — the bag passes hand to hand', 'ok': bool(passed) and not both and jump[0] <= PAIR_JUMP,
                    'note': (f'from {who} to {other}' if passed else f'held by {owners[0][1] if owners else "?"} then {owners[-1][1] if owners else "?"}')
                            + (f', {len(both)} frames with no bag or two bags' if both else ', always exactly one bag')
                            + f', moves at most {jump[0] * 100:.1f} % of height between frames (at {jump[1]} s; limit {PAIR_JUMP * 100:g} %)'})
    return out


# ĐỢT 39 A — quầy thu ngân & quầy cà phê (số đo từ `set.careProbe()` → `d39` của người, `@pay39` của đế thanh toán; moments.json `desk39`).
DESK_QR = 0.16        # quét QR: tâm điện thoại cách tâm mã QR ≤ 16 % chiều cao người (mã lộ ra cạnh máy)
DESK_READER = 0.10    # quẹt thẻ: tâm thẻ cách tâm máy quẹt ≤ 10 %
DESK_TICK = 0.14      # dấu tick xanh nằm cạnh điện thoại / thẻ
DESK_STAMP = 0.06     # đóng dấu: mặt con dấu cách ô đóng dấu ≤ 6 %; dấu đỏ cách ô ≤ 5 %
DESK_STILL = 0.012    # đóng dấu: lúc ấn, con dấu dời ≤ 1,2 % giữa hai khung (ấn giữ, không đung đưa)
DESK_HANDS = 0.12     # đếm tiền: hai bàn tay cách nhau ≤ 12 % lúc tờ tiền sang tay


def check_desk(folder, c, shots, scales):
    """QUẦY THU NGÂN / CÀ PHÊ (đợt 39 A), đo ở từng lúc trong `times` theo nhãn trong `phases`:
      • payByQR — `near`: điện thoại cạnh mã QR (≤ DESK_QR); `tick`: dấu tick xanh cạnh điện thoại; payByCard — thẻ chạm máy quẹt (≤ DESK_READER) rồi tick;
      • stampCard — `press`: mặt con dấu trên ô đóng dấu của thẻ, và đứng yên (`samples`); `mark`: dấu đỏ còn trên thẻ sau khi nhấc con dấu;
      • giveChange — `count`: hai bàn tay gặp nhau lúc tờ tiền sang tay, `notes`: số tờ tiền hiện trong tay kia tăng từng tờ tới đủ; `samples`: xấp tiền luôn
        ở trong tay ai đó (không biến mất), đầu trong tay người đưa, cuối trong tay người nhận;
      • pourDrink — `pour`: dòng nước từ trên xuống tới miệng cốc, mức nước dâng; `full`: cốc đầy vẫn trong tay;
      • wipeCounter — `wipe`: khăn dưới vai, lướt ngang ≥ 5 % chiều cao qua các lúc đo, đầu cúi."""
    name, who, other = c['name'], c['who'], c.get('target')
    phases = c.get('phases') or {}
    dist = lambda p, q: ((p['x'] - q['x']) ** 2 + (p['y'] - q['y']) ** 2) ** 0.5
    def at(t):
        f = {a['name']: a for a in shots.get(float(t), [])}
        care = scales.get(('care', float(t))) or {}
        return f.get(who), f.get(other) if other else None, (care.get(who) or {}).get('d39') or {}, care.get('@pay39') or {}
    def centre(item):
        b = item['box']
        return {'x': (b['x0'] + b['x1']) / 2, 'y': (b['y0'] + b['y1']) / 2}
    out = []
    def report(what, rows, ok_all=True, extra=''):
        if not rows: out.append({'scene': folder, 'what': f'{who} {name} — {what}', 'ok': None, 'note': 'not measured (not in the frame)'}); return
        bad = [r for r in rows if not r[1]]
        worst = max(rows, key=lambda r: (not r[1], r[2]))
        out.append({'scene': folder, 'what': f'{who} {name} — {what} ({len(rows)} moments)', 'ok': not bad and ok_all,
                    'note': f'{worst[3]} at {worst[0]:g} s' + (f' ({len(bad)} of {len(rows)} moments fail)' if bad else '') + extra})
    times = lambda label: [t for t in c['times'] if phases.get(str(t)) == label]
    if name in DESK_PAY:
        qr = name == 'payByQR'; limit = DESK_QR if qr else DESK_READER
        rows = []
        for t in times('near'):
            a, _, d, pay = at(t)
            marks = pay.get('qr' if qr else 'reader') or []
            if not a or not a.get('tall') or not a.get('items') or not marks: continue
            item = centre(a['items'][0]); m = min(marks, key=lambda p: dist(p, item)); d_ = dist(m, item) / a['tall']
            rows.append((t, d_ <= limit, d_, f'{"phone" if qr else "card"} {d_ * 100:.1f} % from the {"QR code" if qr else "card reader"}'))
        report(f'the {"phone is held to the QR code" if qr else "card taps the reader"}', rows)
        rows = []
        for t in times('tick'):
            a, _, d, _ = at(t)
            if not a or not a.get('tall') or not a.get('items'): continue
            item = centre(a['items'][0]); tick = d.get('ting')
            near = dist(tick, item) / a['tall'] if tick else 9
            rows.append((t, tick is not None and near <= DESK_TICK, near, 'green tick ' + (f'{near * 100:.1f} % from the {"phone" if qr else "card"}' if tick else 'not shown')))
        report('the green tick shows on it', rows)
    elif name == 'stampCard':
        rows = []
        for t in times('press'):
            a, _, d, _ = at(t)
            if not a or not a.get('tall') or not d.get('stamp') or not d.get('spot'): continue
            g = dist(d['stamp'], d['spot']) / a['tall']
            rows.append((t, g <= DESK_STAMP, g, f'stamp face {g * 100:.1f} % from the empty box on the card'))
        report('the stamp is pressed on the card', rows)
        ys = []
        for t in c.get('samples') or []:
            a, _, d, _ = at(t)
            if a and a.get('tall') and d.get('stamp'): ys.append((t, d['stamp']['x'] / a['tall'], d['stamp']['y'] / a['tall']))
        if len(ys) >= 8:
            worst = max(((((p[1] - q[1]) ** 2 + (p[2] - q[2]) ** 2) ** 0.5, q[0]) for p, q in zip(ys, ys[1:])), default=(0, 0))
            out.append({'scene': folder, 'what': f'{who} {name} — the press is held still ({len(ys)} frames)', 'ok': worst[0] <= DESK_STILL,
                        'note': f'the stamp moves at most {worst[0] * 100:.2f} % of height between frames (at {worst[1]:g} s; limit {DESK_STILL * 100:g} %)'})
        rows = []
        for t in times('mark'):
            a, _, d, _ = at(t)
            if not a or not a.get('tall') or not d.get('spot'): continue
            ink = d.get('ink'); g = dist(ink, d['spot']) / a['tall'] if ink else 9
            rows.append((t, ink is not None and g <= DESK_STAMP * 0.85, g, 'red mark ' + (f'{g * 100:.1f} % from the box' if ink else 'not on the card')))
        report('a red mark stays on the card', rows)
    elif name == 'giveChange':
        rows, shown = [], []
        for t in times('count'):
            a, _, d, _ = at(t)
            if not a or not a.get('tall') or len(a.get('hands') or []) < 2: continue
            g = dist(a['hands'][0], a['hands'][1]) / a['tall']
            rows.append((t, g <= DESK_HANDS, g, f'hands {g * 100:.1f} % apart as a note passes'))
        report('a note passes from one hand to the other', rows)
        for t in times('notes'):
            a, _, d, _ = at(t)
            if a: shown.append((t, d.get('notes') if 'notes' in d else 0))
        want = c.get('counted', 4)
        okn = len(shown) == want and [n for _, n in shown] == list(range(1, want + 1))
        if shown: out.append({'scene': folder, 'what': f'{who} {name} — the notes appear one by one ({len(shown)} moments)', 'ok': okn, 'note': 'notes in the hand: ' + ', '.join(f'{n} at {t:g} s' for t, n in shown)})
        owners = []
        for t in c.get('samples') or []:
            a, b, _, _ = at(t)
            if not a or not b: continue
            owners.append((t, [p['name'] for p in (a, b) for item in p.get('items') or []]))
        if owners:
            gone = [t for t, held in owners if not held]
            passed = owners[0][1] and owners[0][1][0] == who and owners[-1][1] and owners[-1][1][-1] == other
            out.append({'scene': folder, 'what': f'{who} {name} — the notes pass to {other} ({len(owners)} frames)', 'ok': bool(passed) and not gone,
                        'note': f'held by {owners[0][1]} → {owners[-1][1]}' + (f', {len(gone)} frames with nobody holding them' if gone else ', never out of a hand')})
    elif name == 'pourDrink':
        rows, levels = [], []
        for t in times('pour'):
            a, _, d, _ = at(t)
            if not a or not a.get('tall') or not d.get('cup') or not d.get('mouth'): continue
            levels.append(d.get('level') or 0)
            s_ = d.get('stream')
            if not s_: rows.append((t, False, 9, 'no stream')); continue
            cup, mouth = d['cup'], d['mouth']
            side = max(0, abs(s_['x'] - cup['x']) - cup['w'] / 2) / a['tall']
            reaches = s_['y'] + s_['h'] / 2 >= mouth['y'] - 0.01 * a['tall'] and s_['y'] - s_['h'] / 2 <= mouth['y']
            rows.append((t, side <= 0.01 and reaches, side, f'stream {"reaches" if reaches else "does not reach"} the cup mouth, {side * 100:.1f} % beside the cup'))
        report('the stream falls into the cup', rows)
        if len(levels) >= 2: out.append({'scene': folder, 'what': f'{who} {name} — the level rises ({len(levels)} moments)', 'ok': all(y > x + 0.1 for x, y in zip(levels, levels[1:])),
                                         'note': 'level ' + ' → '.join(f'{v:.2f}' for v in levels)})
        rows = []
        for t in times('full'):
            a, _, d, _ = at(t)
            if not a or not a.get('items'): continue
            rows.append((t, (d.get('level') or 0) >= 0.99, 1 - (d.get('level') or 0), f'cup level {(d.get("level") or 0):.2f} in hand'))
        report('the full cup is still in hand', rows)
    elif name == 'wipeCounter':
        pts, down, below = [], 0, True
        for t in times('wipe'):
            a, _, d, _ = at(t)
            if not a or not a.get('tall') or not d.get('cloth'): continue
            pts.append((t, d['cloth']['x'] / a['tall'], d['cloth']['y'] / a['tall']))
            sh = [p['y'] for p in a.get('shoulders') or []]
            if sh and d['cloth']['y'] < min(sh): below = False
            if (a.get('head') or {}).get('down', 0) >= 3: down += 1
        if len(pts) >= 3:
            xs = [p[1] for p in pts]; spread = max(xs) - min(xs)
            out.append({'scene': folder, 'what': f'{who} {name} — the cloth sweeps across the counter ({len(pts)} moments)', 'ok': spread >= 0.05 and below and down >= len(pts) / 2,
                        'note': f'cloth moves {spread * 100:.1f} % of height sideways, {"below" if below else "ABOVE"} the shoulders, head bent in {down} of {len(pts)} moments'})
        else: out.append({'scene': folder, 'what': f'{who} {name} — the cloth sweeps across the counter', 'ok': None, 'note': 'not measured (not in the frame)'})
    return out


# ĐỢT 42 D — CHẠY, NHẢY LÊN, NHẢY MÚA: đo từ `soles42d` (đáy từng bàn chân, chỗ trong phòng `wx`), `shadow42d` (bóng trên sàn) của
# `set.actingProbe()`, mỗi 1/30 s suốt bước. Mọi độ cao tính theo chiều cao người trên màn hình (`tall`), độ trượt theo chiều cao người
# trong phòng (`wtall`) — máy lia / đẩy không thành "bay" hay "trượt".
FLIGHT_LIFT = 0.008          # bàn chân THẤP NHẤT cao hơn sàn chừng này → cả hai chân đã rời sàn (pha bay)
RUN_FLIGHTS = 3      # chạy: ít nhất chừng ấy pha bay tách rời nhau
JUMP_PEAK = 0.04     # nhảy lên: đỉnh cú nhảy, bàn chân thấp nhất cao hơn sàn ≥ 4 % chiều cao người
FOOT_CONTACT = 0.006      # bàn chân "trên sàn": cách sàn không quá chừng ấy
FOOT_SKATE = 0.012        # chân trụ trượt: giữa hai khung liền nhau mà bàn chân ấy vẫn trên sàn, nó dời ≤ 1,2 % chiều cao người
JUMP_SHADOW = 0.92        # đỉnh cú nhảy: bóng hẹp lại còn ≤ 92 % bề ngang lúc đứng, và vẫn nằm trên sàn (≤ 3 % chiều cao người)


def check_whole_body(folder, c, shots):
    """ĐỢT 42 D: pha bay (cả hai bàn chân rời sàn — chạy: nhiều lần; nhảy: đủ cao, bóng ở lại trên sàn và co lại), chân trụ không trượt,
    hai chân về sàn sau bước, không lún; nhảy / múa: đầu, hai bàn tay, hai bàn chân trong khung suốt bước."""
    W, H = frame_size(folder)
    who, name = c['who'], c['name']
    what = lambda text: f'{who} {name} — {text}'
    track = [(t, next((a for a in shots.get(float(t), []) if a['name'] == who), None)) for t in c.get('samples', [])]
    track = [(t, a) for t, a in track if a and a.get('soles42d') and a.get('tall')]
    if len(track) < 5: return [{'scene': folder, 'what': what('measured'), 'ok': None, 'note': f'{who} not seen during the {name}'}]
    out = []
    offs = [(t, [(a['ground'] - q['y']) / a['tall'] for q in a['soles42d']], a) for t, a in track]
    lows = [(t, min(o), a) for t, o, a in offs]
    flying = [low > FLIGHT_LIFT for _, low, _ in lows]
    flights = sum(1 for n, f in enumerate(flying) if f and (n == 0 or not flying[n - 1]))
    sunk = min(lows, key=lambda x: x[1])
    out.append({'scene': folder, 'what': what('feet never sink into the floor'), 'ok': sunk[1] >= -FEET,
                'note': f'lowest foot {sunk[1] * 100:+.1f} % of height from the floor at {sunk[0]:g} s (limit −{FEET * 100:g} %)'})
    if name == 'run':
        out.append({'scene': folder, 'what': what('flight phases (both feet off the floor)'), 'ok': flights >= RUN_FLIGHTS,
                    'note': f'{flights} separate flight phases, {sum(flying)} of {len(flying)} frames with both feet off the floor (least {RUN_FLIGHTS} phases)'})
    if name == 'jump':
        peak = max(lows, key=lambda x: x[1])
        out.append({'scene': folder, 'what': what('both feet clearly off the floor'), 'ok': peak[1] >= JUMP_PEAK,
                    'note': f'the lower foot rises {peak[1] * 100:.1f} % of height at {peak[0]:g} s ({flights} jump{"" if flights == 1 else "s"} seen; least {JUMP_PEAK * 100:g} %)'})
        rest, top = lows[0][2].get('shadow42d'), peak[2].get('shadow42d')
        if rest and top and rest['w'] > 0:
            near = abs(top['y'] - peak[2]['ground']) / peak[2]['tall']
            out.append({'scene': folder, 'what': what('the shadow stays on the floor and shrinks'), 'ok': top['w'] <= rest['w'] * JUMP_SHADOW and near <= FEET,
                        'note': f'at the top the shadow is {top["w"] / rest["w"] * 100:.0f} % as wide as standing (most {JUMP_SHADOW * 100:g} %), {near * 100:.1f} % of height from the floor line'})
        else: out.append({'scene': folder, 'what': what('the shadow stays on the floor and shrinks'), 'ok': None, 'note': 'no shadow measured'})
    if name == 'dance':
        out.append({'scene': folder, 'what': what('feet stay on the floor'), 'ok': flights == 0,
                    'note': 'both feet never leave the floor together' if flights == 0 else f'both feet leave the floor {flights} time{"" if flights == 1 else "s"}'})
    # CHÂN TRỤ KHÔNG TRƯỢT: bàn chân ở trên sàn ở hai khung liền nhau thì không dời trong phòng.
    worst = None
    for (t0, o0, a0), (t1, o1, a1) in zip(offs, offs[1:]):
        if t1 - t0 > 0.05 or not a0.get('wtall'): continue
        for q0, f0 in zip(a0['soles42d'], o0):
            q1, f1 = next(((q, f) for q, f in zip(a1['soles42d'], o1) if q['side'] == q0['side']), (None, None))
            if q1 is None or q0.get('wx') is None or q1.get('wx') is None or f0 > FOOT_CONTACT or f1 > FOOT_CONTACT: continue
            if abs((a1.get('facing') or 0) - (a0.get('facing') or 0)) > 0.04: continue          # đang XOAY tại chỗ (quay ngang để chạy, xoay khi múa): hình giày đổi từ nhìn thẳng sang nhìn nghiêng — không phải trượt
            slip = abs(q1['wx'] - q0['wx']) / a0['wtall']
            if worst is None or slip > worst[1]: worst = (t1, slip, q0['side'])
    if worst: out.append({'scene': folder, 'what': what('planted feet do not slide'), 'ok': worst[1] <= FOOT_SKATE,
                          'note': f'a foot on the floor moves at most {worst[1] * 100:.2f} % of height between two frames ({"left" if worst[2] == "L" else "right"} foot at {worst[0]:g} s; limit {FOOT_SKATE * 100:g} %)'})
    # ĐẦU, TAY, CHÂN TRONG KHUNG (nhảy, múa): đỉnh cú nhảy không cắt đầu, tay giơ cao không ra ngoài mép, bàn chân không dưới mép dưới.
    if name in ('jump', 'dance'):
        bad = None
        for t, a in track:
            boxes = [('head', a.get('headBox'))] + [(f'{"left" if h["side"] == "L" else "right"} hand', h.get('box')) for h in a.get('hands') or []]
            for part, b in boxes:
                if b and (b['y0'] < 0 or b['x0'] < 0 or b['x1'] > W): bad = bad or (t, part)
            if any(q['y'] > H for q in a['soles42d']): bad = bad or (t, 'a foot')
        out.append({'scene': folder, 'what': what('head, hands and feet in the frame'), 'ok': bad is None,
                    'note': f'{len(track)} frames, all inside' if bad is None else f'the {bad[1]} leaves the frame at {bad[0]:g} s'})
    # SAU BƯỚC: hai bàn chân về sàn.
    for t in c.get('after', []):
        a = next((x for x in shots.get(float(t), []) if x['name'] == who), None)
        if not a or not a.get('soles42d') or not a.get('tall'): continue
        off = max(abs(a['ground'] - q['y']) / a['tall'] for q in a['soles42d'])
        out.append({'scene': folder, 'what': what('both feet back on the floor after it'), 'ok': off <= FEET, 'note': f'feet within {off * 100:.1f} % of height of the floor at {t:g} s (limit {FEET * 100:g} %)'})
    return out


# ĐỢT 42 E — SÁT SÀN (`floor42e`, set3d `actingProbe` → `floor42e`): ngồi bệt — mông trên sàn (đáy mông cao hơn đường sàn ≤ FLOOR_SEAT chiều
# cao, không lún), chân chạm sàn; nằm — thân nằm ngang (≥ 70°), chỗ thấp nhất của người trên mặt nằm (sàn / mặt sofa, ±3 %); nhặt — lòng bàn
# tay tới món đồ lúc nắm (≤ PICK_REACH), bàn chân trên sàn lúc ngồi xổm, món đồ trong tay (và không còn dưới sàn) lúc xong bước.
FLOOR_SEAT = 0.09          # người ngồi bệt nhìn từ trước: hai ống chân chéo ở GẦN máy hơn mông — đáy mông cao hơn đường sàn dưới ống chân chừng ấy
PICK_REACH = 0.07


def check_floor(folder, c, frames):
    out, who, name = [], c['who'], c['name']
    def ok(what, good, note): out.append({'scene': folder, 'what': f'{who} {name} — {what}', 'ok': good, 'note': note})
    seen = [(t, f.get(who)) for t, f in zip(c['times'], frames) if f.get(who) and f[who].get('floor42e') and f[who].get('tall')]
    if not seen:
        out.append({'scene': folder, 'what': f'{who} {name}', 'ok': None, 'note': 'not in the frame (or built before the floor probe)'}); return out
    if name == 'sitOnFloor':
        for t, a in seen:
            q, tall = a['floor42e'], a['tall']
            if q['sit'] < 0.95: ok(f'sitting on the floor at {t:g} s', False, f'floor sitting only {q["sit"] * 100:.0f} % in'); continue
            up = (a['ground'] - q['seat']['y']) / tall
            ok(f'hips on the floor at {t:g} s', -FEET <= up <= FLOOR_SEAT, f'the bottom of the hips is {up * 100:+.1f} % of height above the floor line (limit {-FEET * 100:g} … {FLOOR_SEAT * 100:g} %)')
            low = (q['low']['y'] - a['ground']) / tall
            ok(f'legs on the floor at {t:g} s', abs(low) <= FEET, f'the lowest point of the folded legs is {low * 100:+.1f} % of height off the floor line (limit ±{FEET * 100:g} %; + sunk, − floating)')
    elif name == 'lieDown':
        for t, a in seen:
            q, tall = a['floor42e'], a['tall']
            ok(f'the body horizontal at {t:g} s', q['lie'] > 0.95 and abs(q['angle']) >= 70, f'lying {q["lie"] * 100:.0f} % in, the body turned {abs(q["angle"]):.0f}° from upright (least 70°)')
            surface = q['top'] if c.get('sofa') and q.get('top') is not None else a['ground']
            if c.get('sofa') and q.get('top') is None: ok(f'on the sofa at {t:g} s', False, 'no box (sofa) under the character'); continue
            off = (q['low']['y'] - surface) / tall
            ok(f'lying on the {"sofa" if c.get("sofa") else "floor"} at {t:g} s', abs(off) <= FEET, f'the lowest point of the body is {off * 100:+.1f} % of height off the {"top of the sofa" if c.get("sofa") else "floor line"} (limit ±{FEET * 100:g} %; + sunk, − floating)')
    elif name == 'pickUp':
        t, a = seen[min(1, len(seen) - 1)]
        q, tall = a['floor42e'], a['tall']
        pick = q.get('pick') or {}
        item = next((it for n, it in enumerate(q.get('items') or []) if n == pick.get('n')), None)
        if not item or not item.get('at') or not a.get('hands'): ok('hand at the item', False, f'no item / hands measured at {t:g} s')
        else:
            size = tall * 11 / 400          # quả bóng ~11 đơn vị khung: đo tới TÂM món đồ
            d = min(((h['x'] - item['at']['x']) ** 2 + (h['y'] - item['at']['y'] + size) ** 2) ** 0.5 for h in a['hands']) / tall
            ok('hand at the item when it closes', d <= PICK_REACH, f'the palm is {d * 100:.1f} % of height from the {item["kind"]} at {t:g} s (limit {PICK_REACH * 100:g} %)')
        if a.get('feet') is not None:
            off = (a['feet'] - a['ground']) / tall
            ok('feet on the floor while squatting', abs(off) <= FEET, f'feet {off * 100:+.1f} % of height off the floor at {t:g} s (limit ±{FEET * 100:g} %)')
        ok('squatting at the grasp', q['squat'] > 0.9, f'squat {q["squat"] * 100:.0f} % in at {t:g} s')
        # ĐỢT 44 B: món đồ dưới sàn VÀ người nhặt (cả đầu) trong khung lúc nắm lấy — góc trung của câu nói trước còn giữ thì món đồ ở ngoài
        # đáy khung (`tidyToys` phải tự cho "view" góc toàn).
        if item and item.get('at'):
            W, H = frame_size(folder)
            hb = a.get('headBox') or {}
            inside = 0.02 * W <= item['at']['x'] <= 0.98 * W and 0 <= item['at']['y'] <= 0.98 * H
            head = bool(hb) and hb['y0'] >= -0.05 * (hb['y1'] - hb['y0']) and hb['x0'] >= -0.05 * (hb['x1'] - hb['x0']) and hb['x1'] <= W + 0.05 * (hb['x1'] - hb['x0'])
            ok('the item and the person in the frame at the grasp', inside and head, f'at {t:g} s: the {item["kind"]} ' + ('in the frame' if inside else f'outside the frame ({item["at"]["x"]:.0f}, {item["at"]["y"]:.0f} px)') + ', the head ' + ('in the frame' if head else 'cut by the frame edge'))
        t, a = seen[-1]
        q = a['floor42e']; pick = q.get('pick') or {}
        item = next((it for n, it in enumerate(q.get('items') or []) if n == pick.get('n')), None)
        held = any(i['side'] == pick.get('k') for i in a.get('items') or [])
        ok('the item in the hand at the end', held and bool(item) and not item.get('down'), f'at {t:g} s: ' + ('held in hand ' + str(pick.get('k')) if held else 'not in the hand') + ('' if item and not item.get('down') else ', still on the floor'))
    return out



CAGE_HAND = 0.04       # đợt 49 A: bàn tay cách cửa chuồng (khung hình cửa) ≤ 4 % chiều cao người lúc mở / đóng cửa
CAGE_IN = 0.02         # … con vật trong chuồng: thân + đầu nằm trong ô cửa (lấn ≤ 2 % chiều cao người mỗi bên)


def check_cage49a(folder, c, shots, scales):
    """ĐỢT 49 A — CHUỒNG: lúc mở cửa — bàn tay người trên cửa, cửa đang mở; lúc con vật trong chuồng — không ai bế nó, thân + đầu nó trong ô cửa,
    nó vẽ SAU khung trước (song cửa đè lên nó); cửa đóng lại sau đó; bế ra — tay tới nó trong chuồng, nó trên tay sau khi đóng cửa."""
    name, who_n, pet_n = c['name'], c['who'], c['target']
    care = lambda t: scales.get(('care', float(t))) or {}
    frame = lambda t: {a['name']: a for a in shots.get(float(t), [])}
    out = []

    def row(text, ok, note): out.append({'scene': folder, 'what': f'{who_n} {name} {pet_n} — {text}', 'ok': ok, 'note': note})

    def cage(t):
        cages = care(t).get('@cage49a') or []
        who = frame(t).get(who_n) or {}
        return min(cages, key=lambda k: abs((k['open']['x0'] + k['open']['x1']) / 2 - (who.get('x') or 0)), default=None)

    def pet_box(t):
        parts = ((frame(t).get(pet_n) or {}).get('parts') or {}).values()
        return {'x0': min(p['x0'] for p in parts), 'x1': max(p['x1'] for p in parts), 'y0': min(p['y0'] for p in parts), 'y1': max(p['y1'] for p in parts)} if parts else None

    for t in c.get('open') or []:
        k, who = cage(t), frame(t).get(who_n)
        opened = ((care(t).get(who_n) or {}).get('cage49a') or {}).get('door', 0)
        if not k or not who or not who.get('tall') or not who.get('hands'): row('a hand opens the cage door', None, f'not in the frame at {t:g} s'); continue
        gap = min(box_gap(h['box'], k['door']) for h in who['hands'] if h.get('box')) / who['tall']
        row('a hand opens the cage door', gap <= CAGE_HAND and opened >= 0.2, f'hand {gap * 100:.1f} % of height from the door, door {opened * 100:.0f} % open at {t:g} s (limit {CAGE_HAND * 100:g} %, ≥ 20 % open)')
    for t in c.get('inside') or []:
        k, pet, who, b = cage(t), frame(t).get(pet_n), frame(t).get(who_n), pet_box(t)
        if not k or not pet or not b or not who or not who.get('tall'): row('it is inside the cage', None, f'not in the frame at {t:g} s'); continue
        o, tol = k['open'], CAGE_IN * who['tall']
        within = b['x0'] >= o['x0'] - tol and b['x1'] <= o['x1'] + tol and b['y0'] >= o['y0'] - tol
        behind = (pet.get('layer') or 0) < k['layer']
        row('it is inside the cage, behind the bars', within and behind and not pet.get('carried'),
            f'at {t:g} s: body {b["x0"]:.0f}–{b["x1"]:.0f} × top {b["y0"]:.0f} px, door opening {o["x0"]:.0f}–{o["x1"]:.0f} × top {o["y0"]:.0f} (±{tol:.0f}); layer {pet.get("layer")} vs cage front {k["layer"]}' + (' — still carried' if pet.get('carried') else ''))
    for t in c.get('closed') or []:
        k = cage(t)
        if not k: row('the door is closed again', None, f'no cage in the frame at {t:g} s'); continue
        share = (k['door']['x1'] - k['door']['x0']) / max(1, k['open']['x1'] - k['open']['x0'])
        row('the door is closed again', share >= 0.95, f'the door covers {share * 100:.0f} % of the opening at {t:g} s (least 95 %)')
    for t in c.get('lift') or []:
        who, b = frame(t).get(who_n), pet_box(t)
        if not who or not b or not who.get('tall') or not who.get('hands'): row('both hands reach it in the cage', None, f'not in the frame at {t:g} s'); continue
        gaps = sorted(box_gap(h['box'], b) / who['tall'] for h in who['hands'] if h.get('box'))
        row('a hand reaches it in the cage', bool(gaps) and gaps[0] <= REACH, f'hands {", ".join(f"{g * 100:.1f} %" for g in gaps)} of height from it at {t:g} s (limit {REACH * 100:g} %)')
    for t in c.get('carried') or []:
        pet = frame(t).get(pet_n)
        if not pet: row('it is in the arms', None, f'not in the frame at {t:g} s'); continue
        ok = bool(pet.get('carried')) if name == 'takeOutOfCage' else not pet.get('carried') or t < c['times'][0]
        row('it is in the arms' if name == 'takeOutOfCage' else 'it is held before it goes in', bool(pet.get('carried')), f'{"carried" if pet.get("carried") else "not carried"} at {t:g} s')
    out.extend(check_opaque50c(folder, c, scales, f'{who_n} {name} {pet_n}'))          # đợt 50 C
    return out


# ĐỢT 49 C — DẮT CHÓ ĐI DẠO (`leash49c`, set3d `actingProbe` → `leash49c`): mỗi 1/15 s từ lúc dây đã móc tới hết bước. Mọi độ dài theo chiều cao người
# trên màn hình (`tall`).
LEASH_END = 0.015          # đầu dây cách giữa vòng cổ con vật ≤ chừng ấy
LEASH_HAND = 0.04          # đầu dây cách cổ tay cầm quai dây ≤ chừng ấy (quai dây nằm trong lòng bàn tay, dưới cổ tay)
LEASH_SLACK = 1.06         # khoảng tay — vòng cổ ≤ chừng ấy × độ dài dây (con vật trong tầm dây; dây căng hết cỡ thì gần thẳng)
LEASH_MOVE = 0.15          # có `distance`: người và con vật cùng dời ≥ chừng ấy giữa mốc đầu và mốc cuối


def check_leash(folder, c, shots):
    """ĐỢT 49 C: dây hiện và nối lòng bàn tay với vòng cổ ở mọi mốc, con vật trong tầm dây, cả hai cùng đi, cả hai trọn trong khung."""
    W, H = frame_size(folder)
    who, pet = c['who'], c['target']
    what = lambda text: f'{who} walks {pet} on a leash — {text}'
    track = [(t, {a['name']: a for a in shots.get(float(t), [])}) for t in c.get('samples', [])]
    track = [(t, f[who], f.get(pet)) for t, f in track if f.get(who) and f[who].get('tall') and f[who].get('leash49c')]
    if len(track) < 4: return [{'scene': folder, 'what': what('measured'), 'ok': None, 'note': f'{who} not seen during the walk'}]
    out = []
    hidden = [t for t, a, _ in track if not a['leash49c']['shown'] or not a['leash49c'].get('b')]
    out.append({'scene': folder, 'what': what('leash drawn every frame'), 'ok': not hidden, 'note': f'{len(track) - len(hidden)} of {len(track)} frames' + (f' (missing at {hidden[0]:g} s)' if hidden else '')})
    rows = [(t, a, q, a['leash49c']) for t, a, q, in track if a['leash49c']['shown'] and a['leash49c'].get('b')]
    if not rows: return out
    dist = lambda p, q: ((p['x'] - q['x']) ** 2 + (p['y'] - q['y']) ** 2) ** 0.5
    end = max(((t, dist(L['b'], L['collar']) / a['tall']) for t, a, _, L in rows if L.get('collar')), key=lambda x: x[1], default=None)
    if end: out.append({'scene': folder, 'what': what('the leash ends at the collar'), 'ok': end[1] <= LEASH_END, 'note': f'at most {end[1] * 100:.1f} % of height off the collar (at {end[0]:g} s; limit {LEASH_END * 100:g} %)'})
    def hand_gap(a, L):
        hand = next((h for h in a.get('hands') or [] if h['side'] == L.get('hand')), None)
        return dist(L['a'], hand) / a['tall'] if hand and L.get('a') else None
    grip = max(((t, hand_gap(a, L)) for t, a, _, L in rows if hand_gap(a, L) is not None), key=lambda x: x[1], default=None)
    if grip: out.append({'scene': folder, 'what': what('the leash starts in the hand'), 'ok': grip[1] <= LEASH_HAND, 'note': f'at most {grip[1] * 100:.1f} % of height from the wrist (at {grip[0]:g} s; limit {LEASH_HAND * 100:g} %)'})
    reach = [(t, dist(L['a'], L['b']) / L['ropeLength']) for t, a, _, L in rows if L.get('ropeLength') and L.get('rope', 0) >= 0.99 and L.get('a')]
    if reach:
        far = max(reach, key=lambda x: x[1])
        out.append({'scene': folder, 'what': what('the pet stays within the leash'), 'ok': far[1] <= LEASH_SLACK,
                    'note': f'hand to collar at most {far[1] * 100:.0f} % of the leash length (at {far[0]:g} s; limit {LEASH_SLACK * 100:g} %); least {min(r for _, r in reach) * 100:.0f} %'})
    if c.get('moves'):
        (t0, a0, q0, _), (t1, a1, q1, _) = rows[0], rows[-1]
        moved = abs(a1['x'] - a0['x']) / a0['tall']
        body = lambda q: (q['body']['x0'] + q['body']['x1']) / 2 if q and q.get('body') else None
        pm = abs(body(q1) - body(q0)) / a0['tall'] if body(q0) is not None and body(q1) is not None else 0
        out.append({'scene': folder, 'what': what('both walk'), 'ok': moved >= LEASH_MOVE and pm >= LEASH_MOVE,
                    'note': f'{who} moves {moved * 100:.0f} %, {pet} {pm * 100:.0f} % of {who}\'s height (least {LEASH_MOVE * 100:g} % each)'})
    bad = None
    for t, a, q, _ in rows:
        for name, b in ((who, a.get('body')), (pet, q and q.get('body'))):
            if not b: bad = bad or (t, name, 'not seen'); continue
            cut = max(0, -b['x0'], b['x1'] - W) / max(1, b['x1'] - b['x0'])
            if cut > 0.05: bad = bad or (t, name, f'{cut * 100:.0f} % cut off')
    out.append({'scene': folder, 'what': what('both in the frame'), 'ok': bad is None, 'note': f'{len(rows)} frames, both inside' if bad is None else f'{bad[1]}: {bad[2]} at {bad[0]:g} s'})
    return out


JUMP_ARC74 = 0.03          # đợt 74: cú nhảy lên đùi vồng lên trên đường thẳng từ chỗ đứng tới trước ngực ít nhất bấy nhiêu chiều cao người ngồi


def check_jump74(folder, c, track, centre):
    """Đợt 74 — NHẢY LÊN ĐÙI (`["carry", "@meo", { "jump": true }]`): giữa thân con vật đi theo một đường VÒNG CUNG — ở giữa đường nó cao hơn đường
    thẳng nối chỗ nó đứng dưới sàn với chỗ nằm trước ngực (không trượt thẳng vào lòng như được nhấc lên), và người ngồi không cúi xuống bế."""
    seq = [(t, p) for t, f in track for p in [centre(f)] if p]
    if len(seq) < 3: return [{'scene': folder, 'what': f'{c["who"]} carry {c["target"]} — jumps onto the lap in an arc', 'ok': None, 'note': 'not in the frame'}]
    (_, a), (_, b) = seq[0], seq[-1]
    best = (seq[0][0], 0.0)
    for t, (x, y) in seq:
        if abs(b[0] - a[0]) < 1e-6: continue
        u = (x - a[0]) / (b[0] - a[0])
        if not 0.15 <= u <= 0.85: continue
        above = (a[1] + (b[1] - a[1]) * u) - y          # y đo xuống dưới (màn hình): dương = cao hơn đường thẳng
        if above > best[1]: best = (t, above)
    return [{'scene': folder, 'what': f'{c["who"]} carry {c["target"]} — jumps onto the lap in an arc', 'ok': best[1] >= JUMP_ARC74,
             'note': f'the pet\'s body rises {best[1] * 100:.1f} % of {c["who"]}\'s height above the straight line from the floor to the chest at {best[0]:g} s (least {JUMP_ARC74 * 100:g} %)'}]


def check_scene(folder):
    try: return check_one_scene(folder)
    finally: close_page()          # đợt 45: Chrome chung của cảnh (scene_page)


def check_one_scene(folder):
    moments = json.load(open(os.path.join(folder, 'moments.json'), encoding='utf-8'))
    checks = [m['check'] for m in moments if m.get('check')]
    if not checks and not moments: return []
    # Mọi lúc cần chụp: các dải thời gian của từng phép đo (danh sách số — `reading` của cân là chữ, bỏ qua).
    when = lambda c: [t for key in ('times', 'frames', 'empty', 'track', 'appear', 'after', 'reading', 'raised', 'nods', 'samples', 'chew',
                                    'closed', 'open', 'lifted', 'down', 'hanging', 'falling', 'blink', 'chin', 'wipe', 'shake', 'free', 'scan', 'card') if isinstance(c.get(key), list) for t in c[key] if isinstance(t, (int, float))]
    tool_times = [t for c in checks if c.get('kind') == 'care38' and isinstance(c.get('hit'), (int, float)) for t in (c['hit'] + 0.05,)]      # đợt 38 A: ngay sau lúc giọt thuốc rơi vào mắt
    tool_times += [t for c in checks if c.get('kind') == 'cage49a' for key in ('open', 'inside', 'closed', 'carried', 'lift', 'opaque') for t in c.get(key) or []]      # đợt 49 A (+ đợt 50 C: 'opaque')
    tool_times += [t for c in checks if c.get('kind') in FEED50C_KINDS for key in FEED50C_KEYS for t in c.get(key) or []]      # đợt 50 C
    tool_times += [t for c in checks if c.get('kind') == 'care42f' for key in ('spray', 'lather', 'wet', 'rinsed', 'foamUp', 'rimAt', 'brush', 'lick', 'carry', 'rub', 'happy') for t in c.get(key) or []]      # đợt 42 F
    tool_times += [t for c in checks if c.get('kind') == 'groom49b' for key in ('air', 'ripple', 'before', 'after', 'happy', 'cut', 'shag', 'fall', 'neat') for t in c.get(key) or []]      # đợt 49 B
    tool_times += [t for c in checks if c.get('kind') in ('exam50a', 'micro50a') for key in ('press', 'flinch', 'after', 'probe', 'gel', 'lying', 'card', 'at') for t in c.get(key) or []]      # đợt 50 A
    tool_times += [t for c in checks if c.get('kind') == 'shop50b' for key in ('grab', 'read', 'held', 'beam', 'beep', 'taken') for t in c.get(key) or []]      # đợt 50 B
    tool_times += [t for c in checks if c.get('kind') == 'desk54' for key in DESK54_KEYS for t in c.get(key) or []]      # đợt 54
    tool_times += [t for c in checks if c.get('kind') == 'clinic55' for key in CLINIC55_KEYS for t in c.get(key) or []]      # đợt 55
    tool_times += [t for c in checks if c.get('kind') == 'spa56' for key in SPA56_KEYS for t in c.get(key) or []]      # đợt 56
    tool_times += [t for c in checks if c.get('kind') == 'home57' for key in HOME57_KEYS for t in c.get(key) or []]      # đợt 57
    tool_times += [t for c in checks if c.get('kind') == 'desk58' for key in DESK58_KEYS for t in c.get(key) or []]      # đợt 58
    tool_times += [t for c in checks if c.get('kind') == 'surgery59' for key in SURGERY59_KEYS for t in c.get(key) or []]      # đợt 59
    tool_times += [t for c in checks if c.get('kind') == 'recovery60' for key in RECOVERY60_KEYS for t in c.get(key) or []]      # đợt 60
    tool_times += [t for c in checks if c.get('kind') == 'ward61' for key in WARD61_KEYS for t in c.get(key) or []]      # đợt 61
    tool_times += [t for c in checks if c.get('kind') == 'clinic71' for key in CLINIC71_KEYS for t in c.get(key) or []]      # đợt 71
    tool_times += [t for c in checks if c.get('kind') == 'physio73' for key in PHYSIO73_KEYS for t in c.get(key) or []]      # đợt 73
    tool_times += [t for c in checks if c.get('kind') == 'xray77' for key in XRAY77_KEYS for t in c.get(key) or []]      # đợt 77
    tool_times += [c2[0] for c in checks if c.get('kind') == 'clinic71' for c2 in c.get('counts') or []]      # đợt 71
    tool_times += [t for c in checks if c.get('kind') == 'home68' for key in HOME68_KEYS for t in c.get(key) or []]      # đợt 68
    tool_times += [t for c in checks if c.get('kind') == 'yard79' for key in YARD79_KEYS for t in c.get(key) or []]      # đợt 79
    tool_times += [t for c in checks if c.get('kind') == 'talk82' for key in TALK82_KEYS for t in c.get(key) or []]      # đợt 82
    tool_times += [t for c in checks if c.get('kind') == 'dance84' for key in DANCE84_KEYS for t in c.get(key) or []]      # đợt 84
    tool_times += [t for c in checks if c.get('kind') == 'sing85' for key in SING85_KEYS for t in c.get(key) or []]      # đợt 85
    tool_times += [t for c in checks if c.get('kind') == 'music86' for key in MUSIC86_KEYS for t in c.get(key) or []]      # đợt 86
    tool_times += [t for c in checks if c.get('kind') == 'party87' for key in PARTY87_KEYS for t in c.get(key) or []]      # đợt 87
    tool_times += [t for c in checks if c.get('kind') == 'moon93' for key in MOON93_KEYS for t in c.get(key) or []]      # đợt 93
    tool_times += [t for c in checks if c.get('kind') == 'tet89' for key in TET89_KEYS for t in c.get(key) or []]      # đợt 89
    tool_times += [t for c in checks if c.get('kind') == 'react69' for key in REACT69_KEYS for t in c.get(key) or []]      # đợt 69
    tool_times += [t for c in checks if c.get('kind') == 'face72' for key in FACE72_KEYS for t in c.get(key) or []]      # đợt 72
    tool_times += [t for c in checks if c.get('kind') == 'petAct' and c.get('r69') for key in REACT69_PET_KEYS for t in c['r69'].get(key) or []]      # đợt 69
    tool_times += [t for c in checks if c.get('kind') == 'petAct' and c.get('t70') for key in TRICKS70_KEYS for t in c['t70'].get(key) or []]      # đợt 70
    tool_times += [t for c in checks if c.get('kind') == 'petAct' and c.get('h57') for key in HOME57_PET_KEYS for t in c['h57'].get(key) or []]      # đợt 57
    tool_times += [t for c in checks if c.get('kind') == 'petAct' and c.get('m66') for key in MISCHIEF66_KEYS for t in c['m66'].get(key) or []]      # đợt 66
    tool_times += [t for c in checks if c.get('kind') == 'petAct' and c.get('p75') for key in ('air', 'landed', 'before') for t in c['p75'].get(key) or []]      # đợt 75
    tool_times += [t for c in checks if c.get('kind') == 'petAct' and c.get('l76') for t in c['l76'].get('sat') or []]      # đợt 76
    tool_times += [t for c in checks if c.get('kind') == 'petAct' and c.get('u67') for key in UPRIGHT67_KEYS for t in (c['u67'].get(key) or []) if isinstance(t, (int, float))]      # đợt 67
    shots, cuts, log = probe(folder, [t for c in checks for t in when(c)] + tool_times + [m['t'] for m in moments if isinstance(m.get('t'), (int, float))])
    scales = SCALES
    # NẤP (đợt 35): con vật thấy bao nhiêu, đầu bao nhiêu — đo bằng pixel ở lúc được hỏi.
    hide_jobs = [(c['times'][len(c['times']) // 2], c['who'], c.get('target') or c['who']) for c in checks if c['kind'] == 'petAct' and c['name'] == 'hide']
    hidden = pet_pixels_sharp(folder, hide_jobs, KEEP and os.path.join(KEEP, 'hide')) if hide_jobs else None
    results = check_props(folder, moments, cuts, log) + check_depths(folder) + check_shots(folder, log) + check_seen(folder, checks, KEEP) + check_track(folder, checks, KEEP and os.path.join(KEEP, 'track'))
    global DOG_TARGETS
    DOG_TARGETS = {c['target'] for c in checks if c.get('kind') == 'petAct' and c.get('name') in DOG_ACTS and c.get('target')}
    results += check_people_framed(folder, moments, shots)
    results += check_pov51(folder, moments)          # đợt 51
    results += check_clerk(folder, moments, shots)       # đợt 44 B
    if TORSO_CHECK: results += check_torso(folder, moments, shots)
    for c in checks:
        frames = [{a['name']: a for a in shots.get(float(t), [])} for t in c['times']]
        if c['kind'] == 'leash49c':        # đợt 49 C
            results.extend(check_leash(folder, c, shots))
            continue
        if c['kind'] == 'motion42d':       # đợt 42 D
            results.extend(check_whole_body(folder, c, shots))
            continue
        if c['kind'] == 'desk39':          # đợt 39 A
            results.extend(check_desk(folder, c, shots, scales))
            continue
        if c['kind'] in CARE_ACTIONS and c.get('track'): results.extend(check_care(folder, c, shots))
        if c['kind'] == 'prep':
            results.extend(check_prep(folder, c, shots))
            continue
        if c['kind'] == 'restrain' and c.get('track'):
            results.extend(check_restrain(folder, c, shots))
            if c.get('frames'): results.extend(check_jumps(folder, c, [{a['name']: a for a in shots.get(float(t), [])} for t in c['frames']]))
        if c['kind'] == 'showXray' and c.get('listener'): results.extend(check_gaze(folder, c, shots))
        if c['kind'] == 'readChart' and c.get('reading'): results.extend(check_reading(folder, c, shots))
        if c.get('gaze'): results.extend(check_gaze_dir(folder, c, shots))
        if c['kind'] == 'care38':
            results.extend(check_care_tools(folder, c, shots, scales))
            continue
        if c['kind'] == 'cage49a':          # đợt 49 A
            results.extend(check_cage49a(folder, c, shots, scales))
            continue
        if c['kind'] in FEED50C_KINDS:      # đợt 50 C
            results.extend(check_feed50c(folder, c, shots, scales))
            continue
        if c['kind'] == 'care42f':          # đợt 42 F
            results.extend(check_grooming(folder, c, shots, scales))
            continue
        if c['kind'] == 'shop50b':          # đợt 50 B
            results.extend(check_shop50b(folder, c, shots, scales))
            continue
        if c['kind'] == 'desk58':         # đợt 58
            results.extend(check_desk58(folder, c, shots, scales))
            continue
        if c['kind'] == 'face72':         # đợt 72
            results.extend(check_face72(folder, c, shots, scales))
            continue
        if c['kind'] == 'react69':        # đợt 69
            results.extend(check_react69(folder, c, shots, scales))
            continue
        if c['kind'] == 'home68':         # đợt 68
            results.extend(check_home68(folder, c, shots, scales))
            continue
        if c['kind'] == 'dance84':        # đợt 84
            results.extend(check_dance84(folder, c, shots, scales))
            continue
        if c['kind'] == 'talk82':         # đợt 82
            results.extend(check_talk82(folder, c, shots, scales))
            continue
        if c['kind'] == 'sing85':         # đợt 85
            results.extend(check_sing85(folder, c, shots, scales))
            continue
        if c['kind'] == 'tet89':          # đợt 89
            results.extend(check_tet89(folder, c, shots, scales))
            continue
        if c['kind'] == 'moon93':        # đợt 93
            results.extend(check_moon93(folder, c, shots, scales))
            continue
        if c['kind'] == 'party87':        # đợt 87
            results.extend(check_party87(folder, c, shots, scales))
            continue
        if c['kind'] == 'music86':        # đợt 86
            results.extend(check_music86(folder, c, shots, scales))
            continue
        if c['kind'] == 'yard79':         # đợt 79
            results.extend(check_yard79(folder, c, shots, scales))
            continue
        if c['kind'] == 'physio73':       # đợt 73
            results.extend(check_physio73(folder, c, shots, scales))
            continue
        if c['kind'] == 'xray77':       # đợt 77
            results.extend(check_xray77(folder, c, shots, scales))
            continue
        if c['kind'] == 'clinic71':       # đợt 71
            results.extend(check_clinic71(folder, c, shots, scales))
            continue
        if c['kind'] == 'ward61':         # đợt 61
            results.extend(check_ward61(folder, c, shots, scales))
            continue
        if c['kind'] == 'recovery60':     # đợt 60
            results.extend(check_recovery60(folder, c, shots, scales))
            continue
        if c['kind'] == 'surgery59':      # đợt 59
            results.extend(check_surgery59(folder, c, shots, scales))
            continue
        if c['kind'] == 'home57':         # đợt 57
            results.extend(check_home57(folder, c, shots, scales))
            continue
        if c['kind'] == 'spa56':         # đợt 56
            results.extend(check_spa56(folder, c, shots, scales))
            continue
        if c['kind'] == 'clinic55':         # đợt 55
            results.extend(check_clinic55(folder, c, shots, scales))
            continue
        if c['kind'] == 'desk54':           # đợt 54
            results.extend(check_desk54(folder, c, shots, scales))
            continue
        if c['kind'] == 'groom49b':         # đợt 49 B
            results.extend(check_groom49b(folder, c, shots, scales))
            continue
        if c['kind'] == 'exam50a':          # đợt 50 A
            results.extend(check_exam50a(folder, c, shots, scales))
            continue
        if c['kind'] == 'micro50a':         # đợt 50 A
            results.extend(check_micro50a(folder, c, shots, scales))
            continue
        if c['kind'] == 'walk':
            worst = None
            for t, frame in zip(c['times'], frames):
                who = frame.get(c['who'])
                if not who or who['feet'] is None or not who['tall']: continue
                off = (who['feet'] - who['ground']) / who['tall']
                if worst is None or abs(off) > abs(worst[1]): worst = (t, off)
            if worst is None: results.append({'scene': folder, 'what': f'{c["who"]} walking', 'ok': None, 'note': 'not in the frame'}); continue
            results.append({'scene': folder, 'what': f'{c["who"]} walking — feet on the floor', 'ok': abs(worst[1]) <= FEET,
                            'note': f'feet {worst[1] * 100:+.1f} % of height off the floor at {worst[0]:g} s (limit ±{FEET * 100:g} %)'})
            continue
        if c['kind'] == 'carry': results.extend(check_cuddle52(folder, c, scales))      # đợt 52 A
        if c['kind'] in ('putDown', 'carry'):
            # BẾ / ĐẶT XUỐNG TRONG KHUNG (đợt 35, lượt ba): ở mọi lúc đo, ≥ 70 % con vật trong khung — không thì nó "bay" vào tay từ mép
            # dưới, hay "biến mất" khỏi tay khi được đặt xuống ngoài khung (góc trung cắt ngang người bế).
            W, H = frame_size(folder)
            worst = None
            for t, frame in zip(c['times'], frames):
                pet = frame.get(c['target'])
                box = pet and (pet.get('body') or pet.get('face'))
                if not box: worst = (t, 0.0); break
                area = max(1, (box['x1'] - box['x0']) * (box['y1'] - box['y0']))
                seen = max(0, min(box['x1'], W) - max(box['x0'], 0)) * max(0, min(box['y1'], H) - max(box['y0'], 0)) / area
                if worst is None or seen < worst[1]: worst = (t, seen)
            if worst: results.append({'scene': folder, 'what': f'{c["who"]} {c["kind"]} {c["target"]} — the pet stays in the frame', 'ok': worst[1] >= 0.7,
                                      'note': f'least {worst[1] * 100:.0f} % of {c["target"]} in the frame (at {worst[0]:g} s; least 70 % at every moment measured)'})
            # MƯỢT (lượt bốn): mỗi 1/30 s suốt bước, giữa thân con vật dời ≤ 2,5 % chiều cao người bế giữa hai khung — không nhảy vào tay,
            # không rơi bịch xuống sàn.
            if c.get('samples'):
                track = [(t, {a['name']: a for a in shots.get(float(t), [])}) for t in c['samples']]
                def centre(f):
                    b, who = ((f.get(c['target']) or {}).get('parts') or {}).get('back'), f.get(c['who'])
                    if not b or not who or not who.get('tall'): return None
                    return (((b['x0'] + b['x1']) / 2 - who['x']) / who['tall'], ((b['y0'] + b['y1']) / 2 - who['ground']) / who['tall'])
                hop = biggest_jump(track, centre)
                if hop: results.append({'scene': folder, 'what': f'{c["who"]} {c["kind"]} {c["target"]} — the pet moves smoothly, no jump', 'ok': hop[1] <= PET_JUMP,
                                        'note': f'the pet\'s body moves at most {hop[1] * 100:.1f} % of {c["who"]}\'s height between two frames, measured against {c["who"]} (at {hop[0]:g} s; limit {PET_JUMP * 100:g} %)'})
                if c.get('jump74'): results.extend(check_jump74(folder, c, track, centre))
        if c['kind'] == 'putDown':
            results.extend(check_put_down(folder, c, frames))
            continue
        if c['kind'] == 'floor42e':          # đợt 42 E
            results.extend(check_floor(folder, c, frames))
            continue
        if c['kind'] == 'talk39':
            # đợt 39 C: tay trong khung ở lúc giữa (như `gesture`; tự sướng: bỏ lúc chớp sáng ở cuối) + số đo riêng của từng động tác
            hands = {**c, 'times': c['times'][:3]}
            results.extend(check_gesture(folder, hands, frames[:3]))
            results.extend(check_presenter(folder, c, frames))
            continue
        if c['kind'] == 'gesture':
            results.extend(check_gesture(folder, c, frames))
            if c['name'] in EVERYDAY_GESTURES: results.extend(check_everyday_gesture(folder, c, scales))          # đợt 39 B
            continue
        if c['kind'] == 'reaction':
            results.extend(check_reaction(folder, c, frames, log))
            continue
        if c['kind'] == 'weigh':
            results.extend(check_weigh(folder, c, frames, scales))
            if c.get('frames'): results.extend(check_jumps(folder, c, [{a['name']: a for a in shots.get(float(t), [])} for t in c['frames']]))
            continue
        if c['kind'] == 'look':
            results.extend(check_look(folder, c, scales))
            continue
        if c['kind'] == 'pill':
            results.extend(check_pill(folder, c, scales))
            results.extend(check_gape(folder, c, scales))
            results.extend(check_chin_hold(folder, c, shots, scales))
            continue
        if c['kind'] == 'worn':
            results.extend(check_worn(folder, c, frames))
            continue
        if c['kind'] == 'readChart':
            results.extend(check_chart(folder, c, frames))
            continue
        if c['kind'] == 'showXray':
            results.extend(check_xray(folder, c, frames))
            continue
        if c['kind'] in ('pair', 'pairLook'):
            if c['kind'] == 'pair': results.extend(check_pair(folder, c, shots, scales))
            continue
        if c['kind'] == 'petAct':
            results.extend(check_pet_act(folder, c, frames, hidden, [{a['name']: a for a in shots.get(float(t), [])} for t in c.get('samples', [])]))
            if c['name'] in DOG_ACTS: results.extend(check_dog_act(folder, c, frames, [{a['name']: a for a in shots.get(float(t), [])} for t in c.get('samples', [])]))
            if c.get('h57'): results.extend(check_home57_pet(folder, c, shots, scales))      # đợt 57
            if c.get('m66'): results.extend(check_mischief66(folder, c, shots, scales))      # đợt 66
            if c.get('p75'): results.extend(check_perch75(folder, c, shots))      # đợt 75
            if c.get('l76'): results.extend(check_laptop76(folder, c, shots))      # đợt 76
            if c.get('u67'): results.extend(check_upright67(folder, c, shots, scales))      # đợt 67
            if c.get('r69'): results.extend(check_react69_pet(folder, c, shots, scales))      # đợt 69
            if c.get('t70'): results.extend(check_tricks70(folder, c, shots, scales))      # đợt 70
            continue
        best, asked, lap, bent, depth144 = None, None, None, None, None
        for t, frame in zip(c['times'], frames):
            who, target = frame.get(c['who']), frame.get(c['target'])
            if not who or not target or not who['hands'] or not who['tall']: continue
            if c['to'] == 'hands':
                if not target['hands']: continue
                d = min(((h['x'] - g['x']) ** 2 + (h['y'] - g['y']) ** 2) ** 0.5 for h in who['hands'] for g in target['hands'])
            else:
                box = target['face'] if c['to'] == 'face' else target['body']
                if not box: continue
                # Con vật (đợt 30): đo tới ĐẦU / THÂN THẤY ĐƯỢC của nó, không tới khung chụp — khung ấy của con mèo ngồi cạnh bà
                # trên sofa lan ra sau đầu gối bà, tay bà đặt trên gối mình vẫn "chạm" (0,0 %), cả hai người chấm đều thấy hụt.
                seen = visible_points(target, frame) if not target['person'] and not target.get('carried') else None
                if seen is not None:
                    if not seen: continue
                    d = min(((h['x'] - p['x']) ** 2 + (h['y'] - p['y']) ** 2) ** 0.5 for h in who['hands'] for p in seen)
                else:
                    d = min(gap(h, box) for h in who['hands'])
            if best is None or d / who['tall'] < best[1]: best = (t, d / who['tall'])
            if t == c['times'][len(c['times']) // 2]:
                asked = (t, d / who['tall'])
                # ĐỢT 144: CHIỀU SÂU — trên hình phẳng bàn tay "chạm" thân người kia mà hai người cách nhau 430 đơn vị chiều sâu (mẹ ngồi ghế
                # dài sau lưng bé, tay buông trên đùi — demo đợt 141 qua được dòng trên). Con vật đang được bế thì thôi.
                rw, rt = who.get('room') or {}, target.get('room') or {}
                if isinstance(rw.get('z'), (int, float)) and isinstance(rt.get('z'), (int, float)) and not target.get('carried'):
                    depth144 = (t, abs(rw['z'] - rt['z']), bool(who.get('counter44b')) != bool(target.get('counter44b')))
                # Tay gần đích nhất mà lại nằm trên đùi / gối của chính mình (người ngồi vuốt con vật): chưa chạm tới nó.
                if who.get('seated') and c['kind'] != 'carry' and not target['person']:
                    near = min(who['hands'], key=lambda h: min(((h['x'] - p['x']) ** 2 + (h['y'] - p['y']) ** 2) ** 0.5 for p in seen) if seen else gap(h, box))
                    if on_lap(near, who, target, seen): lap = t
                # CÚI (đợt 31): người ngồi cúi qua đầu gối tới con vật dưới sàn không quá SEATED_LEAN độ — 40° (đợt 30) là gập
                # người gần nửa vuông góc, mèo vẫn đứng sau ống chân.
                if who.get('seated') and not target['person'] and who.get('lean') is not None:
                    bent = (t, who['lean'])
        if best is None: results.append({'scene': folder, 'what': f'{c["who"]} {c["kind"]} {c["target"]}', 'ok': None, 'note': 'not both in the frame'}); continue
        # Chấm ở LÚC GIỮA — lúc moments.json hỏi người chấm (đợt 29: lấy lúc gần nhất trong ba lúc thì "đạt" dù lúc được hỏi hai
        # tay ông còn buông bên hông). Không đo được lúc ấy thì lấy lúc gần nhất.
        judged = asked or best
        results.append({'scene': folder, 'what': f'{c["who"]} {c["kind"]} {c["target"]} — hand reaches', 'ok': judged[1] <= REACH,
                        'note': f'{judged[1] * 100:.1f} % of height at {judged[0]:g} s, the moment asked about (closest {best[1] * 100:.1f} % at {best[0]:g} s; limit {REACH * 100:g} %)'})
        if depth144 is not None:
            limit = COUNTER_REACH144 if depth144[2] else DEPTH_REACH144
            results.append({'scene': folder, 'what': f'{c["who"]} {c["kind"]} {c["target"]} — within reach in depth', 'ok': depth144[1] <= limit,
                            'note': f'{depth144[1]:.0f} units of depth apart at {depth144[0]:g} s, the moment asked about (limit {limit}' + (' — across the counter' if depth144[2] else '') + ') — a hand only reaches in its own plane'})
        # Lượt bốn — CHẠM THẬT ở lúc được hỏi (lúc giữa): đo nhiệt — ĐẦU ĐO (khung nhiệt kế) sát hình đầu / thân con vật; cho thuốc — CẢ HAI
        # bàn tay sát hình đầu nó (một tay ở mõm, một tay đỡ cằm). Lượt ba: nhiệt kế lơ lửng sau đuôi con mèo, tay đỡ buông ở eo.
        if c['kind'] in ('takeTemp', 'givePill') and asked:
            t = asked[0]; frame = frames[c['times'].index(t)] if t in c['times'] else {}
            who, pet = frame.get(c['who']), frame.get(c['target'])
            drawn = list(((pet or {}).get('parts') or {}).items())
            if who and who.get('tall') and drawn:
                if c['kind'] == 'takeTemp':
                    tool = next((g for g in ((scales.get(('care', float(t))) or {}).get(c['who']) or {}).get('gadgets', []) if g['kind'] == 6), None)
                    if tool:
                        tb = {'x0': tool['x'] - tool['w'] / 2, 'x1': tool['x'] + tool['w'] / 2, 'y0': tool['y'] - tool['h'] / 2, 'y1': tool['y'] + tool['h'] / 2}
                        g = min(max(0, b['x0'] - tb['x1'], tb['x0'] - b['x1']) ** 2 + max(0, b['y0'] - tb['y1'], tb['y0'] - b['y1']) ** 2 for _, b in drawn) ** 0.5 / who['tall']
                        results.append({'scene': folder, 'what': f'{c["who"]} takeTemp {c["target"]} — the thermometer touches it', 'ok': g <= TIP_TOUCH,
                                        'note': f'the thermometer is {g * 100:.1f} % of height from {c["target"]}\'s body at {t:g} s (limit {TIP_TOUCH * 100:g} %)'})
                    else: results.append({'scene': folder, 'what': f'{c["who"]} takeTemp {c["target"]} — the thermometer touches it', 'ok': False, 'note': f'no thermometer in the hand at {t:g} s'})
                else:
                    head = dict(drawn).get('head') or drawn[0][1]
                    gaps = sorted(max(0, head['x0'] - h['box']['x1'], h['box']['x0'] - head['x1'], head['y0'] - h['box']['y1'], h['box']['y0'] - head['y1']) / who['tall'] for h in who['hands'] if h.get('box'))
                    ok = len(gaps) == 2 and gaps[-1] <= TOUCH
                    results.append({'scene': folder, 'what': f'{c["who"]} givePill {c["target"]} — both hands on its head', 'ok': ok,
                                    'note': f'hands {", ".join(f"{x * 100:.1f} %" for x in gaps)} of height from {c["target"]}\'s head at {t:g} s (limit {TOUCH * 100:g} % each)'})
        if bent is not None:
            results.append({'scene': folder, 'what': f'{c["who"]} {c["kind"]} {c["target"]} — leans no more than {SEATED_LEAN:g}°', 'ok': bent[1] <= SEATED_LEAN + 0.5,
                            'note': f'the body leans {bent[1]:.0f}° at {bent[0]:g} s, the moment asked about (limit {SEATED_LEAN:g}°)'})
        if lap is not None:
            results.append({'scene': folder, 'what': f'{c["who"]} {c["kind"]} {c["target"]} — hand off the own lap', 'ok': False,
                            'note': f'the hand rests on {c["who"]}\'s own thigh / knee at {lap:g} s, the moment asked about'})
        if c['kind'] == 'carry' and c.get('only') != 'reach':
            # BẾ: ở lúc đo cuối, con vật nằm TRONG VÒNG TAY — hình nó trong hình người bế, giữa thân nằm trong khung thân người
            # ấy. Chỉ đo tay thì con mèo bay ra mép khung (đợt 29, người ngồi sofa bế mèo) vẫn "đạt": tay chạm khung con mèo lúc
            # nhấc nó lên.
            # Ở LÚC GIỮA (lúc được hỏi) và lúc cuối — đợt 29: lúc 50 % lượt con mèo còn ngồi dưới sàn cạnh ống chân bà. Giữa thân con
            # vật phải ở NỬA TRÊN thân người bế (trước ngực), không chỉ trong khung thân.
            for t, frame in list(zip(c['times'], frames))[len(c['times']) // 2:]:
                who, pet = frame.get(c['who']), frame.get(c['target'])
                box = pet and pet.get('body')
                held = bool(who and who.get('body') and pet and pet.get('carried') and box)
                if held:
                    cx, cy, body = (box['x0'] + box['x1']) / 2, (box['y0'] + box['y1']) / 2, who['body']
                    # Người NGỒI: khung thân kéo tới bàn chân — vạch là đường mặt ghế (con vật trên lòng, trước ngực).
                    low = who['seat']['y'] if who.get('seated') and who.get('seat') else body['y0'] + (body['y1'] - body['y0']) * 0.6
                    # Đợt 52 A — thế ôm gọn: ĐẦU con vật ở trước ngực — tâm khung mặt nó trong 70 % trên của khung người (trẻ con đầu chibi
                    # chiếm quá nửa khung: 60 % chỉ vừa qua cằm), thân nó gập ngay dưới — tâm khung thân trong 85 % trên; người ngồi vẫn đo
                    # giữa thân trên lòng như cũ.
                    face = pet.get('face')
                    if face and not who.get('seated'):
                        fy = (face['y0'] + face['y1']) / 2
                        held = body['x0'] <= cx <= body['x1'] and body['y0'] <= fy <= body['y0'] + (body['y1'] - body['y0']) * 0.7 and cy <= body['y0'] + (body['y1'] - body['y0']) * 0.85
                    else: held = body['x0'] <= cx <= body['x1'] and body['y0'] <= cy <= low
                results.append({'scene': folder, 'what': f'{c["who"]} {c["kind"]} {c["target"]} — in the arms at {t:g} s', 'ok': held,
                                'note': 'the pet is held against the chest' if held else 'the pet is not in the arms' if not (pet and pet.get('carried')) else 'the pet is held low or away from the body'})
        # Chân của mọi người ở lúc tay gần đích nhất; người NGỒI trên hộp: mông trên mặt ghế (đợt 29).
        frame = frames[c['times'].index(best[0])]
        for name, a in frame.items():
            if not a['person'] or a['feet'] is None or not a['tall'] or ((a.get('floor42e') or {}).get('lie') or 0) > 0.05: continue          # đợt 42 E: người nằm — đo riêng (`floor42e`)
            off = (a['feet'] - a['ground']) / a['tall']
            if abs(off) > FEET: results.append({'scene': folder, 'what': f'{name} feet on the floor during {c["kind"]}', 'ok': False, 'note': f'{off * 100:+.1f} % of height at {best[0]:g} s'})
            seat = a.get('seat')
            if a['seated'] and seat and seat.get('top') is not None:
                off = (seat['y'] - seat['top']) / a['tall']
                results.append({'scene': folder, 'what': f'{name} seated on the seat during {c["kind"]}', 'ok': abs(off) <= FEET,
                                'note': f'seat line {off * 100:+.1f} % of height ' + ('below' if off > 0 else 'above') + f' the top of the seat at {best[0]:g} s (limit ±{FEET * 100:g} %; above = floating, below = sunk in)'})
    return results


# ĐỢT 50 A — phòng khám: sờ nắn, siêu âm, kính hiển vi (số đo từ `set.careProbe()` → `c50a` của người và con vật; mặt con vật ở `c38` / `c42`).
HANDS_ON_50A = 0.025   # sờ nắn: mỗi bàn tay cách khung thân con vật ≤ 2,5 % chiều cao người …
BELLY_LOW_50A = 0.25   # … và (bụng) tâm bàn tay ở dưới 25 % trên của khung thân — không trên sống lưng
PROBE_ON_50A = 0.025   # siêu âm: mặt đầu dò cách khung thân con vật ≤ 2,5 % chiều cao người, ở 60 % dưới của khung thân (bụng)
GEL_ON_50A = 0.02      # … lớp gel nằm trong khung thân (lấn ≤ 2 %)
SIDE_LOW_50A = 0.9     # … con vật nằm nghiêng (mức ≥ 0,9) suốt lúc rà
CARD_OVER_50A = 0.15   # … thẻ ảnh siêu âm che khung đầu con vật / đầu người ≤ 15 %
EYE_AT_50A = 0.06      # kính hiển vi: giữa hai mắt cách đỉnh thị kính ≤ 6 % chiều cao người …
KNOB_AT_50A = 0.05     # … lòng bàn tay gần cách núm chỉnh ≤ 5 %
FACE_COVER_50A = 0.3   # một bàn tay / dụng cụ che ≥ 30 % mặt con vật là "che mặt" — cho phép ở ≤ 25 % các lúc đo


def check_exam50a(folder, c, shots, scales):
    """ĐỢT 50 A: sờ nắn — hai bàn tay trên bụng / sườn ở mọi nhịp ấn, ấn từng nhịp, con vật giật mình khẽ rồi yên; siêu âm — con vật nằm nghiêng, gel
    trên bụng, mặt đầu dò trên bụng suốt lúc rà, thẻ ảnh hiện mà không che mặt ai, con vật dậy sau đó. Cả hai: không bàn tay / dụng cụ nào che mặt nó lâu."""
    name, who_n, pet_n = c['name'], c['who'], c['target']
    care = lambda t: scales.get(('care', float(t))) or {}
    person = lambda t: (care(t).get(who_n) or {}).get('c50a') or {}
    pet = lambda t: (care(t).get(pet_n) or {}).get('c50a') or {}
    frame = lambda t: {a['name']: a for a in shots.get(float(t), [])}
    H = lambda t: care(t).get('@H') or frame_size(folder)[1]
    tall = lambda t: (frame(t).get(who_n) or {}).get('tall') or 0
    out = []

    def row(text, ok, note): out.append({'scene': folder, 'what': f'{who_n} {name} {pet_n} — {text}', 'ok': ok, 'note': note})

    def body(t):
        b = pet(t).get('body')
        return box_of(b) if b else None

    def point_gap(p, b): return (max(0, b['x0'] - p['x'], p['x'] - b['x1']) ** 2 + max(0, b['y0'] - p['y'], p['y'] - b['y1']) ** 2) ** 0.5

    def overlap(a, b): return max(0, min(a['x1'], b['x1']) - max(a['x0'], b['x0'])) * max(0, min(a['y1'], b['y1']) - max(a['y0'], b['y0']))

    def covered(t):
        # MẶT con vật: hai mắt và miệng, nới ra 35 % khoảng hai mắt (như đợt 49 B); bàn tay: ô vuông 6 % chiều cao người; đầu dò / lọ gel: phần đặc.
        q = care(t).get(pet_n) or {}
        eyes = [e for e in ((q.get('c38') or {}).get('eyes') or []) if e]
        mouth = (q.get('c42') or {}).get('mouth')
        if not eyes or not mouth or not tall(t): return None
        pad = max(0.35 * (abs(eyes[0]['x'] - eyes[-1]['x']) if len(eyes) > 1 else 0), 3)
        xs = [e['x'] for e in eyes] + [mouth['x']]; ys = [e['y'] for e in eyes] + [mouth['y']]
        fb = {'x0': min(xs) - pad, 'x1': max(xs) + pad, 'y0': min(ys) - pad, 'y1': max(ys) + pad}
        area = max(1, (fb['x1'] - fb['x0']) * (fb['y1'] - fb['y0']))
        r = 0.03 * tall(t)
        boxes = [{'x0': h['x'] - r, 'x1': h['x'] + r, 'y0': h['y'] - r, 'y1': h['y'] + r} for h in (frame(t).get(who_n) or {}).get('hands') or [] if 'x' in h]
        tool = person(t).get('solid') or person(t).get('tool')
        if tool: boxes.append(box_of(tool))
        return max([overlap(b, fb) / area for b in boxes] or [0])

    if name == 'palpate':
        work, belly = c['press'], c.get('part', 'belly') == 'belly'
        on = []
        for t in work:
            b, hands = body(t), [h for h in (frame(t).get(who_n) or {}).get('hands') or [] if h.get('box')]
            if not b or not tall(t) or len(hands) < 2: on.append((t, None)); continue
            gaps = [box_gap(h['box'], b) / tall(t) for h in hands]
            low = all((h['y'] - b['y0']) / max(1, b['y1'] - b['y0']) >= BELLY_LOW_50A for h in hands) if belly else True
            on.append((t, max(gaps) if low else 1))
        seen = [x for x in on if x[1] is not None]
        good = [x for x in seen if x[1] <= HANDS_ON_50A]
        worst = max(seen, key=lambda x: x[1], default=None)
        row(f'both hands on its {"belly" if belly else "flanks"} ({len(on)} moments)', len(on) >= 4 and len(good) >= 0.8 * len(on),
            f'both hands within {HANDS_ON_50A * 100:g} % of height of its body' + (' (on the lower part)' if belly else '') + f' at {len(good)} of {len(on)} moments' + (f'; worst {worst[1] * 100:.1f} % at {worst[0]:g} s' if worst else ''))
        press = [person(t).get('press', 0) for t in work]
        row('it presses in beats (kneading)', max(press) >= 0.6 and min(press) <= 0.35, f'press {min(press):.2f}…{max(press):.2f} over the beats (want ≥ 0.6 and ≤ 0.35)')
        flinch = [pet(t).get('flinch', 0) for t in c['flinch']]; ears = [pet(t).get('ears', 0) for t in c['flinch']]
        row('it reacts mildly (a small flinch, ears back), then calms', max(flinch) >= 0.5 and min(ears) < ears[0] - 0.3 and pet(c['after'][0]).get('flinch', 1) == 0,
            f'flinch up to {max(flinch):.2f}, ears {ears[0]:+.2f} → {min(ears):+.2f}, flinch {pet(c["after"][0]).get("flinch", 0):.2f} after')
    else:
        lying = [pet(t).get('side', 0) for t in c['lying'] if pet(t)]
        low = [pet(t).get('low', 0) for t in c['lying'] if pet(t)]
        row('it lies on its side', bool(lying) and min(lying[2:] or lying) >= SIDE_LOW_50A and max(low) >= 30, f'lying {min(lying[2:] or lying or [0]):.2f} at least while scanned (want ≥ {SIDE_LOW_50A}); body lowered {max(low or [0]):.0f} frame units')
        gel = []
        for t in c['gel']:
            g, b = pet(t).get('gel'), body(t)
            gel.append(bool(g and b and tall(t) and box_gap(box_of(g), b) / tall(t) <= GEL_ON_50A and box_of(g)['y0'] >= b['y0'] + 0.3 * (b['y1'] - b['y0'])))
        row('gel on its belly', all(gel), f'gel on the lower part of its body at {sum(gel)} of {len(gel)} moments')
        tips = []
        for t in c['probe']:
            p, b = person(t), body(t)
            if not p.get('tip') or p.get('kind') != 46 or not b or not tall(t): tips.append((t, None)); continue
            inside = (p['tip']['y'] - b['y0']) / max(1, b['y1'] - b['y0']) >= 0.4
            tips.append((t, point_gap(p['tip'], b) / tall(t) if inside else 1))
        seen = [x for x in tips if x[1] is not None]
        good = [x for x in seen if x[1] <= PROBE_ON_50A]
        worst = max(seen, key=lambda x: x[1], default=None)
        row(f'the probe on its belly ({len(tips)} moments)', len(tips) >= 4 and len(good) >= 0.85 * len(tips),
            f'probe face within {PROBE_ON_50A * 100:g} % of height of the lower part of its body at {len(good)} of {len(tips)} moments' + (f'; worst {worst[1] * 100:.1f} % at {worst[0]:g} s' if worst else ''))
        cards, cover = [], []
        for t in c['card']:
            card = person(t).get('card')
            cards.append(bool(card and person(t).get('scan', 0) > 0.9))
            if card:
                cb = box_of(card)
                heads = [box_of(h) for h in (pet(t).get('head'), (care(t).get(who_n) or {}).get('head')) if h]
                cover.append(max([overlap(cb, h) / max(1, (h['x1'] - h['x0']) * (h['y1'] - h['y0'])) for h in heads] or [0]))
        row('a scan picture is shown, off the faces', all(cards) and bool(cover) and max(cover) <= CARD_OVER_50A, f'scan card at {sum(cards)} of {len(cards)} moments, covering at most {max(cover or [0]) * 100:.0f} % of a head (limit {CARD_OVER_50A * 100:g} %)')
        after = pet(c['after'][-1])
        row('it gets up after, the gel gone', after.get('side', 1) <= 0.05 and not after.get('gel') and person(c['after'][-1]).get('kind') == 0, f'lying {after.get("side", 0):.2f}, gel ' + ('gone' if not after.get('gel') else 'STILL there') + f', tool {person(c["after"][-1]).get("kind")}')
        work = c['probe']
        when = c['times'][1]
        tool = person(when).get('solid')
        size = max(tool['w'], tool['h']) / H(when) if tool else 0
        row('the probe big enough on screen', size >= TOOL_SEEN, f'the probe is {size * 100:.1f} % of the frame height at {when:g} s (least {TOOL_SEEN * 100:g} %)')
    cov = [x for x in (covered(t) for t in work) if x is not None]
    row('nothing covers its face for long', bool(cov) and sum(1 for x in cov if x >= FACE_COVER_50A) <= 0.25 * len(cov), f'a hand or the tool covers ≥ {FACE_COVER_50A * 100:g} % of its face at {sum(1 for x in cov if x >= FACE_COVER_50A)} of {len(cov)} moments (at most 25 %; most {max(cov) * 100:.0f} %)' if cov else 'face not measured')
    return out


def check_micro50a(folder, c, shots, scales):
    """ĐỢT 50 A: soi kính hiển vi — mắt ở thị kính, tay ở núm chỉnh suốt lúc soi, cúi người tới; rồi đứng thẳng lên."""
    who_n = c['who']
    care = lambda t: scales.get(('care', float(t))) or {}
    person = lambda t: (care(t).get(who_n) or {}).get('c50a') or {}
    tall = lambda t: ({a['name']: a for a in shots.get(float(t), [])}.get(who_n) or {}).get('tall') or 0
    out = []

    def row(text, ok, note): out.append({'scene': folder, 'what': f'{who_n} lookMicroscope — {text}', 'ok': ok, 'note': note})

    eyes, knobs, bent = [], [], []
    for t in c['at']:
        p = person(t)
        bent.append(p.get('micro', 0))
        if not c.get('prop') or not tall(t): continue
        if p.get('eyeL') and p.get('eyeR') and p.get('eyepiece'):
            e = {'x': (p['eyeL']['x'] + p['eyeR']['x']) / 2, 'y': (p['eyeL']['y'] + p['eyeR']['y']) / 2}
            eyes.append(((e['x'] - p['eyepiece']['x']) ** 2 + (e['y'] - p['eyepiece']['y']) ** 2) ** 0.5 / tall(t))
        if p.get('palm') and p.get('knobAt'): knobs.append(((p['palm']['x'] - p['knobAt']['x']) ** 2 + (p['palm']['y'] - p['knobAt']['y']) ** 2) ** 0.5 / tall(t))
    row('bends over to the eyepiece', min(bent or [0]) >= 0.9, f'bent {min(bent or [0]):.2f} at least while looking (want ≥ 0.9)')
    if c.get('prop'):
        row(f'an eye at the eyepiece ({len(c["at"])} moments)', len(eyes) == len(c['at']) and max(eyes or [1]) <= EYE_AT_50A, f'eyes {min(eyes or [1]) * 100:.1f}…{max(eyes or [1]) * 100:.1f} % of height from the top of the eyepiece (limit {EYE_AT_50A * 100:g} %)')
        row('a hand on the focus knob', len(knobs) == len(c['at']) and max(knobs or [1]) <= KNOB_AT_50A, f'palm {min(knobs or [1]) * 100:.1f}…{max(knobs or [1]) * 100:.1f} % of height from the knob (limit {KNOB_AT_50A * 100:g} %)')
        turns = len({person(t).get('knob') for t in c['at']})
        row('turns the knob a few notches', turns >= 3, f'{turns} different knob notches while looking (want ≥ 3)')
    row('straightens up after', person(c['after'][0]).get('micro', 1) <= 0.05, f'bent {person(c["after"][0]).get("micro", 0):.2f} after')
    return out


# ĐỢT 50 B — CỬA HÀNG & QUẦY THU NGÂN (`shop50b`, set3d `careProbe` → `c50b`): lấy hàng trên kệ, quét mã vạch. Mọi độ dài theo chiều cao người trên màn hình.
SHOP_SHELF = 0.04          # lòng bàn tay cách khung ảnh kệ ≤ chừng ấy lúc nắm lấy món hàng
SHOP_HOLD = 0.06           # tâm món hàng cách lòng bàn tay cầm nó ≤ chừng ấy (món hàng treo dưới / nằm trên nắm tay)
SHOP_BEAM = 0.015          # cuối tia đỏ (vạch quét) cách khung món hàng ≤ chừng ấy
SHOP_BEAM_SHARE = 0.8      # … ở ít nhất chừng ấy phần các lúc đo trong khi tia bật
SHOP_FACE = 0.15          # quét món hàng của khách: đầu người này che đầu người kia ≤ chừng ấy phần diện tích đầu nhỏ hơn (lượt hai: đầu khách che nửa mặt thu ngân)
SHOP_AIM = 60              # hướng máy quét (ô kính → cuối tia) lệch hướng ô kính → tâm món hàng ≤ chừng ấy độ (máy sát món hàng to: lệch nhỏ thành góc lớn) — và ô kính NGOÀI món hàng


def check_shop50b(folder, c, shots, scales):
    """ĐỢT 50 B: lấy hàng — lúc nắm, bàn tay ở kệ (có kệ) và món hàng trong tay; lúc đọc — món hàng trước người, mặt nhãn; cuối bước vẫn cầm.
    Quét mã — món hàng trong tay thu ngân (nhận từ khách), máy quét chĩa vào nó, vạch quét đỏ chạm món hàng, "bíp" và thẻ giá."""
    name, who_n = c['name'], c['who']
    care = lambda t: scales.get(('care', float(t))) or {}
    me = lambda t: (care(t).get(who_n) or {}).get('c50b') or {}
    frame = lambda t: {a['name']: a for a in shots.get(float(t), [])}
    tall = lambda t: (frame(t).get(who_n) or {}).get('tall') or 0
    out = []

    def row(text, ok, note): out.append({'scene': folder, 'what': f'{who_n} {name} — {text}', 'ok': ok, 'note': note})

    def bx(b): return {'x0': b['x'] - b['w'] / 2, 'x1': b['x'] + b['w'] / 2, 'y0': b['y'] - b['h'] / 2, 'y1': b['y'] + b['h'] / 2}

    def pgap(p, b): return (max(0, b['x0'] - p['x'], p['x'] - b['x1']) ** 2 + max(0, b['y0'] - p['y'], p['y'] - b['y1']) ** 2) ** 0.5

    def held(t):
        q = me(t)
        if not q.get('goods') or not q.get('hand') or not tall(t): return None
        g = q['goods']
        return ((g['x'] - q['hand']['x']) ** 2 + (g['y'] - q['hand']['y']) ** 2) ** 0.5 / tall(t) - 0.5 * max(g['w'], g['h']) / tall(t)
    if name == 'takeFromShelf':
        for t in c.get('grab') or []:
            q = me(t)
            if not tall(t): row('a hand takes the product off the shelf', None, f'not in the frame at {t:g} s'); continue
            d = held(t)
            if c.get('target'):
                shelf = q.get('shelf')
                gap = pgap(q['hand'], bx(shelf)) / tall(t) if shelf and q.get('hand') else None
                row('the hand is at the shelf', gap is not None and gap <= SHOP_SHELF, f'palm {gap * 100:.1f} % of height from the shelf at {t:g} s (limit {SHOP_SHELF * 100:g} %)' if gap is not None else f'no hand / shelf measured at {t:g} s')
            row('the product is in the hand', d is not None and d <= SHOP_HOLD, f'product {d * 100:.1f} % of height from the palm at {t:g} s (limit {SHOP_HOLD * 100:g} %)' if d is not None else f'no product in hand at {t:g} s')
        for t in c.get('read') or []:
            q = me(t)
            row('reads the label (product held up, label side out)', bool(q.get('goods')) and q.get('label') is True, f'product {"in hand" if q.get("goods") else "missing"}, {"label" if q.get("label") else "back"} side at {t:g} s')
        for t in c.get('held') or []:
            d = held(t)
            row('keeps holding the product', d is not None and d <= SHOP_HOLD, f'product {d * 100:.1f} % of height from the palm at {t:g} s' if d is not None else f'no product in hand at {t:g} s')
        return out
    for t in c.get('taken') or []:
        d = held(t)
        row("the product is in the cashier's hand (taken from the customer)", d is not None and d <= SHOP_HOLD, f'product {d * 100:.1f} % of height from the palm at {t:g} s' if d is not None else f'no product in hand at {t:g} s')
    hits, aims, notes = 0, [], []
    for t in c.get('beam') or []:
        q = me(t)
        if not q.get('beam') or not q.get('beamEnd') or not q.get('goods') or not q.get('window') or not tall(t): notes.append(f'{t:g} s: no beam / product'); continue
        g, e, w = bx(q['goods']), q['beamEnd'], q['window']
        gap = pgap(e, g) / tall(t)
        hits += gap <= SHOP_BEAM
        import math
        a1, a2 = math.atan2(e['y'] - w['y'], e['x'] - w['x']), math.atan2(q['goods']['y'] - w['y'], q['goods']['x'] - w['x'])
        aims.append(abs((math.degrees(a1 - a2) + 180) % 360 - 180) if pgap(w, g) > 0 else 180.0)          # ô kính trong món hàng: không phải "chĩa vào" 
        notes.append(f'{t:g} s: {gap * 100:.1f} %')
    n = len(c.get('beam') or [])
    row('the red scan line touches the product', n > 0 and hits >= SHOP_BEAM_SHARE * n, f'{hits}/{n} moments with the end of the beam ≤ {SHOP_BEAM * 100:g} % of height from the product ({", ".join(notes[:6])})')
    row('the scanner is aimed at the product', bool(aims) and max(aims) <= SHOP_AIM, (f'beam off the product centre by at most {max(aims):.0f}°' if aims else 'no beam measured') + f' (limit {SHOP_AIM}°, the scanner outside the product)')
    if c.get('target'):
        worst = None
        for t in (c.get('taken') or []) + (c.get('beam') or []) + (c.get('beep') or []):
            a, b = (care(t).get(who_n) or {}).get('head'), (care(t).get(c['target']) or {}).get('head')
            if not a or not b: continue
            A, B = bx(a), bx(b)
            share = max(0, min(A['x1'], B['x1']) - max(A['x0'], B['x0'])) * max(0, min(A['y1'], B['y1']) - max(A['y0'], B['y0'])) / max(1, min(a['w'] * a['h'], b['w'] * b['h']))
            if worst is None or share > worst[1]: worst = (t, share)
        row(f'both faces stay visible ({who_n} and {c["target"]} do not cover each other)', None if worst is None else worst[1] <= SHOP_FACE,
            f'the two heads overlap by at most {worst[1] * 100:.0f} % of the smaller head (at {worst[0]:g} s; limit {SHOP_FACE * 100:g} %)' if worst else 'no heads measured')
    for t in c.get('beep') or []:
        q = me(t)
        row('bíp: a green flash and the price card', q.get('beep', 0) > 0.5 and q.get('readout', 0) > 0.5, f'beep {q.get("beep", 0)}, price card {q.get("readout", 0)} at {t:g} s')
    return out




# ĐỢT 55 — THỦ THUẬT THÚ Y (`clinic55`, set3d `careProbe` → `c55` của người và con vật): lấy máu, xi lanh cho uống, nhỏ gáy, rọ mõm, test nhanh. Mọi
# độ dài theo chiều cao người trên màn hình.
TIP_ON_55 = 0.06            # đầu kim / vòi cách ống chân / miệng con vật ≤ chừng ấy × chiều cao người
KIT_TALL_55 = 0.035         # khay test cao ≥ chừng ấy × chiều cao khung (vạch đọc được)
CLINIC55_KEYS = ('tool', 'filled', 'lifted', 'lick', 'drops', 'mark', 'worn', 'off', 'kit', 'drop', 'lineC', 'lineT', 'noT')


def check_clinic55(folder, c, shots, scales):
    """ĐỢT 55: đầu kim ở ống chân con vật và máu dâng, chân được nhấc; vòi xi lanh ở miệng và con vật liếm mép; tuýp trên gáy, giọt rơi, vệt thuốc còn lại;
    rọ mõm trên mõm sau khi đeo / hết sau khi tháo; khay test đủ to, giọt mẫu, vạch C (và T chỉ khi dương tính)."""
    name, who_n, pet_n = c['name'], c['who'], c.get('target')
    care = lambda t: scales.get(('care', float(t))) or {}
    person = lambda t: (care(t).get(who_n) or {}).get('c55') or {}
    pet = lambda t: (care(t).get(pet_n) or {}).get('c55') or {} if pet_n else {}
    frame = lambda t: {a['name']: a for a in shots.get(float(t), [])}
    tall = lambda t: (frame(t).get(who_n) or {}).get('tall') or 0
    out = []

    def row(text, ok, note): out.append({'scene': folder, 'what': f'{who_n} {name}' + (f' {pet_n}' if pet_n and name != 'rapidTest' else '') + f' — {text}', 'ok': ok, 'note': note})

    def tip_gap(t, part):
        tip, el = person(t).get('tip'), pet(t).get(part)
        if not tip or not el or not tall(t): return None
        return box_gap({'x0': tip['x'], 'x1': tip['x'], 'y0': tip['y'], 'y1': tip['y']}, box_of(el)) / tall(t)

    def near(times, part, label):
        gaps = [(t, tip_gap(t, part)) for t in times]
        seen = [g for g in gaps if g[1] is not None]
        good = [g for g in seen if g[1] <= TIP_ON_55]
        worst = max(seen, key=lambda g: g[1], default=None)
        row(f'the {label} is at its {"leg" if part == "leg" else "mouth"} ({len(times)} moments)', bool(seen) and len(good) >= 0.8 * len(times),
            f'within {TIP_ON_55 * 100:g} % of height at {len(good)} of {len(times)} moments' + (f'; worst {worst[1] * 100:.1f} % at {worst[0]:g} s' if worst else '; not measured'))

    def shown(times, getter, label, want=True):
        got = [bool(getter(t)) for t in times]
        row(label, all(g == want for g in got) and bool(times), f'{sum(got)} of {len(times)} moments show it' + ('' if want else ' (want none)'))

    if name == 'drawBlood':
        near(c['tool'], 'leg', 'needle')
        row('blood fills the syringe', person(c['filled'][0]).get('blood', 0) >= 0.9, f'blood {person(c["filled"][0]).get("blood", 0):.2f} at the end (want ≥ 0.9)')
        lifted = [((care(t).get(pet_n) or {}).get('c38') or {}).get('lift', 0) for t in c['lifted']]
        row('the paw is held up while the blood is drawn', bool(lifted) and min(lifted) >= 0.9, f'paw lifted {min(lifted or [0]):.2f} at least (want ≥ 0.9)')
    elif name == 'oralSyringe':
        near(c['tool'], 'lips', 'syringe tip')
        dose = [person(t).get('dose', 1) for t in c['tool']]
        row('the medicine empties out of the syringe', dose[0] - dose[-1] >= 0.6, f'dose {dose[0]:.2f} → {dose[-1]:.2f}')
        lick = [pet(t).get('lick', 0) for t in c['lick']]
        row('the pet licks its lips after', max(lick or [0]) >= 0.6, f'lick up to {max(lick or [0]):.2f} (want ≥ 0.6)')
    elif name == 'spotOn':
        def above(t):
            tip, head = person(t).get('tip'), pet(t).get('head')
            return tip and head and tall(t) and tip['y'] <= box_of(head)['y1'] and abs(tip['x'] - head['x']) <= 0.25 * tall(t)
        shown(c['tool'], above, 'the tube is held over its neck, pointing down')
        shown(c['drops'], lambda t: person(t).get('drop'), 'drops fall from the tube')
        shown(c['mark'], lambda t: pet(t).get('spot'), 'a wet spot-on mark stays on the scruff')
    elif name == 'putMuzzle':
        shown(c['tool'], lambda t: person(t).get('kind') == 64, 'the muzzle is in hand before it goes on')
        def worn(t):
            m, h = pet(t).get('muzzle'), pet(t).get('head')
            return m and h and box_gap(box_of(m), box_of(h)) == 0
        shown(c['worn'], worn, 'the muzzle is on its snout afterwards')
    elif name == 'removeMuzzle':
        shown(c['worn'], lambda t: pet(t).get('muzzle'), 'the muzzle is on before it is taken off')
        shown(c['off'], lambda t: pet(t).get('muzzle'), 'the muzzle is off its snout afterwards', want=False)
        shown(c['tool'], lambda t: person(t).get('kind') == 64, 'the muzzle is in hand after it comes off')
    else:
        H = frame_size(folder)[1]
        shown(c['kit'], lambda t: person(t).get('kit') and person(t)['kit']['h'] >= KIT_TALL_55 * H, f'the test kit is up in front, at least {KIT_TALL_55 * 100:g} % of the frame tall')
        drops = [bool(person(t).get('drop')) for t in c['drop']]
        row('sample drops fall onto the kit', any(drops), f'{sum(drops)} of {len(drops)} moments show a drop')
        shown(c['lineC'], lambda t: person(t).get('lineC'), 'the control line (C) shows')
        if c.get('lineT'): shown(c['lineT'], lambda t: person(t).get('lineT'), 'the test line (T) shows — positive')
        if c.get('noT'): shown(c['noT'], lambda t: person(t).get('lineT'), 'no test line (T) — negative', want=False)
    return out


# ĐỢT 56 — SPA & PHỤ KIỆN (`spa56`, set3d `careProbe` → `c56` của người và con vật): nơ, xịt thơm, khăn cổ, yếm, áo. Độ dài theo chiều cao người.
SPA56_NEAR = 0.07           # món trong tay cách chỗ đặt (đầu / vòng cổ / thân) ≤ chừng ấy × chiều cao người trước khi chuyển sang con vật
SPA56_KEYS = ('tool', 'worn', 'mist', 'fresh')
SPA56_PART = {'bow': 'head', 'bandana': 'collar', 'harness': 'body', 'shirt': 'body'}
SPA56_TOOL_PART = {'bow': 'head', 'bandana': 'collar', 'harness': 'collar', 'shirt': 'collar'}      # món trong tay tới đâu trước khi chuyển sang (yếm, áo: chui qua đầu xuống cổ)


def check_spa56(folder, c, shots, scales):
    """ĐỢT 56: món đồ trong tay tới đúng chỗ (đầu / cổ / thân) rồi CÒN LẠI trên con vật ở đúng chỗ ấy, đúng màu; xịt thơm — sương ở vòi lúc bấm, lông lấp lánh sau đó."""
    name, who_n, pet_n = c['name'], c['who'], c.get('target')
    care = lambda t: scales.get(('care', float(t))) or {}
    person = lambda t: (care(t).get(who_n) or {}).get('c56') or {}
    pet = lambda t: (care(t).get(pet_n) or {}).get('c56') or {}
    tall = lambda t: ({a['name']: a for a in shots.get(float(t), [])}.get(who_n) or {}).get('tall') or 0
    out = []

    def row(text, ok, note): out.append({'scene': folder, 'what': f'{who_n} {name} {pet_n} — {text}', 'ok': ok, 'note': note})

    def shown(times, getter, label, want=True):
        got = [bool(getter(t)) for t in times]
        row(label, all(g == want for g in got) and bool(times), f'{sum(got)} of {len(times)} moments show it' + ('' if want else ' (want none)'))

    if name == 'sprayPerfume':
        shown(c['mist'], lambda t: person(t).get('kind') == 67 and person(t).get('mist'), 'a puff of mist comes out of the bottle')
        shown(c['fresh'], lambda t: pet(t).get('fresh'), 'the coat sparkles afterwards')
        return out
    item, part = c['item'], SPA56_PART[c['item']]
    for t in c['tool']:
        tip, el, h = person(t).get('tip'), pet(t).get(SPA56_TOOL_PART[item]), tall(t)
        gap = box_gap({'x0': tip['x'], 'x1': tip['x'], 'y0': tip['y'], 'y1': tip['y']}, box_of(el)) / h if tip and el and h else None
        row(f'the {item} in hand reaches its {"head" if SPA56_TOOL_PART[item] == "head" else "neck"}', gap is not None and person(t).get('kind') == c['gadget'] and gap <= SPA56_NEAR,
            f'{gap * 100:.1f} % of height at {t:g} s (limit {SPA56_NEAR * 100:g} %)' if gap is not None else f'not measured at {t:g} s')
    def worn(t):
        m, p = pet(t).get(item), pet(t).get(part)
        return m and p and box_gap(box_of(m), box_of(p)) == 0
    shown(c['worn'], worn, f'the {item} stays on the pet, on its {part if part != "collar" else "neck"}')
    got = [(pet(t).get('colors') or {}).get(item) for t in c['worn']]
    row(f'the {item} is {c["color"]}', bool(got) and all(g == c['color'] for g in got), f'colour {", ".join(str(g) for g in got)}')
    return out


# ĐỢT 57 — Ở NHÀ (`home57`, set3d `careProbe` → `c57` của người và con vật): cần câu lông vũ, xúc cát mèo, nhặt phân; bốn động tác thú (nôn, bỏ ăn,
# đi vệ sinh khay cát, chờ ở cửa). Độ dài theo chiều cao người (việc của người) hay của con vật (`tall`).
HOME57_KEYS = ('feather', 'swipe', 'rest', 'tray', 'dig', 'clump', 'bagged', 'poop', 'grab', 'gone', 'knot')
HOME57_PET_KEYS = ('heave', 'pool', 'before', 'sniff', 'away', 'tray', 'squat', 'sand', 'sitting')
HOME57_FEATHER = 0.1        # chùm lông vũ cách đầu con vật ≤ chừng ấy × chiều cao người
HOME57_PAW = 0.02           # con vật vồ: bàn chân trước nhấc lên ≥ chừng ấy × chiều cao người so với lúc đầu
HOME57_GRAB = 0.05          # đáy túi cách cục phân ≤ chừng ấy × chiều cao người lúc nắm
HOME57_HEAVE = 0.1          # nôn: đầu hạ ≥ chừng ấy × chiều cao con vật so với lúc đầu
HOME57_FLOOR = 0.1          # vũng nôn nằm trên sàn: đáy vũng cách mặt sàn ≤ chừng ấy × chiều cao con vật
HOME57_AWAY = 0.05          # bỏ ăn: đầu lùi khỏi bát ≥ chừng ấy × chiều cao con vật, ngẩng lên ≥ 2 lần chừng ấy


def check_home57(folder, c, shots, scales):
    """ĐỢT 57 (người): lông vũ ngay trước mặt con vật, nó vồ; xẻng cắm vào khay cát, nhấc cục cát, đổ vào túi; túi tới cục phân, phân vào túi, buộc nút."""
    name, who_n, pet_n = c['name'], c['who'], c.get('target')
    care = lambda t: scales.get(('care', float(t))) or {}
    person = lambda t: (care(t).get(who_n) or {}).get('c57') or {}
    pet = lambda t: (care(t).get(pet_n) or {}).get('c57') or {}
    tall = lambda t: ({a['name']: a for a in shots.get(float(t), [])}.get(who_n) or {}).get('tall') or 0
    out = []

    def row(text, ok, note): out.append({'scene': folder, 'what': f'{who_n} {name}' + (f' {pet_n}' if pet_n else '') + f' — {text}', 'ok': bool(ok), 'note': note})

    def shown(times, getter, label, want=True):
        got = [bool(getter(t)) for t in times]
        row(label, all(g == want for g in got) and bool(times), f'{sum(got)} of {len(times)} moments show it' + ('' if want else ' (want none)'))

    if name == 'playWand':
        gaps = []
        for t in c['feather']:
            f, hd, h = person(t).get('feather'), pet(t).get('head'), tall(t)
            gaps.append(box_gap(box_of(f), box_of(hd)) / h if f and hd and h and person(t).get('kind') == 71 else None)
        near = [g for g in gaps if g is not None]
        row('the feather dances in front of the pet\'s face', len(near) == len(gaps) and bool(gaps) and max(near) <= HOME57_FEATHER,
            f'feather at most {max(near) * 100:.1f} % of height from its head (limit {HOME57_FEATHER * 100:g} %; measured {len(near)} of {len(gaps)})' if near else 'feather not measured')
        if pet_n and c.get('swipe'):
            base = (pet(c['rest'][0]).get('paw') or {}).get('y') if c.get('rest') else None
            lift = [(base - pet(t)['paw']['y']) / tall(t) for t in c['swipe'] if base is not None and pet(t).get('paw') and tall(t)]
            row('the pet bats at it with a front paw', bool(lift) and max(lift) >= HOME57_PAW, f'paw up {max(lift) * 100:.1f} % of height at best (least {HOME57_PAW * 100:g} %)' if lift else 'paw not measured')
        return out
    if name == 'scoopLitter':
        shown(c['tray'], lambda t: person(t).get('tray'), 'a litter tray on the floor in front')
        inside = []
        for t in c['dig']:
            tip, tray = person(t).get('tip'), person(t).get('tray')
            inside.append(bool(tip and tray and person(t).get('kind') == 72 and box_of(tray)['x0'] <= tip['x'] <= box_of(tray)['x1'] and tip['y'] >= box_of(tray)['y0'] - 0.01 * (tall(t) or 1)))
        row('the scoop goes down into the litter', all(inside) and bool(inside), f'{sum(inside)} of {len(inside)} scoops reach into the tray')
        shown(c['clump'], lambda t: person(t).get('clump'), 'a clump comes up on the scoop')
        shown(c['bagged'], lambda t: person(t).get('lump'), 'the clumps end up in the bag')
        return out
    shown(c['poop'], lambda t: person(t).get('poop'), 'the poop lies on the floor in front')
    for t in c['grab']:
        tip, poop, h = person(t).get('tip'), person(t).get('poop'), tall(t)
        d = box_gap({'x0': tip['x'], 'x1': tip['x'], 'y0': tip['y'], 'y1': tip['y']}, box_of(poop)) / h if tip and poop and h else None
        row('the bagged hand reaches the poop', d is not None and person(t).get('kind') == 73 and d <= HOME57_GRAB, f'{d * 100:.1f} % of height at {t:g} s (limit {HOME57_GRAB * 100:g} %)' if d is not None else f'not measured at {t:g} s')
    shown(c['gone'], lambda t: not person(t).get('poop') and person(t).get('lump'), 'the poop is in the bag, not on the floor')
    shown(c['knot'], lambda t: person(t).get('knot'), 'the bag is tied')
    return out


# ĐỢT 66 — MÈO NGHỊCH (`c66` của set3d careProbe): gạt ly rơi, bắt chuột, mang quà về, giật mình vì dưa leo, cào trụ. Độ dài theo chiều cao con vật (`tall`).
MISCHIEF66_KEYS = ('cup', 'tap', 'stare', 'tipped', 'start', 'mouse', 'pinned', 'air', 'mouth', 'dropped', 'cuke', 'ground', 'arched', 'post', 'paws', 'shred', 'claw')
MISCHIEF66_TOUCH = 0.06     # bàn chân cách cái ly / con chuột / trụ cào ≤ chừng ấy × chiều cao con vật
MISCHIEF66_TIP = 60         # ly lật ≥ chừng ấy độ
MISCHIEF66_LEAP = 0.35      # giật mình: bật lên ≥ chừng ấy × chiều cao con vật
MISCHIEF66_PAW_UP = 0.25    # cào trụ: bàn chân trước cao hơn mặt sàn ≥ chừng ấy × chiều cao con vật


PERCH75_AIR = 0.03          # đợt 75: giữa cú bay, chân thấp nhất cao hơn mặt nó đang qua ít nhất bấy nhiêu chiều cao nó
PERCH75_LIFT = 1.0          # đáp xong: độ cao trong phòng lệch mặt hộp / sàn ít nhất bấy nhiêu đơn vị phòng


def check_perch75(folder, c, shots):
    """Đợt 75 — NHẢY LÊN / XUỐNG đồ đạc (`jumpOnto`, `jumpDown`): trước cú bật nó đứng ở chỗ cũ; giữa cú bay cả bốn chân rời mặt (nó bay, không
    trượt lên); đáp xong nó ĐỨNG TRÊN mặt hộp (độ cao trong phòng = mặt hộp) / trên sàn (= 0), chân chạm mặt ấy — và vẫn ở đó lúc sau."""
    T, who_n, name = c['p75'], c['who'], c['name']
    pet = lambda t: {a['name']: a for a in shots.get(float(t), [])}.get(who_n) or {}
    start, goal = (0.0, T.get('to') or 0.0) if name == 'jumpOnto' else (T.get('top') or 0.0, 0.0)
    where = f'the top of {T.get("box")}' if name == 'jumpOnto' else 'the floor'
    out = []
    row = lambda text, ok, note: out.append({'scene': folder, 'what': f'{who_n} {name} — {text}', 'ok': bool(ok), 'note': note})
    for t in T.get('before') or []:
        lift = pet(t).get('lift')
        row('stands where it was before the leap', lift is not None and abs(lift - start) <= PERCH75_LIFT, f'height in the room {lift if lift is not None else "?"} at {t:g} s (want {start:g})')
    for t in T.get('air') or []:
        a = pet(t)
        paws, tall = a.get('paws') or [], a.get('tall') or 0
        up = (a['ground'] - max(p['y1'] for p in paws)) / tall if paws and tall and a.get('ground') is not None else None
        between = a.get('lift') is not None and min(start, goal) - PERCH75_LIFT <= a['lift'] <= max(start, goal) + PERCH75_LIFT
        row('in the air mid-leap — all four paws off the surface', up is not None and up >= PERCH75_AIR and between,
            f'lowest paw {up * 100:.1f} % of its height above its line, height in the room {a.get("lift")} at {t:g} s (least {PERCH75_AIR * 100:g} %)' if up is not None else 'not measured')
    for t in T.get('landed') or []:
        a = pet(t)
        paws, tall, lift = a.get('paws') or [], a.get('tall') or 0, a.get('lift')
        off = (max(p['y1'] for p in paws) - a['ground']) / tall if paws and tall and a.get('ground') is not None else None
        row(f'lands standing on {where}', lift is not None and abs(lift - goal) <= PERCH75_LIFT and off is not None and abs(off) <= PAW_FLOOR,
            f'height in the room {lift if lift is not None else "?"} (want {goal:g}), lowest paw {off * 100:+.1f} % of its height off it at {t:g} s (limit ±{PAW_FLOOR * 100:g} %)' if off is not None else f'not measured at {t:g} s')
    return out


LAPTOP76_SIT = 0.8           # đợt 76: đang ngồi (kênh `ngoi` của rig) ít nhất bấy nhiêu
LAPTOP76_KEYS = 12           # … chiều sâu lệch chỗ ngồi (sát cái máy, phía máy quay) không quá bấy nhiêu đơn vị phòng


def check_laptop76(folder, c, shots):
    """Đợt 76 — NGỒI LÊN BÀN PHÍM laptop (`sitOnLaptop`): suốt lúc ngồi, con vật NGỒI (không đứng) trên mặt hộp có cái laptop (độ cao trong phòng =
    mặt hộp, chân chạm mặt ấy), giữa bề ngang cái máy, sát cái máy về phía máy quay (che nó)."""
    T, who_n = c['l76'], c['who']
    pet = lambda t: {a['name']: a for a in shots.get(float(t), [])}.get(who_n) or {}
    out = []
    row = lambda text, ok, note: out.append({'scene': folder, 'what': f'{who_n} sitOnLaptop — {text}', 'ok': bool(ok), 'note': note})
    half = (T.get('width') or 0) / 2
    for t in T.get('sat') or []:
        a = pet(t)
        room, sits, lift = a.get('room') or {}, a.get('sits'), a.get('lift')
        if not room or sits is None or lift is None: row(f'sits on the laptop on {T.get("box")}', False, f'not measured at {t:g} s'); continue
        dx, dz = room['x'] - (T.get('x') or 0), room['z'] - (T.get('keys') or 0)
        paws, tall = a.get('paws') or [], a.get('tall') or 0
        off = (max(p['y1'] for p in paws) - a['ground']) / tall if paws and tall and a.get('ground') is not None else None
        ok = sits >= LAPTOP76_SIT and abs(dx) <= half and abs(dz) <= LAPTOP76_KEYS and abs(lift - (T.get('top') or 0)) <= PERCH75_LIFT and off is not None and abs(off) <= PAW_FLOOR
        row(f'sits right on the laptop on {T.get("box")}', ok,
            f'sitting {sits:g} (least {LAPTOP76_SIT:g}), {dx:+.0f} across the laptop (within ±{half:.0f}), {dz:+.0f} from its seat against the laptop in depth (within ±{LAPTOP76_KEYS:g}), '
            f'height {lift:g} (want {T.get("top")}), lowest paw {off * 100 if off is not None else float("nan"):+.1f} % of its height off the top at {t:g} s')
    return out


def check_mischief66(folder, c, shots, scales):
    """ĐỢT 66 (mèo): gạt ly — ly trước chân, chân chạm ly mỗi lần khều, mèo nhìn thẳng người xem, ly lật; bắt chuột — chuột trước mặt, vồ (bốn chân rời
    sàn), hai chân trước đè lên chuột; mang quà — chuột trong miệng, rồi nằm trên sàn trước mặt; giật mình — dưa leo sau lưng, bật cao, đáp xuống quay
    mặt về phía nó, lông dựng; cào trụ — trụ trước mặt, hai chân trước cao trên trụ, vụn sợi, vết cào."""
    name, who_n, T = c['name'], c['who'], c.get('m66') or {}
    care = lambda t: scales.get(('care', float(t))) or {}
    pet = lambda t: (care(t).get(who_n) or {}).get('c66') or {}
    frame = lambda t: {a['name']: a for a in shots.get(float(t), [])}.get(who_n) or {}
    tall = lambda t: frame(t).get('tall') or 0
    out = []

    def row(text, ok, note): out.append({'scene': folder, 'what': f'{who_n} {name} — {text}', 'ok': bool(ok), 'note': note})

    def shown(times, getter, label, want=True):
        got = [bool(getter(t)) for t in times]
        row(label, all(g == want for g in got) and bool(times), f'{sum(got)} of {len(times)} moments show it' + ('' if want else ' (want none)'))

    def touch(times, prop, label, paws=('paw',)):
        gaps = []
        for t in times:
            p, h = pet(t).get(prop), tall(t)
            near = [box_gap(box_of(pet(t)[k]), box_of(p)) / h for k in paws if p and h and pet(t).get(k)]
            gaps.append(min(near) if near else None)
        got = [g for g in gaps if g is not None]
        row(label, len(got) == len(gaps) and bool(gaps) and max(got) <= MISCHIEF66_TOUCH,
            f'paw at most {max(got) * 100:.1f} % of its height from it (limit {MISCHIEF66_TOUCH * 100:g} %; measured {len(got)} of {len(gaps)})' if got else 'not measured')

    if name == 'knockOff':
        shown(T['cup'], lambda t: pet(t).get('cup'), 'a glass stands on the floor in front of its paws')
        shown(T['start'], lambda t: pet(t).get('cup') and abs(pet(t).get('tilt') or 0) < 5, 'the glass stands upright at first')
        touch(T['tap'], 'cup', 'the paw pats the glass each time')
        tilts = [abs(pet(t).get('tilt') or 0) for t in T['tipped']]
        row('the glass tips over', bool(tilts) and min(tilts) >= MISCHIEF66_TIP, f'tilted {", ".join(f"{v:.0f}°" for v in tilts)} (least {MISCHIEF66_TIP}°)')
        return out
    if name == 'catchMouse':
        shown(T['mouse'], lambda t: pet(t).get('mouse'), 'a toy mouse on the floor in front of it')
        for t in T['air']:
            row('pounces — all four paws off the floor', (pet(t).get('lift') or 0) > 5, f'body up {pet(t).get("lift") or 0:.0f} units at {t:g} s')
        touch(T['pinned'], 'mouse', 'both front paws land on the mouse', ('paw', 'paw2'))
        return out
    if name == 'bringGift':
        shown(T['mouth'], lambda t: pet(t).get('mouth'), 'the toy mouse in its mouth')
        shown(T['mouth'], lambda t: pet(t).get('mouse'), 'no mouse on the floor while carrying', want=False)
        shown(T['dropped'], lambda t: pet(t).get('mouse') and not pet(t).get('mouth'), 'drops it on the floor in front')
        for t in T['dropped'][:1]:
            m, body, a = pet(t).get('mouse'), pet(t).get('body'), frame(t)
            if m and body:
                ahead = (m['x'] - body['x']) * (1 if (a.get('facing') or 1) >= 0 else -1) > 0
                row('the gift lies in front of it, not behind', ahead, f'{"ahead of" if ahead else "behind"} the body at {t:g} s')
        return out
    if name == 'startledJump':
        shown(T['cuke'], lambda t: pet(t).get('cuke'), 'a cucumber on the floor')
        g0 = pet(T['ground'][0]) if T.get('ground') else {}
        for t in T['air']:
            h0, h1, hh = (g0.get('body') or {}).get('y'), (pet(t).get('body') or {}).get('y'), tall(t)
            up = (h0 - h1) / hh if h0 is not None and h1 is not None and hh else None
            row('leaps high into the air', up is not None and up >= MISCHIEF66_LEAP, f'body up {up * 100:.0f} % of its height at {t:g} s (least {MISCHIEF66_LEAP * 100:g} %)' if up is not None else 'not measured')
        for t in T['arched'][:1]:
            p, k, body, f0 = pet(t), pet(t).get('cuke'), pet(t).get('body'), frame(t)
            facing = (f0.get('facing') or 0)
            toward = k and body and (k['x'] - body['x']) * (1 if facing >= 0 else -1) > 0
            row('lands facing the cucumber, fur on end', bool(toward) and (p.get('arch') or 0) >= 0.8, f'{"faces" if toward else "does not face"} it, fur {p.get("arch") or 0:.2f} at {t:g} s')
        return out
    shown(T['post'], lambda t: pet(t).get('post'), 'a scratching post in front of it')
    ups = []
    for t in T['paws']:
        paw, a = pet(t).get('paw'), frame(t)
        ups.append((a['ground'] - paw['y']) / a['tall'] if paw and a.get('tall') else None)
    got = [u for u in ups if u is not None]
    row('stands up, front paws high', len(got) == len(ups) and bool(ups) and min(got) >= MISCHIEF66_PAW_UP, f'front paw at least {min(got) * 100:.0f} % of its height above the floor (least {MISCHIEF66_PAW_UP * 100:g} %)' if got else 'not measured')
    touch(T['paws'], 'post', 'the front paws are on the post', ('paw', 'paw2'))
    shown(T['shred'], lambda t: pet(t).get('shred'), 'bits of sisal fly off')
    shown(T['claw'], lambda t: pet(t).get('claw'), 'claw marks on the post')
    return out


UPRIGHT67_KEYS = ('up', 'hold', 'palm', 'from', 'to', 'down')
UPRIGHT67_SIDE = 0.08       # đứng hai chân: tâm đầu lệch ngang khỏi tâm thân ≤ chừng ấy × chiều cao con vật (bốn chân: đầu chìa ra trước 16 %)
UPRIGHT67_ABOVE = 0.15      # … và cao hơn tâm thân ≥ chừng ấy (đo được 22–24 %)
UPRIGHT67_POINT = 0.12      # chỉ tay: bàn chân trước chìa ra trước tâm thân ≥ chừng ấy × chiều cao (buông tay: ≈ 4 %; chỉ: 16–17 %)
UPRIGHT67_WAVE = 0.05       # nói kèm cử chỉ: bàn chân lên xuống ≥ chừng ấy × chiều cao giữa các lúc đo
UPRIGHT67_WALK = 0.1        # đi hai chân: quãng đi lệch quãng định đi ≤ chừng ấy (tỉ lệ)


def check_upright67(folder, c, shots, scales):
    """ĐỢT 67 (mèo đứng hai chân như người): đầu chồng thẳng trên thân (không chìa ra trước như lúc bốn chân); chỉ tay — bàn chân trước chìa xa ra
    trước, cao hơn tâm thân; khoanh tay — hai chân trước co, bàn chân ở trước ngực; ôm mặt — bàn chân vẽ đè lên đầu; nói — bàn chân vung lên xuống;
    đi hai chân — vẫn đứng giữa đường, đi đúng quãng; về bốn chân — đầu lại chìa ra trước thân."""
    name, who_n, T = c['name'], c['who'], c.get('u67') or {}
    care = lambda t: scales.get(('care', float(t))) or {}
    pet = lambda t: (care(t).get(who_n) or {}).get('c67') or {}
    frame = lambda t: {a['name']: a for a in shots.get(float(t), [])}.get(who_n) or {}
    tall = lambda t: frame(t).get('tall') or 0
    out = []

    def row(text, ok, note): out.append({'scene': folder, 'what': f'{who_n} {name} — {text}', 'ok': bool(ok), 'note': note})

    def stacked(t):
        p, h = pet(t), tall(t)
        head, body = p.get('head'), p.get('body')
        if not (head and body and h): return None
        return abs(head['x'] - body['x']) / h, (body['y'] - head['y']) / h

    for t in T.get('up') or []:
        s = stacked(t)
        row('stands upright — the head right above the body', s is not None and (pet(t).get('up') or 0) >= 0.95 and s[0] <= UPRIGHT67_SIDE and s[1] >= UPRIGHT67_ABOVE,
            f'up {pet(t).get("up") or 0:.2f}, head {s[0] * 100:.0f} % of its height off the body centre sideways (at most {UPRIGHT67_SIDE * 100:g} %), {s[1] * 100:.0f} % above it (least {UPRIGHT67_ABOVE * 100:g} %) at {t:g} s' if s else 'not measured')
    for t in T.get('down') or []:
        s = stacked(t)
        row('back on all fours — the head ahead of the body again', s is not None and (pet(t).get('up') or 0) <= 0.01 and s[0] > UPRIGHT67_SIDE,
            f'up {pet(t).get("up") or 0:.2f}, head {s[0] * 100:.0f} % of its height ahead of the body centre (more than {UPRIGHT67_SIDE * 100:g} %) at {t:g} s' if s else 'not measured')
    hold = T.get('hold') or []
    if name == 'pawPoint':
        for t in hold[:2]:
            p, h = pet(t), tall(t)
            paw, body = p.get('paw'), p.get('body')
            ahead = (paw['x'] - body['x']) * (p.get('facing') or 1) / h if paw and body and h else None
            row('points ahead — the front paw held out in front', ahead is not None and ahead >= UPRIGHT67_POINT and paw['y'] < body['y'],
                f'paw {ahead * 100:.0f} % of its height ahead of the body (least {UPRIGHT67_POINT * 100:g} %), ' + ('above' if paw['y'] < body['y'] else 'below') + f' the body centre at {t:g} s' if ahead is not None else 'not measured')
    if name == 'crossArms':
        for t in hold[:2]:
            p, h = pet(t), tall(t)
            paw, body, head = p.get('paw'), p.get('body'), p.get('head')
            at_chest = paw and body and head and h and head['y'] < paw['y'] < body['y'] + 0.1 * h and abs(paw['x'] - body['x']) <= 0.3 * h
            row('arms folded — the paw in front of the chest', at_chest and (p.get('fold') or 0) >= 0.3,
                f'fold {p.get("fold") or 0:.2f} (least 0.3), paw ' + ('at the chest' if at_chest else 'not at the chest') + f' at {t:g} s')
    if name == 'facepalm':
        for t in T.get('palm') or []:
            p = pet(t)
            face, head = p.get('face'), p.get('head')
            on = face and head and box_gap(box_of(face), box_of(head)) == 0
            row('a paw over the face', p.get('palm') and on, ('the paw is drawn over the head' if on else 'no paw over the head') + f' at {t:g} s')
    if name == 'pawTalk':
        ys = [(pet(t).get('paw') or {}).get('y') for t in hold]
        h = max([tall(t) for t in hold] or [0])
        got = [y for y in ys if y is not None]
        row('gestures with the paw as it talks', len(got) == len(ys) and h and (max(got) - min(got)) / h >= UPRIGHT67_WAVE,
            f'paw moves {(max(got) - min(got)) / h * 100:.0f} % of its height up and down (least {UPRIGHT67_WAVE * 100:g} %)' if got and h else 'not measured')
    if name == 'walkUpright' and T.get('from') and T.get('to'):
        a, b = pet(T['from'][0]), pet(T['to'][0])
        if a.get('x') is not None and b.get('x') is not None:
            went, want = (b['x'] - a['x']) * (b.get('facing') or 1), float(T.get('distance') or 0)
            row('walks the distance on two legs', want and abs(went - want) <= UPRIGHT67_WALK * abs(want) + 2,
                f'{went:.0f} units the way it faces (want {want:g})')
    return out


def check_home57_pet(folder, c, shots, scales):
    """ĐỢT 57 (con vật): nôn — đầu hạ từng cơn, vũng nôn trên sàn trước mõm; bỏ ăn — cúi tới bát rồi lùi đầu ngẩng lên; khay cát quanh chân, ngồi xổm, cát
    văng; chờ ở cửa — ngồi, tai vểnh."""
    name, who_n, T = c['name'], c['who'], c.get('h57') or {}
    care = lambda t: scales.get(('care', float(t))) or {}
    pet = lambda t: (care(t).get(who_n) or {}).get('c57') or {}
    frame = lambda t: {a['name']: a for a in shots.get(float(t), [])}.get(who_n) or {}
    out = []

    def row(text, ok, note): out.append({'scene': folder, 'what': f'{who_n} {name} — {text}', 'ok': bool(ok), 'note': note})

    def shown(times, getter, label):
        got = [bool(getter(t)) for t in times]
        row(label, all(got) and bool(times), f'{sum(got)} of {len(times)} moments show it')

    if name == 'vomit':
        y0 = (pet(T['before'][0]).get('head') or {}).get('y')
        drops = [((pet(t).get('head') or {}).get('y', y0) - y0) / (frame(t).get('tall') or 1) for t in T['heave']] if y0 is not None else []
        row('the head drops low with each heave', bool(drops) and min(drops) >= HOME57_HEAVE, f'head lower by {", ".join(f"{d * 100:.0f} %" for d in drops)} of its height (least {HOME57_HEAVE * 100:g} %)')
        shown(T['pool'], lambda t: pet(t).get('pool'), 'a puddle of vomit appears')
        for t in T['pool'][:1]:
            p, hd, body, a = pet(t).get('pool'), pet(t).get('head'), pet(t).get('body'), frame(t)
            if not (p and hd and body and a.get('tall')): continue
            ahead = (p['x'] - body['x']) * (1 if (a.get('facing') or 1) >= 0 else -1) > 0
            low = abs(p['y'] + p['h'] / 2 - a['ground']) / a['tall']
            row('the puddle lies on the floor in front of the mouth', ahead and low <= HOME57_FLOOR, f'{"ahead of" if ahead else "behind"} the body, its bottom {low * 100:.0f} % of its height from the floor (limit {HOME57_FLOOR * 100:g} %)')
        return out
    if name == 'refuseFood':
        a0, b0, f0 = pet(T['sniff'][0]).get('head'), None, frame(T['sniff'][0])
        for t in T['away']:
            b0 = pet(t).get('head') or b0
        if a0 and b0 and f0.get('tall'):
            side = 1 if (f0.get('facing') or 1) >= 0 else -1
            back, up = (a0['x'] - b0['x']) * side / f0['tall'], (a0['y'] - b0['y']) / f0['tall']
            row('sniffs the bowl, then turns its head away', back >= HOME57_AWAY and up >= 2 * HOME57_AWAY, f'head moves back {back * 100:.0f} % and up {up * 100:.0f} % of its height (least {HOME57_AWAY * 100:g} % and {2 * HOME57_AWAY * 100:g} %)')
        else: row('sniffs the bowl, then turns its head away', False, 'head not measured')
        return out
    if name == 'useLitter':
        shown(T['tray'], lambda t: pet(t).get('tray'), 'a litter tray round its paws')
        def in_tray(t):
            tr, paw = pet(t).get('tray'), pet(t).get('paw')
            return tr and paw and box_of(tr)['x0'] <= paw['x'] <= box_of(tr)['x1']
        shown(T['tray'], in_tray, 'its front paw stands in the tray')
        shown(T['squat'], lambda t: (pet(t).get('hips') or 0) >= 10, 'squats — hips low, tail up')
        shown(T['sand'], lambda t: pet(t).get('sand'), 'scratches the litter over, sand flying back')
        return out
    shown(T['sitting'], lambda t: (pet(t).get('sit') or 0) >= 0.5 and (pet(t).get('ears') or 0) >= 0.5, 'sits with its ears up, waiting')
    return out


# ĐỢT 54 — QUẦY LỄ TÂN (`desk54`, set3d `careProbe` → `c54`): khoe màn hình máy tính bảng / sổ tiêm (ngón trỏ chạm điểm), ký tên (ngòi bút trong ô ký, chữ ký
# hiện), in hoá đơn (tờ giấy trồi lên, tay nắm mép trên, tờ hoá đơn trong tay). Mọi độ dài theo chiều cao người trên màn hình.
DESK54_KEYS = ('point', 'shown', 'pen', 'signed', 'feed', 'grab', 'held')
DESK54_TOUCH = 0.035       # đầu ngón trỏ cách điểm chỉ ≤ chừng ấy
DESK54_SHOWN = 0.12        # món đồ khoe cao ≥ chừng ấy (đọc được ở góc trung) và trọn trong khung
DESK54_PEN = 0.03          # ngòi bút cách khung nét chữ ký ≤ chừng ấy
DESK54_GRAB = 0.045        # lòng bàn tay cách mép trên tờ giấy đang trồi ≤ chừng ấy lúc nắm
DESK54_HELD = 0.08         # tâm tờ hoá đơn cách lòng bàn tay cầm nó ≤ chừng ấy (cộng nửa cỡ tờ giấy)


def check_desk54(folder, c, shots, scales):
    """ĐỢT 54: khoe — món đồ đúng loại trong tay, đủ to, trong khung; đầu ngón trỏ chạm điểm chỉ ở mọi lúc đo; sổ tiêm đang mở. Ký — ngòi bút trên ô ký
    lúc ký, chữ ký hiện đủ sau đó. In — tờ giấy trồi lên ở khe; tay nắm mép trên lúc xé; tờ hoá đơn trong tay về sau."""
    name, who_n = c['name'], c['who']
    W, H = frame_size(folder)
    q = lambda t: ((scales.get(('care', float(t))) or {}).get(who_n) or {}).get('c54') or {}
    tall = lambda t: ({a['name']: a for a in shots.get(float(t), [])}.get(who_n) or {}).get('tall') or 0
    out = []

    def row(text, ok, note): out.append({'scene': folder, 'what': f'{who_n} {name} — {text}', 'ok': ok, 'note': note})

    def gap(p, b):
        x0, x1, y0, y1 = b['x'] - b['w'] / 2, b['x'] + b['w'] / 2, b['y'] - b['h'] / 2, b['y'] + b['h'] / 2
        return (max(0, x0 - p['x'], p['x'] - x1) ** 2 + max(0, y0 - p['y'], p['y'] - y1) ** 2) ** 0.5

    dist = lambda a, b: ((a['x'] - b['x']) ** 2 + (a['y'] - b['y']) ** 2) ** 0.5
    want = {'showScreen': 'tablet', 'vaccineCard': 'card', 'signForm': None, 'printReceipt': 'receipt'}[name]
    if name in ('showScreen', 'vaccineCard'):
        for t in c.get('shown') or []:
            p, h = q(t), tall(t)
            item = p.get('item')
            if not h or not item: row(f'the {want} is held up', None if not h else False, f'not in the frame at {t:g} s' if not h else f'no {want} in hand at {t:g} s'); continue
            inside = item['x'] - item['w'] / 2 >= 0 and item['x'] + item['w'] / 2 <= W and item['y'] - item['h'] / 2 >= 0 and item['y'] + item['h'] / 2 <= H
            row(f'the {want} is held up, big enough to read, in the frame', p.get('kind') == want and item['h'] / h >= DESK54_SHOWN and inside,
                f'{p.get("kind")} {item["h"] / h * 100:.0f} % of height (least {DESK54_SHOWN * 100:g} %), {"inside" if inside else "cut by"} the frame at {t:g} s' + (', open' if p.get('open') else ', closed' if want == 'card' else ''))
            if want == 'card': row('the booklet is open', p.get('open') is True, f'{"open" if p.get("open") else "closed"} at {t:g} s')
        worst, notes = None, []
        for t in c.get('point') or []:
            p, h = q(t), tall(t)
            if not h or not p.get('tip') or not p.get('spot'): notes.append(f'{t:g} s: no finger / spot'); worst = 9.0; continue
            d = dist(p['tip'], p['spot']) / h
            notes.append(f'{t:g} s: {d * 100:.1f} %'); worst = d if worst is None else max(worst, d)
        row('the index finger touches the spot on it', worst is not None and worst <= DESK54_TOUCH, f'fingertip at most {worst * 100:.1f} % of height from the spot (limit {DESK54_TOUCH * 100:g} %; {", ".join(notes)})' if worst is not None and worst < 9 else 'no finger measured — ' + ', '.join(notes))
    elif name == 'signForm':
        worst, notes = None, []
        for t in c.get('pen') or []:
            p, h = q(t), tall(t)
            if not h or not p.get('pen') or not p.get('sign'): notes.append(f'{t:g} s: no pen / signature'); worst = 9.0; continue
            d = gap(p['pen'], p['sign']) / h
            notes.append(f'{t:g} s: {d * 100:.1f} %'); worst = d if worst is None else max(worst, d)
        row('the pen nib is on the signature line while signing', worst is not None and worst <= DESK54_PEN, f'nib at most {worst * 100:.1f} % of height from the signature (limit {DESK54_PEN * 100:g} %; {", ".join(notes)})' if worst is not None and worst < 9 else 'no pen measured — ' + ', '.join(notes))
        for t in c.get('signed') or []:
            p = q(t)
            row('the signature is there afterwards', p.get('signed', 0) >= 0.99 and (p.get('sign') is not None or not p.get('item')), f'signature drawn {p.get("signed", 0) * 100:.0f} % at {t:g} s' + ('' if p.get('item') else ' (form put away)'))
    else:
        for t in c.get('feed') or []:
            p, h = q(t), tall(t)
            s = p.get('strip')
            row('the receipt comes out of the printer', bool(s) and h and s['h'] / h >= 0.02, f'paper {s["h"] / h * 100:.1f} % of height out of the slot at {t:g} s' if s and h else f'no paper at {t:g} s')
        for t in c.get('grab') or []:
            p, h = q(t), tall(t)
            s = p.get('strip')
            if not s or not h: row('the hand grips the top of the receipt', False, f'no paper at {t:g} s'); continue
            top = {'x': s['x'], 'y': s['y'] - s['h'] / 2}
            d = min(dist(hand, top) for hand in (p.get('handL'), p.get('handR')) if hand) / h
            row('the hand grips the top of the receipt', d <= DESK54_GRAB, f'palm {d * 100:.1f} % of height from the top edge at {t:g} s (limit {DESK54_GRAB * 100:g} %)')
        for t in c.get('held') or []:
            p, h = q(t), tall(t)
            item = p.get('item')
            if not h or not item or p.get('kind') != 'receipt' or not p.get('hand'): row('keeps the torn receipt in hand', False, f'no receipt in hand at {t:g} s'); continue
            d = max(0, dist(item, p['hand']) - 0.5 * max(item['w'], item['h'])) / h
            row('keeps the torn receipt in hand', d <= DESK54_HELD, f'receipt {d * 100:.1f} % of height from the palm at {t:g} s (limit {DESK54_HELD * 100:g} %)')
    return out



# ĐỢT 58 — LỄ TÂN (`desk58`, set3d `careProbe` → `c58` của người): mã QR trên điện thoại khách, tia máy quét tới nó, "bíp"; điện thoại bàn reo, ống nghe
# cạnh đầu, đặt lại; cây lấy số, ngón trỏ ở nút, vé trồi ra, vé có số trong tay; nhãn trên túi thuốc. Độ dài theo chiều cao người (`tall`).
DESK58_KEYS = ('beam', 'beep', 'qr', 'ring', 'ear', 'back', 'kiosk', 'press', 'strip', 'ticket', 'bag', 'sticker', 'label')
DESK58_BEAM = 0.05          # đầu tia đỏ cách khung mã QR ≤ chừng ấy × chiều cao người
DESK58_EAR = 0.06           # tai nghe của ống nghe cách khung đầu ≤ chừng ấy
DESK58_PRESS = 0.05         # đầu ngón trỏ cách nút đỏ ≤ chừng ấy
DESK58_QR = 0.025           # mã QR cao ≥ chừng ấy (nhìn ra được)


def check_desk58(folder, c, shots, scales):
    """ĐỢT 58: quét mã — điện thoại khách hiện mã QR, đầu tia đỏ trên mã ở mọi lúc rà, "bíp"; cho xem mã — mã QR đủ to; điện thoại bàn — máy trên quầy reo,
    ống nghe cạnh đầu lúc nghe, đặt lại sau; lấy số — cây lấy số, ngón trỏ ở nút, vé trồi khỏi khe, vé có số trong tay; dán nhãn — túi, tờ nhãn trong
    tay, nhãn còn trên túi."""
    name, who_n, to = c['name'], c['who'], c.get('target')
    care = lambda t: scales.get(('care', float(t))) or {}
    q = lambda t, n=who_n: (care(t).get(n) or {}).get('c58') or {}
    tall = lambda t: ({a['name']: a for a in shots.get(float(t), [])}.get(who_n) or {}).get('tall') or 0
    out = []

    def row(text, ok, note): out.append({'scene': folder, 'what': f'{who_n} {name}' + (f' {to}' if to else '') + f' — {text}', 'ok': bool(ok), 'note': note})

    def shown(times, getter, label):
        got = [bool(getter(t)) for t in times]
        row(label, all(got) and bool(times), f'{sum(got)} of {len(times)} moments show it ({", ".join(f"{t:g} s" for t in times)})')

    def near(times, a, b, limit, label, what):
        gaps = []
        for t in times:
            pa, pb, h = a(t), b(t), tall(t)
            gaps.append(box_gap(box_of(dict({'w': 0, 'h': 0}, **pa)), box_of(dict({'w': 0, 'h': 0}, **pb))) / h if pa and pb and h else None)
        got = [g for g in gaps if g is not None]
        row(label, bool(gaps) and len(got) == len(gaps) and max(got) <= limit,
            f'{what} at most {max(got) * 100:.1f} % of height (limit {limit * 100:g} %; measured {len(got)} of {len(gaps)})' if got else f'{what}: not measured')

    if name in ('scanCustomerQR', 'showQR'):
        owner = to if name == 'scanCustomerQR' else who_n
        if name == 'showQR' or to:
            times = c.get('beam') or c.get('qr') or []
            shown(times, lambda t: q(t, owner).get('qr'), f'a QR code on the phone of {owner}')
            big = [(q(t, owner).get('qr') or {}).get('h', 0) / tall(t) for t in times if tall(t)]
            row('the QR code is big enough to see', bool(big) and min(big) >= DESK58_QR, f'QR {min(big) * 100:.1f} % of height at least (least {DESK58_QR * 100:g} %)' if big else 'not measured')
        if name == 'scanCustomerQR':
            if to: near(c['beam'], lambda t: q(t).get('beamEnd'), lambda t: q(t, to).get('qr'), DESK58_BEAM, 'the red beam lands on the QR code', 'beam end from the code')
            else: shown(c['beam'], lambda t: q(t).get('beamEnd'), 'the scanner shines its red beam')
            row('the scanner beeps', all((q(t).get('beep') or 0) >= 0.5 for t in c['beep']), ', '.join(f'beep {q(t).get("beep") or 0:g} at {t:g} s' for t in c['beep']))
        return out
    if name == 'answerDeskPhone':
        shown(c['ring'], lambda t: q(t).get('base') and q(t).get('bell') and (q(t).get('ring') or 0) >= 0.5, 'a desk phone on the counter, ringing')
        shown(c['ear'], lambda t: q(t).get('handset') and not q(t).get('cradle'), 'the handset is lifted off the phone')
        near(c['ear'], lambda t: q(t).get('ear'), lambda t: q(t).get('head'), DESK58_EAR, 'the handset is held at the side of the head', 'earpiece from the head')
        shown(c['back'], lambda t: q(t).get('cradle') and not q(t).get('handset'), 'the handset is put back on the phone')
        return out
    if name == 'takeQueueNumber':
        shown(c['kiosk'], lambda t: q(t).get('kiosk') and q(t).get('button'), 'a ticket kiosk stands beside the person')
        near(c['press'], lambda t: q(t).get('finger'), lambda t: q(t).get('button'), DESK58_PRESS, 'the index finger presses the red button', 'fingertip from the button')
        shown(c['strip'], lambda t: q(t).get('strip'), 'the ticket comes out of the slot')
        shown(c['ticket'], lambda t: q(t).get('ticket') and q(t).get('number') == c.get('number', 12), f'the ticket with number {c.get("number", 12)} is in hand')
        return out
    shown(c['bag'], lambda t: q(t).get('bag'), 'the medicine bag is held up')
    shown(c['sticker'], lambda t: q(t).get('sticker'), 'a label in the other hand')
    shown(c['label'], lambda t: q(t).get('bag') and q(t).get('label'), 'the label stays on the bag')
    return out


# ĐỢT 50 C — BÁT ĂN (`serveBowl`) và LỒNG VẬN CHUYỂN (`putInCarrier`, `takeOutOfCarrier`, `pickUpCarrier`, `putDownCarrier`): số đo từ set3d `careProbe`
# (`f50c` của người — bát, dòng đổ, lồng trên tay; `@carrier50c` — lồng trên sàn) và khung chụp (`shots`). Mọi độ dài theo chiều cao người (`tall`).
FEED50C_KINDS = ('feed50c', 'carrier50c')
FEED50C_KEYS = ('down', 'pour', 'full', 'mouth', 'stays', 'opaque', 'open', 'openIn', 'inside', 'closed', 'held', 'carried', 'out')
BOWL_FRONT50C = 0.4        # bát cách tâm đầu con vật (ngang) ≤ chừng ấy, về phía nó quay mặt
BOWL_FLOOR50C = 0.05       # đáy bát cách chân con vật (dọc) ≤ chừng ấy — trên sàn
MOUTH_BOWL50C = 0.06       # nét môi con vật cách vành bát ≤ chừng ấy lúc ăn / uống (ít nhất 2 trong 3 lúc)
CARRIER_IN50C = 0.03       # thân con vật trong lòng lồng (lấn ≤ chừng ấy mỗi bên)
CARRIER_HAND50C = 0.05     # bàn tay cách cửa lưới ≤ chừng ấy lúc mở cửa


def check_feed50c(folder, c, shots, scales):
    """ĐỢT 50 C: bát đặt dưới sàn trước mõm, đổ hạt / nước (bát đầy dần), mõm con vật ở bát lúc ăn, bát còn đó; lồng — cửa mở khi con vật vào / ra,
    con vật trong lồng (sau vỏ, trong lòng lồng), cửa đóng lại, lồng trên tay có con vật trong đó (cả lúc đi), con vật bước ra ngoài lồng."""
    name, who_n, pet_n = c['name'], c['who'], c['target']
    care = lambda t: scales.get(('care', float(t))) or {}
    frame = lambda t: {a['name']: a for a in shots.get(float(t), [])}
    mine = lambda t: (care(t).get(who_n) or {}).get('f50c') or {}
    out = []

    def row(text, ok, note): out.append({'scene': folder, 'what': f'{who_n} {name} {pet_n} — {text}'.replace('  ', ' '), 'ok': ok, 'note': note})

    def body(t, n=pet_n):
        parts = ((frame(t).get(n) or {}).get('parts') or {}).values()
        return {'x0': min(p['x0'] for p in parts), 'x1': max(p['x1'] for p in parts), 'y0': min(p['y0'] for p in parts), 'y1': max(p['y1'] for p in parts)} if parts else None

    def tall(t): return (frame(t).get(who_n) or {}).get('tall') or 0

    if c['kind'] == 'feed50c':
        for t in c.get('down') or []:
            f, b, pet, T = mine(t), body(t), care(t).get(pet_n) or {}, tall(t)
            bowls = f.get('bowls') or []
            if not bowls or not b or not T: row('the bowl is on the floor in front of the pet', None, f'not measured at {t:g} s'); continue
            bw, lips = bowls[-1], pet.get('lips') or {'x': (b['x0'] + b['x1']) / 2, 'y': b['y1']}
            dx, dy = abs(bw['x'] - lips['x']) / T, abs(bw['y'] + 12 - b['y1']) / T
            row('the bowl is on the floor in front of the pet', dx <= BOWL_FRONT50C and dy <= BOWL_FLOOR50C + 0.03, f'at {t:g} s: bowl {dx * 100:.1f} % of height from its muzzle (≤ {BOWL_FRONT50C * 100:g} %), rim {dy * 100:.1f} % from its feet line')
        pours = [(t, mine(t)) for t in c.get('pour') or []]
        if pours:
            ok = all((f.get('pour') or 0) > 0.5 and f.get('tool') in (55, 56) for _, f in pours) and len(pours) > 1 and ((pours[-1][1].get('bowls') or [{}])[-1].get('fill', 0) > (pours[0][1].get('bowls') or [{}])[-1].get('fill', 1))
            row('kibble / water pours from the scoop / jug and the bowl fills', ok, ', '.join(f'{t:g} s: pour {f.get("pour", 0):.2f}, tool {f.get("tool")}, fill {((f.get("bowls") or [{}])[-1]).get("fill", 0):.2f}' for t, f in pours))
        for t in c.get('full') or []:
            bowls = mine(t).get('bowls') or []
            row('the bowl is full', bool(bowls) and bowls[-1].get('fill', 0) >= 0.99, f'fill {(bowls[-1].get("fill", 0) if bowls else 0):.2f} at {t:g} s')
        hits = []
        for t in c.get('mouth') or []:
            bowls, lips, T = mine(t).get('bowls') or [], (care(t).get(pet_n) or {}).get('lips'), tall(t)
            if not bowls or not lips or not T: continue
            hits.append((t, ((bowls[-1]['x'] - lips['x']) ** 2 + (bowls[-1]['y'] - lips['y']) ** 2) ** 0.5 / T))
        row("the pet's mouth is at the bowl (eating / drinking)", sum(1 for _, d in hits if d <= MOUTH_BOWL50C) >= min(2, len(hits)) and bool(hits),
            ', '.join(f'{d * 100:.1f} %' for _, d in hits) + f' of height from the bowl rim (≤ {MOUTH_BOWL50C * 100:g} % at 2 of 3 moments)' if hits else 'not measured')
        for t in c.get('stays') or []:
            bowls = mine(t).get('bowls') or []
            row('the bowl stays on the floor after', bool(bowls), f'{len(bowls)} bowl(s) on the floor at {t:g} s')
        return out
    # LỒNG
    def carrier(t):
        ks = [k for k in care(t).get('@carrier50c') or [] if k.get('shown')]
        who = frame(t).get(who_n) or {}
        return min(ks, key=lambda k: abs((k['room']['x0'] + k['room']['x1']) / 2 - (who.get('x') or 0)), default=None)

    for t in c.get('open') or []:
        k, who, f = carrier(t), frame(t).get(who_n), mine(t)
        if not k or not who or not who.get('tall') or not who.get('hands'): row('the carrier door opens (a hand on it)', None, f'not in the frame at {t:g} s'); continue
        gap = min(box_gap(h['box'], k['door']) for h in who['hands'] if h.get('box')) / who['tall']
        row('the carrier door opens (a hand on it)', gap <= CARRIER_HAND50C and (f.get('door') or 0) >= 0.3, f'hand {gap * 100:.1f} % of height from the door, door {(f.get("door") or 0) * 100:.0f} % open at {t:g} s')
    if c['kind'] == 'carrier50c' and c.get('opaque'): out.extend(check_opaque50c(folder, c, scales, f'{who_n} {name} {pet_n}'))
    for t in c.get('openIn') or []:
        f, pet = mine(t), frame(t).get(pet_n) or {}
        row('the door is open while it goes in', (f.get('door') or 0) >= 0.9, f'door {(f.get("door") or 0) * 100:.0f} % open at {t:g} s, {pet_n} {"in the arms" if pet.get("carried") else "lowered"}')
    for t in c.get('inside') or []:
        k, pet, b, T = carrier(t), frame(t).get(pet_n), body(t), tall(t)
        if not k or not pet or not b or not T: row('it is inside the carrier, behind the shell', None, f'not in the frame at {t:g} s'); continue
        r, tol = k['room'], CARRIER_IN50C * T
        within = b['x0'] >= r['x0'] - tol and b['x1'] <= r['x1'] + tol and b['y1'] <= r['y1'] + tol
        behind = (pet.get('layer') or 0) < k['layer']
        row('it is inside the carrier, behind the shell', within and behind and not pet.get('carried'), f'at {t:g} s: body {b["x0"]:.0f}–{b["x1"]:.0f} px, inside {r["x0"]:.0f}–{r["x1"]:.0f} (±{tol:.0f}); layer {pet.get("layer")} vs carrier {k["layer"]}' + (' — still carried' if pet.get('carried') else ''))
    for t in c.get('closed') or []:
        k = carrier(t)
        if not k: row('the carrier door is closed again', None, f'no carrier in the frame at {t:g} s'); continue
        share = (k['door']['x1'] - k['door']['x0']) / max(1, k['open']['x1'] - k['open']['x0'])
        row('the carrier door is closed again', share >= 0.95, f'the door covers {share * 100:.0f} % of its opening at {t:g} s')
    for key, label in (('held', 'the carrier is in the hand'), ('carried', 'it rides in the carrier in the hand')):
        for t in c.get(key) or []:
            f = mine(t)
            if key == 'carried' and not pet_n: continue
            box, head = f.get('carrier'), f.get('petHead')
            ok = bool(f.get('held')) and bool(box) and (not pet_n or (f.get('petInSlot') and head and head['x0'] >= box['x0'] - 2 and head['x1'] <= box['x1'] + 2 and head['y1'] <= box['y1'] + 2))
            row(label, ok, f'at {t:g} s: held {bool(f.get("held"))}, hand {f.get("hand")}' + (f', pet in the carrier {bool(f.get("petInSlot"))}' if pet_n else ''))
    for t in c.get('out') or []:
        k, b, f = carrier(t), body(t), mine(t)
        if not k or not b: row('it has walked out of the carrier', None, f'not in the frame at {t:g} s'); continue
        cx = (b['x0'] + b['x1']) / 2
        row('it has walked out of the carrier', not (k['room']['x0'] < cx < k['room']['x1']) and not f.get('petInSlot'), f'body centre {cx:.0f} px, carrier {k["room"]["x0"]:.0f}–{k["room"]["x1"]:.0f} at {t:g} s')
    for t in c.get('down') or []:
        f, k = mine(t), carrier(t)
        row('the carrier is set down', not f.get('held') and bool(k), f'held {bool(f.get("held"))}, a carrier on the floor {bool(k)} at {t:g} s')
    return out



def check_opaque50c(folder, c, scales, label):
    """ĐỢT 50 C (duyệt): con vật ĐỤC HẲN (độ đục thật trên trang = 1 — set3d `careProbe` → `op50c`) ở mọi mốc `opaque` (mỗi 0,25 s suốt bước): bế, hạ vào,
    lấy ra khỏi chuồng / lồng không bao giờ làm nó mờ đi."""
    vals = [((scales.get(('care', float(t))) or {}).get(c['target']) or {}).get('op50c') for t in c.get('opaque') or []]
    vals = [(t, v) for t, v in zip(c.get('opaque') or [], vals) if v is not None]
    if not vals: return [{'scene': folder, 'what': f'{label} — the pet stays fully opaque', 'ok': None, 'note': 'not measured'}]
    worst = min(vals, key=lambda tv: tv[1])
    return [{'scene': folder, 'what': f'{label} — the pet stays fully opaque', 'ok': worst[1] >= 0.999, 'note': f'least opacity {worst[1]:.3f} at {worst[0]:g} s over {len(vals)} moments (want 1)'}]



# ═══════════════════════════════════════════════ ĐỢT 51 — GÓC NHÌN CẦM ĐIỆN THOẠI (`"view": { "phone": … }`)
# Mốc `pov51` trong moments.json (tools/scenelib/phone51.py): lúc đầu / cuối góc nhìn, người cầm máy, các dải phụ đề phải tránh. Trang của
# cảnh có `window.__pov51` (probe() của runtime/phone-view.js: thân máy, màn hình, chữ đang hiện, hai lớp tay, đầu ngón cái — px của khung).
POV_EDGE51 = 2           # chữ / máy lấn ra ngoài khung hay vào dải phụ đề ≤ chừng ấy px
POV_TAP51 = 0.07         # đầu ngón cái cách đích lúc chạm ≤ chừng ấy × bề ngang máy
POV_COVER51 = 0.03       # chữ trên màn hình nằm dưới các ngón bám mép ≤ chừng ấy diện tích (ngón cái chạm thì được che)
POV_GRIP51 = 0.02        # ngón tay trước phủ qua mép máy ≥ chừng ấy × bề ngang máy (bám mép, không lơ lửng cạnh máy)


def check_pov51(folder, moments):
    """Đo từng góc nhìn cầm điện thoại: máy trong khung; chữ trên màn hình trong khung, ngoài dải phụ đề; bàn tay bám mép máy (ngón trước
    phủ qua mép, lòng tay sau ló dưới đáy máy); ngón cái chạm đúng đích ở mỗi cú chạm; người cầm máy ẨN suốt góc nhìn và HIỆN lại sau đó;
    thông báo mở ra khung chat (nếu luồng có "open")."""
    povs = [m['pov51'] for m in moments if isinstance(m.get('pov51'), dict)]
    if not povs: return []
    out = []
    html = open(os.path.join(folder, 'index.html'), encoding='utf-8').read()
    found = re.search(r'data-composition-id="([^"]+)"', html)
    script = ("(() => { const tl = window.__timelines[%s], all = window.__pov51 || [], out = []; for (const pov of all) { const tap = (pov.taps || []).map((t) => pov.start + t.t + 0.07);"
              " const times = [pov.start + 0.45, (pov.start + pov.end) / 2, pov.end - 0.15, ...tap], rows = [];"
              " const hostOf = () => [...window.__set.view.querySelectorAll('[data-name]')].find((e) => e.dataset.name === pov.holder);"
              " for (const t of times.concat([pov.end + 0.3])) { tl.seek(Math.min(t, tl.duration() - 0.01), false); window.__set.update(); const h = hostOf();"
              " rows.push({ t: +t.toFixed(3), probe: pov.probe(), holderShown: !!h && h.style.display !== 'none' && getComputedStyle(h).display !== 'none' }); }"
              " out.push({ name: pov.name, holder: pov.holder, start: pov.start, end: pov.end, bands: pov.bands, taps: pov.taps, tapTimes: tap, rows }); } tl.seek(0, false); window.__set.update(); return out; })()"
              % json.dumps(found.group(1) if found else ''))
    try: got = scene_page(folder).evaluate(script)
    except RuntimeError as error: return [{'scene': folder, 'what': 'phone POV — measured', 'ok': False, 'note': str(error)[-300:]}]
    for pov in got or []:
        label = f"{pov['holder']} phone POV {pov['start']:.1f}–{pov['end']:.1f} s"
        rows, after = pov['rows'][:-1], pov['rows'][-1]
        row = lambda what, ok, note: out.append({'scene': folder, 'what': f'{label} — {what}', 'ok': ok, 'note': note})
        W, H = rows[0]['probe']['frame']['w'], rows[0]['probe']['frame']['h']
        bad = [(r['t'], r['probe']['phone']) for r in rows if not r['probe']['shown'] or r['probe']['phone']['x0'] < -POV_EDGE51 or r['probe']['phone']['y0'] < -POV_EDGE51
               or r['probe']['phone']['x1'] > W + POV_EDGE51 or r['probe']['phone']['y1'] > H + POV_EDGE51]
        p0 = rows[0]['probe']['phone']
        row('the phone is in the frame', not bad, f'phone {p0["x1"] - p0["x0"]:.0f} × {p0["y1"] - p0["y0"]:.0f} px ({(p0["y1"] - p0["y0"]) / H * 100:.0f} % of the frame height) at {p0["x0"]:.0f}, {p0["y0"]:.0f}'
            + (f'; out of the frame / not shown at {bad[0][0]:g} s' if bad else f', inside at {len(rows)} moments'))
        texts = [(r['t'], x) for r in rows for x in r['probe']['texts']]
        outside = [(t, x) for t, x in texts if x['x0'] < -POV_EDGE51 or x['y0'] < -POV_EDGE51 or x['x1'] > W + POV_EDGE51 or x['y1'] > H + POV_EDGE51]
        under = [(t, x, b) for t, x in texts for b in pov['bands'] or [] if x['y1'] > b[0] + POV_EDGE51 and x['y0'] < b[1] - POV_EDGE51]
        lowest = max((x['y1'] for _, x in texts), default=0)
        row('the screen text is inside the frame and clear of the subtitle bands', bool(texts) and not outside and not under,
            (f'{len(texts)} text boxes, lowest edge {lowest:.0f} px; bands ' + ', '.join(f'{b[0]:g}–{b[1]:g}' for b in pov['bands'] or []) if not outside and not under else
             f'"{(outside or under)[0][1]["text"]}" at {(outside or under)[0][0]:g} s: {(outside or under)[0][1]["y0"]:.0f}–{(outside or under)[0][1]["y1"]:.0f} px' + (f' under the band {under[0][2]}' if under else ' outside the frame')) if texts else 'no text on the screen')
        grip = []
        for r in rows:
            # Ngón tay trước bám mép phía ngoài (tay phải: mép trái): thò ra ngoài mép VÀ phủ vào trong mép.
            pr = r['probe']; ph, fg, bk = pr['phone'], pr['fingers'], pr['back']; wp = ph['x1'] - ph['x0']
            over = min(fg['x1'] - ph['x0'], ph['x0'] - fg['x0']) if pr.get('hand') != 'left' else min(ph['x1'] - fg['x0'], fg['x1'] - ph['x1'])
            grip.append((r['t'], over / wp, (bk['y1'] - ph['y1']) / wp))
        worst = min(grip, key=lambda g: min(g[1], g[2]))
        row('the hand holds the phone edge', all(g[1] >= POV_GRIP51 and g[2] >= 0.05 for g in grip),
            f'fingers over the edge {worst[1] * 100:.0f} % of the phone width (≥ {POV_GRIP51 * 100:g} %), palm {worst[2] * 100:.0f} % below its bottom at {worst[0]:g} s (least over {len(grip)} moments)')
        # Các ngón bám mép (không phải ngón cái) không che chữ trên màn hình: phần chữ nằm dưới khung các ngón ≤ POV_COVER51.
        cover = []
        for r in rows:
            for x in r['probe']['texts']:
                area = max(1, (x['x1'] - x['x0']) * (x['y1'] - x['y0']))
                hid = sum(max(0, min(x['x1'], f['x1']) - max(x['x0'], f['x0'])) * max(0, min(x['y1'], f['y1']) - max(x['y0'], f['y0'])) for f in r['probe'].get('fingerBoxes') or [])
                cover.append((hid / area, r['t'], x['text']))
        worst = max(cover, default=(0, 0, ''))
        row('the fingers on the edge cover no screen text', worst[0] <= POV_COVER51, f'at most {worst[0] * 100:.1f} % of a text box under the fingers (≤ {POV_COVER51 * 100:g} %' + (f', "{worst[2]}" at {worst[1]:g} s)' if worst[0] > 0 else ')'))
        if pov['taps']:
            misses = []
            for tap, t in zip(pov['taps'], pov['tapTimes']):
                r = next(x for x in rows if abs(x['t'] - round(t, 3)) < 1e-3)
                ph, tip = r['probe']['phone'], r['probe']['tip']; wp = ph['x1'] - ph['x0']; k = wp / max(1, ph['x1'] - ph['x0'])
                d = ((ph['x0'] + tap['x'] * k - tip['x']) ** 2 + (ph['y0'] + tap['y'] * k - tip['y']) ** 2) ** 0.5 / wp
                misses.append((t, d))
            far = max(misses, key=lambda m: m[1])
            row('the thumb taps its targets on the screen', far[1] <= POV_TAP51, f'{len(misses)} tap{"" if len(misses) == 1 else "s"}; the tip is at most {far[1] * 100:.1f} % of the phone width from the target (≤ {POV_TAP51 * 100:g} %, at {far[0]:.2f} s)')
        else: row('the thumb taps its targets on the screen', None, 'no tap in this flow')
        shown = [r['t'] for r in rows if r['holderShown']]
        row('the holder is hidden during the shot and back after', not shown and after['holderShown'] and not after['probe']['shown'],
            f'hidden at {len(rows)} moments, shown again at {after["t"]:g} s' if not shown and after['holderShown'] else
            (f'{pov["holder"]} seen at {shown[0]:g} s' if shown else f'not back at {after["t"]:g} s (holder shown {after["holderShown"]}, phone still shown {after["probe"]["shown"]})'))
        end = rows[2]['probe']
        if any(r['probe']['chat'] for r in rows) or end['chat']:
            row('the notification opens into the chat', end['chat'] and end['bubbles'] >= 1, f'chat shown at {rows[2]["t"]:g} s with {end["bubbles"]} bubble{"" if end["bubbles"] == 1 else "s"}')
    return out

# ĐỢT 52 A — THẾ ÔM GỌN: con vật trong tay có cỡ theo NGƯỜI BẾ và nằm gọn trước ngực (số đo `u52` của người bế, qua `set.careProbe()` —
# `rig.cuddle52Probe()`). Đo ở mọi lúc của phép đo `carry` mà con vật đã lên hẳn tay (`omRise` ≥ 0,99):
CUDDLE_W52 = (0.68, 1.0)     # bề ngang bọc (thân + đầu, không tính đuôi) / bề ngang thân trên ở thế ôm (mép ngoài hai bắp tay); mèo đứng ≈ 0,8, người ngồi quay 3/4 ≈ 0,71
CUDDLE_HEAD52 = (0.36, 0.56) # bề ngang đầu con vật / bề ngang đầu người bế (người lớn 0,5; trẻ tay ngắn ≈ 0,45; thỏ tai dài trong tay trẻ ≈ 0,37)
CUDDLE_OUT52 = 0.1           # bọc không thò ra ngoài hai bắp tay quá 10 % bề ngang đầu người
CUDDLE_CHIN52 = 0.02         # đỉnh đầu con vật (hình tròn đầu) không cao hơn cằm người bế quá 2 % bề ngang đầu người


def check_cuddle52(folder, c, scales):
    """ĐỢT 52 A: con vật bế trong tay — bọc vừa bề ngang thân trên, đầu cỡ một nửa đầu người bế, không thò ra ngoài hai tay, đầu dưới cằm,
    ống nghe / dây đeo (lớp phụ kiện vắt vai) nằm SAU con vật."""
    who_n, pet_n = c['who'], c['target']
    held = []
    for t in sorted(set(float(x) for x in c.get('times') or [])):
        q = ((scales.get(('care', t)) or {}).get(who_n) or {}).get('u52') or {}
        if q.get('held') and q.get('rise', 0) >= 0.99 and q.get('bundle'): held.append((t, q))
    if not held: return []
    out = []

    def row(text, ok, note): out.append({'scene': folder, 'what': f'{who_n} carry {pet_n} — {text}', 'ok': ok, 'note': note})

    def worst(fn, bad):
        vals = [(t, fn(q)) for t, q in held]
        return max(vals, key=lambda v: bad(v[1]))
    span = lambda q: max(1e-6, q['torso']['x1'] - q['torso']['x0'])
    t, w = worst(lambda q: (q['bundle']['x1'] - q['bundle']['x0']) / span(q), lambda v: max(CUDDLE_W52[0] - v, v - CUDDLE_W52[1]))
    row('a compact bundle, as wide as the upper body', CUDDLE_W52[0] <= w <= CUDDLE_W52[1], f'the bundle is {w:.2f} × the width across the upper arms at {t:g} s (allowed {CUDDLE_W52[0]:g}–{CUDDLE_W52[1]:g}; {len(held)} moments)')
    t, h = worst(lambda q: 2 * q['petHead']['r'] / max(1e-6, q['headW']), lambda v: max(CUDDLE_HEAD52[0] - v, v - CUDDLE_HEAD52[1]))
    row('its head about half the holder\'s head', CUDDLE_HEAD52[0] <= h <= CUDDLE_HEAD52[1], f'the pet\'s head is {h:.2f} × the holder\'s head width at {t:g} s (allowed {CUDDLE_HEAD52[0]:g}–{CUDDLE_HEAD52[1]:g})')
    t, o = worst(lambda q: max(q['torso']['x0'] - q['bundle']['x0'], q['bundle']['x1'] - q['torso']['x1']) / max(1e-6, q['headW']), lambda v: v)
    row('nothing sticks out beyond the arms', o <= CUDDLE_OUT52, f'the bundle reaches {o * 100:+.1f} % of the holder\'s head width past the upper arms at {t:g} s (limit {CUDDLE_OUT52 * 100:g} %)')
    t, g = worst(lambda q: (q['petHead']['y'] - q['petHead']['r'] - q['chinY']) / max(1e-6, q['headW']), lambda v: -v)
    row('its head below the holder\'s chin', g >= -CUDDLE_CHIN52, f'the top of the pet\'s head is {g * 100:+.1f} % of the holder\'s head width below the chin at {t:g} s (least −{CUDDLE_CHIN52 * 100:g} %)')
    bad = [t for t, q in held if not q.get('accBehind')]
    row('the stethoscope / strap layer behind the pet', not bad, 'the shoulder accessory layer is drawn behind the pet at every moment' if not bad else f'the shoulder accessory layer is drawn OVER the pet at {bad[0]:g} s')
    return out


# ĐỢT 59 — TRƯỚC CA MỔ (`surgery59`, set3d `careProbe` → `c59` của người và con vật): tông đơ / bông i-ốt ở ống chân, mảng cạo / vệt i-ốt còn lại, mặt nạ
# oxy trên mõm, kim trong nắp lọ. Mọi độ dài theo chiều cao người trên màn hình.
TIP_ON_59 = 0.06            # đầu tông đơ / bông / tâm mặt nạ cách ống chân / mõm con vật ≤ chừng ấy × chiều cao người
CAP_ON_59 = 0.025           # đầu kim cách nắp lọ ≤ chừng ấy × chiều cao người
SURGERY59_KEYS = ('tool', 'buzz', 'lifted', 'mark', 'calm', 'after', 'needle', 'filled', 'squirt')


def check_surgery59(folder, c, shots, scales):
    """ĐỢT 59: tông đơ chạy dọc ống chân con vật (chân nhấc), mảng da cạo còn lại; bông i-ốt chấm ở ống chân, vệt i-ốt còn lại; mặt nạ oxy trên mõm,
    con vật lim dim, mặt nạ không ở lại; kim xi lanh trong nắp lọ lúc rút thuốc, ống đầy, giọt ở đầu kim."""
    name, who_n, pet_n = c['name'], c['who'], c.get('target')
    care = lambda t: scales.get(('care', float(t))) or {}
    person = lambda t: (care(t).get(who_n) or {}).get('c59') or {}
    pet = lambda t: ((care(t).get(pet_n) or {}).get('c59') or {}) if pet_n else {}
    frame = lambda t: {a['name']: a for a in shots.get(float(t), [])}
    tall = lambda t: (frame(t).get(who_n) or {}).get('tall') or 0
    out = []

    def row(text, ok, note): out.append({'scene': folder, 'what': f'{who_n} {name}' + (f' {pet_n}' if pet_n else '') + f' — {text}', 'ok': ok, 'note': note})

    def gap(t, a, el):
        if not a or not el or not tall(t): return None
        return box_gap({'x0': a['x'], 'x1': a['x'], 'y0': a['y'], 'y1': a['y']}, box_of(el)) / tall(t)

    def near(times, part, label, limit=TIP_ON_59):
        gaps = [(t, gap(t, person(t).get('tip'), pet(t).get(part))) for t in times]
        seen = [g for g in gaps if g[1] is not None]
        good = [g for g in seen if g[1] <= limit]
        worst = max(seen, key=lambda g: g[1], default=None)
        row(f'the {label} is at its {"leg" if part == "leg" else "snout"} ({len(times)} moments)', bool(seen) and len(good) >= 0.8 * len(times),
            f'within {limit * 100:g} % of height at {len(good)} of {len(times)} moments' + (f'; worst {worst[1] * 100:.1f} % at {worst[0]:g} s' if worst else '; not measured'))

    def shown(times, getter, label, want=True):
        got = [bool(getter(t)) for t in times]
        row(label, all(g == want for g in got) and bool(times), f'{sum(got)} of {len(times)} moments show it' + ('' if want else ' (want none)'))

    def lifted(times):
        lift = [((care(t).get(pet_n) or {}).get('c38') or {}).get('lift', 0) for t in times]
        row('the paw is held up meanwhile', bool(lift) and min(lift) >= 0.9, f'paw lifted {min(lift or [0]):.2f} at least (want ≥ 0.9)')

    def on_leg(t, key):
        m, leg = pet(t).get(key), pet(t).get('leg')
        return m and leg and box_gap(box_of(m), box_of(leg)) == 0

    if name == 'shaveSpot':
        near(c['tool'], 'leg', 'clipper blade')
        shown(c['buzz'], lambda t: person(t).get('buzz'), 'the clipper runs (buzz lines, falling fur)')
        lifted(c['lifted'])
        shown(c['mark'], lambda t: on_leg(t, 'shave'), 'a shaved patch stays on the leg')
    elif name == 'disinfect':
        near(c['tool'], 'leg', 'iodine swab')
        lifted(c['lifted'])
        shown(c['mark'], lambda t: on_leg(t, 'iodine'), 'an iodine mark stays on the leg')
    elif name == 'oxygenMask':
        near(c['tool'], 'lips', 'oxygen mask', TIP_ON_59)
        calm = [pet(t).get('calm', 0) for t in c['calm']]
        row('the pet calms under the mask (eyes half closed)', bool(calm) and min(calm) >= 0.5, f'calm {min(calm or [0]):.2f} (want ≥ 0.5)')
        shown(c['after'], lambda t: person(t).get('kind') == 81, 'the mask is put away afterwards', want=False)
    else:
        def miss(t):
            tip, cap = person(t).get('tip'), person(t).get('cap')
            return ((tip['x'] - cap['x']) ** 2 + (tip['y'] - cap['y']) ** 2) ** 0.5 / tall(t) if tip and cap and tall(t) else None
        gaps = [(t, miss(t)) for t in c['needle']]
        seen = [g for g in gaps if g[1] is not None]
        worst = max(seen, key=lambda g: g[1], default=None)
        row(f'the needle is in the vial cap ({len(gaps)} moments)', len(seen) == len(gaps) and bool(gaps) and worst[1] <= CAP_ON_59,
            f'within {CAP_ON_59 * 100:g} % of height at {sum(1 for g in seen if g[1] <= CAP_ON_59)} of {len(gaps)} moments' + (f'; worst {worst[1] * 100:.1f} % at {worst[0]:g} s' if worst else '; not measured'))
        row('the syringe fills', person(c['filled'][0]).get('fill', 0) >= 0.9, f'fill {person(c["filled"][0]).get("fill", 0):.2f} at the end (want ≥ 0.9)')
        shown(c['squirt'], lambda t: person(t).get('squirt'), 'a drop shows at the needle tip')
        shown(c['after'], lambda t: person(t).get('kind'), 'the syringe and vial are put away afterwards', want=False)
    return out


# ĐỢT 60 — HỒI SỨC SAU MỔ (`recovery60`, set3d `careProbe` → `c60` của người và con vật): ngón tay bắt mạch trên thân con vật và đồng hồ giơ lên; ngón cái ở
# mép môi và lợi lộ ra; chăn gấp trong tay rồi trải trên lưng, còn lại. Mọi độ dài theo chiều cao người trên màn hình.
TIP_ON_60 = 0.06
RECOVERY60_KEYS = ('fingers', 'watch', 'after', 'thumb', 'gum', 'fold', 'spread', 'stays', 'look')      # 'look': lúc đo hướng nhìn (bắt mạch: lúc nhìn con vật)


def check_recovery60(folder, c, shots, scales):
    """ĐỢT 60: hai ngón tay trên thân con vật trong lúc đếm, đồng hồ đeo tay giơ lên rồi hạ; ngón cái ở miệng, lợi hồng lộ ra rồi khuất; chăn gấp trong
    tay, trải trên lưng con vật và còn lại."""
    name, who_n, pet_n = c['name'], c['who'], c.get('target')
    care = lambda t: scales.get(('care', float(t))) or {}
    person = lambda t: (care(t).get(who_n) or {}).get('c60') or {}
    pet = lambda t: ((care(t).get(pet_n) or {}).get('c60') or {}) if pet_n else {}
    frame = lambda t: {a['name']: a for a in shots.get(float(t), [])}
    tall = lambda t: (frame(t).get(who_n) or {}).get('tall') or 0
    out = []

    def row(text, ok, note): out.append({'scene': folder, 'what': f'{who_n} {name} {pet_n} — {text}', 'ok': ok, 'note': note})

    def near(times, part, label):
        def gap(t):
            tip, el = person(t).get('tip'), pet(t).get(part)
            if not tip or not el or not tall(t): return None
            return box_gap({'x0': tip['x'], 'x1': tip['x'], 'y0': tip['y'], 'y1': tip['y']}, box_of(el)) / tall(t)
        gaps = [(t, gap(t)) for t in times]
        seen = [g for g in gaps if g[1] is not None]
        good = [g for g in seen if g[1] <= TIP_ON_60]
        worst = max(seen, key=lambda g: g[1], default=None)
        row(f'the {label} ({len(times)} moments)', bool(seen) and len(good) >= 0.8 * len(times),
            f'within {TIP_ON_60 * 100:g} % of height at {len(good)} of {len(times)} moments' + (f'; worst {worst[1] * 100:.1f} % at {worst[0]:g} s' if worst else '; not measured'))

    def shown(times, getter, label, want=True):
        got = [bool(getter(t)) for t in times]
        row(label, all(g == want for g in got) and bool(times), f'{sum(got)} of {len(times)} moments show it' + ('' if want else ' (want none)'))

    if name == 'takePulse':
        near(c['fingers'], 'body', 'fingers are on its side')
        shown(c['watch'], lambda t: person(t).get('watch', 0) >= 0.5, 'the wristwatch is raised while counting')
        shown(c['after'], lambda t: person(t).get('watch', 0) >= 0.5, 'the watch is lowered afterwards', want=False)
    elif name == 'checkGums':
        near(c['thumb'], 'lips', 'thumb is at its mouth')
        shown(c['gum'], lambda t: pet(t).get('gum'), 'the pink gums show while the lip is lifted')
        shown(c['after'], lambda t: pet(t).get('gum'), 'the lip is let go afterwards', want=False)
    else:
        shown(c['fold'], lambda t: person(t).get('fold'), 'the folded blanket is in hand before it is laid on')
        def spread(t):
            b, body = pet(t).get('blanket'), pet(t).get('body')
            return b and body and box_gap(box_of(b), box_of(body)) == 0 and b['w'] >= 0.5 * body['w']
        shown(c['spread'], spread, 'the blanket is spread over its back')
        shown(c['stays'], spread, 'the blanket stays on it')
    return out

# ĐỢT 73 — VẬT LÝ TRỊ LIỆU (`physio73`, set3d `careProbe` → `c73` của người và con vật): một lòng bàn tay ở bàn chân trước, chân duỗi ra / co về đúng
# nhịp; lòng bàn tay ở gáy lúc xoa, con vật lim dim, dấu dễ chịu hiện rồi mất; đầu bút laser ngay trên đốm đỏ, đốm sáng rồi tắt, cất bút. Theo chiều cao người.
TIP_ON_73 = 0.06
PHYSIO73_KEYS = ('out', 'bent', 'rub', 'relax', 'beam', 'after', 'look')


def check_physio73(folder, c, shots, scales):
    """ĐỢT 73: gập duỗi chân trước theo nhịp, tay ở bàn chân; xoa bóp ở gáy, con vật lim dim; bút laser chĩa vào đốm đỏ trên sườn; xong thì hết."""
    name, who_n, pet_n = c['name'], c['who'], c.get('target')
    care = lambda t: scales.get(('care', float(t))) or {}
    person = lambda t: (care(t).get(who_n) or {}).get('c73') or {}
    pet = lambda t: ((care(t).get(pet_n) or {}).get('c73') or {}) if pet_n else {}
    frame = lambda t: {a['name']: a for a in shots.get(float(t), [])}
    tall = lambda t: (frame(t).get(who_n) or {}).get('tall') or 0
    out = []

    def row(text, ok, note): out.append({'scene': folder, 'what': f'{who_n} {name} {pet_n} — {text}', 'ok': ok, 'note': note})

    def near(times, points, part, label, share=0.8):
        def gap(t):
            el, h = pet(t).get(part), tall(t)
            if not el or not h: return None
            box = box_of(el) if 'w' in el or 'x0' in el else {'x0': el['x'], 'x1': el['x'], 'y0': el['y'], 'y1': el['y']}
            got = [box_gap({'x0': p['x'], 'x1': p['x'], 'y0': p['y'], 'y1': p['y']}, box) / h for p in (person(t).get(k) for k in points) if p]
            return min(got) if got else None
        gaps = [(t, gap(t)) for t in times]
        seen = [g for g in gaps if g[1] is not None]
        good = [g for g in seen if g[1] <= TIP_ON_73]
        worst = max(seen, key=lambda g: g[1], default=None)
        row(f'the {label} ({len(times)} moments)', bool(seen) and len(good) >= share * len(times),
            f'within {TIP_ON_73 * 100:g} % of height at {len(good)} of {len(times)} moments' + (f'; worst {worst[1] * 100:.1f} % at {worst[0]:g} s' if worst else '; not measured'))

    def shown(times, getter, label, want=True):
        got = [bool(getter(t)) for t in times]
        row(label, all(g == want for g in got) and bool(times), f'{sum(got)} of {len(times)} moments show it' + ('' if want else ' (want none)'))

    if name == 'flexLeg':
        near(c['out'] + c['bent'], ('palmL', 'palmR'), 'paw', 'hand holds the front paw')
        shown(c['out'], lambda t: (person(t).get('paw') or 0) >= 0.95, f'the leg is stretched out ({c["reps"]} times and at the end)')
        shown(c['bent'], lambda t: (person(t).get('paw') or 1) <= 0.45, f'the leg is bent back between ({c["reps"]} times)')
        shown(c['after'], lambda t: (person(t).get('paw') or 0) > 0.05, 'the paw is put down afterwards', want=False)
    elif name == 'massagePet':
        near(c['rub'], ('palmL', 'palmR'), 'scruff', 'hand rubs its scruff')
        shown(c['relax'], lambda t: pet(t).get('relax') and (person(t).get('blink') or 0) >= 0.5, 'it half closes its eyes, relaxed curls by its head')
        shown(c['after'], lambda t: pet(t).get('relax'), 'the relaxed curls are gone afterwards', want=False)
    else:
        near(c['beam'], ('tip',), 'laser', 'laser pen is just over the red spot')
        shown(c['beam'], lambda t: pet(t).get('laser'), 'a glowing red spot shows on its side')
        shown(c['after'], lambda t: pet(t).get('laser') or person(t).get('tool') == 97, 'the laser is off and the pen put away', want=False)
    return out


# ĐỢT 77 — CHỤP X-QUANG (`xray77`, set3d `careProbe` → `c77` của người và con vật): con vật nằm nghiêng duỗi chân suốt lúc giữ, một lòng bàn tay ở bàn
# chân trước, lòng kia ở bàn chân sau; chớp sáng trên nó lúc chụp (chỉ lúc ấy); xong thì dậy, hết chớp. Theo chiều cao người.
PAW_ON_77 = 0.06
XRAY77_KEYS = ('held', 'flash', 'dark', 'after', 'look')


def check_xray77(folder, c, shots, scales):
    """ĐỢT 77: nằm nghiêng, hai tay nắm bàn chân trước và sau suốt lúc giữ; chớp đúng lúc chụp; buông xong thì nó dậy."""
    name, who_n, pet_n = c['name'], c['who'], c.get('target')
    care = lambda t: scales.get(('care', float(t))) or {}
    person = lambda t: (care(t).get(who_n) or {}).get('c77') or {}
    pet = lambda t: ((care(t).get(pet_n) or {}).get('c77') or {}) if pet_n else {}
    frame = lambda t: {a['name']: a for a in shots.get(float(t), [])}
    tall = lambda t: (frame(t).get(who_n) or {}).get('tall') or 0
    out = []

    def row(text, ok, note): out.append({'scene': folder, 'what': f'{who_n} {name} {pet_n} — {text}', 'ok': ok, 'note': note})

    def gap(t, part, palm):
        el, h, p = pet(t).get(part), tall(t), person(t).get(palm)
        if not el or not h or not p: return None
        box = box_of(el) if 'w' in el or 'x0' in el else {'x0': el['x'], 'x1': el['x'], 'y0': el['y'], 'y1': el['y']}
        return box_gap({'x0': p['x'], 'x1': p['x'], 'y0': p['y'], 'y1': p['y']}, box) / h

    def held(t):
        side = person(t).get('front')
        if side not in ('L', 'R'): return None
        other = 'R' if side == 'L' else 'L'
        a, b = gap(t, 'front', 'palm' + side), gap(t, 'hind', 'palm' + other)
        if a is not None and b is not None: parts77[t] = (a, b)
        return None if a is None or b is None else max(a, b)

    times, parts77 = c['held'], {}
    gaps = [(t, held(t)) for t in times]
    seen = [g for g in gaps if g[1] is not None]
    good = [g for g in seen if g[1] <= PAW_ON_77]
    worst = max(seen, key=lambda g: g[1], default=None)
    row(f'one hand holds the front paw, the other the hind paw ({len(times)} moments)', bool(seen) and len(good) >= 0.8 * len(times),
        f'both within {PAW_ON_77 * 100:g} % of height at {len(good)} of {len(times)} moments' + (f'; worst {worst[1] * 100:.1f} % at {worst[0]:g} s (front paw {parts77[worst[0]][0] * 100:.1f} %, hind {parts77[worst[0]][1] * 100:.1f} %)' if worst else '; not measured'))

    def shown(times, getter, label, want=True):
        got = [bool(getter(t)) for t in times]
        row(label, all(g == want for g in got) and bool(times), f'{sum(got)} of {len(times)} moments show it' + ('' if want else ' (want none)'))

    shown(times, lambda t: (pet(t).get('pose') or 0) >= 0.95, 'it lies on its side, legs stretched, all the while it is held')
    shown(c['flash'], lambda t: pet(t).get('glow'), 'a flash shows on it when the picture is taken')
    shown(c['dark'], lambda t: pet(t).get('glow'), 'no flash before or after the picture', want=False)
    shown(c['after'], lambda t: (pet(t).get('pose') or 0) > 0.05 or pet(t).get('glow'), 'it is let go and gets up afterwards', want=False)
    return out


# ĐỢT 71 — TÁI KHÁM (`clinic71`, set3d `careProbe` → `c71` của người và con vật): miếng gạc chấm lên vết thương, vết bẩn hết; đầu kéo ở đường chỉ, mũi
# chỉ mất dần đúng số; đầu cây cạo ở miệng, cao răng lộ ra rồi sạch. Mọi độ dài theo chiều cao người trên màn hình.
TIP_ON_71 = 0.06
CLINIC71_KEYS = ('swab', 'dirty', 'clean', 'after', 'snips', 'scaler', 'tartar', 'look')


def check_clinic71(folder, c, shots, scales):
    """ĐỢT 71: gạc ở vết thương lúc chấm, vết bẩn có lúc đầu và hết lúc xong; đầu kéo ở đường chỉ mỗi lần cắt, số mũi chỉ còn đúng; đầu cây cạo ở lợi,
    cao răng hiện lúc đầu và sạch lúc xong; dụng cụ cất, vết thương / đường chỉ khuất sau đó."""
    name, who_n, pet_n = c['name'], c['who'], c.get('target')
    care = lambda t: scales.get(('care', float(t))) or {}
    person = lambda t: (care(t).get(who_n) or {}).get('c71') or {}
    pet = lambda t: ((care(t).get(pet_n) or {}).get('c71') or {}) if pet_n else {}
    frame = lambda t: {a['name']: a for a in shots.get(float(t), [])}
    tall = lambda t: (frame(t).get(who_n) or {}).get('tall') or 0
    out = []

    def row(text, ok, note): out.append({'scene': folder, 'what': f'{who_n} {name} {pet_n} — {text}', 'ok': ok, 'note': note})

    def near(times, part, label, share=0.8):
        def gap(t):
            tip, el = person(t).get('tip'), pet(t).get(part)
            if not tip or not el or not tall(t): return None
            return box_gap({'x0': tip['x'], 'x1': tip['x'], 'y0': tip['y'], 'y1': tip['y']}, box_of(el)) / tall(t)
        gaps = [(t, gap(t)) for t in times]
        seen = [g for g in gaps if g[1] is not None]
        good = [g for g in seen if g[1] <= TIP_ON_71]
        worst = max(seen, key=lambda g: g[1], default=None)
        row(f'the {label} ({len(times)} moments)', bool(seen) and len(good) >= share * len(times),
            f'within {TIP_ON_71 * 100:g} % of height at {len(good)} of {len(times)} moments' + (f'; worst {worst[1] * 100:.1f} % at {worst[0]:g} s' if worst else '; not measured'))

    def shown(times, getter, label, want=True):
        got = [bool(getter(t)) for t in times]
        row(label, all(g == want for g in got) and bool(times), f'{sum(got)} of {len(times)} moments show it' + ('' if want else ' (want none)'))

    if name == 'cleanWound':
        near(c['swab'], 'wound', 'gauze pad is at the wound')
        shown(c['dirty'], lambda t: pet(t).get('wound') and (pet(t).get('dirt') or 0) >= 0.5, 'the wound is red and dirty at first')
        shown(c['clean'], lambda t: pet(t).get('wound') and (pet(t).get('dirt') or 0) <= 0.05, 'the dirt is gone after the last dab')
        shown(c['after'], lambda t: person(t).get('tool') == 94 or pet(t).get('wound'), 'the pad is put away and the wound left clean', want=False)
    elif name == 'removeStitches':
        near(c['snips'], 'cut', 'scissors are at the stitched cut when they snip', share=1)
        got = [(t, pet(t).get('stitches')) for t, _ in c['counts']]
        want = [n for _, n in c['counts']]
        row(f'the stitches go one by one ({c["stitches"]} → 0)', [g for _, g in got] == want, 'shown ' + ', '.join(f'{g} at {t:g} s' for t, g in got) + f'; want {want}')
        shown(c['after'], lambda t: person(t).get('tool') == 44 or pet(t).get('cut'), 'the scissors are put away and the cut is gone', want=False)
    else:
        near(c['scaler'], 'mouth', 'scaler is at its teeth')
        shown(c['tartar'], lambda t: pet(t).get('tartar') and pet(t).get('mouth'), 'yellow tartar shows on the teeth when the lip is lifted')
        shown(c['clean'], lambda t: (pet(t).get('tartarLevel') or 0) <= 0.05, 'the teeth are clean after the last stroke')
        shown(c['after'], lambda t: person(t).get('tool') == 96 or pet(t).get('mouth'), 'the scaler is put away and the lip let go', want=False)
    return out


# ĐỢT 61 — NẰM VIỆN (`ward61`, set3d `careProbe` → `c61` của người và con vật): túi dịch trong tay rồi trên móc cây treo, dây dán ở chân, còn lại;
# núm bình ở miệng con vật lúc bú, con vật lim dim; đầu núm thẳng trên cổ tay lúc nhỏ giọt, giọt sữa trên cổ tay. Mọi độ dài theo chiều cao người.
TIP_ON_61 = 0.06
WARD61_KEYS = ('bag', 'hook', 'hung', 'taped', 'stays', 'teat', 'suck', 'after', 'pour', 'drop', 'look')


def check_ward61(folder, c, shots, scales):
    """ĐỢT 61: túi dịch mắc lên móc cây treo, dây truyền dán ở chân trước và còn lại; núm bình trong miệng con vật, nó lim dim bú; thử sữa — núm thẳng
    trên cổ tay, giọt sữa trên cổ tay, cất bình."""
    name, who_n, pet_n = c['name'], c['who'], c.get('target')
    care = lambda t: scales.get(('care', float(t))) or {}
    person = lambda t: (care(t).get(who_n) or {}).get('c61') or {}
    pet = lambda t: ((care(t).get(pet_n) or {}).get('c61') or {}) if pet_n else {}
    frame = lambda t: {a['name']: a for a in shots.get(float(t), [])}
    tall = lambda t: (frame(t).get(who_n) or {}).get('tall') or 0
    out = []

    def row(text, ok, note): out.append({'scene': folder, 'what': f'{who_n} {name}' + (f' {pet_n}' if pet_n else '') + f' — {text}', 'ok': ok, 'note': note})

    def shown(times, getter, label, want=True):
        got = [bool(getter(t)) for t in times]
        row(label, all(g == want for g in got) and bool(times), f'{sum(got)} of {len(times)} moments show it' + ('' if want else ' (want none)'))

    def close(times, gap, label, limit=TIP_ON_61):
        gaps = [(t, gap(t)) for t in times]
        seen = [g for g in gaps if g[1] is not None]
        good = [g for g in seen if g[1] <= limit]
        worst = max(seen, key=lambda g: g[1], default=None)
        row(f'{label} ({len(times)} moments)', bool(seen) and len(good) >= 0.8 * len(times),
            f'within {limit * 100:g} % of height at {len(good)} of {len(times)} moments' + (f'; worst {worst[1] * 100:.1f} % at {worst[0]:g} s' if worst else '; not measured'))

    point_gap = lambda a, b, t: (((a['x'] - b['x']) ** 2 + (a['y'] - b['y']) ** 2) ** 0.5 / tall(t)) if a and b and tall(t) else None
    if name == 'hangDrip':
        shown(c['bag'], lambda t: person(t).get('bag'), 'the IV bag is in hand before it is hung')
        close(c['hook'], lambda t: point_gap(person(t).get('tab'), pet(t).get('hook'), t), 'the bag is at the hook of the drip stand')
        shown(c['hung'], lambda t: pet(t).get('bag') and not person(t).get('bag'), 'the bag hangs on the stand, the hand let go')
        shown(c['taped'], lambda t: pet(t).get('line') and pet(t).get('tape'), 'the line runs to the front leg, taped')
        shown(c['stays'], lambda t: pet(t).get('pole') and pet(t).get('bag') and pet(t).get('line'), 'the stand, bag and line stay')
    elif name == 'bottleFeed':
        def teat(t):
            tip, lips = person(t).get('teat'), pet(t).get('lips')
            if not tip or not lips or not tall(t): return None
            return box_gap({'x0': tip['x'], 'x1': tip['x'], 'y0': tip['y'], 'y1': tip['y']}, box_of(lips)) / tall(t)
        close(c['teat'], teat, 'the teat is at its mouth')
        shown(c['suck'], lambda t: (pet(t).get('suck') or 0) >= 0.5, 'it sucks with half-closed eyes')
        shown(c['after'], lambda t: person(t).get('bottle') or (pet(t).get('suck') or 0) > 0.05, 'the bottle is taken away afterwards', want=False)
    else:
        def over(t):
            tip, wrist = person(t).get('teat'), person(t).get('wrist')
            if not tip or not wrist or not tall(t): return None
            dx, dy = abs(tip['x'] - wrist['x']) / tall(t), (wrist['y'] - tip['y']) / tall(t)
            return dx if 0 <= dy <= 0.08 else max(dx, 1)
        close(c['pour'], over, 'the teat is right above the other wrist', 0.03)
        shown(c['drop'], lambda t: person(t).get('drop'), 'a drop of milk is on the wrist')
        shown(c['after'], lambda t: person(t).get('bottle') or person(t).get('drop'), 'the bottle is put away, the drop wiped', want=False)
    return out



THINGS_SEEN80 = 0.8      # đồ vật người tự vẽ (đợt 80): thấy ít nhất chừng ấy bề ngang trong khung, đáy không ra khỏi mép dưới


def things_framed80(folder, who_n, name, times, things, me):
    """ĐỢT 80 — ĐỒ VẬT TRONG KHUNG: ở các lúc chính của việc, mọi đồ vật người này tự vẽ (bếp, chậu cây, lu nước, thùng gánh, gà con …)
    nằm trong khung — demo đợt 79: góc trung khung dọc cắt mất lu và thùng nước."""
    W, H = frame_size(folder)
    cut, seen_any = [], False
    for t in times:
        for key in things:
            b = me(t).get(key)
            if not b or not b.get('w'): continue
            seen_any = True
            x0, x1, y1 = b['x'] - b['w'] / 2, b['x'] + b['w'] / 2, b['y'] + b['h'] / 2
            share = (min(x1, W) - max(x0, 0)) / (x1 - x0)
            if share < THINGS_SEEN80 or y1 > H * 1.02: cut.append(f'{key} at {t:g} s ({share * 100:.0f} % across' + (', below the bottom edge' if y1 > H * 1.02 else '') + ')')
    return [{'scene': folder, 'what': f'{who_n} {name} — the things drawn are inside the frame', 'ok': seen_any and not cut,
             'note': '; '.join(cut[:4]) or ('all inside' if seen_any else 'not measured')}]


# ĐỢT 68 — ĐỜI SỐNG TRONG NHÀ (`home68`, set3d `careProbe` → `c68` của người): đầu đũa ở miệng, chén cơm trong tay; xẻng trong chảo trên bếp, thức ăn
# nảy; đầu chổi trên sàn, đống rác dịch đi; quạt bên mặt, có gió; tia nước rơi xuống chậu cây, lá tươi lại; áo trong tay rồi trên dây phơi. Mọi
# độ dài theo chiều cao người. Xong việc: không còn đồ trong tay, không còn đồ người này vẽ.
HOME68_KEYS = ('bowl', 'rice', 'mouth', 'stove', 'stir', 'toss', 'floor', 'moved', 'fan', 'pot', 'pour', 'perk', 'line', 'shirt', 'hung', 'after')
HOME68_MOUTH, HOME68_PAN, HOME68_FLOOR, HOME68_FAN, HOME68_SPOUT = 0.05, 0.03, 0.04, 0.1, 0.12
HOME68_LEFT = {'eatWithChopsticks': ('chopsticks', 'bowl'), 'cook': ('spatula', 'pan'), 'sweepFloor': ('broom', 'pile'), 'fanSelf': ('fan',),
               'waterPlants': ('spout', 'pot', 'water'), 'hangLaundry': ('shirt', 'line', 'basket')}


def check_home68(folder, c, shots, scales):
    """ĐỢT 68: ăn cơm bằng đũa, nấu ăn, quét nhà, quạt, tưới cây, phơi đồ — cái làm nên chữ "đọc được" của từng việc, rồi dọn sạch."""
    name, who_n = c['name'], c['who']
    care = lambda t: scales.get(('care', float(t))) or {}
    me = lambda t: (care(t).get(who_n) or {}).get('c68') or {}
    frame = lambda t: {a['name']: a for a in shots.get(float(t), [])}
    tall = lambda t: (frame(t).get(who_n) or {}).get('tall') or 0
    out = []

    def row(text, ok, note): out.append({'scene': folder, 'what': f'{who_n} {name} — {text}', 'ok': ok, 'note': note})

    def shown(times, test, label, want=True):
        got = [bool(test(t)) for t in times]
        row(label, all(g == want for g in got) and bool(times), f'{sum(got)} of {len(times)} moments show it' + ('' if want else ' (want none)'))

    def close(times, gap, label, limit):
        gaps = [(t, gap(t)) for t in times]
        seen = [g for g in gaps if g[1] is not None]
        good = [g for g in seen if g[1] <= limit]
        worst = max(seen, key=lambda g: g[1], default=None)
        row(f'{label} ({len(times)} moments)', bool(seen) and len(good) >= 0.8 * len(times),
            f'within {limit * 100:g} % of height at {len(good)} of {len(times)} moments' + (f'; worst {worst[1] * 100:.1f} % at {worst[0]:g} s' if worst else '; not measured'))

    def at_box(t, tip, box):
        p, b = me(t).get(tip), me(t).get(box)
        if not p or not b or not b.get('w') or not tall(t): return None
        return box_gap({'x0': p['x'], 'x1': p['x'], 'y0': p['y'], 'y1': p['y']}, box_of(b)) / tall(t)

    if name == 'eatWithChopsticks':
        shown(c['bowl'], lambda t: me(t).get('bowl') and me(t).get('chopsticks'), 'a rice bowl in one hand, chopsticks in the other')
        shown(c['rice'], lambda t: me(t).get('rice'), 'rice between the chopsticks after each pick')
        close(c['mouth'], lambda t: at_box(t, 'chopsticks', 'mouth'), 'the chopstick tips are at the mouth', HOME68_MOUTH)
    elif name == 'cook':
        shown(c['stove'], lambda t: me(t).get('pan') and me(t).get('spatula'), 'a pan on the stove, a spatula in hand')
        close(c['stir'], lambda t: at_box(t, 'spatula', 'pan'), 'the spatula is in the pan', HOME68_PAN)
        shown(c['toss'], lambda t: (me(t).get('toss') or 0) >= 0.5, 'the food jumps in the pan')
    elif name == 'sweepFloor':
        def floor(t):
            p, b = me(t).get('broom'), me(t).get('pile')
            if not p or not b or not tall(t): return None
            return abs(p['y'] - (b['y'] + b['h'] / 2)) / tall(t)
        close(c['floor'], floor, 'the broom head is on the floor', HOME68_FLOOR)
        a, b = (me(t).get('dustX') or 0 for t in c['moved'])
        row('the pile of dirt is pushed along', b - a >= 5, f'moved {b - a:g} units')
    elif name == 'fanSelf':
        shown(c['fan'], lambda t: me(t).get('wind'), 'the fan blows air')
        close(c['fan'], lambda t: at_box(t, 'fan', 'face'), 'the fan is by the face', HOME68_FAN)
    elif name == 'waterPlants':
        shown(c['pot'], lambda t: me(t).get('pot') and me(t).get('spout'), 'a potted plant on the floor, a watering can in hand')
        shown(c['pour'], lambda t: me(t).get('water'), 'water falls from the can')
        def over(t):
            p, b = me(t).get('spout'), me(t).get('pot')
            if not p or not b or not tall(t): return None
            return max(0, abs(p['x'] - b['x']) - b['w'] / 2) / tall(t) if p['y'] < b['y'] else 1
        close(c['pour'], over, 'the spout is above the pot', HOME68_SPOUT)
        shown(c['perk'], lambda t: (me(t).get('perk') or 0) >= 0.5, 'the plant perks up')
    else:
        shown(c['line'], lambda t: me(t).get('line') and me(t).get('basket'), 'a washing line and a basket of clothes')
        shown(c['shirt'], lambda t: me(t).get('shirt'), 'a shirt in hand')
        got = [(me(t).get('hung') or 0) >= i + 1 for i, t in enumerate(c['hung'])]
        row(f'the shirts stay on the line ({len(got)})', all(got) and bool(got), f'{sum(got)} of {len(got)} hung in turn')
    shown(c['after'], lambda t: any(me(t).get(k) for k in HOME68_LEFT[name]), 'everything is put away afterwards', want=False)
    things = {'cook': ('pan',), 'sweepFloor': ('pile',), 'waterPlants': ('pot',), 'hangLaundry': ('line',)}.get(name)
    if things: out.extend(things_framed80(folder, who_n, name, c['times'], things, me))      # đợt 80
    return out



# ĐỢT 79 — VIỆC Ở SÂN QUÊ (`yard79`, set3d `careProbe` → `c79` của người): gáo dừa nhúng vào miệng lu, gáo đầy nước rồi ở miệng; mẹt thóc trong tay, hạt
# thóc bay rồi nằm lại trên sàn, gà con tới; đòn gánh nằm ngang trên vai, hai thùng nước treo hai đầu, trên sàn mà dưới hông. Mọi độ dài theo chiều
# cao người. Xong việc: không còn đồ trong tay, không còn đồ người này vẽ.
YARD79_KEYS = ('jar', 'dip', 'full', 'drink', 'sips', 'tray', 'fly', 'landed', 'chicks', 'yoke', 'after')
YARD79_DIP, YARD79_MOUTH, YARD79_TILT, YARD79_SHOULDER = 0.04, 0.07, 12, 0.12
YARD79_LEFT = {'scoopWater': ('ladle', 'jar'), 'scatterGrain': ('tray', 'landed', 'chick', 'flying'), 'carryYoke': ('poleBack', 'poleFront', 'bucket0', 'bucket1')}


def check_yard79(folder, c, shots, scales):
    """ĐỢT 79: múc nước lu, rải thóc, gánh nước — cái làm nên chữ "đọc được" của từng việc, rồi dọn sạch."""
    name, who_n = c['name'], c['who']
    care = lambda t: scales.get(('care', float(t))) or {}
    me = lambda t: (care(t).get(who_n) or {}).get('c79') or {}
    frame = lambda t: {a['name']: a for a in shots.get(float(t), [])}
    tall = lambda t: (frame(t).get(who_n) or {}).get('tall') or 0
    out = []

    def row(text, ok, note): out.append({'scene': folder, 'what': f'{who_n} {name} — {text}', 'ok': ok, 'note': note})

    def shown(times, test, label, want=True):
        got = [bool(test(t)) for t in times]
        row(label, all(g == want for g in got) and bool(times), f'{sum(got)} of {len(times)} moments show it' + ('' if want else ' (want none)'))

    def close(times, gap, label, limit):
        gaps = [(t, gap(t)) for t in times]
        seen = [g for g in gaps if g[1] is not None]
        good = [g for g in seen if g[1] <= limit]
        worst = max(seen, key=lambda g: g[1], default=None)
        row(f'{label} ({len(times)} moments)', bool(seen) and len(good) >= 0.8 * len(times),
            f'within {limit * 100:g} % of height at {len(good)} of {len(times)} moments' + (f'; worst {worst[1] * 100:.1f} % at {worst[0]:g} s' if worst else '; not measured'))

    def at_box(t, tip, box):
        p, b = me(t).get(tip), me(t).get(box)
        if not p or not b or not b.get('w') or not tall(t): return None
        return box_gap({'x0': p['x'], 'x1': p['x'], 'y0': p['y'], 'y1': p['y']}, box_of(b)) / tall(t)

    if name == 'scoopWater':
        shown(c['jar'], lambda t: me(t).get('jar') and me(t).get('ladle'), 'a water jar on the floor, a coconut-shell ladle in hand')
        def in_jar(t):
            p, b = me(t).get('ladle'), me(t).get('jar')
            if not p or not b or not tall(t): return None
            top = b['y'] - b['h'] / 2
            return (max(0, abs(p['x'] - b['x']) - b['w'] * 0.3) + max(0, abs(p['y'] - top) - b['h'] * 0.2)) / tall(t)
        close(c['dip'], in_jar, 'the ladle dips into the mouth of the jar', YARD79_DIP)
        shown(c['full'], lambda t: me(t).get('full'), 'the ladle comes up full of water')
        close(c['drink'], lambda t: at_box(t, 'ladle', 'mouth'), 'the ladle is at the mouth', YARD79_MOUTH)
        got = [(me(t).get('sips') or 0) for t in c['sips']]
        row('every ladle is drunk', bool(got) and got[0] >= int(c.get('num') or 1), f'{got[0] if got else 0} of {int(c.get("num") or 1)}')
    elif name == 'scatterGrain':
        shown(c['tray'], lambda t: me(t).get('tray'), 'a flat basket of grain in hand')
        shown(c['fly'], lambda t: me(t).get('flying'), 'a handful of grain flies through the air')
        got = [(me(t).get('grains') or 0) >= i + 1 for i, t in enumerate(c['landed'])]
        row(f'the grain stays on the floor ({len(got)})', all(got) and bool(got), f'{sum(got)} of {len(got)} handfuls landed in turn')
        shown(c['chicks'], lambda t: me(t).get('chick') and (me(t).get('come') or 0) >= 0.99, 'the chicks have come to peck')
    else:
        def level(t):
            a, b = me(t).get('poleBack'), me(t).get('poleFront')
            if not a or not b or abs(a['x'] - b['x']) < 1: return None
            return math.degrees(math.atan2(abs(a['y'] - b['y']), abs(a['x'] - b['x'])))
        tilt = [level(t) for t in c['yoke']]
        seen = [v for v in tilt if v is not None]
        row(f'the shoulder pole lies level ({len(tilt)} moments)', bool(seen) and len(seen) == len(tilt) and max(seen) <= YARD79_TILT,
            f'tilted at most {max(seen):.1f}° (limit {YARD79_TILT:g}°)' if seen else 'not measured')
        def shoulder(t):
            a, b, f = me(t).get('poleBack'), me(t).get('poleFront'), me(t).get('face')
            if not a or not b or not f or not tall(t): return None
            y, low = (a['y'] + b['y']) / 2, f['y'] + f['h'] / 2
            return max(0, low - y, y - (low + 0.2 * tall(t))) / tall(t)          # dưới cằm, trên ngực: trên vai
        close(c['yoke'], shoulder, 'the pole rests on the shoulder', YARD79_SHOULDER)
        def hanging(t):
            a, b, x0, x1 = me(t).get('poleBack'), me(t).get('poleFront'), me(t).get('bucket0'), me(t).get('bucket1')
            return a and b and x0 and x1 and x0['y'] > a['y'] and x1['y'] > b['y']
        shown(c['yoke'], hanging, 'a bucket hangs below each end of the pole')
    shown(c['after'], lambda t: any(me(t).get(k) for k in YARD79_LEFT[name]), 'everything is put away afterwards', want=False)
    things = {'scoopWater': ('jar',), 'scatterGrain': ('landed', 'chick'), 'carryYoke': ('bucket0', 'bucket1')}[name]
    out.extend(things_framed80(folder, who_n, name, c['times'], things, me))      # đợt 80
    return out


# ĐỢT 84 — CON VẬT NHẢY MÚA (`dance84`, set3d `careProbe` → `c84` của con vật): nốt nhạc bay quanh đầu suốt điệu nhảy; đầu dạt trái / phải theo từng
# phách; người nhún / nảy theo phách; mèo nhảy trên hai chân, một bàn chân trước giơ lên ngang mặt; chó / thỏ nhấc một chân trước; xong thì thôi
# nhảy, nốt nhạc tắt, về thế lúc đầu.
DANCE84_KEYS = ('sway', 'bob', 'paws', 'notes', 'start', 'after')
DANCE84_SWAY, DANCE84_BOB, DANCE84_LIFT, DANCE84_SHARE = 0.02, 0.008, 0.02, 0.7


def check_dance84(folder, c, shots, scales):
    """ĐỢT 84: con vật nhảy múa theo nhịp."""
    who_n = c['who']
    care = lambda t: scales.get(('care', float(t))) or {}
    me = lambda t: (care(t).get(who_n) or {}).get('c84') or {}
    tall = lambda t: next((a.get('tall') for a in shots.get(float(t), []) if a['name'] == who_n), None) or 0
    out = []

    def row(text, ok, note): out.append({'scene': folder, 'what': f'{who_n} dances — {text}', 'ok': ok, 'note': note})

    seen = [me(t).get('notes') or 0 for t in c['notes']]
    row('music notes float around it', bool(seen) and min(seen) >= 2, f'notes shown: {seen} (least 2 each time)')
    xs = [(t, (me(t).get('head') or {}).get('x'), tall(t)) for t in c['sway']]
    steps = [(b[1] - a[1]) / max(a[2], 1) for a, b in zip(xs, xs[1:]) if a[1] is not None and b[1] is not None and a[2]]
    swung = [abs(d) >= DANCE84_SWAY and (i == 0 or d * steps[i - 1] < 0) for i, d in enumerate(steps)]      # mỗi phách dạt đủ xa, ngược chiều phách trước
    row('sways side to side on the beat', bool(swung) and sum(swung) >= DANCE84_SHARE * len(swung),
        f'{sum(swung)} of {len(swung)} beats swing the other way, ≥ {DANCE84_SWAY * 100:g} % of its height (least {DANCE84_SHARE * 100:g} %)')
    bobs = []
    for a, b in c.get('pairs') or []:
        ya, yb, h = (me(a).get('head') or {}).get('y'), (me(b).get('head') or {}).get('y'), tall(a)
        if ya is not None and yb is not None and h: bobs.append(abs(ya - yb) / h >= DANCE84_BOB)
    row('bounces on the beat', bool(bobs) and sum(bobs) >= DANCE84_SHARE * len(bobs), f'{sum(bobs)} of {len(bobs)} beats move the head ≥ {DANCE84_BOB * 100:g} % of its height up / down')
    mid = c['times'][1] if len(c['times']) > 1 else c['times'][0]
    upright = (me(mid).get('up') or 0) >= 0.9
    lifted = []
    for t in c.get('paws') or []:
        q, h = me(t), tall(t)
        paw, far, head = q.get('paw'), q.get('far'), q.get('head')
        if not paw or not far or not head or not h: continue
        if upright: lifted.append(min(paw['y'], far['y']) <= head['y'] + 0.6 * head.get('h', 0))      # mèo: bàn chân lên tới ngang mặt
        else: lifted.append(abs(paw['y'] - far['y']) / h >= DANCE84_LIFT)                         # chó, thỏ: một chân trước nhấc khỏi sàn
    row('a cat on its hind legs, a front paw up by the face' if upright else 'a front paw lifted in turn', bool(lifted) and sum(lifted) >= DANCE84_SHARE * len(lifted),
        f'{sum(lifted)} of {len(lifted)} moments')
    a0, a1 = me(c['start'][0]), me(c['after'][0])
    row('stops after the dance, back as it was', (a1.get('dance') or 0) <= 0.01 and not a1.get('notes') and abs((a1.get('up') or 0) - (a0.get('up') or 0)) <= 0.05,
        f'dancing {a1.get("dance") or 0}, notes {a1.get("notes") or 0}, on two legs {a0.get("up") or 0} → {a1.get("up") or 0}')
    return out


# ĐỢT 85 — HÁT (`sing85`, set3d `careProbe` → `c85` của người và con vật): suốt câu ở thế hát; miệng MỞ gần suốt câu (hát liền hơi — nói thì
# khép giữa các âm), có nốt NGÂN (miệng mở to, giữ ≥ 0,4 s); đầu đung đưa theo giai điệu; nốt nhạc bay quanh đầu; người cầm micro thì đầu micro ở
# ngay miệng; mặt trong khung; hết câu miệng khép, nốt nhạc tắt.
SING85_KEYS = ('sing', 'after')
SING85_OPEN, SING85_SHARE, SING85_LONG, SING85_HELD = 0.25, 0.7, 0.6, 0.4
SING85_SWAY = {'person': 8, 'pet': 4}          # biên độ đung đưa ít nhất (độ nghiêng đầu `dau` của người; `dauX` của con vật)
SING85_MIC = 0.06                               # đầu micro cách miệng ≤ chừng này × chiều cao người (khung `dau` đo được rộng gấp mấy cái đầu)


def check_sing85(folder, c, shots, scales):
    """ĐỢT 85: hát — miệng mở liền hơi, nốt ngân, đầu đung đưa, nốt nhạc, micro ở miệng, rồi thôi."""
    who_n = c['who']
    care = lambda t: scales.get(('care', float(t))) or {}
    me = lambda t: (care(t).get(who_n) or {}).get('c85') or {}
    out = []

    def row(text, ok, note): out.append({'scene': folder, 'what': f'{who_n} sings — {text}', 'ok': ok, 'note': note})

    times = c['sing']
    on = [t for t in times if (me(t).get('sing') or 0) >= 0.99]
    row(f'singing through the whole line ({len(times)} moments)', bool(times) and len(on) == len(times), f'{len(on)} of {len(times)} moments')
    mouth = [me(t).get('mouth') or 0 for t in times]
    share = sum(1 for v in mouth if v >= SING85_OPEN) / (len(mouth) or 1)
    row('the mouth stays open through the notes (sung, not spoken)', share >= SING85_SHARE, f'open ≥ {SING85_OPEN:g} at {share * 100:.0f} % of the line (least {SING85_SHARE * 100:g} %)')
    best, start = 0.0, None
    for t, v in zip(times, mouth):
        if v >= SING85_LONG: start = t if start is None else start; best = max(best, t - start)
        else: start = None
    row('a long note held', best >= SING85_HELD, f'the mouth wide (≥ {SING85_LONG:g}) for {best:.2f} s at most (least {SING85_HELD:g} s)')
    sway = [me(t).get('sway') or 0 for t in times]
    want = SING85_SWAY['pet' if c.get('pet') else 'person']
    row('the head sways with the tune', max(sway, default=0) - min(sway, default=0) >= want, f'head swings {max(sway, default=0) - min(sway, default=0):.1f}° (least {want})')
    notes = [me(t).get('notes') or 0 for t in c['times']]
    row('music notes float around it', all(n >= 2 for n in notes), f'notes shown: {notes} (least 2 each time)')
    W, H = frame_size(folder)
    seen = [t for t in times if (h := me(t).get('head')) and 0 <= h['x'] <= W and 0 <= h['y'] <= H]
    row('the face is in the frame', len(seen) >= 0.8 * len(times), f'{len(seen)} of {len(times)} moments (least 80 %)')
    if c.get('mic'):
        gaps = []
        for t in c['times']:
            m = me(t); mic, lips, tall = m.get('mic'), m.get('lips'), (care(t).get(who_n) or {}).get('tall')
            if mic and lips and tall: gaps.append(math.hypot(mic['x'] - lips['x'], mic['y'] - lips['y']) / tall)
        row('sings into the microphone (at the mouth)', len(gaps) == len(c['times']) and max(gaps) <= SING85_MIC,
            f'microphone head {", ".join(f"{g:.2f}" for g in gaps) or "not found"} × its height from the mouth (most {SING85_MIC:g})')
    after = [me(t) for t in c['after']]
    row('stops after the line: mouth back as at rest, notes gone', bool(after) and all((m.get('mouth') or 0) <= max(0.05, (m.get('rest') or 0) + 0.05) and (m.get('sing') or 0) <= 0.01 and not (m.get('notes') or 0) for m in after),
        ', '.join(f'singing {m.get("sing") or 0:.2f}, mouth {m.get("mouth") or 0:.2f}, notes {m.get("notes") or 0}' for m in after))
    return out


# ĐỢT 88 — ĐỒ CẦM TRƯỚC NGỰC TRONG KHUNG (bánh sinh nhật, pháo giấy, đàn guitar): ở các lúc đang cầm, món đồ nằm TRỌN trong khung (cách mép
# ≥ 1 % bề ngang / bề cao) và ĐỦ TO (cao ≥ 5 % bề cao khung) — máy (tools/scenelib/views.py: góc trung, đo lại khi cầm) không để món đồ ra mép
# hay nhỏ xíu trong góc toàn.
HELD88_EDGE, HELD88_TALL = 0.01, 0.05


def held88_row(folder, times, box, W, H):
    """(đạt, ghi chú) cho món đồ cầm `box(t)` (tâm x, y, w, h — px của khung) ở các lúc `times`."""
    seen = [(t, box(t)) for t in times]
    got = [(t, b) for t, b in seen if b]
    if not got: return False, 'not measured'
    bad = [t for t, b in got if b['x'] - b['w'] / 2 < HELD88_EDGE * W or b['x'] + b['w'] / 2 > (1 - HELD88_EDGE) * W
           or b['y'] - b['h'] / 2 < HELD88_EDGE * H or b['y'] + b['h'] / 2 > (1 - HELD88_EDGE) * H]
    small = min(b['h'] for _, b in got) / H
    return (len(got) == len(times) and not bad and small >= HELD88_TALL,
            f'inside the frame at {len(got) - len(bad)} of {len(times)} moments' + (f' (cut at {", ".join(f"{t:g}" for t in bad)} s)' if bad else '')
            + f'; at least {small * 100:.1f} % of the frame height (least {HELD88_TALL * 100:g} %)')


# ĐỢT 89 — CHÚC TẾT (`tet89`, set3d `careProbe` → `c89` của người). Chắp tay vái: hai lòng bàn tay áp vào nhau (cách nhau ≤ 6 % chiều cao người),
# ở trước ngực (dưới cằm, trên hông — giữa mặt theo bề ngang); mỗi lần vái đầu cúi xuống ≥ 2 % chiều cao so với lúc đứng thẳng; đủ số lần;
# rồi buông tay. (Trao bao lì xì là `handOverBag` — kiểm cặp hai người như túi thuốc.)
TET89_KEYS = ('up', 'down', 'after')
TET89_CLASP, TET89_DIP = 0.06, 0.02


def check_tet89(folder, c, shots, scales):
    """ĐỢT 89: chắp tay vái chúc Tết."""
    who_n = c['who']
    care = lambda t: scales.get(('care', float(t))) or {}
    me = lambda t: (care(t).get(who_n) or {}).get('c89') or {}
    tall = lambda t: (care(t).get(who_n) or {}).get('tall') or next((a.get('tall') for a in shots.get(float(t), []) if a['name'] == who_n), None) or 0
    out = []

    def row(text, ok, note): out.append({'scene': folder, 'what': f'{who_n} bowWish — {text}', 'ok': bool(ok), 'note': note})

    moments = c['up'] + c['down']
    gaps, chest = [], []
    for t in moments:
        m, h = me(t), tall(t)
        a, b, head = m.get('palmL'), m.get('palmR'), m.get('head')
        if not (a and b and head and h): continue
        gaps.append(math.hypot(a['x'] - b['x'], a['y'] - b['y']) / h)
        mid = ((a['x'] + b['x']) / 2, (a['y'] + b['y']) / 2)
        chest.append(head['y'] + head['h'] * 0.4 <= mid[1] <= head['y'] + 0.75 * h and abs(mid[0] - head['x']) <= head['w'] * 0.45)
    row('palms pressed together', len(gaps) == len(moments) and max(gaps) <= TET89_CLASP,
        f'palms {", ".join(f"{g * 100:.1f}" for g in gaps) or "not measured"} % of the height apart (most {TET89_CLASP * 100:g} %)')
    row('the hands in front of the chest', len(chest) == len(moments) and all(chest), f'{sum(chest)} of {len(moments)} moments under the chin, over the hips, mid-body')
    # Đầu so với HÔNG cùng lúc, chia chiều cao người lúc ấy — máy có thể cắt sang góc khác giữa lúc đứng thẳng và lúc cúi.
    def lift(t):
        m, h = me(t), tall(t)
        head, hip = m.get('head'), m.get('hip')
        return (hip['y'] - head['y']) / h if head and hip and h else None
    up, down = lift(c['up'][0]), [lift(t) for t in c['down']]
    dips = [up - d for d in down if d is not None] if up is not None else []
    row(f'bows its head ({c["bows"]} times)', len(dips) == len(down) and min(dips, default=0) >= TET89_DIP,
        f'the head lower by {", ".join(f"{d * 100:.1f}" for d in dips) or "—"} % of the height at each bow (least {TET89_DIP * 100:g} %)')
    got = max((me(t).get('bows') or 0) for t in c['down'])
    row('as many bows as asked', got == int(c['bows']), f'{got} of {c["bows"]} bows')
    after = [me(t) for t in c['after']]
    row('lets the hands go afterwards', bool(after) and all((m.get('clasp') or 0) <= 0.01 and (m.get('bow') or 0) <= 0.01 for m in after),
        ', '.join(f'clasped {m.get("clasp") or 0:.2f}, bowing {m.get("bow") or 0:.2f}' for m in after))
    return out


# ĐỢT 93 — TRUNG THU (`moon93`, set3d `careProbe` → `c93` của người). Rước đèn: ngôi sao ở trên vai, ngang đầu (đỉnh đầu … cằm); lòng đèn sáng;
# đèn đung đưa — tâm ngôi sao ở hai đầu nhịp cách nhau ≥ 3 % chiều cao người; rồi hạ đèn. Ăn bánh: bánh cầm trước ngực, dưới mặt; lúc cắn mép trên
# bánh ngay ở miệng; sau mỗi miếng đủ số vết cắn; miệng nhóp nhép (mở / khép xen kẽ); rồi cất bánh.
MOON93_KEYS = ('up', 'sway', 'hold', 'mouth', 'bitten', 'chew', 'after')
MOON93_SWAY, MOON93_MOUTH, MOON93_CHEW = 0.03, 0.08, 0.12


def check_moon93(folder, c, shots, scales):
    """ĐỢT 93: rước đèn ông sao, ăn bánh trung thu."""
    who_n, name = c['who'], c['name']
    care = lambda t: scales.get(('care', float(t))) or {}
    me = lambda t: (care(t).get(who_n) or {}).get('c93') or {}
    tall = lambda t: (care(t).get(who_n) or {}).get('tall') or next((a.get('tall') for a in shots.get(float(t), []) if a['name'] == who_n), None) or 0
    out = []

    def row(text, ok, note): out.append({'scene': folder, 'what': f'{who_n} {name} — {text}', 'ok': bool(ok), 'note': note})

    def shown(times, test, label, want=True):
        got = [bool(test(t)) for t in times]
        row(label, bool(times) and all(g == want for g in got), f'{sum(got)} of {len(times)} moments show it' + ('' if want else ' (want none)'))

    if name == 'carryLantern':
        def up(t):
            m = me(t); star, face = m.get('star'), m.get('face')
            return bool(m.get('lantern') and star and face and star['y'] <= face['y'] + face['h'] * 0.25)          # ngôi sao trên nửa dưới mặt — ngang đầu trở lên
        shown(c['up'], up, 'holds a star lantern up at the height of the head')
        row('the lantern is big and whole in the frame', *held88_row(folder, c['up'], lambda t: me(t).get('lantern'), *frame_size(folder)))
        shown(c['up'], lambda t: (me(t).get('glow') or 0) >= 0.4, 'a candle glows inside it')
        xs = [(me(t).get('star') or {}).get('x') for t in c['sway']]
        h = max((tall(t) for t in c['sway']), default=0)
        swing = [abs(a - b) / h for a, b in zip(xs, xs[1:]) if a is not None and b is not None] if h else []
        row('the lantern sways from side to side', len(swing) == len(xs) - 1 and swing and min(swing) >= MOON93_SWAY,
            f'the star moves {", ".join(f"{v * 100:.1f} %" for v in swing)} of height between the ends of each swing (least {MOON93_SWAY * 100:g} %)')
        shown(c['up'], lambda t: (me(t).get('look') or 0) <= -0.5, 'the eyes look up at it')
        shown(c['after'], lambda t: me(t).get('lantern'), 'puts the lantern down afterwards', want=False)
    else:
        n = int(c.get('bites') or 2)
        def held(t):
            m = me(t); cake, face = m.get('cake'), m.get('face')
            return bool(cake and face and cake['y'] > face['y'])
        shown(c['hold'], held, 'holds a mooncake below the face')
        row('the mooncake is big and whole in the frame', *held88_row(folder, c['hold'], lambda t: me(t).get('cake'), *frame_size(folder)))
        def at_mouth(t):
            m, h = me(t), tall(t); top, mouth = m.get('cakeTop'), m.get('mouth')
            return bool(top and mouth and h and math.hypot(top['x'] - mouth['x'], top['y'] - mouth['y']) <= MOON93_MOUTH * h and (m.get('open') or 0) >= 0.3)
        shown(c['mouth'], at_mouth, 'brings it to the open mouth')
        bites = [me(t).get('bites') or 0 for t in c['bitten']]
        row(f'takes {n} bite{"s" if n > 1 else ""} — the cake gets a notch each time', bites == list(range(1, n + 1)), f'bites seen in the cake: {bites} (want {list(range(1, n + 1))})')
        opens = [me(t).get('open') or 0 for t in c['chew']]
        row('chews — the mouth opens and shuts', len(opens) >= 2 and max(opens) - min(opens) >= MOON93_CHEW, f'mouth {", ".join(f"{v:.2f}" for v in opens)} (want a change ≥ {MOON93_CHEW:g})')
        shown(c['after'], lambda t: me(t).get('cake'), 'puts the mooncake away afterwards', want=False)
    return out


# ĐỢT 87 — TIỆC SINH NHẬT (`party87`, set3d `careProbe` → `c87` của người). Thổi nến: hai lòng bàn tay đỡ dưới bánh, bánh ngay dưới mặt; nến
# cháy đủ trước khi thổi; mắt nhắm lúc ước; chu môi, hơi thổi ra; nến tắt hết, khói bốc lên; rồi cất bánh. Pháo giấy: ống giơ lên ngang mặt;
# chớp ở miệng ống; giấy màu bung lên trên miệng ống rồi rơi xuống; rồi cất hết.
PARTY87_KEYS = ('hold', 'wish', 'lit', 'blow', 'out', 'raise', 'flash', 'burst', 'fall', 'after')
PARTY87_PALM, PARTY87_BELOW, PARTY87_EYES, PARTY87_LIPS = 0.16, 0.4, 0.8, 0.8


def check_party87(folder, c, shots, scales):
    """ĐỢT 87: thổi nến trên bánh kem, bắn pháo giấy."""
    who_n, name = c['who'], c['name']
    care = lambda t: scales.get(('care', float(t))) or {}
    me = lambda t: (care(t).get(who_n) or {}).get('c87') or {}
    tall = lambda t: (care(t).get(who_n) or {}).get('tall') or next((a.get('tall') for a in shots.get(float(t), []) if a['name'] == who_n), None) or 0
    out = []

    def row(text, ok, note): out.append({'scene': folder, 'what': f'{who_n} {name} — {text}', 'ok': bool(ok), 'note': note})

    def shown(times, test, label, want=True):
        got = [bool(test(t)) for t in times]
        row(label, bool(times) and all(g == want for g in got), f'{sum(got)} of {len(times)} moments show it' + ('' if want else ' (want none)'))

    if name == 'blowCandles':
        n = int(c.get('candles') or 3)
        def held(t):
            m, h = me(t), tall(t)
            top, a, b = m.get('top'), m.get('palmL'), m.get('palmR')
            if not (m.get('cake') and top and a and b and h): return False
            return all(p['y'] > top['y'] and abs(p['x'] - top['x']) <= PARTY87_PALM * h for p in (a, b))
        shown(c['hold'], held, 'holds a birthday cake in both hands (palms under it)')
        def below(t):
            m, h = me(t), tall(t)
            top, face = m.get('top'), m.get('face')
            return bool(top and face and h and face['y'] < top['y'] <= face['y'] + PARTY87_BELOW * h)
        shown(c['hold'], below, 'the cake is held up just under the face')
        row('the cake is big and whole in the frame', *held88_row(folder, c['hold'], lambda t: me(t).get('cake'), *frame_size(folder)))          # đợt 88
        lit = [me(t).get('lit') or 0 for t in c['lit']]
        row(f'{n} candles burning before the blow', bool(lit) and all(v == n for v in lit) and all((me(t).get('candles') or 0) == n for t in c['lit']), f'flames lit: {lit} (want {n})')
        eyes = [me(t).get('eyes') or 0 for t in c['wish']]
        row('the eyes shut for a wish', bool(eyes) and min(eyes) >= PARTY87_EYES, f'eyes closed {", ".join(f"{v:.2f}" for v in eyes)} (least {PARTY87_EYES:g})')
        shown(c['blow'], lambda t: (me(t).get('lips') or 0) >= PARTY87_LIPS and me(t).get('puff'), 'blows with rounded lips, puffs of air toward the candles')
        shown(c['out'], lambda t: (me(t).get('lit') or 0) == 0 and (me(t).get('smoke') or 0) >= 1, 'every flame goes out, smoke curls up')
        shown(c['after'], lambda t: me(t).get('cake') or me(t).get('puff'), 'puts the cake away afterwards', want=False)
    else:
        def up(t):
            m, h = me(t), tall(t)
            tip, face = m.get('tip'), m.get('face')
            return bool(m.get('popper') and tip and face and h and tip['y'] <= face['y'] + face['h'] / 2 - 0.02 * h)          # miệng ống trên cằm
        shown(c['raise'], up, 'holds a party popper up beside the face')
        row('the popper is big and whole in the frame', *held88_row(folder, c['raise'], lambda t: me(t).get('popper'), *frame_size(folder)))          # đợt 88
        shown(c['flash'], lambda t: me(t).get('flash'), 'pop! a flash at the mouth of the tube')
        def burst(t):
            m = me(t); paper, tip = m.get('confetti'), m.get('tip')
            return bool(paper and tip and paper['y'] < tip['y'] and (m.get('paper') or 0) >= 12)
        shown(c['burst'], burst, 'coloured paper bursts up out of it')
        a, b = (me(c['burst'][0]).get('confetti') or {}), (me(c['fall'][0]).get('confetti') or {})
        row('and flutters down', bool(a and b and b['y'] > a['y']), f'the paper\'s middle at {a.get("y", 0):.0f} px, then {b.get("y", 0):.0f} px' if a and b else 'not measured')
        shown(c['after'], lambda t: me(t).get('popper') or me(t).get('confetti'), 'puts the popper away, the paper gone', want=False)
    return out


# ĐỢT 86 — ĐÀN (`music86`, set3d `careProbe` → `c86` của người và con vật). Guitar: cây đàn ôm trước thân (lỗ thoát âm dưới cằm, trên hông, giữa
# người), tay gẩy ở trên dây gần lỗ thoát âm, tay kia giữ cần đàn; gẩy theo phách (đúng phách tay ở thấp — gẩy xuống, giữa phách tay đã lên); đủ
# số nhát. Piano: cây đàn trên sàn ngay trước hai chân trước, con vật ngồi; đúng phách có một phím sáng; trước mỗi phách một bàn chân trước nhấc
# lên khỏi phím. Cả hai: nốt nhạc bay quanh đầu; xong thì cất đàn, tắt nốt nhạc.
MUSIC86_KEYS = ('hits', 'swing', 'notes', 'after')
MUSIC86_STRUM, MUSIC86_NECK, MUSIC86_STROKE, MUSIC86_SHARE = 0.08, (15, 60), 0.012, 0.75
MUSIC86_KEY, MUSIC86_TAP = 0.9, 0.015


def check_music86(folder, c, shots, scales):
    """ĐỢT 86: người đàn guitar, con vật đàn piano — theo phách."""
    who_n, name = c['who'], c['name']
    care = lambda t: scales.get(('care', float(t))) or {}
    me = lambda t: (care(t).get(who_n) or {}).get('c86') or {}
    tall = lambda t: (care(t).get(who_n) or {}).get('tall') or next((a.get('tall') for a in shots.get(float(t), []) if a['name'] == who_n), None) or 0
    out = []
    verb = 'plays the guitar' if name == 'playGuitar' else 'plays the piano'

    def row(text, ok, note): out.append({'scene': folder, 'what': f'{who_n} {verb} — {text}', 'ok': bool(ok), 'note': note})

    def gap(t, a, b):
        p, q, h = me(t).get(a), me(t).get(b), tall(t)
        return math.hypot(p['x'] - q['x'], p['y'] - q['y']) / h if p and q and h else None

    hits, pairs = c['hits'], c.get('pairs') or []
    if name == 'playGuitar':
        def across(t):
            m, h = me(t), tall(t)
            hole, head = m.get('hole'), m.get('head')
            if not hole or not head or not h: return False
            return abs(hole['x'] - head['x']) <= 0.2 * h and head['y'] + head['h'] * 0.35 <= hole['y'] <= head['y'] + 0.75 * h
        held = [t for t in hits if across(t)]
        row(f'holds a guitar across the body ({len(hits)} beats)', len(held) == len(hits), f'the sound hole in front of the body at {len(held)} of {len(hits)} beats')
        row('the guitar is big and whole in the frame', *held88_row(folder, hits, lambda t: me(t).get('guitar'), *frame_size(folder)))          # đợt 88
        strum = [g for g in (gap(t, 'strumHand', 'hole') for t in hits) if g is not None]
        row('the strumming hand is over the strings', len(strum) == len(hits) and max(strum) <= MUSIC86_STRUM,
            f'the strumming palm at most {max(strum, default=0):.3f} × height from the sound hole (most {MUSIC86_STRUM:g})' if strum else 'not measured')
        def rise(t):
            m = me(t); hole, hand = m.get('hole'), m.get('fretHand')
            return math.degrees(math.atan2(hole['y'] - hand['y'], abs(hand['x'] - hole['x']) or 1e-6)) if hole and hand else None
        fret = [a for a in (rise(t) for t in hits) if a is not None]
        row('the other hand holds the neck, up to the side', len(fret) == len(hits) and all(MUSIC86_NECK[0] <= a <= MUSIC86_NECK[1] for a in fret),
            f'the neck rises {min(fret, default=0):.0f}…{max(fret, default=0):.0f}° from the sound hole to the fretting hand (want {MUSIC86_NECK[0]}…{MUSIC86_NECK[1]}°)' if fret else 'not measured')
        strokes = []
        for a, b in pairs:
            p, q, h = me(a).get('strumHand'), me(b).get('strumHand'), tall(a)
            if p and q and h: strokes.append((p['y'] - q['y']) / h >= MUSIC86_STROKE)
        row('strums on the beat (down on the beat, up between)', bool(strokes) and sum(strokes) >= MUSIC86_SHARE * len(strokes),
            f'{sum(strokes)} of {len(strokes)} beats: the hand lower on the beat than between by ≥ {MUSIC86_STROKE * 100:g} % of the height')
        got = me(hits[-1]).get('strums') or 0
        row('a strum on every beat', got >= int(c['beats']), f'{got} of {c["beats"]} strums')
    else:
        def before(t):
            m, h = me(t), tall(t)
            piano, paw = m.get('piano'), m.get('paw')
            if not piano or not paw or not h: return False
            return abs(paw['x'] - piano['x']) <= piano['w'] * 0.75 and abs(paw['y'] - piano['y']) <= piano['h'] * 1.2 + 0.08 * h
        at = [t for t in hits if before(t)]
        row(f'a toy piano right at its front paws ({len(hits)} beats)', len(at) == len(hits), f'the keyboard under the paws at {len(at)} of {len(hits)} beats')
        sat = [t for t in hits if (me(t).get('sat') or 0) >= 0.9]
        row('sits at the keyboard', len(sat) == len(hits), f'sitting at {len(sat)} of {len(hits)} beats')
        lit = [t for t in hits if me(t).get('lit')]
        row('a key lights up on every beat', len(lit) >= MUSIC86_KEY * len(hits), f'a key lit at {len(lit)} of {len(hits)} beats (least {MUSIC86_KEY * 100:g} %)')
        taps = []
        for a, b in pairs:
            h = tall(a)
            low = lambda t: min((me(t).get(k) or {}).get('y', 1e9) for k in ('paw', 'far'))
            if h and low(a) < 1e8 and low(b) < 1e8: taps.append((low(a) - low(b)) / h >= MUSIC86_TAP)
        row('taps the keys with its front paws in turn', bool(taps) and sum(taps) >= MUSIC86_SHARE * len(taps),
            f'{sum(taps)} of {len(taps)} beats: a front paw raised before the beat by ≥ {MUSIC86_TAP * 100:g} % of its height')
        got = me(hits[-1]).get('taps') or 0
        row('a key on every beat', got >= int(c['beats']), f'{got} of {c["beats"]} keys')
    notes = [me(t).get('notes') or 0 for t in c['notes']]
    row('music notes float around it', all(n >= 2 for n in notes), f'notes shown: {notes} (least 2 each time)')
    after = [me(t) for t in c['after']]
    thing = 'guitar' if name == 'playGuitar' else 'piano'
    row(f'puts the {thing} away afterwards, notes gone', bool(after) and all(not m.get(thing) and (m.get('playing') or 0) <= 0.01 and not (m.get('notes') or 0) for m in after),
        ', '.join(f'playing {m.get("playing") or 0:.2f}, {thing} {"shown" if m.get(thing) else "gone"}, notes {m.get("notes") or 0}' for m in after))
    return out


# ĐỢT 82 — CON VẬT NÓI CÓ LỜI (`talk82`, set3d `careProbe` → `c82` của con vật): suốt câu con vật ở thế nói, mõm mở ra khép lại nhiều lần (không há
# một lần rồi đứng), cái mặt trong khung; hết câu mõm khép, thôi thế nói.
TALK82_KEYS = ('talk', 'after')
TALK82_OPEN, TALK82_BEAT, TALK82_BEATS, TALK82_SEEN = 0.3, 0.12, 3, 0.8


def check_talk82(folder, c, shots, scales):
    """ĐỢT 82: con vật nói — mõm mấp máy theo lời suốt câu, mặt trong khung, rồi khép mõm."""
    who_n = c['who']
    care = lambda t: scales.get(('care', float(t))) or {}
    me = lambda t: (care(t).get(who_n) or {}).get('c82') or {}
    out = []

    def row(text, ok, note): out.append({'scene': folder, 'what': f'{who_n} talks — {text}', 'ok': ok, 'note': note})

    times = c['talk']
    on = [t for t in times if (me(t).get('talk') or 0) >= 0.99]
    row(f'talking through the whole line ({len(times)} moments)', bool(times) and len(on) == len(times), f'{len(on)} of {len(times)} moments')
    mouth = [me(t).get('mouth') or 0 for t in times]
    # Nhịp mấp máy: mõm mở ra (đỉnh) rồi khép bớt (đáy) — đếm các lần mở cách lần khép trước ít nhất TALK82_BEAT.
    beats, low, rising = 0, mouth[0] if mouth else 0, True
    for v in mouth[1:]:
        if rising and v >= low + TALK82_BEAT: beats, rising, high = beats + 1, False, v
        elif not rising and v <= high - TALK82_BEAT: rising, low = True, v
        if rising: low = min(low, v)
        else: high = max(high, v)
    row('the mouth opens wide', bool(mouth) and max(mouth) >= TALK82_OPEN, f'opens at most {max(mouth, default=0):.2f} (least {TALK82_OPEN:g})')
    row('the mouth opens and closes with the words', beats >= TALK82_BEATS, f'{beats} openings over the line (least {TALK82_BEATS})')
    W, H = frame_size(folder)
    seen = [t for t in times if (h := me(t).get('head')) and 0 <= h['x'] <= W and 0 <= h['y'] <= H]
    row('the face is in the frame', len(seen) >= TALK82_SEEN * len(times), f'{len(seen)} of {len(times)} moments (least {TALK82_SEEN * 100:g} %)')
    after = [me(t) for t in c['after']]
    # Nét mặt giữ suốt lượt (`mood`: chó vui há miệng cười) thì mõm sau câu là của nét mặt ấy — chỉ đo là đã thôi nói.
    held = bool(c.get('mood'))
    row('the mouth closes after the line' if not held else f'stops talking after the line (the {c["mood"]} face stays)',
        all(((m.get('mouth') or 0) <= 0.02 or held) and (m.get('talk') or 0) <= 0.01 for m in after) and bool(after),
        ', '.join(f'talking {m.get("talk") or 0:.2f}, mouth {m.get("mouth") or 0:.2f}' for m in after))
    return out


# ĐỢT 72 — NÉT MẶT HÀI & HO (`face72`, set3d `careProbe` → `c72` của người): dấu hiệu của nét mặt (sao lấp lánh, vạch sợ, mặt xanh, mắt tim) hiện
# suốt lúc giữ nét mặt (cả khi đang nói) rồi mất; ho — đầu gập tới và cụm hơi ở miệng mỗi tiếng ho, rồi không còn.
FACE72_KEYS = ('mark', 'puff', 'bow', 'after')
FACE72_LEVEL = {'sparkle': 'smug', 'gloom': 'fear', 'green': 'disgust', 'hearts': 'love'}


def check_face72(folder, c, shots, scales):
    """ĐỢT 72 (người): tự đắc, sợ, ghê tởm, mê mẩn — dấu hiệu của nét mặt hiện suốt lúc giữ rồi mất; ho — cụm hơi ở miệng, đầu gập tới mỗi tiếng."""
    name, who_n = c['name'], c['who']
    care = lambda t: scales.get(('care', float(t))) or {}
    me = lambda t: (care(t).get(who_n) or {}).get('c72') or {}
    out = []

    def row(text, ok, note): out.append({'scene': folder, 'what': f'{who_n} {name} — {text}', 'ok': ok, 'note': note})

    def shown(times, test, label, want=True):
        got = [bool(test(t)) for t in times]
        row(label, all(g == want for g in got) and bool(times), f'{sum(got)} of {len(times)} moments show it' + ('' if want else ' (want none)'))

    if name == 'cough':
        shown(c['puff'], lambda t: me(t).get('puff_el') or me(t).get('cough'), 'a puff comes out of the mouth at each cough')
        shown(c['bow'], lambda t: (me(t).get('headY') or 0) >= 5 and (me(t).get('shut') or 0) >= 0.6, 'the head jerks forward, eyes shut, at each cough')
        if c['after']: shown(c['after'], lambda t: me(t).get('cough'), 'no puff left afterwards', want=False)
    else:
        mark, level = c['sign'], FACE72_LEVEL[c['sign']]
        W, H = frame_size(folder)
        def head_in(t):
            a = next((a for a in shots.get(float(t), []) if a.get('name') == who_n), None)
            h = a and a.get('headBox')
            return bool(h) and h['x0'] >= -0.1 * (h['x1'] - h['x0']) and h['x1'] <= W + 0.1 * (h['x1'] - h['x0']) and h['y0'] >= -0.2 * (h['y1'] - h['y0']) and h['y1'] <= H
        shown(c['mark'], head_in, 'the face is on screen while the face is held')
        shown(c['mark'], lambda t: me(t).get(mark) and (me(t).get(level) or 0) >= 0.9, f'the {mark} shows' + (' through the line' if c.get('spoken') else ' while the face is held'))
        if c['after']: shown(c['after'], lambda t: me(t).get(mark), f'the {mark} is gone afterwards', want=False)
    return out


# ĐỢT 69 — PHẢN ỨNG HÀI (`react69`, set3d `careProbe` → `c69` của người và con vật). Người: làn hơi thở dài ở miệng, vai sụp; đầu ngửa rồi tia
# hắt hơi; chân nhấc cao mỗi cú dậm, khói giận trên đầu; ngã nằm ra sàn, vòng sao trên đầu, rồi đứng dậy. Thú: mắt mở to, đồng tử nở, đầu đứng
# im (lườm); quay lưng lại, ngẩng mặt nhắm mắt, liếc lại một cái, rồi quay về như cũ (dỗi). Độ dài theo chiều cao người / con vật.
REACT69_KEYS = ('puff', 'slump', 'build', 'spray', 'lift', 'steam', 'down', 'stars', 'up', 'after')
REACT69_PET_KEYS = ('wide', 'start', 'away', 'glance', 'back')
REACT69_STILL = 0.04         # lườm: tâm đầu xê dịch ≤ chừng ấy × chiều cao con vật giữa các lúc đo
REACT69_PUPIL = 1.6          # lườm: đồng tử nở ≥ chừng ấy lần (thường: 1)


def check_react69(folder, c, shots, scales):
    """ĐỢT 69 (người): thở dài, hắt hơi, dậm chân, ngất — cái làm nên chữ "đọc được" của từng phản ứng, rồi không còn hiệu ứng nào."""
    name, who_n = c['name'], c['who']
    care = lambda t: scales.get(('care', float(t))) or {}
    me = lambda t: (care(t).get(who_n) or {}).get('c69') or {}
    out = []

    def row(text, ok, note): out.append({'scene': folder, 'what': f'{who_n} {name} — {text}', 'ok': ok, 'note': note})

    def shown(times, test, label, want=True):
        got = [bool(test(t)) for t in times]
        row(label, all(g == want for g in got) and bool(times), f'{sum(got)} of {len(times)} moments show it' + ('' if want else ' (want none)'))

    if name == 'sigh':
        shown(c['puff'], lambda t: me(t).get('puff'), 'a puff of breath comes out of the mouth')
        shown(c['slump'], lambda t: (me(t).get('shoulders') or 0) >= 5 and (me(t).get('headY') or 0) >= 4, 'the shoulders sag, the head drops')
    elif name == 'sneeze':
        shown(c['build'], lambda t: (me(t).get('headY') or 0) <= -6 and (me(t).get('shut') or 0) >= 0.4, '"ah… ah…" — the head tips back, the eyes squeeze')
        shown(c['spray'], lambda t: me(t).get('spray'), 'a spray of droplets bursts from the mouth at each sneeze')
    elif name == 'stompFeet':
        shown(c['lift'], lambda t: max(me(t).get('liftL') or 0, me(t).get('liftR') or 0) >= 0.8, 'a foot is lifted high at each stomp')
        shown(c['steam'], lambda t: me(t).get('steam'), 'steam puffs off the head')
    else:
        shown(c['down'], lambda t: (me(t).get('lie') or 0) >= 0.9, 'lying flat on the floor')
        shown(c['stars'], lambda t: me(t).get('stars'), 'stars circle over the head')
        shown(c['up'], lambda t: (me(t).get('lie') or 0) < 0.05 and (me(t).get('floor') or 0) < 0.05 and (me(t).get('kneel') or 0) < 0.05, 'back on the feet afterwards')
    shown(c['after'], lambda t: any(me(t).get(k) for k in ('puff', 'spray', 'steam', 'stars')), 'no effect left afterwards', want=False)
    return out


def check_react69_pet(folder, c, shots, scales):
    """ĐỢT 69 (thú): lườm — mắt mở to, đồng tử nở, đầu đứng im; dỗi — quay lưng, ngẩng mặt nhắm mắt, liếc lại, rồi quay về như cũ."""
    name, who_n, T = c['name'], c['who'], c.get('r69') or {}
    care = lambda t: scales.get(('care', float(t))) or {}
    pet = lambda t: (care(t).get(who_n) or {}).get('c69') or {}
    frame = lambda t: {a['name']: a for a in shots.get(float(t), [])}.get(who_n) or {}
    tall = lambda t: frame(t).get('tall') or 0
    out = []

    def row(text, ok, note): out.append({'scene': folder, 'what': f'{who_n} {name} — {text}', 'ok': bool(ok), 'note': note})

    def shown(times, test, label):
        got = [bool(test(t)) for t in times]
        row(label, all(got) and bool(times), f'{sum(got)} of {len(times)} moments')

    if name == 'stare':
        W = T.get('wide') or []
        shown(W, lambda t: (pet(t).get('pupil') or 0) >= REACT69_PUPIL and (pet(t).get('open') or 0) >= 0.3, f'eyes wide, pupils ≥ {REACT69_PUPIL:g}× (at {len(W)} moments)')
        heads = [(pet(t).get('head'), tall(t)) for t in W]
        heads = [(h, s) for h, s in heads if h and s]
        move = max((((a['x'] - b['x']) ** 2 + (a['y'] - b['y']) ** 2) ** 0.5 / s for (a, s) in heads for (b, _) in heads), default=None)
        row('the head holds still while staring', move is not None and move <= REACT69_STILL, 'not measured' if move is None else f'moves {move * 100:.1f} % of its height (limit {REACT69_STILL * 100:g} %)')
    else:
        side = lambda t: 1 if (pet(t).get('facing') or 0) >= 0 else -1
        S = (T.get('start') or [None])[0]
        start = side(S) if S is not None else None
        shown(T.get('away') or [], lambda t: start is not None and side(t) == -start, 'the back is turned (facing the other way)')
        shown((T.get('away') or [])[:1] + (T.get('away') or [])[-1:], lambda t: (pet(t).get('sit') or 0) >= 0.9 and -(pet(t).get('open') or 0) >= 0.6, 'sitting, eyes shut, snubbing')
        shown(T.get('glance') or [], lambda t: (pet(t).get('look') or 0) <= -1.5 and -(pet(t).get('open') or 0) <= 0.4, 'a glance back over the shoulder')
        shown(T.get('back') or [], lambda t: start is not None and side(t) == start, 'facing the way it started afterwards')
    return out



# ĐỢT 70 — TRÒ CỦA CHÓ (`tricks70`, set3d `careProbe` → `c70` của con vật). Giả chết: nằm ngửa, bốn chân chổng, lưỡi thè, mắt nhắm, hé mắt một lần,
# rồi dậy; bánh trên mũi khi ngồi im, tung lên, mất (đã đớp); chạy điên: xa chỗ cũ rồi về đúng chỗ, đúng hướng; ăn vụng: đùi gà trên đĩa → trong
# miệng → hết thịt, mặt "có lỗi", xong thì đĩa biến; đi hai chân: đứng thẳng, đi đúng quãng, rồi về bốn chân.
TRICKS70_KEYS = ('dead', 'shut', 'peek', 'up', 'treat', 'flip', 'gone', 'sit', 'start', 'run', 'home', 'sneak', 'mouth', 'eaten', 'guilty', 'after', 'from', 'to', 'down')
TRICKS70_RUN = 60          # đơn vị khung: chạy điên ra xa chỗ cũ ít nhất bấy nhiêu


def check_tricks70(folder, c, shots, scales):
    """ĐỢT 70 (chó): các mốc của playDead / balanceTreat / dashAround / stealFood / walkOnHindLegs (xem TRICKS70_KEYS)."""
    name, who_n, T = c['name'], c['who'], c.get('t70') or {}
    care = lambda t: scales.get(('care', float(t))) or {}
    dog = lambda t: (care(t).get(who_n) or {}).get('c70') or {}
    out = []

    def row(text, ok, note): out.append({'scene': folder, 'what': f'{who_n} {name} — {text}', 'ok': bool(ok), 'note': note})

    def shown(times, test, label, want=True):
        got = [bool(test(t)) for t in times]
        good = all(got) if want else not any(got)
        row(label, good and bool(times), f'{sum(got)} of {len(times)} moments' + ('' if want else ' (want none)'))

    if name == 'playDead':
        shown(T.get('dead') or [], lambda t: (dog(t).get('roll') or 0) >= 0.95 and (dog(t).get('legsUp') or 0) >= 0.95 and (dog(t).get('tongue') or 0) >= 0.8, 'on its back, legs in the air, tongue out')
        shown(T.get('shut') or [], lambda t: (dog(t).get('shut') or 0) >= 0.9, 'eyes shut')
        shown(T.get('peek') or [], lambda t: (dog(t).get('shut') or 0) <= 0.5, 'one peek with the eyes open')
        shown(T.get('up') or [], lambda t: (dog(t).get('roll') or 0) <= 0.02, 'back on its feet afterwards')
    elif name == 'balanceTreat':
        shown(T.get('treat') or [], lambda t: dog(t).get('treat'), 'a biscuit on the nose')
        shown(T.get('sit') or [], lambda t: (dog(t).get('sit') or 0) >= 0.9, 'sitting still')
        shown(T.get('flip') or [], lambda t: dog(t).get('treat') and (dog(t).get('treatY') or 0) <= -30, 'the biscuit flipped up in the air')
        shown(T.get('gone') or [], lambda t: dog(t).get('treat'), 'the biscuit caught (gone)', want=False)
    elif name == 'dashAround':
        # Chỗ và hướng lúc đầu: con chó tự nhớ (`homeX`, `homeFacing`) — lúc bước bắt đầu nó có thể chưa ở trong khung (cảnh trước còn giữ).
        seen = [t for t in T.get('run') or [] if dog(t)]
        far = max((abs((dog(t).get('x') or 0) - (dog(t).get('homeX') or 0)) for t in seen), default=None)
        row(f'races at least {TRICKS70_RUN} units from where it was', far is not None and far >= TRICKS70_RUN, 'not measured' if far is None else f'{far:.0f} units at most')
        shown(seen, lambda t: (dog(t).get('ears') or 0) <= -0.5 and (dog(t).get('tongue') or 0) >= 0.8, 'low, ears back, tongue out while racing')
        shown(T.get('home') or [], lambda t: abs((dog(t).get('x') or 0) - (dog(t).get('homeX') or 0)) <= 2 and (dog(t).get('facing') or 0) * (dog(t).get('homeFacing') or 0) > 0, 'back on the same spot, facing the same way')
    elif name == 'stealFood':
        shown(T.get('sneak') or [], lambda t: dog(t).get('plate') and dog(t).get('onPlate'), 'a drumstick on a plate in front')
        shown(T.get('mouth') or [], lambda t: dog(t).get('inMouth') and not dog(t).get('onPlate'), 'the drumstick in its mouth')
        shown(T.get('eaten') or [], lambda t: (dog(t).get('meat') or 0) <= 0.15, 'the meat eaten')
        shown(T.get('guilty') or [], lambda t: (dog(t).get('look') or 0) <= -1 and (dog(t).get('ears') or 0) <= -0.3 and dog(t).get('plate') and not dog(t).get('inMouth'), 'the guilty look by the empty plate')
        shown(T.get('after') or [], lambda t: dog(t).get('plate') or dog(t).get('inMouth'), 'no plate left afterwards', want=False)
    else:
        F, To = (T.get('from') or [None])[0], (T.get('to') or [None])[0]
        shown(T.get('up') or [], lambda t: (dog(t).get('up') or 0) >= 0.95, 'up on the hind legs while walking')
        if F is not None and To is not None and dog(F).get('x') is not None and dog(To).get('x') is not None:
            moved, want = abs(dog(To)['x'] - dog(F)['x']), abs(T.get('distance') or 0)
            row('walks the distance asked', abs(moved - want) <= max(8, want * 0.15), f'{moved:.0f} units (asked {want:g})')
        shown(T.get('down') or [], lambda t: (dog(t).get('up') or 0) <= 0.02, 'back on all fours afterwards')
    return out


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description='Measure the acting of 3D scenes: hands reaching, feet on the floor, pets put down and in view, furniture at the frame edges, medium shots narrower than full ones.')
    parser.add_argument('scenes', nargs='+', help='scene folders built by tools/scene.py')
    parser.add_argument('--json', help='also write the measurements here')
    parser.add_argument('--keep', help='keep the frames captured to see how much of each pet shows (only the region measured)')
    parser.add_argument('--torso44b', action='store_true', help='also fail a person cut at the neck by the top edge (a body without a head) — not on by default: "alone" pet close-ups still let people behind be cut')
    args = parser.parse_args()
    KEEP = args.keep
    TORSO_CHECK = args.torso44b
    results =[r for folder in args.scenes for r in check_scene(folder)]
    for r in results: print(f'  {"✓" if r["ok"] else "·" if r["ok"] is None else "✗"} {os.path.basename(os.path.normpath(r["scene"]))}: {r["what"]} — {r["note"]}')
    bad = [r for r in results if r['ok'] is False]
    kept = sum(1 for r in results if r.get('kept'))
    print(f'acting_check: {sum(1 for r in results if r["ok"])}/{sum(1 for r in results if r["ok"] is not None)} pass' + (f', {len(bad)} fail' if bad else '')
          + f'; {kept} medium shot{"" if kept == 1 else "s"} kept as the full shot')
    if args.json: json.dump(results, open(args.json, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    sys.exit(1 if bad else 0)
