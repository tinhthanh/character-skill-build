"""Wave 70 — dog tricks (dogs only).

    ["playDead", 2]          "bang!" — a jolt, a wobble, then flat on its back, legs stiff in the air, tongue out, eyes shut; `hold` (1…5) s
                             still (one peek halfway), then springs up wagging
    ["balanceTreat", 2]      sits, a bone-shaped biscuit on its nose, perfectly still and cross-eyed `hold` (1…5) s — then flips it up and catches it
    ["dashAround", 2]           the zoomies: low, ears back, tongue out, dashes one way, skids round, dashes back past where it was — `laps` (1…4)
                             there-and-back runs; ends panting on the spot it started, facing the same way
    ["stealFood", 2]         a plate with a chicken drumstick appears in front; sneaks up, looks left and right, snatches it, gulps it in `bites`
                             (1…4) bites — then freezes and looks guilty (ears down, eyes up); the empty plate goes at the end
    ["walkOnHindLegs", 120]  up on the hind legs, front paws paddling at the chest, waddles `distance` units the way it faces (−400…400,
                             negative backs up), then down on all fours

They are pet actions (PET_ACTS; close shot except `dashAround`, which runs out of a close frame), measured by `tricks70` in tools/acting_check.py
(`c70` of set3d careProbe) on top of the usual pet checks."""
from .util import fail, js

PETS = ('playDead', 'balanceTreat', 'dashAround', 'stealFood', 'walkOnHindLegs')
NUM = {'playDead': ('hold', 1, 5, 2, float), 'balanceTreat': ('hold', 1, 5, 2, float), 'dashAround': ('laps', 1, 4, 2, int), 'stealFood': ('bites', 1, 4, 2, int),
       'walkOnHindLegs': ('distance', -400, 400, 120, float)}
USAGE = {'playDead': '["playDead", 2]', 'balanceTreat': '["balanceTreat", 2]', 'dashAround': '["dashAround", 2]', 'stealFood': '["stealFood", 2]',
         'walkOnHindLegs': '["walkOnHindLegs", 120]  (units, negative: backs up)'}
PET_ASK = {'playDead': 'Is the dog lying on its back with its legs stiff in the air and its tongue out, playing dead?',
           'balanceTreat': 'Is the dog sitting perfectly still with a biscuit balanced on its nose?',
           'dashAround': 'Is the dog racing across the floor, low to the ground with its ears back?',
           'stealFood': 'Is the dog with a chicken drumstick in its mouth, next to a plate, looking sneaky or guilty?',
           'walkOnHindLegs': 'Is the dog walking upright on its two hind legs, front paws held up at its chest?'}
PET_FILLS = {'playDead': 0.7, 'balanceTreat': 0.75, 'dashAround': 0.5, 'stealFood': 0.7, 'walkOnHindLegs': 0.7}
CLOSE = ('playDead', 'balanceTreat', 'stealFood', 'walkOnHindLegs')
# Nhịp của rig (runtime/pet/tricks70.js).
STEP, STRIDE = 0.3, 22          # STEP70, STRIDE70
CHEW = 0.55


def _value(name, num):
    label, lo, hi, default, kind = NUM[name]
    return float(num) if isinstance(num, (int, float)) and not isinstance(num, bool) and lo <= num <= hi else float(default)


def pet_code(st, step, where, actor):
    """["playDead" | … , số] → JS. Số trong khoảng; lượt / miếng là số nguyên. (Loài khác chó: runtime báo lúc dựng.)"""
    names = st.names
    name = step if isinstance(step, str) else step[0]
    if not names[actor]['_pet']: fail(f'{where}: "{name}" is a dog\'s trick, not a person\'s')
    args = [] if isinstance(step, str) else list(step[1:])
    if len(args) > 1 or (args and not (isinstance(args[0], (int, float)) and not isinstance(args[0], bool))):
        fail(f'{where}: "{name}" takes {USAGE[name]} — got {js(step)}')
    label, lo, hi, default, kind = NUM[name]
    if args and (not lo <= args[0] <= hi or (kind is int and not float(args[0]).is_integer())):
        fail(f'{where}: "{name}" {label} must be {lo:g}…{hi:g}' + (' seconds' if label == 'hold' else '') + f' — got {js(args[0])}')
    if args and kind is int: return js([name, int(args[0])])
    return js(step)


def pet_plan(name, num, t0, t1):
    """Các lúc đo (đợt 70) — thêm vào phép đo `petAct` (acting_check `check_tricks70`). Tính từ CUỐI bước `t1` (đầu bước có hay không có nhịp đứng dậy
    tuỳ con chó đang ngồi), trừ `balanceTreat` (luôn bắt đầu ngay)."""
    v = _value(name, num)
    e = lambda a: round(t1 - a, 2)
    s = lambda a: round(t0 + a, 2)
    if name == 'playDead':
        lie = t1 - 1.6 - v                       # lúc nằm im xong
        return {'dead': [round(lie + 0.1, 2), round(lie + v * 0.3, 2), round(t1 - 1.7, 2)], 'shut': [round(lie + 0.15, 2)], 'peek': [round(lie + v * 0.55 + 0.3, 2)], 'up': [e(0.02)]}
    if name == 'balanceTreat':
        return {'treat': [s(0.65), s(0.6 + v / 2), s(0.55 + v)], 'flip': [s(0.6 + v + 0.3)], 'gone': [s(0.6 + v + 0.8)], 'sit': [s(0.6 + v / 2)]}
    if name == 'dashAround':
        n = int(v)
        run = [round(t0 + 0.4 + (t1 - t0 - 1.7) * k / (4 * n), 2) for k in range(1, 4 * n)]
        return {'start': [s(0.0)], 'run': run, 'home': [e(0.02)]}
    if name == 'stealFood':
        n, E = int(v), t1 - 0.4
        chew0 = E - 2.0 - n * CHEW
        return {'sneak': [round(chew0 - 1.0, 2)], 'mouth': [round(chew0 + 0.1, 2), round(E - 2.05, 2)], 'eaten': [round(E - 2.05, 2)],
                'guilty': [round(E - 1.0, 2), round(E - 0.2, 2)], 'after': [e(0.02)]}
    n = max(2, round(abs(v) / STRIDE))
    return {'up': [e(0.8 + n * STEP * 0.5)], 'from': [e(0.8 + n * STEP)], 'to': [e(0.8)], 'down': [e(0.02)], 'distance': v}
