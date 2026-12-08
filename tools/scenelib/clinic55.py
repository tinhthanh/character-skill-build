"""Wave 55 — clinic procedures: draw blood from a foreleg (`drawBlood`), liquid medicine from an oral syringe (`oralSyringe`), spot-on drops on the
scruff (`spotOn`), a muzzle put on and taken off (`putMuzzle`, `removeMuzzle`), and a rapid test kit read in hand (`rapidTest`).

    ["drawBlood", "@cho", { "hold": 1.6 }]           the near foreleg is lifted, the needle goes in, blood rises in the syringe
    ["oralSyringe", "@meo", { "hold": 1.2 }]         chin held up, the syringe at the corner of the mouth, the pet licks its lips
    ["spotOn", "@cho", { "hold": 1.2 }]              fur parted on the scruff, three drops; a wet mark stays on the scruff
    ["putMuzzle", "@cho"] … ["removeMuzzle", "@cho"]  the muzzle stays on the pet in between (dogs and cats; "wears": "muzzle" starts with one)
    ["rapidTest", "@chu", { "result": "neg" | "pos", "hold": 2 }]     the listener is optional; one line (C) or two (C and T)

The four pet steps are hands-on care (HANDS_ON_CARE, like `eyeDrops`): the person goes to the head end of the pet, the pet reads the person's
channels (paw lifted, chin up, wince, licking, the muzzle, the wet spot) — nothing to add for the pet. `rapidTest` needs one free hand for the kit
(the rig gives one, put away) and the other free for the dropper.

Medical guardrail: nothing here writes a diagnosis on screen — the test kit shows only the letters C and T and its lines."""
from .util import fail, js

CLINIC_55 = ('drawBlood', 'oralSyringe', 'spotOn', 'putMuzzle', 'removeMuzzle')
TEST = 'rapidTest'
RESULTS = ('neg', 'pos')
HOLD = {'drawBlood': (0.8, 5, 1.6), 'oralSyringe': (0.6, 4, 1.2), 'spotOn': (0.6, 4, 1.2), TEST: (1, 6, 2)}           # (ít nhất, nhiều nhất, mặc định) — runtime/person/clinic55.js
OPTIONS = {'drawBlood': {'hold'}, 'oralSyringe': {'hold'}, 'spotOn': {'hold'}, 'putMuzzle': set(), 'removeMuzzle': set(), TEST: {'hold', 'result'}}
GAP = {'drawBlood': 0.17, 'oralSyringe': 0.2, 'spotOn': 0.12, 'putMuzzle': 0.2, 'removeMuzzle': 0.2}      # đứng cách ĐẦU con vật bấy nhiêu chiều cao người
REACH = {'drawBlood': 'body', 'oralSyringe': 'face', 'spotOn': 'body', 'putMuzzle': 'face', 'removeMuzzle': 'face'}
USAGE = {name: f'["{name}", "@pet", {{ "hold": {HOLD[name][2]:g} }}]' for name in ('drawBlood', 'oralSyringe', 'spotOn')}
USAGE.update({'putMuzzle': '["putMuzzle", "@pet"]', 'removeMuzzle': '["removeMuzzle", "@pet"]', TEST: '["rapidTest", "@<listener>" (or leave it out), { "result": "neg" | "pos", "hold": 2 }]'})
TOOL = {'drawBlood': 61, 'oralSyringe': 62, 'spotOn': 63, 'putMuzzle': 64, 'removeMuzzle': 64, TEST: 65}
# Nhịp của rig (runtime/person/clinic55.js), giây từ đầu bước.
BLOOD_IN = 1.1                  # drawBlood: kim vào; máu dâng từ BLOOD_IN + 0,3 trong `hold` giây
ORAL_PUSH = 1.15                # oralSyringe: bắt đầu đẩy thuốc
SPOT_D0, SPOT_PER = 1.15, 0.55  # spotOn: giọt đầu, mỗi giọt (ít nhất)
MUZZLE_ON, MUZZLE_OFF = 1.17, 1.2
TEST_WAIT = 2.1                 # rapidTest: bắt đầu chờ; vạch C ở 0,6, T ở 1 của `test55`


def _options(name, step, where):
    rest = list(step[2:])
    options = rest.pop(0) if rest and isinstance(rest[0], dict) else {}
    if rest or not isinstance(options, dict) or set(options) - OPTIONS[name]: fail(f'{where}: "{name}" takes {USAGE[name]} — got {js(step)}')
    if 'hold' in options:
        lo, hi, _ = HOLD[name]
        if not (isinstance(options['hold'], (int, float)) and not isinstance(options['hold'], bool) and lo <= options['hold'] <= hi): fail(f'{where}: "{name}" hold must be {lo:g}…{hi:g} seconds — got {js(options["hold"])}')
    if 'result' in options and options['result'] not in RESULTS: fail(f'{where}: "rapidTest" result must be "neg" (one line, C) or "pos" (two lines, C and T) — got {js(options["result"])}')
    return options


def care_code(st, step, where, actor):
    """["drawBlood" | "oralSyringe" | "spotOn" | "putMuzzle" | "removeMuzzle", "@pet", {…}] → JS (đích: giữa mặt con vật, như các động tác đợt 38 A)."""
    names, stage_set = st.names, st.stage_set
    name = step[0]
    options = _options(name, step, where)
    pet = step[1][1:]
    other = names[pet]
    if name in ('putMuzzle', 'removeMuzzle') and str(other.get('species', '')) == 'rabbit': fail(f'{where}: "{name}" — "{pet}" is a rabbit; a muzzle is for dogs and cats')
    if name == 'removeMuzzle':
        worn = other.get('wears') or []
        if 'muzzle' not in (worn if isinstance(worn, list) else [worn]) and pet not in st.__dict__.setdefault('_muzzled55', set()):
            fail(f'{where}: "removeMuzzle" — "{pet}" is not wearing a muzzle: put one on first (["putMuzzle", "@{pet}"]) or give it "wears": "muzzle"')
    if name == 'putMuzzle': st.__dict__.setdefault('_muzzled55', set()).add(pet)
    if stage_set is not None and abs(float(other.get('z', -300)) - float(names[actor].get('z', -300))) > 15:
        st.reach_notes.append(f'{where}: "{actor}" {name} "{pet}" from z {float(names[actor].get("z", -300)):g}, "{pet}" is at z {float(other.get("z", -300)):g} — the hands reach it only in the same plane: give them the same z')
    walked = (float(other['x']) - float(other['_x0'])) / other['_unit'] if other.get('_unit') and other.get('_x0') is not None else 0
    at = f", {{ at: {round(walked, 1):g} }}" if abs(walked) > 0.5 else ''
    aim = f"set.target({actor}, {pet}, 'head'{at})" if stage_set is not None else pet
    return '[' + ', '.join([js(name), aim] + ([js(options)] if options else [])) + ']'


def test_code(st, step, where, actor):
    """["rapidTest", "@người"?, {…}] → JS; ghi một phép đo cho moments.json (tools/acting_check.py `clinic55`)."""
    names = st.names
    if actor not in names or names[actor]['_pet']: fail(f'{where}: "{TEST}" is done by a person, not a pet')
    step = list(step) if isinstance(step, list) else [step]
    if len(step) > 1 and isinstance(step[1], dict): other, rest = None, step[1:]
    else: other, rest = (step[1] if len(step) > 1 else None), step[2:]
    options = rest[0] if rest and isinstance(rest[0], dict) else {}
    if len(rest) > 1 or (rest and not isinstance(rest[0], dict)) or not (other is None or (isinstance(other, str) and other.startswith('@'))): fail(f'{where}: "{TEST}" takes {USAGE[TEST]} — got {js(step)}')
    options = _options(TEST, [TEST, None, options], where) if options else {}
    if other is not None:
        if other[1:] not in names: fail(f'{where}: "{other}" refers to a character that is not in the scene')
        if names[other[1:]]['_pet']: fail(f'{where}: "{TEST}" is shown to a person — "{other[1:]}" is a pet (show the pet\'s owner)')
        if other[1:] == actor: fail(f'{where}: "{TEST}" — "{other}" is the same character; leave it out')
    holds = names[actor].get('holds')
    held = list(holds.values()) if isinstance(holds, dict) else [holds] if holds else []
    if len(held) >= 2 or (held and 'testKit' not in [h if isinstance(h, str) else (h or {}).get('kind') for h in held] and not names[actor].get('holdsHidden')):
        fail(f'{where}: "{TEST}" needs both hands — one for the test kit, one for the dropper: "{actor}" holds {js(holds)} (put it away: "holdsHidden": true)')
    st.gear_ops.append({'turn': st.emitted[0], 'kind': 'clinic55', 'name': TEST, 'who': actor, 'target': other[1:] if other else None,
                        'hold': float(options.get('hold', HOLD[TEST][2])), 'result': options.get('result', 'neg')})
    return f"[{js(TEST)}, {other[1:] if other else 'null'}, {js(options)}]"


def care_plan(op, t0):
    """Các lúc đo (tools/acting_check.py `clinic55`) của bốn thủ thuật trên con vật, tính từ đầu bước `t0` theo nhịp của rig."""
    kind, who, pet = op['kind'], op['who'], op['target']
    hold = float(op.get('hold') or (HOLD[kind][2] if kind in HOLD else 0))
    r = lambda a: round(t0 + a, 2)
    every = lambda a, b, d=0.15: [r(a + d * n) for n in range(int(round((b - a) / d)) + 1)]
    if kind == 'drawBlood':
        F = BLOOD_IN + 0.3
        times = [r(BLOOD_IN + 0.2), r(F + hold / 2), r(F + hold - 0.05)]
        check = {'tool': every(BLOOD_IN + 0.2, F + hold - 0.05), 'filled': [r(F + hold - 0.05)], 'lifted': every(BLOOD_IN, F + hold - 0.1)}
        ask = [f'Is {who} holding a small syringe with its needle at the front leg of the animal ({pet}), the other hand holding the paw up?', 'Is there red blood in the syringe?']
    elif kind == 'oralSyringe':
        times = [r(ORAL_PUSH), r(ORAL_PUSH + hold / 2), r(ORAL_PUSH + hold - 0.05)]
        check = {'tool': every(ORAL_PUSH, ORAL_PUSH + hold - 0.05), 'lick': [r(ORAL_PUSH + hold + 0.45), r(ORAL_PUSH + hold + 0.9)]}
        ask = [f'Is {who} holding a small syringe (no needle) at the corner of the mouth of the animal ({pet}), the other hand under its chin?']
    elif kind == 'spotOn':
        per = max(SPOT_PER, hold / 3)
        times = [r(SPOT_D0 + 0.2), r(SPOT_D0 + per + 0.2), r(SPOT_D0 + 2 * per + 0.2)]
        check = {'tool': times, 'drops': [r(SPOT_D0 + i * per + 0.36) for i in range(3)], 'mark': [r(SPOT_D0 + 3 * per + 1.6)]}
        ask = [f'Is {who} holding a small tube upright just above the back of the neck of the animal ({pet}), squeezing drops onto it?']
    elif kind == 'putMuzzle':
        times = [r(MUZZLE_ON - 0.3), r(MUZZLE_ON + 0.3), r(MUZZLE_ON + 0.8)]
        check = {'tool': [r(MUZZLE_ON - 0.3)], 'worn': [r(MUZZLE_ON + 0.3), r(MUZZLE_ON + 1.6)]}
        ask = [f'Is a basket muzzle (a small cage of straps) being put on, or now on, the snout of the animal ({pet})?']
    else:
        times = [r(MUZZLE_OFF - 0.3), r(MUZZLE_OFF + 0.3), r(MUZZLE_OFF + 0.6)]
        check = {'worn': [r(MUZZLE_OFF - 0.3)], 'off': [r(MUZZLE_OFF + 0.3), r(MUZZLE_OFF + 1.6)], 'tool': [r(MUZZLE_OFF + 0.3)]}
        ask = [f'Is {who} pulling a basket muzzle off the snout of the animal ({pet}), the muzzle now in the hand?']
    gaze = [{'times': times[:2], 'aim': 'pet', 'on': pet, 'what': f'{pet} ({kind})'}]
    return {'times': times, 'gaze': gaze, 'check': dict(check, kind='clinic55', name=kind, who=who, target=pet, times=times, hold=hold, gadget=TOOL[kind]), 'ask': ask}


def test_plan(op, t0, duration):
    """Các lúc đo của `rapidTest`: khay trước ngực, giọt mẫu, vạch C (và T), khay giơ lên."""
    r = lambda a: round(t0 + a, 2)
    hold, result = float(op.get('hold', HOLD[TEST][2])), op.get('result', 'neg')
    C, T, R = TEST_WAIT + hold * 0.55 + 0.3, TEST_WAIT + hold + 0.1, TEST_WAIT + hold + 0.6
    times = [r(1.1), r(C), r(R)]
    check = {'kit': [r(0.6), r(C), r(R)], 'drop': [r(1.12), r(1.67)], 'lineC': [r(C), r(R)], 'lineT': [r(R)] if result == 'pos' else [], 'noT': [r(R)] if result == 'neg' else [],
             'after': [r(min(duration - 0.05, R + 1.6))]}
    ask = [f'Is {op["who"]} holding a small white rapid test kit up, its window with ' + ('two red lines' if result == 'pos' else 'one red line') + ' readable?']
    return {'times': times, 'ask': ask, 'check': dict(check, kind='clinic55', name=TEST, who=op['who'], target=op.get('target'), times=times, hold=hold, result=result, gadget=TOOL[TEST])}
