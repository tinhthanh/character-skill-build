"""Wave 73 — physiotherapy: bend and stretch the pet's front leg (`flexLeg`), massage its shoulders in small circles (`massagePet`), hold a red
therapy laser over its shoulder (`laserTherapy`).

    ["flexLeg", "@cho", { "reps": 3 }]          the far hand under the front paw, the near hand at the elbow — the leg stretched out, then bent back; 2…6
    ["massagePet", "@cho", { "hold": 2 }]       the near hand rubs small circles on the scruff; the pet half closes its eyes, relaxed curls by its head
    ["laserTherapy", "@cho", { "hold": 2 }]     a laser pen held just over the shoulder — a glowing red spot on it, the pen circling slowly

All three are hands-on care (HANDS_ON_CARE, like `cleanWound`): the person goes to the head end of the pet, the pet reads the person's channels."""
from .util import fail, js

CARE_73 = ('flexLeg', 'massagePet', 'laserTherapy')
HOLD = {'massagePet': (1, 6, 2), 'laserTherapy': (1, 6, 2)}      # (ít nhất, nhiều nhất, mặc định) — runtime/person/physio73.js
NUM = {'flexLeg': ('reps', 2, 6, 3)}                             # (tên, ít nhất, nhiều nhất, mặc định) — số nguyên
OPTIONS = {'flexLeg': {'reps'}, 'massagePet': {'hold'}, 'laserTherapy': {'hold'}}
GAP = {'flexLeg': 0.15, 'massagePet': 0.17, 'laserTherapy': 0.17}      # đứng cách ĐẦU con vật bấy nhiêu chiều cao người (như đợt 59 / 71)
REACH = {'flexLeg': 'body', 'massagePet': 'body', 'laserTherapy': 'body'}
USAGE = {'flexLeg': '["flexLeg", "@pet", { "reps": 3 }]', 'massagePet': '["massagePet", "@pet", { "hold": 2 }]', 'laserTherapy': '["laserTherapy", "@pet", { "hold": 2 }]'}
# Nhịp của rig (runtime/person/physio73.js), giây từ đầu bước.
REP_R0, REP = 1.1, 0.8          # flexLeg: lần gập — duỗi thứ i từ R0 + i·REP (chân co hẳn ở +0,4, duỗi lại ở +0,8)
RUB_M0 = 0.8                    # massagePet: xoa từ đây suốt `hold` giây
BEAM_B0 = 0.95                  # laserTherapy: đốm sáng từ đây suốt `hold` giây


def numbers(name, options):
    """(hold, số) của một bước — mặc định nếu không ghi."""
    hold = float(options.get('hold', HOLD[name][2])) if name in HOLD else 0
    count = int(options.get(NUM[name][0], NUM[name][3])) if name in NUM else 0
    return hold, count


def care_code(st, step, where, actor):
    """["flexLeg" | "massagePet" | "laserTherapy", "@pet", {…}] → JS (đích: giữa mặt con vật, như các động tác đợt 55)."""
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
    if stage_set is not None and abs(float(other.get('z', -300)) - float(names[actor].get('z', -300))) > 15:
        st.reach_notes.append(f'{where}: "{actor}" {name} "{pet}" from z {float(names[actor].get("z", -300)):g}, "{pet}" is at z {float(other.get("z", -300)):g} — the hands reach it only in the same plane: give them the same z')
    walked = (float(other['x']) - float(other['_x0'])) / other['_unit'] if other.get('_unit') and other.get('_x0') is not None else 0
    at = f", {{ at: {round(walked, 1):g} }}" if abs(walked) > 0.5 else ''
    aim = f"set.target({actor}, {pet}, 'head'{at})" if stage_set is not None else pet
    return '[' + ', '.join([js(name), aim] + ([js(options)] if options else [])) + ']'


def care_plan(op, t0):
    """Các lúc đo (tools/acting_check.py `physio73`), tính từ đầu bước `t0` theo nhịp của rig."""
    kind, who, pet = op['kind'], op['who'], op['target']
    hold, count = numbers(kind, {k: v for k, v in op.items() if k in ('hold', 'reps') and v is not None})
    r = lambda a: round(t0 + a, 2)
    every = lambda a, b, d=0.2: [r(a + d * n) for n in range(int(round((b - a) / d)) + 1)]
    if kind == 'flexLeg':
        E = REP_R0 + count * REP
        out = [r(REP_R0 + i * REP - 0.02) for i in range(count)] + [r(E - 0.02)]
        bent = [r(REP_R0 + i * REP + REP / 2) for i in range(count)]
        times = [out[0], bent[0], out[-1]]
        check = {'out': out, 'bent': bent, 'after': [r(E + 0.6)], 'reps': count}
        ask = [f'Is {who} holding the front paw of the animal ({pet}) and gently bending and stretching its leg?']
    elif kind == 'massagePet':
        E = RUB_M0 + hold
        times = [r(RUB_M0 + 0.2), r(RUB_M0 + hold / 2), r(E - 0.1)]
        check = {'rub': every(RUB_M0 + 0.1, E - 0.1), 'relax': [r(RUB_M0 + 0.6), r(E - 0.1)], 'after': [r(E + 1.5)]}
        ask = [f'Is {who} massaging the shoulders of the animal ({pet}) with one hand while it half closes its eyes, relaxed?']
    else:
        E = BEAM_B0 + hold
        times = [r(BEAM_B0 + 0.2), r(BEAM_B0 + hold / 2), r(E - 0.1)]
        check = {'beam': every(BEAM_B0 + 0.2, E - 0.1), 'after': [r(E + 1.1)]}
        ask = [f'Is {who} holding a small laser pen just over the shoulder of the animal ({pet}), a glowing red spot on its fur?']
    looks = times[:2]
    gaze = [{'times': looks, 'aim': 'pet', 'on': pet, 'what': f'{pet} ({kind})'}]
    return {'times': times, 'gaze': gaze, 'check': dict(check, look=looks, kind='physio73', name=kind, who=who, target=pet, times=times, hold=hold), 'ask': ask}
