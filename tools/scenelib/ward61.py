"""Wave 61 — the inpatient ward: hang an IV drip for the pet (`hangDrip`), feed it from a small milk bottle (`bottleFeed`), and test the milk on the
inside of the wrist first (`testMilk`, alone).

    ["hangDrip", "@cho"]                     an IV stand behind its shoulders; the bag hung on the hook, the line taped to the front leg — all three stay
    ["bottleFeed", "@meo", { "hold": 2 }]    the chin held, the teat in its mouth; it sucks with half-closed eyes, the milk goes down
    ["testMilk", { "hold": 1 }]              alone: shake the bottle, a drop of milk on the inside of the other wrist, a nod

The two pet steps are hands-on care (HANDS_ON_CARE, like `drawBlood`): the person goes to the head end of the pet, the pet reads the person's
channels. `testMilk` needs both hands (things held are put away for it and taken out again).

Medical guardrail: nothing here names a drug, a dose or a diagnosis — the IV bag has no words on it."""
from .util import fail, js

CARE_61 = ('hangDrip', 'bottleFeed')
SOLO = 'testMilk'
ACTIONS = CARE_61 + (SOLO,)
HOLD = {'bottleFeed': (1, 6, 2), SOLO: (0.5, 4, 1)}      # (ít nhất, nhiều nhất, mặc định) — runtime/person/ward61.js
OPTIONS = {'hangDrip': set(), 'bottleFeed': {'hold'}, SOLO: {'hold'}}
GAP = {'hangDrip': 0.17, 'bottleFeed': 0.2}      # đứng cách ĐẦU con vật bấy nhiêu chiều cao người (như đợt 55)
REACH = {'hangDrip': 'body', 'bottleFeed': 'face'}
USAGE = {'hangDrip': '["hangDrip", "@pet"]', 'bottleFeed': '["bottleFeed", "@pet", { "hold": 2 }]', SOLO: '["testMilk", { "hold": 1 }]'}
# Nhịp của rig (runtime/person/ward61.js), giây từ đầu bước.
DRIP_H0 = 1.05                  # hangDrip: túi lên móc
DRIP_D1 = DRIP_H0 + 0.25 + 0.8  # hangDrip: dây tới chân (băng keo dán từ +0,15)
FEED_F0 = 1.15                  # bottleFeed: núm trong miệng, bú `hold` giây
MILK_D = 1.65                   # testMilk: giọt ở đầu núm từ đây (0,35 s), rơi xuống cổ tay; nhìn `hold` giây


def _options(name, options, where, step):
    if not isinstance(options, dict) or set(options) - OPTIONS[name]: fail(f'{where}: "{name}" takes {USAGE[name]} — got {js(step)}')
    if 'hold' in options:
        lo, hi, _ = HOLD[name]
        if not (isinstance(options['hold'], (int, float)) and not isinstance(options['hold'], bool) and lo <= options['hold'] <= hi): fail(f'{where}: "{name}" hold must be {lo:g}…{hi:g} seconds — got {js(options["hold"])}')
    return options


def care_code(st, step, where, actor):
    """["hangDrip" | "bottleFeed", "@pet", {…}] → JS (đích: giữa mặt con vật, như các động tác đợt 55)."""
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
    """["testMilk", { "hold": 1 }] → JS; ghi một phép đo cho moments.json (tools/acting_check.py `ward61`)."""
    names = st.names
    if actor not in names or names[actor]['_pet']: fail(f'{where}: "{SOLO}" is done by a person, not a pet')
    step = list(step) if isinstance(step, list) else [step]
    if len(step) > 2: fail(f'{where}: "{SOLO}" takes {USAGE[SOLO]} — got {js(step)}')
    options = _options(SOLO, step[1] if len(step) > 1 else {}, where, step)
    if names[actor].get('seated'): fail(f'{where}: "{actor}" is seated — "{SOLO}" is done from standing ("standUp" first)')
    st.gear_ops.append({'turn': st.emitted[0], 'kind': 'ward61', 'name': SOLO, 'who': actor, 'target': None, 'hold': float(options.get('hold', HOLD[SOLO][2]))})
    return f"[{js(SOLO)}" + (f", {js(options)}" if options else '') + ']'


def care_plan(op, t0):
    """Các lúc đo (tools/acting_check.py `ward61`) của hai việc trên con vật, tính từ đầu bước `t0` theo nhịp của rig."""
    kind, who, pet = op['kind'], op['who'], op['target']
    hold = float(op.get('hold') or HOLD.get(kind, (0, 0, 0))[2])
    r = lambda a: round(t0 + a, 2)
    every = lambda a, b, d=0.2: [r(a + d * n) for n in range(int(round((b - a) / d)) + 1)]
    if kind == 'hangDrip':
        times = [r(DRIP_H0 - 0.3), r(DRIP_H0 + 0.6), r(DRIP_D1 + 0.3)]
        check = {'bag': [r(0.5), r(DRIP_H0 - 0.15)], 'hook': [r(DRIP_H0 - 0.1)], 'hung': [r(DRIP_H0 + 0.1)], 'taped': [r(DRIP_D1 + 0.3)], 'stays': [r(DRIP_D1 + 2.6)]}
        ask = [f'Is {who} hanging a clear IV fluid bag on a drip stand beside the animal ({pet}), a thin line running from it to the front leg?']
        looks = [r(DRIP_H0 + 0.6)]
    else:
        E = FEED_F0 + hold
        times = [r(FEED_F0 + 0.2), r(FEED_F0 + hold / 2), r(E - 0.1)]
        check = {'teat': every(FEED_F0 + 0.1, E - 0.1), 'suck': [r(FEED_F0 + 0.5), r(E - 0.1)], 'after': [r(E + 1.0)]}
        ask = [f'Is {who} feeding the animal ({pet}) from a small milk bottle, the teat in its mouth, the other hand under its chin?']
        looks = times[:2]
    gaze = [{'times': looks, 'aim': 'pet', 'on': pet, 'what': f'{pet} ({kind})'}]
    return {'times': times, 'gaze': gaze, 'check': dict(check, look=looks, kind='ward61', name=kind, who=who, target=pet, times=times, hold=hold), 'ask': ask}


def solo_plan(op, t0, duration):
    """Các lúc đo của `testMilk`: núm thẳng trên cổ tay lúc giọt rơi, giọt sữa trên cổ tay, cất bình."""
    r = lambda a: round(t0 + a, 2)
    hold = float(op.get('hold') or HOLD[SOLO][2])
    W = MILK_D + 0.35
    times = [r(MILK_D + 0.15), r(W + hold / 2), r(W + hold - 0.1)]
    check = {'pour': [r(MILK_D + 0.05), r(MILK_D + 0.25)], 'drop': [r(W + 0.1), r(W + hold - 0.1)], 'after': [r(min(duration - 0.05, W + hold + 0.9))]}
    ask = [f'Is {op["who"]} letting a drop of milk fall from a small baby bottle onto the inside of the other wrist?']
    return {'times': times, 'ask': ask, 'check': dict(check, kind='ward61', name=SOLO, who=op['who'], target=None, times=times, hold=hold)}
