"""Wave 79 — chores in a Vietnamese country yard (people, alone).

    ["scoopWater", { "sips": 2 }]       a clay water jar on the floor in front (drawn by the person), a coconut-shell ladle: squat, scoop, stand,
                                        drink — `sips` 1…4
    ["scatterGrain", { "throws": 3 }]   a flat basket of rice grain held at the belly, handfuls flung out — the grain arcs down and stays on the
                                        floor, two chicks run in and peck; 2…6 handfuls
    ["carryYoke", { "hold": 2 }]        a shoulder pole across the shoulder, a bucket of water hanging at each end, bouncing in step and swaying —
                                        1…6 seconds

All are done alone, from standing; things held are put away and taken out again. Their check is `yard79` in tools/acting_check.py (`c79` of
set3d careProbe)."""
from .util import fail, js

SOLO = ('scoopWater', 'scatterGrain', 'carryYoke')
OPTION = {'scoopWater': ('sips', 1, 4, 2, int), 'scatterGrain': ('throws', 2, 6, 3, int), 'carryYoke': ('hold', 1, 6, 2, float)}
USAGE = {name: f'["{name}", {{ "{o[0]}": {o[3]:g} }}]' for name, o in OPTION.items()}
# Nhịp của rig (runtime/person/yard79.js), giây từ đầu bước.
SIP, A0 = 2.4, 0.4
THROW, T0 = 0.9, 0.5
STRIDE, B0 = 0.45, 0.55
ASK = {'scoopWater': 'Is {who} drinking water from a coconut-shell ladle, a clay water jar on the ground?',
       'scatterGrain': 'Is {who} scattering rice grain from a flat basket, chicks pecking at the grain on the ground?',
       'carryYoke': 'Is {who} carrying two buckets of water on a pole across the shoulder?'}


def solo_code(st, step, where, actor):
    """["scoopWater" | … , { "sips": 2 }] → JS; ghi một phép đo cho moments.json (tools/acting_check.py `yard79`)."""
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
    if names[actor].get('seated'): fail(f'{where}: "{actor}" is seated — "{name}" is done from standing ("standUp" first)')
    st.gear_ops.append({'turn': st.emitted[0], 'kind': 'yard79', 'name': name, 'who': actor, 'target': None, 'num': float(options.get(label, default))})
    return f"[{js(name)}" + (f", {js(options)}" if options else '') + ']'


def solo_plan(op, t0, duration):
    """Các lúc đo (tools/acting_check.py `yard79`), tính từ đầu bước `t0` theo nhịp của rig."""
    name, v = op['name'], op.get('num')
    label, lo, hi, default, kind = OPTION[name]
    v = default if v is None else v
    r = lambda a: round(t0 + a, 2)
    end = r(duration - 0.05)
    if name == 'scoopWater':
        n = int(v)
        check = {'jar': [r(0.5), r(A0 + n * SIP - 0.1)], 'dip': [r(A0 + i * SIP + 0.6) for i in range(n)], 'full': [r(A0 + i * SIP + 1.2) for i in range(n)],
                 'drink': [r(A0 + i * SIP + 1.5) for i in range(n)], 'sips': [r(A0 + n * SIP)], 'after': [end]}
        times = [r(A0 + 0.6), r(A0 + 1.5), r(A0 + n * SIP - 0.2)]
    elif name == 'scatterGrain':
        n = int(v); E = T0 + n * THROW
        check = {'tray': [r(T0 + i * THROW + 0.1) for i in range(n)], 'fly': [r(T0 + i * THROW + 0.65) for i in range(n)],
                 'landed': [r(T0 + i * THROW + 0.88) for i in range(n)], 'chicks': [r(E - 0.05), r(E + 0.4)], 'after': [end]}
        times = [r(T0 + 0.65), r(E - 0.05), r(E + 0.4)]
    else:
        E = B0 + max(2, round(v / STRIDE)) * STRIDE
        check = {'yoke': [r(B0 + (E - B0) * k) for k in (0.05, 0.3, 0.55, 0.8)] + [r(E - 0.05)], 'after': [end]}
        times = [r(B0 + 0.1), r((B0 + E) / 2), r(E - 0.1)]
    return {'times': times, 'ask': [ASK[name].format(who=op['who'])], 'check': dict(check, kind='yard79', name=name, who=op['who'], target=None, times=times, num=v)}
