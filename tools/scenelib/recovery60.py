"""Wave 60 — after an operation, in the recovery ward: take the pet's pulse against a wristwatch (`takePulse`), lift its lip to check the gums
(`checkGums`), spread a blanket over it (`coverBlanket`).

    ["takePulse", "@cho", { "hold": 2 }]       two fingers on its side behind the front leg, the other wrist's watch raised; counting, no number shown
    ["checkGums", "@cho", { "hold": 1.2 }]     the chin held up, the thumb lifts the lip — pink gums and teeth show (dogs and cats)
    ["coverBlanket", "@cho"]                   a folded blanket laid on the scruff and drawn down the back; it stays on the pet

All three are hands-on care (HANDS_ON_CARE, like `drawBlood`): the person goes to the head end of the pet, the pet reads the person's channels."""
from .util import fail, js

CARE_60 = ('takePulse', 'checkGums', 'coverBlanket')
HOLD = {'takePulse': (1, 6, 2), 'checkGums': (0.6, 4, 1.2)}      # (ít nhất, nhiều nhất, mặc định) — runtime/person/recovery60.js
OPTIONS = {'takePulse': {'hold'}, 'checkGums': {'hold'}, 'coverBlanket': set()}
GAP = {'takePulse': 0.17, 'checkGums': 0.2, 'coverBlanket': 0.15}      # đứng cách ĐẦU con vật bấy nhiêu chiều cao người (như đợt 55)
REACH = {'takePulse': 'body', 'checkGums': 'face', 'coverBlanket': 'body'}
USAGE = {'takePulse': '["takePulse", "@pet", { "hold": 2 }]', 'checkGums': '["checkGums", "@pet", { "hold": 1.2 }]', 'coverBlanket': '["coverBlanket", "@pet"]'}
# Nhịp của rig (runtime/person/recovery60.js), giây từ đầu bước.
PULSE_C0 = 1.0                  # takePulse: bắt đầu đếm (ngón tay đã áp, đồng hồ đã giơ) trong `hold` giây
GUM_L0 = 0.95                   # checkGums: môi vén từ đây; lợi lộ suốt `hold` giây (+0,3)
BLANKET_S0, BLANKET_S1 = 0.95, 1.85     # coverBlanket: chăn sang con vật, trải xong


def care_code(st, step, where, actor):
    """["takePulse" | "checkGums" | "coverBlanket", "@pet", {…}] → JS (đích: giữa mặt con vật, như các động tác đợt 55)."""
    names, stage_set = st.names, st.stage_set
    name = step[0]
    rest = list(step[2:])
    options = rest.pop(0) if rest and isinstance(rest[0], dict) else {}
    if rest or not isinstance(options, dict) or set(options) - OPTIONS[name]: fail(f'{where}: "{name}" takes {USAGE[name]} — got {js(step)}')
    if 'hold' in options:
        lo, hi, _ = HOLD[name]
        if not (isinstance(options['hold'], (int, float)) and not isinstance(options['hold'], bool) and lo <= options['hold'] <= hi): fail(f'{where}: "{name}" hold must be {lo:g}…{hi:g} seconds — got {js(options["hold"])}')
    pet = step[1][1:]
    other = names[pet]
    if name == 'checkGums' and str(other.get('species', '')) == 'rabbit': fail(f'{where}: "checkGums" — "{pet}" is a rabbit; the gums are checked on dogs and cats')
    if stage_set is not None and abs(float(other.get('z', -300)) - float(names[actor].get('z', -300))) > 15:
        st.reach_notes.append(f'{where}: "{actor}" {name} "{pet}" from z {float(names[actor].get("z", -300)):g}, "{pet}" is at z {float(other.get("z", -300)):g} — the hands reach it only in the same plane: give them the same z')
    walked = (float(other['x']) - float(other['_x0'])) / other['_unit'] if other.get('_unit') and other.get('_x0') is not None else 0
    at = f", {{ at: {round(walked, 1):g} }}" if abs(walked) > 0.5 else ''
    aim = f"set.target({actor}, {pet}, 'head'{at})" if stage_set is not None else pet
    return '[' + ', '.join([js(name), aim] + ([js(options)] if options else [])) + ']'


def care_plan(op, t0):
    """Các lúc đo (tools/acting_check.py `recovery60`), tính từ đầu bước `t0` theo nhịp của rig."""
    kind, who, pet = op['kind'], op['who'], op['target']
    hold = float(op.get('hold') or HOLD.get(kind, (0, 0, 0))[2])
    r = lambda a: round(t0 + a, 2)
    every = lambda a, b, d=0.2: [r(a + d * n) for n in range(int(round((b - a) / d)) + 1)]
    if kind == 'takePulse':
        E = PULSE_C0 + hold
        times = [r(PULSE_C0 + 0.1), r(PULSE_C0 + hold / 2), r(E - 0.1)]
        check = {'fingers': every(PULSE_C0 + 0.1, E - 0.1), 'watch': [r(PULSE_C0 + 0.1), r(E - 0.1)], 'after': [r(E + 1.2)]}
        ask = [f'Is {who} pressing two fingers on the side of the animal ({pet}) while looking at a wristwatch held up on the other arm?']
    elif kind == 'checkGums':
        E = GUM_L0 + 0.3 + hold
        times = [r(GUM_L0 + 0.35), r(GUM_L0 + 0.3 + hold / 2), r(E - 0.1)]
        check = {'thumb': every(GUM_L0 + 0.35, E - 0.1), 'gum': [r(GUM_L0 + 0.35), r(E - 0.1)], 'after': [r(E + 0.6)]}
        ask = [f'Is {who} lifting the lip of the animal ({pet}) with a thumb so its pink gums show, the other hand under its chin?']
    else:
        times = [r(BLANKET_S0 - 0.2), r((BLANKET_S0 + BLANKET_S1) / 2), r(BLANKET_S1 + 0.3)]
        check = {'fold': [r(0.4), r(BLANKET_S0 - 0.1)], 'spread': [r(BLANKET_S1 + 0.3)], 'stays': [r(BLANKET_S1 + 2.2)]}
        ask = [f'Is {who} spreading a blue blanket over the back of the animal ({pet})?']
    # Bắt mạch: lúc đếm mắt ở đồng hồ — đo hướng nhìn lúc nhìn con vật (đặt ngón tay; giữa lúc đếm khi đếm ≥ 2 s).
    looks = ([r(0.5)] + ([r(PULSE_C0 + hold * 0.45 + 0.35)] if hold >= 2 else [])) if kind == 'takePulse' else times[:2]
    gaze = [{'times': looks, 'aim': 'pet', 'on': pet, 'what': f'{pet} ({kind})'}]
    return {'times': times, 'gaze': gaze, 'check': dict(check, look=looks, kind='recovery60', name=kind, who=who, target=pet, times=times, hold=hold), 'ask': ask}
