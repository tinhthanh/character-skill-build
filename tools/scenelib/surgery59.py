"""Wave 59 — before an operation: shave a patch on the front leg (`shaveSpot`), swab it with iodine (`disinfect`), hold an oxygen mask over the
snout (`oxygenMask`), and draw medicine from a vial into a syringe (`fillSyringe`).

    ["shaveSpot", "@cho", { "hold": 1.4 }]       the near front paw lifted, a small clipper down the leg; a pink shaved patch stays
    ["disinfect", "@cho", { "hold": 1.2 }]       the paw lifted, an iodine swab in forceps dabbed three times; a brown-orange mark stays
    ["oxygenMask", "@meo", { "hold": 2 }]        a clear mask on its snout, breath fogging it, the pet calm with half-closed eyes
    ["fillSyringe", { "hold": 1.2 }]             alone: a vial held upside down, the needle into its cap, the syringe fills; a drop at the tip

The three pet steps are hands-on care (HANDS_ON_CARE, like `drawBlood`): the person goes to the head end of the pet, the pet reads the person's
channels — nothing to add for the pet. `fillSyringe` needs both hands (things held are put away for it and taken out again).

Medical guardrail: nothing here names a drug, a dose or a diagnosis — the vial has no words on it."""
from .util import fail, js

CARE_59 = ('shaveSpot', 'disinfect', 'oxygenMask')
SOLO = 'fillSyringe'
ACTIONS = CARE_59 + (SOLO,)
HOLD = {'shaveSpot': (0.8, 5, 1.4), 'disinfect': (0.6, 4, 1.2), 'oxygenMask': (1, 8, 2), SOLO: (0.6, 4, 1.2)}      # (ít nhất, nhiều nhất, mặc định) — runtime/person/surgery59.js
OPTIONS = {name: {'hold'} for name in ACTIONS}
GAP = {'shaveSpot': 0.17, 'disinfect': 0.17, 'oxygenMask': 0.2}      # đứng cách ĐẦU con vật bấy nhiêu chiều cao người (như đợt 55)
REACH = {'shaveSpot': 'body', 'disinfect': 'body', 'oxygenMask': 'face'}
USAGE = {name: f'["{name}", "@pet", {{ "hold": {HOLD[name][2]:g} }}]' for name in CARE_59}
USAGE[SOLO] = '["fillSyringe", { "hold": 1.2 }]'
TOOL = {'shaveSpot': 77, 'disinfect': 78, 'oxygenMask': 81, SOLO: 80}
# Nhịp của rig (runtime/person/surgery59.js), giây từ đầu bước.
SHAVE_B = 1.1                   # shaveSpot: tông đơ chạy từ đây trong `hold` giây
DAB_D0 = 1.1                    # disinfect: lần chấm đầu; ba lần trong `hold` giây
MASK_B = 1.15                   # oxygenMask: mặt nạ đã úp; thở trong `hold` giây
FILL_F = 0.95                   # fillSyringe: thuốc dâng từ đây trong `hold` giây


def _options(name, options, where, step):
    if not isinstance(options, dict) or set(options) - OPTIONS[name]: fail(f'{where}: "{name}" takes {USAGE[name]} — got {js(step)}')
    if 'hold' in options:
        lo, hi, _ = HOLD[name]
        if not (isinstance(options['hold'], (int, float)) and not isinstance(options['hold'], bool) and lo <= options['hold'] <= hi): fail(f'{where}: "{name}" hold must be {lo:g}…{hi:g} seconds — got {js(options["hold"])}')
    return options


def care_code(st, step, where, actor):
    """["shaveSpot" | "disinfect" | "oxygenMask", "@pet", {…}] → JS (đích: giữa mặt con vật, như các động tác đợt 55)."""
    names, stage_set = st.names, st.stage_set
    name = step[0]
    rest = list(step[2:])
    options = rest.pop(0) if rest and isinstance(rest[0], dict) else {}
    if rest: fail(f'{where}: "{name}" takes {USAGE[name]} — got {js(step)}')
    options = _options(name, options, where, step)
    pet = step[1][1:]
    other = names[pet]
    if stage_set is not None and abs(float(other.get('z', -300)) - float(names[actor].get('z', -300))) > 15:
        st.reach_notes.append(f'{where}: "{actor}" {name} "{pet}" from z {float(names[actor].get("z", -300)):g}, "{pet}" is at z {float(other.get("z", -300)):g} — the hands reach it only in the same plane: give them the same z')
    walked = (float(other['x']) - float(other['_x0'])) / other['_unit'] if other.get('_unit') and other.get('_x0') is not None else 0
    at = f", {{ at: {round(walked, 1):g} }}" if abs(walked) > 0.5 else ''
    aim = f"set.target({actor}, {pet}, 'head'{at})" if stage_set is not None else pet
    return '[' + ', '.join([js(name), aim] + ([js(options)] if options else [])) + ']'


def solo_code(st, step, where, actor):
    """["fillSyringe", { "hold": 1.2 }] → JS; ghi một phép đo cho moments.json (tools/acting_check.py `surgery59`)."""
    names = st.names
    if actor not in names or names[actor]['_pet']: fail(f'{where}: "{SOLO}" is done by a person, not a pet')
    step = list(step) if isinstance(step, list) else [step]
    if len(step) > 2: fail(f'{where}: "{SOLO}" takes {USAGE[SOLO]} — got {js(step)}')
    options = _options(SOLO, step[1] if len(step) > 1 else {}, where, step)
    if names[actor].get('seated'): fail(f'{where}: "{actor}" is seated — "{SOLO}" is done from standing ("standUp" first)')
    st.gear_ops.append({'turn': st.emitted[0], 'kind': 'surgery59', 'name': SOLO, 'who': actor, 'target': None, 'hold': float(options.get('hold', HOLD[SOLO][2]))})
    return f"[{js(SOLO)}" + (f", {js(options)}" if options else '') + ']'


def care_plan(op, t0):
    """Các lúc đo (tools/acting_check.py `surgery59`) của ba việc trên con vật, tính từ đầu bước `t0` theo nhịp của rig."""
    kind, who, pet = op['kind'], op['who'], op['target']
    hold = float(op.get('hold') or HOLD[kind][2])
    r = lambda a: round(t0 + a, 2)
    every = lambda a, b, d=0.15: [r(a + d * n) for n in range(int(round((b - a) / d)) + 1)]
    if kind == 'shaveSpot':
        E = SHAVE_B + hold
        times = [r(SHAVE_B + 0.15), r(SHAVE_B + hold / 2), r(E - 0.1)]
        check = {'tool': every(SHAVE_B + 0.1, E - 0.1), 'buzz': [r(SHAVE_B + 0.1), r(E - 0.1)], 'lifted': every(SHAVE_B, E - 0.1), 'mark': [r(E + 1.8)]}
        ask = [f'Is {who} running a small electric clipper down the front leg of the animal ({pet}), the other hand holding the paw up?']
    elif kind == 'disinfect':
        per, E = hold / 3, DAB_D0 + hold
        dabs = [r(DAB_D0 + i * per + per * 0.45) for i in range(3)]
        times = dabs
        check = {'tool': dabs, 'lifted': every(DAB_D0, E - 0.1), 'mark': [r(E + 1.8)]}
        ask = [f'Is {who} dabbing the front leg of the animal ({pet}) with a brown-orange swab held in forceps, the other hand holding the paw up?']
    else:
        E = MASK_B + hold
        times = [r(MASK_B + 0.1), r(MASK_B + hold / 2), r(E - 0.1)]
        check = {'tool': every(MASK_B + 0.1, E - 0.1, 0.2), 'calm': [r(E - 0.1)], 'after': [r(E + 1.2)]}
        ask = [f'Is {who} holding a clear oxygen mask over the snout of the animal ({pet}), the other hand on its head?']
    gaze = [{'times': times[:2], 'aim': 'pet', 'on': pet, 'what': f'{pet} ({kind})'}]
    return {'times': times, 'gaze': gaze, 'check': dict(check, kind='surgery59', name=kind, who=who, target=pet, times=times, hold=hold, gadget=TOOL[kind]), 'ask': ask}


def solo_plan(op, t0, duration):
    """Các lúc đo của `fillSyringe`: kim trong nắp lọ lúc rút thuốc, ống đầy, giọt ở đầu kim."""
    r = lambda a: round(t0 + a, 2)
    hold = float(op.get('hold') or HOLD[SOLO][2])
    E, Q = FILL_F + hold, FILL_F + hold + 0.3
    times = [r(FILL_F + 0.1), r(FILL_F + hold / 2), r(Q + 0.7)]
    check = {'needle': [r(FILL_F + 0.1 + (hold - 0.2) * i / 3) for i in range(4)], 'filled': [r(E - 0.05)], 'squirt': [r(Q + 0.7)], 'after': [r(min(duration - 0.05, Q + 2.2))]}
    ask = [f'Is {op["who"]} holding a small vial upside down, drawing liquid into a syringe through its cap?']
    return {'times': times, 'ask': ask, 'check': dict(check, kind='surgery59', name=SOLO, who=op['who'], target=None, times=times, hold=hold, gadget=TOOL[SOLO])}
