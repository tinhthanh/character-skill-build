"""Wave 69 — comic reactions.

People (alone):
    ["sigh", { "hold": 1 }]         a deep breath in, then a long sigh out — shoulders sag, head drops, a puff of breath from the mouth; 0.5…3 s
    ["sneeze", { "times": 1 }]      "ah… ah… CHOO!" — head back, eyes squeezing, then snapping forward, a spray from the mouth; 1…3 sneezes
                                    (a pet's "sneeze" is the pet action of the same name)
    ["stompFeet", { "stomps": 4 }]  a tantrum: red-faced, fists down, stamping left and right, steam puffing off the head; 2…8 stomps (from standing)
    ["faint", { "hold": 1.5 }]      a hand to the chest, eyes rolling up, a wobble — knees give, down onto the floor, stars circling over the head
                                    `hold` 0.5…4 s, then sits up, shakes it off and stands (from standing)
Pets (cats and dogs):
    ["stare", 2]                    wide eyes, big round pupils, perfectly still but for the tail tip — 1…6 s
    ["turnAway", 2]                 sulks: turns its back, sits, chin up, eyes shut, ears back; one glance back over the shoulder — 1…6 s

People's are measured by `react69` in tools/acting_check.py (`c69` of set3d careProbe); pets' are pet actions (PET_ACTS, close shot) with the
extra `r69` measures."""
from .util import fail, js

SOLO = ('sigh', 'sneeze', 'stompFeet', 'faint')
OPTION = {'sigh': ('hold', 0.5, 3, 1, float), 'sneeze': ('times', 1, 3, 1, int), 'stompFeet': ('stomps', 2, 8, 4, int), 'faint': ('hold', 0.5, 4, 1.5, float)}
USAGE = {name: f'["{name}", {{ "{o[0]}": {o[3]:g} }}]' for name, o in OPTION.items()}
STANDING = ('stompFeet', 'faint')
PET_SHARED = ('sneeze',)          # cũng là động tác thú (cùng tên): thú làm thì đi đường cũ của thú
ASK = {'sigh': 'Is {who} sighing deeply — shoulders sagging, a puff of breath coming out of the mouth?',
       'sneeze': 'Is {who} sneezing, head jerking forward, a spray of droplets from the mouth?',
       'stompFeet': 'Is {who} angrily stamping their feet, fists clenched, steam puffing off the head?',
       'faint': 'Has {who} fainted dramatically — lying on the floor with stars circling over the head?'}
PETS = ('stare', 'turnAway')
NUM = {'stare': ('hold', 1, 6, 2), 'turnAway': ('hold', 1, 6, 2)}
PET_USAGE = {'stare': '["stare", 2]', 'turnAway': '["turnAway", 2]'}
PET_ASK = {'stare': 'Is the animal staring straight ahead, unblinking, with wide eyes and big round pupils?',
           'turnAway': 'Is the animal sitting with its back turned, chin up and eyes shut, as if sulking?'}
PET_FILLS = {'stare': 0.85, 'turnAway': 0.75}
# Nhịp của rig (runtime/person/react69.js, runtime/pet/react69.js), giây từ đầu bước.
CHOO, STOMP = 1.0, 0.42


def solo_code(st, step, where, actor):
    """["sigh" | … , { "hold": 1 }] → JS; ghi một phép đo cho moments.json (tools/acting_check.py `react69`)."""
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
    if names[actor].get('seated') and name in STANDING: fail(f'{where}: "{actor}" is seated — "{name}" is done from standing ("standUp" first)')
    st.gear_ops.append({'turn': st.emitted[0], 'kind': 'react69', 'name': name, 'who': actor, 'target': None, 'num': float(options.get(label, default))})
    return f"[{js(name)}" + (f", {js(options)}" if options else '') + ']'


def solo_plan(op, t0, duration):
    """Các lúc đo (tools/acting_check.py `react69`), tính từ đầu bước `t0` theo nhịp của rig."""
    name, v = op['name'], op.get('num')
    label, lo, hi, default, kind = OPTION[name]
    v = default if v is None else v
    r = lambda a: round(t0 + a, 2)
    end = r(duration - 0.05)
    if name == 'sigh':
        check = {'puff': [r(0.95), r(1.25)], 'slump': [r(1.55), r(1.5 + v * 0.5)]}
        times = [r(0.4), r(1.1), r(1.55)]
    elif name == 'sneeze':
        n = int(v)
        check = {'build': [r(0.78)], 'spray': [r(0.85 + i * CHOO + 0.15) for i in range(n)]}
        times = [r(0.78), r(1.0), r(0.85 + (n - 1) * CHOO + 0.3)]
    elif name == 'stompFeet':
        n = int(v)
        check = {'lift': [r(0.35 + i * STOMP + STOMP * 0.45) for i in range(n)], 'steam': [r(0.7), r(0.35 + n * STOMP - 0.1)]}
        times = [r(0.35 + STOMP * 0.45), r(0.35 + STOMP * 1.45), r(0.35 + n * STOMP - 0.1)]
    else:
        check = {'down': [r(2.45), r(2.4 + v)], 'stars': [r(2.7), r(2.4 + v)], 'up': [end]}
        times = [r(0.5), r(2.7), r(2.4 + v)]
    check['after'] = [end]
    return {'times': times, 'ask': [ASK[name].format(who=op['who'])], 'check': dict(check, kind='react69', name=name, who=op['who'], target=None, times=times, num=v)}


def pet_code(st, step, where, actor):
    """["stare" | "turnAway", số] → JS. Số trong khoảng. (Thỏ: runtime báo lúc dựng.)"""
    names = st.names
    name = step if isinstance(step, str) else step[0]
    if not names[actor]['_pet']: fail(f'{where}: "{name}" is a pet\'s action (cats and dogs), not a person\'s')
    args = [] if isinstance(step, str) else list(step[1:])
    if len(args) > 1 or (args and not (isinstance(args[0], (int, float)) and not isinstance(args[0], bool))):
        fail(f'{where}: "{name}" takes {PET_USAGE[name]} — got {js(step)}')
    label, lo, hi, default = NUM[name]
    if args and not lo <= args[0] <= hi: fail(f'{where}: "{name}" {label} must be {lo:g}…{hi:g} seconds — got {js(args[0])}')
    return js(step)


def pet_plan(name, num, t0, t1):
    """Các lúc đo (đợt 69) — thêm vào phép đo `petAct` (acting_check `check_react69_pet`), tính từ đầu bước `t0`."""
    label, lo, hi, default = NUM[name]
    v = float(num) if isinstance(num, (int, float)) and not isinstance(num, bool) and lo <= num <= hi else default
    r = lambda a: round(t0 + a, 2)
    if name == 'stare':
        return {'wide': [r(0.5), r(0.4 + v / 2), r(0.3 + v)]}
    g = 0.6 + v * 0.45
    return {'start': [r(0.0)], 'away': [r(0.75), r(g - 0.1), r(0.55 + v)], 'glance': [r(g + 0.35)], 'back': [round(t1, 2)]}
