"""Wave 68 — daily life in a Vietnamese home (people, alone).

    ["eatWithChopsticks", { "bites": 3 }]   a rice bowl held under the chin, chopsticks pick rice and bring it to the mouth, chewing — `bites` 1…6
    ["cook", { "times": 3 }]                a little gas stove on a small table in front (drawn by the person), stir-fry in the pan `times` 1…6, a taste
    ["sweepFloor", { "strokes": 4 }]        bent over a long broom, both hands on it — a little pile of dirt pushed along the floor, dust flying; 2…8 strokes
    ["fanSelf", { "hold": 2 }]              a woven hand fan waved by the cheek in the heat, eyes half shut, the other hand at the collar — 1…8 seconds
    ["waterPlants", { "hold": 2 }]          a potted plant on the floor (drawn by the person), a watering can tipped — water falls on it, it perks up; 1…6 s
    ["hangLaundry", { "items": 2 }]         a washing line on two poles and a basket (drawn by the person); a shirt from the basket, shaken, hung — 1…4

All are done alone, from standing (`fanSelf` also sitting); things held are put away and taken out again. Their check is `home68` in
tools/acting_check.py (`c68` of set3d careProbe)."""
from .util import fail, js

SOLO = ('eatWithChopsticks', 'cook', 'sweepFloor', 'fanSelf', 'waterPlants', 'hangLaundry')
OPTION = {'eatWithChopsticks': ('bites', 1, 6, 3, int), 'cook': ('times', 1, 6, 3, int), 'sweepFloor': ('strokes', 2, 8, 4, int),
          'fanSelf': ('hold', 1, 8, 2, float), 'waterPlants': ('hold', 1, 6, 2, float), 'hangLaundry': ('items', 1, 4, 2, int)}
USAGE = {name: f'["{name}", {{ "{o[0]}": {o[3]:g} }}]' for name, o in OPTION.items()}
SITTING = ('fanSelf',)
# Nhịp của rig (runtime/person/home68.js), giây từ đầu bước.
BITE, B0 = 1.3, 0.6
STIR, C0 = 0.8, 0.7
SWEEP, S0 = 0.6, 0.65
HANG, H0 = 2.3, 0.4
ASK = {'eatWithChopsticks': 'Is {who} eating rice from a small bowl with chopsticks, the chopsticks at the mouth?',
       'cook': 'Is {who} stir-frying food in a pan on a small gas stove, a spatula in the pan?',
       'sweepFloor': 'Is {who} sweeping the floor with a broom, a small pile of dirt in front of it?',
       'fanSelf': 'Is {who} fanning their face with a round hand fan, looking hot?',
       'waterPlants': 'Is {who} watering a potted plant with a watering can, water falling onto the plant?',
       'hangLaundry': 'Is {who} hanging shirts on a washing line, a basket of clothes on the floor?'}


def solo_code(st, step, where, actor):
    """["eatWithChopsticks" | … , { "bites": 3 }] → JS; ghi một phép đo cho moments.json (tools/acting_check.py `home68`)."""
    names = st.names
    name = step if isinstance(step, str) else step[0]
    if actor not in names or names[actor]['_pet']: fail(f'{where}: "{name}" is done by a person, not a pet')
    step = list(step) if isinstance(step, list) else [step]
    if len(step) > 2 or (len(step) == 2 and not isinstance(step[1], dict)): fail(f'{where}: "{name}" takes {USAGE[name]} — got {js(step)}')
    options = step[1] if len(step) == 2 else {}
    label, lo, hi, default, kind = OPTION[name]
    if set(options) - {label}: fail(f'{where}: "{name}" takes {USAGE[name]} — got {js(step)}')
    if label in options:
        v = options[label]
        good = isinstance(v, (int, float)) and not isinstance(v, bool) and lo <= v <= hi and (kind is float or float(v).is_integer())
        if not good: fail(f'{where}: "{name}" {label} must be {lo:g}…{hi:g}' + (' seconds' if kind is float else '') + f' — got {js(v)}')
        options = {label: int(v) if kind is int else v}
    if names[actor].get('seated') and name not in SITTING: fail(f'{where}: "{actor}" is seated — "{name}" is done from standing ("standUp" first)')
    st.gear_ops.append({'turn': st.emitted[0], 'kind': 'home68', 'name': name, 'who': actor, 'target': None, 'num': float(options.get(label, default))})
    return f"[{js(name)}" + (f", {js(options)}" if options else '') + ']'


def solo_plan(op, t0, duration):
    """Các lúc đo (tools/acting_check.py `home68`), tính từ đầu bước `t0` theo nhịp của rig."""
    name, v = op['name'], op.get('num')
    label, lo, hi, default, kind = OPTION[name]
    v = default if v is None else v
    r = lambda a: round(t0 + a, 2)
    end = r(min(duration - 0.05, duration))
    if name == 'eatWithChopsticks':
        n = int(v); E = B0 + n * BITE
        check = {'bowl': [r(0.8), r(E - 0.1)], 'rice': [r(B0 + i * BITE + 0.4) for i in range(n)], 'mouth': [r(B0 + i * BITE + 0.6) for i in range(n)], 'after': [end]}
        times = [r(B0 + 0.4), r(B0 + 0.6), r(E - 0.2)]
    elif name == 'cook':
        n = int(v); E = C0 + n * STIR
        check = {'stove': [r(0.5), r(E)], 'stir': [r(C0 + i * STIR + 0.3) for i in range(n)], 'toss': [r(C0 + i * STIR + STIR * 0.68) for i in range(n)], 'after': [end]}
        times = [r(C0 + 0.3), r(C0 + STIR * 0.68), r(E - 0.1)]
    elif name == 'sweepFloor':
        n = int(v); E = S0 + n * SWEEP
        check = {'floor': [r(S0 + i * SWEEP + SWEEP * 0.45) for i in range(n)] + [r(S0 + i * SWEEP) for i in range(n)], 'moved': [r(S0 - 0.05), r(E)], 'after': [end]}
        times = [r(S0 + SWEEP * 0.45), r(S0 + SWEEP * 1.45), r(E - 0.1)]
    elif name == 'fanSelf':
        E = 0.4 + max(2, round(v / 0.3)) * 0.3
        check = {'fan': [r(0.5 + E * k) for k in (0, 0.25, 0.5)] + [r(E - 0.1)], 'after': [end]}
        times = [r(0.6), r((0.4 + E) / 2), r(E - 0.1)]
    elif name == 'waterPlants':
        W = 1.2; E = W + v
        check = {'pot': [r(0.4), r(E)], 'pour': [r(W + 0.2), r(W + v / 2), r(E - 0.1)], 'perk': [r(E + 0.1)], 'after': [end]}
        times = [r(W + 0.2), r(W + v / 2), r(E - 0.1)]
    else:
        n = int(v)
        check = {'line': [r(0.5), r(H0 + n * HANG)], 'shirt': [r(H0 + i * HANG + 1.0) for i in range(n)], 'hung': [r(H0 + i * HANG + 2.0) for i in range(n)], 'after': [end]}
        times = [r(H0 + 1.0), r(H0 + 1.7), r(H0 + 2.0)]
    return {'times': times, 'ask': [ASK[name].format(who=op['who'])], 'check': dict(check, kind='home68', name=name, who=op['who'], target=None, times=times, num=v)}
