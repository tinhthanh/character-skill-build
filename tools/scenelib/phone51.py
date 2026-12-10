"""Đợt 51 — GÓC NHÌN CẦM ĐIỆN THOẠI (POV): `"view": { "phone": { … } }` trên một lượt (hay trên một mục `together`) cắt sang góc nhìn của
người cầm máy suốt lượt ấy rồi cắt về: máy quay ở mắt họ (`set.eyeOf`), họ được ẩn (`set.hide`), bàn tay + điện thoại + giao diện HTML phủ
lên khung (`VGCharacter.phoneView`, runtime/phone-view.js). Lượt của người cầm máy không có "do" thì tự là `["readPhone", <độ dài luồng>]`.

Các bước, theo thứ tự chạy: `prepare` (trước khi lượt được viết ra: kiểm, gắn bước đọc máy), `view` (từ views.view_of: góc máy của lượt),
`page_code` (timeline.py: phần tử, kiểu, mã dựng + máy quay + ẩn người), `moments` (output.py: mốc cho tools/acting_check.py)."""
import re
from .util import fail, js, known

PHONE_KEYS = ('holder', 'screen', 'time', 'date', 'app', 'from', 'avatar', 'messages', 'reply', 'chip', 'steps', 'hold', 'hand', 'size', 'top', 'x',
              'dim', 'labels', 'avoid', 'yaw', 'pitch', 'ahead', 'lens', 'near')
RUNTIME_KEYS = ('screen', 'time', 'date', 'app', 'from', 'avatar', 'messages', 'reply', 'chip', 'steps', 'hold', 'hand', 'size', 'top', 'x', 'dim', 'labels')
EYE_KEYS = ('yaw', 'pitch', 'ahead', 'lens')
SCREENS = ('lock', 'home', 'chat')
STEP_NAMES = ('wait', 'banner', 'open', 'tap', 'typing', 'message', 'reply', 'chip', 'choose', 'scroll', 'screen')
LABEL_KEYS = ('now', 'typing', 'input', 'online', 'today', 'app')
ASPECT, BEZEL = 0.47, 0.034                     # runtime/phone-view.js: bề ngang / chiều cao thân máy, viền màn hình (phần bề ngang máy)
NEAR = 160                                      # suốt góc nhìn: tấm hình nào cách mắt máy dưới chừng ấy px thì ẩn (quá sát ống kính)


def _holds_phone(who):
    holds = who.get('holds')
    items = [holds] if isinstance(holds, (str, dict)) and not (isinstance(holds, dict) and set(holds) <= {'L', 'R'}) else list(holds.values()) if isinstance(holds, dict) else []
    return any((item if isinstance(item, str) else item.get('kind') if isinstance(item, dict) else None) == 'phone' for item in items)


def _spec_of(entry):
    view = entry.get('view') if isinstance(entry, dict) else None
    return view.get('phone') if isinstance(view, dict) and 'phone' in view else None


def caption_band(st):
    """Dải phụ đề của cảnh (px, theo tools/scenelib/layers.py) — chữ trên màn hình điện thoại không được nằm dưới nó."""
    if not st.__dict__.get('captions'): return None
    width, height = st.width, st.height
    if st.__dict__.get('caption_mode') == 'tiktok':          # đợt 62: chữ to kiểu TikTok, tới hai dòng (layers.py)
        if width >= height:
            size = round(height * 0.062); bottom = height - round(height * 0.06)
            return [bottom - round(size * 1.18) * 2 - 20, bottom]
        size = round(width * 0.068); top = round(height * 0.17)
        return [top, top + round(size * 1.18) * 2 + 20]
    size = round(min(width, height) * 0.041)
    if width >= height:
        bottom = height - round(height * 0.03)
        return [bottom - round(size * 1.25) - 20, bottom]
    top = round(height * 0.17)
    return [top, top + round(size * 1.25) * 2 + 20]


def phone_box(st, spec):
    """Khung thân máy và màn hình (px) như runtime/phone-view.js tính — để kiểm vùng an toàn lúc dựng."""
    width, height = st.width, st.height
    portrait = height > width
    size = float(spec.get('size', 0.52 if portrait else 0.86))
    Hp = round(height * size); Wp = round(Hp * ASPECT)
    left = round(width * float(spec.get('x', 0.5)) - Wp / 2); top = round(height * float(spec.get('top', 0.43 - size / 2 if portrait else 0.05)))          # dọc: giữa máy ở 43 % (như runtime)
    bezel = round(Wp * BEZEL)
    return {'x0': left, 'y0': top, 'x1': left + Wp, 'y1': top + Hp}, {'x0': left + bezel, 'y0': top + bezel, 'x1': left + Wp - bezel, 'y1': top + Hp - bezel}


def prepare(st, entry, where):
    """Trước khi lượt được viết ra: kiểm `view.phone`, tìm người cầm máy, gắn bước `readPhone` (độ dài điền sau: `__pov51_<n>__`)."""
    spec = _spec_of(entry)
    if spec is None: return
    names, narrators, stage_set = st.take('names', 'narrators', 'stage_set')
    if stage_set is None: fail(f'{where}: "view": {{ "phone": … }} puts the camera at the holder\'s eyes in a 3D set — add "set" at the top of the scene file')
    if not isinstance(spec, dict): fail(f'{where}: "view.phone" must be an object such as {{ "from": "PHÒNG KHÁM THÚ Y MẪU", "messages": ["…"] }}')
    known(f'{where}.view.phone', spec, PHONE_KEYS)
    if set(entry['view']) - {'phone'}: fail(f'{where}: "view" with "phone" takes nothing else — the camera goes to the holder\'s eyes (put "yaw", "pitch", "ahead", "lens" inside "phone")')
    group = entry['together'] if isinstance(entry.get('together'), list) else [entry]
    people = [turn for turn in group if isinstance(turn, dict) and turn.get('who') in names and not names[turn['who']]['_pet']]
    if 'holder' in spec:
        turn = next((t for t in people if t['who'] == spec['holder']), None)
        if turn is None: fail(f'{where}: "view.phone.holder" must name a person who has a turn in this entry — got {js(spec["holder"])}')
    elif isinstance(entry.get('together'), list):
        if len(people) != 1: fail(f'{where}: "view.phone" on a "together" entry — say whose phone it is with "holder" (one of {", ".join(t["who"] for t in people) or "nobody"})')
        turn = people[0]
    else:
        if entry.get('who') in narrators: fail(f'{where}: a narrator has no hands — put "view.phone" on the turn of the person holding the phone')
        if entry.get('who') not in names or names[entry['who']]['_pet']: fail(f'{where}: "view.phone" needs a person holding a phone — "{entry.get("who")}" is not one')
        turn = entry
    who = names[turn['who']]
    if not _holds_phone(who): fail(f'{where}: "view.phone" — "{who["name"]}" must hold a phone: "holds": "phone" (put away is fine: "holdsHidden": true)')
    # Kiểm dữ liệu màn hình (runtime cũng kiểm — báo sớm, rõ, bằng tên khoá của tệp cảnh).
    if spec.get('screen', 'lock') not in SCREENS: fail(f'{where}: "view.phone.screen" must be {", ".join(SCREENS)} — got {js(spec.get("screen"))}')
    messages = spec.get('messages', [])
    if isinstance(messages, str): messages = [messages]
    if not isinstance(messages, list) or not all(isinstance(m, str) and m.strip() for m in messages): fail(f'{where}: "view.phone.messages" is a list of message texts')
    for key in ('from', 'time', 'date', 'app', 'reply', 'chip'):
        if key in spec and not (isinstance(spec[key], str) and spec[key].strip()): fail(f'{where}: "view.phone.{key}" must be a text')
    if 'steps' not in spec and not messages and spec.get('screen', 'lock') != 'home': fail(f'{where}: "view.phone" shows nothing — give "messages" (the first one is the notification), or "steps"')
    if spec.get('screen', 'lock') != 'chat' and messages and 'from' not in spec and 'steps' not in spec: fail(f'{where}: "view.phone.from" — who sends the message (the notification and the chat header), e.g. "PHÒNG KHÁM THÚ Y MẪU"')
    if 'steps' in spec:
        steps = spec['steps']
        if not isinstance(steps, list) or not steps: fail(f'{where}: "view.phone.steps" is a list such as [["banner"], ["open"], ["typing", 1], ["message", "…"]]')
        for n, step in enumerate(steps):
            name = step[0] if isinstance(step, list) and step else step
            if name not in STEP_NAMES: fail(f'{where}: "view.phone.steps[{n}]" — unknown step {js(name)} ({", ".join(STEP_NAMES)})')
    if spec.get('hand', 'right') not in ('right', 'left'): fail(f'{where}: "view.phone.hand" must be "right" or "left"')
    for key, low, high in (('size', 0.3, 0.95), ('top', 0, 0.7), ('x', 0.15, 0.85), ('dim', 0, 0.7), ('hold', 0, 20), ('pitch', -8, 15), ('yaw', -60, 60), ('ahead', 0, 2000), ('lens', 400, 4000), ('near', 0, 1000)):
        if key in spec and not (isinstance(spec[key], (int, float)) and not isinstance(spec[key], bool) and low <= spec[key] <= high): fail(f'{where}: "view.phone.{key}" must be a number {low:g}–{high:g} — got {js(spec[key])}')
    if 'labels' in spec and not (isinstance(spec['labels'], dict) and set(spec['labels']) <= set(LABEL_KEYS) and all(isinstance(v, str) for v in spec['labels'].values())):
        fail(f'{where}: "view.phone.labels" translates the interface words: {{ {", ".join(LABEL_KEYS)} }} — texts')
    # VÙNG AN TOÀN: màn hình (chữ) trong khung, không dưới phụ đề của cảnh hay các dải `avoid` ([[y0, y1]…] px — phụ đề riêng của video).
    bands = spec.get('avoid', [])
    if bands and isinstance(bands[0], (int, float)): bands = [bands]
    if not isinstance(bands, list) or not all(isinstance(b, list) and len(b) == 2 and all(isinstance(v, (int, float)) for v in b) and b[0] < b[1] for b in bands):
        fail(f'{where}: "view.phone.avoid" is a band [y0, y1] (px) or a list of them — the video\'s own subtitle band, e.g. [1480, 1640]')
    phone, screen = phone_box(st, spec)
    if phone['x0'] < 0 or phone['x1'] > st.width or phone['y0'] < 0 or phone['y1'] > st.height:
        fail(f'{where}: the phone ({phone["x1"] - phone["x0"]} × {phone["y1"] - phone["y0"]} px at {phone["x0"]}, {phone["y0"]}) does not fit in the {st.width} × {st.height} frame — lower "size" or move "top" / "x"')
    _clear(screen, bands, where)
    n = len(st.__dict__.setdefault('povs51', [])) + 1
    say = turn.get('dur') if turn.get('say') and isinstance(turn.get('dur'), (int, float)) else 0
    if not turn.get('do'):
        turn['do'] = [['readPhone', f'__pov51_{n}__']]
    st.povs51.append({'n': n, 'holder': who['name'], 'spec': spec, 'where': where, 'say': float(say), 'bands': bands, 'screen': screen})


def _clear(screen, bands, where):
    for y0, y1 in bands:
        if screen['y0'] < y1 and screen['y1'] > y0:
            fail(f'{where}: the phone screen ({screen["y0"]}–{screen["y1"]} px) runs under the subtitle band {y0:g}–{y1:g} px — move it with "top" (share of the frame height) or make it smaller with "size"')


def view(st, entry, where):
    """Từ views.view_of: góc máy của lượt là mắt người cầm máy (đo lúc dựng), cắt vào, cắt về ở mục sau (`back`)."""
    emitted, views = st.take('emitted', 'views')
    pov = next(p for p in reversed(st.povs51) if p['where'] == where)
    pov['turn'] = emitted[0]
    views.append({'turn': emitted[0], 'pov51': pov['n'], 'values': {}, 'wide': False, 'cut': True, 'dur': 0, 'ease': 'none', 'where': where, 'back': True})


def after(st, where):
    """Sau khi mục đã viết ra (cả các bước lùi lại): lượt đầu tiên SAU nó — góc nhìn kéo dài tới đó (lúc cắt về)."""
    for pov in st.__dict__.get('povs51') or []:
        if pov['where'] == where and 'next' not in pov: pov['next'] = st.emitted[0]


def fill_lines(st, lines):
    """Độ dài bước `readPhone` của người cầm máy = độ dài luồng màn hình (biết lúc chạy) — trừ câu nói có "dur" trước nó và 0,9 s vào / ra dáng đọc."""
    say = {str(p['n']): p['say'] for p in st.__dict__.get('povs51') or []}
    return [re.sub(r'"__pov51_(\d+)__"', lambda m: f'Math.max(0.2, pov51_{m.group(1)}.duration - {0.9 + say.get(m.group(1), 0):g})', line) for line in lines]


def page_code(st):
    """Phần tử phủ khung, kiểu, mã dựng góc nhìn (setup) và mã timeline (máy ở mắt, ẩn người cầm, luồng màn hình). Trả về mã timeline."""
    povs = st.__dict__.get('povs51') or []
    if not povs: return ''
    body, setup, style, track = st.take('body', 'setup', 'style', 'track')
    style.append('  .pov51 { position: absolute; inset: 0; z-index: 20; }')
    style.append('  #caption { z-index: 40; }          /* đợt 51: phụ đề trên góc nhìn cầm điện thoại */')
    code = ["    // FIRST-PERSON PHONE SHOTS (\"view\": { \"phone\": … }): the camera at the holder's eyes, the holder hidden, the hand + phone over the frame.",
            "    // The lens, zoom and depth of field before each phone shot: the cut back takes them again (a cut only sets the values it names).",
            "    const back51 = {}, eyeAt51 = (n, time, rig, opts) => { tl.seek(time, false); set.update(); back51[n] = { lens: set.camera.lens, zoom: set.camera.zoom, blur: set.camera.blur }; return set.eyeOf(rig, opts); };",
            "    window.__pov51 = [];"]
    band = caption_band(st)          # phụ đề của chính cảnh (biết sau khi dựng các lớp)
    for pov in povs:
        n, spec, holder = pov['n'], pov['spec'], pov['holder']
        if band:
            # Phụ đề của chính cảnh (khung dọc 3D: 17–24 % chiều cao) chồng lên màn hình ở chỗ mặc định: hạ máy xuống ngay dưới nó (cả góc nhìn
            # một chỗ cố định) — trừ khi kịch bản tự cho "top", khi ấy báo lỗi.
            if 'top' not in spec and pov['screen']['y0'] < band[1] and pov['screen']['y1'] > band[0]:
                phone, _ = phone_box(st, spec)
                spec = pov['spec'] = dict(spec, top=round((band[1] + 12 - (pov['screen']['y0'] - phone['y0'])) / st.height, 4))
                phone, pov['screen'] = phone_box(st, spec)
                if phone['y1'] > st.height: fail(f'{pov["where"]}: the phone does not fit between the captions ({band[0]}–{band[1]} px) and the bottom of the frame — lower "size", or turn the captions off ("captions": false)')
                _clear(pov['screen'], pov['bands'], pov['where'])
            _clear(pov['screen'], [band], pov['where'])
            pov['bands'] = [band] + pov['bands']
        body.append(f'  <div id="pov51-{n}" class="clip pov51" data-start="0" data-duration="__TOTAL__" data-track-index="{track[0]}" data-layout-ignore=""></div>')
        track[0] += 1
        options = {key: spec[key] for key in RUNTIME_KEYS if key in spec}
        setup.append(f"    const pov51_{n} = VGCharacter.phoneView($('pov51-{n}'), {{ width: {st.width}, height: {st.height}, holder: {holder}, ...{js(options)} }});          // đợt 51: {holder}'s phone")
        eye = {key: spec[key] for key in EYE_KEYS if key in spec}
        turn = pov['turn']
        start = f'T0 + talk.turns[{turn}].start'
        nxt = pov.get('next', turn + 1)
        until = f'(talk.turns[{nxt}] ? talk.turns[{nxt}].start : Math.max(...talk.turns.slice({turn}, {nxt}).map((t) => t.end)) + 0.3)'
        code.append(f"    {{ const at = {start}, length = T0 + {until} - at;          // {holder} looks at the phone\n"
                    f"      tl.add(set.hide({holder}, length, {{ near: {js(spec.get('near', NEAR))} }}), at); tl.add(pov51_{n}.play(length), at);\n"
                    f"      window.__pov51.push({{ name: 'pov51_{n}', holder: {js(holder)}, start: at, end: at + length, bands: {js(pov['bands'])}, taps: pov51_{n}.taps, probe: () => pov51_{n}.probe() }}); }}")
        pov['eye'] = eye
    return '\n'.join(code)


def moments(st, timings):
    """Mốc cho tools/acting_check.py (không có "t": các phép đo khác của cảnh không đụng tới nó)."""
    turns = timings.get('turns', [])
    out = []
    for pov in st.__dict__.get('povs51') or []:
        turn = pov.get('turn')
        if turn is None or turn >= len(turns): continue
        start = float(turns[turn][0])
        nxt = pov.get('next', turn + 1)
        end = float(turns[nxt][0]) if nxt < len(turns) else max(float(t[1]) for t in turns[turn:nxt]) + 0.3
        out.append({'what': 'phone POV', 'pov51': {'n': pov['n'], 'holder': pov['holder'], 'start': round(start, 3), 'end': round(end, 3), 'bands': pov['bands']}})
    return out
