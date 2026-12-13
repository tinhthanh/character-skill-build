"""Wave 71 — the follow-up visit at the clinic: clean a wound on the pet's side (`cleanWound`), snip out the stitches of a healed cut one by one
(`removeStitches`), scrape the tartar off its teeth (`dentalScale`).

    ["cleanWound", "@cho", { "hold": 1.5 }]        the far hand steadies the back, a gauze pad dabs a red wound on the side — the dirt goes, the pad browns
    ["removeStitches", "@cho", { "stitches": 3 }]  a healed cut with blue stitches on the side; scissors snip them out one by one
    ["dentalScale", "@cho", { "strokes": 3 }]      the chin held up, the lip lifts — yellow tartar on the teeth, a scaler scrapes it off (dogs and cats)

All three are hands-on care (HANDS_ON_CARE, like `checkGums`): the person goes to the head end of the pet, the pet reads the person's channels."""
from .util import fail, js

CARE_71 = ('cleanWound', 'removeStitches', 'dentalScale')
HOLD = {'cleanWound': (0.8, 4, 1.5)}      # (ít nhất, nhiều nhất, mặc định) — runtime/person/clinic71.js
NUM = {'removeStitches': ('stitches', 2, 5, 3), 'dentalScale': ('strokes', 2, 6, 3)}      # (tên, ít nhất, nhiều nhất, mặc định) — số nguyên
OPTIONS = {'cleanWound': {'hold'}, 'removeStitches': {'stitches'}, 'dentalScale': {'strokes'}}
GAP = {'cleanWound': 0.17, 'removeStitches': 0.17, 'dentalScale': 0.2}      # đứng cách ĐẦU con vật bấy nhiêu chiều cao người (như đợt 60)
REACH = {'cleanWound': 'body', 'removeStitches': 'body', 'dentalScale': 'face'}
USAGE = {'cleanWound': '["cleanWound", "@pet", { "hold": 1.5 }]', 'removeStitches': '["removeStitches", "@pet", { "stitches": 3 }]',
         'dentalScale': '["dentalScale", "@pet", { "strokes": 3 }]'}
# Nhịp của rig (runtime/person/clinic71.js), giây từ đầu bước.
DAB_D0 = 0.6                    # cleanWound: lần chấm đầu; chấm suốt `hold` giây
SNIP_S0, SNIP = 0.6, 0.7        # removeStitches: mũi thứ i cắt ở S0 + i·SNIP (kéo tới +0,22, khép +0,28, mũi chỉ mất +0,38)
SCALE_S0, SCALE = 1.0, 0.42     # dentalScale: môi vén xong ~0,95; nhát cạo thứ i ở S0 + i·SCALE


def numbers(name, options):
    """(hold, số) của một bước — mặc định nếu không ghi."""
    hold = float(options.get('hold', HOLD[name][2])) if name in HOLD else 0
    count = int(options.get(NUM[name][0], NUM[name][3])) if name in NUM else 0
    return hold, count


def care_code(st, step, where, actor):
    """["cleanWound" | "removeStitches" | "dentalScale", "@pet", {…}] → JS (đích: giữa mặt con vật, như các động tác đợt 55)."""
    names, stage_set = st.names, st.stage_set
    name = step[0]
    rest = list(step[2:])
    options = rest.pop(0) if rest and isinstance(rest[0], dict) else {}
    if rest or not isinstance(options, dict) or set(options) - OPTIONS[name]: fail(f'{where}: "{name}" takes {USAGE[name]} — got {js(step)}')
    if 'hold' in options:
        lo, hi, _ = HOLD[name]
        if not (isinstance(options['hold'], (int, float)) and not isinstance(options['hold'], bool) and lo <= options['hold'] <= hi): fail(f'{where}: "{name}" hold must be {lo:g}…{hi:g} seconds — got {js(options["hold"])}')
    if name in NUM and NUM[name][0] in options:
        key, lo, hi, _ = NUM[name]
        v = options[key]
        if not (isinstance(v, int) and not isinstance(v, bool) and lo <= v <= hi): fail(f'{where}: "{name}" {key} must be a whole number {lo}…{hi} — got {js(v)}')
    pet = step[1][1:]
    other = names[pet]
    if name == 'dentalScale' and str(other.get('species', '')) == 'rabbit': fail(f'{where}: "dentalScale" — "{pet}" is a rabbit; teeth are scaled on dogs and cats')
    if stage_set is not None and abs(float(other.get('z', -300)) - float(names[actor].get('z', -300))) > 15:
        st.reach_notes.append(f'{where}: "{actor}" {name} "{pet}" from z {float(names[actor].get("z", -300)):g}, "{pet}" is at z {float(other.get("z", -300)):g} — the hands reach it only in the same plane: give them the same z')
    walked = (float(other['x']) - float(other['_x0'])) / other['_unit'] if other.get('_unit') and other.get('_x0') is not None else 0
    at = f", {{ at: {round(walked, 1):g} }}" if abs(walked) > 0.5 else ''
    aim = f"set.target({actor}, {pet}, 'head'{at})" if stage_set is not None else pet
    return '[' + ', '.join([js(name), aim] + ([js(options)] if options else [])) + ']'


def care_plan(op, t0):
    """Các lúc đo (tools/acting_check.py `clinic71`), tính từ đầu bước `t0` theo nhịp của rig."""
    kind, who, pet = op['kind'], op['who'], op['target']
    hold, count = numbers(kind, {k: v for k, v in op.items() if k in ('hold', 'stitches', 'strokes') and v is not None})
    r = lambda a: round(t0 + a, 2)
    every = lambda a, b, d=0.2: [r(a + d * n) for n in range(int(round((b - a) / d)) + 1)]
    if kind == 'cleanWound':
        E = DAB_D0 + hold
        times = [r(DAB_D0 + 0.1), r(DAB_D0 + hold / 2), r(E - 0.1)]
        check = {'swab': every(DAB_D0 + 0.1, E - 0.1), 'dirty': [r(DAB_D0 + 0.1)], 'clean': [r(E + 0.05)], 'after': [r(E + 2.4)]}
        ask = [f'Is {who} dabbing a red wound on the side of the animal ({pet}) with a white gauze pad, the other hand on its back?']
    elif kind == 'removeStitches':
        E = SNIP_S0 + count * SNIP
        snips = [r(SNIP_S0 + i * SNIP + 0.25) for i in range(count)]
        counts = [[r(SNIP_S0 + i * SNIP + 0.2), count - i] for i in range(count)] + [[r(E + 0.02), 0]]
        times = [snips[0], snips[count // 2], snips[-1]]
        check = {'snips': snips, 'counts': counts, 'stitches': count, 'after': [r(E + 2.3)]}
        ask = [f'Is {who} snipping blue stitches out of a healed cut on the side of the animal ({pet}) with small scissors?']
    else:
        E = SCALE_S0 + count * SCALE
        times = [r(SCALE_S0 + 0.1), r(SCALE_S0 + count * SCALE / 2), r(E - 0.05)]
        check = {'scaler': every(SCALE_S0 + 0.1, E - 0.05), 'tartar': [r(SCALE_S0 + 0.1)], 'clean': [r(E + 0.05)], 'strokes': count, 'after': [r(E + 2.0)]}
        ask = [f'Is {who} scraping yellow tartar off the teeth of the animal ({pet}) with a small dental scaler, the other hand under its chin?']
    looks = times[:2]
    gaze = [{'times': looks, 'aim': 'pet', 'on': pet, 'what': f'{pet} ({kind})'}]
    return {'times': times, 'gaze': gaze, 'check': dict(check, look=looks, kind='clinic71', name=kind, who=who, target=pet, times=times, hold=hold), 'ask': ask}
