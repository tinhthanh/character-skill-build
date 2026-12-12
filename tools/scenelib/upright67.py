"""Wave 67 — a cat standing on two legs like a person (cats only).

    ["standUpright", 0.4]    rises onto the hind legs and STAYS up (a held stance, like sitDown) — `hold` (0…4) seconds still after rising
    ["dropToFours"]          back down on all four paws (standUp / sitDown / lieDown do it too)
    ["walkUpright", 200]     walks on two legs `distance` units the way it faces (−600…600, negative: backs up), arms swinging
    ["pawPoint", 1.2]        points with a front paw, straight ahead and a little up — `hold` (0.6…4) seconds
    ["crossArms", 1.6]       front paws folded across the chest, chin up, eyes half shut, tail swishing — `hold` (0.8…6) seconds
    ["facepalm", 1.4]        a paw over the face, head down, ears flat, a slow shake — `hold` (0.8…4) seconds
    ["pawTalk", 2]           talks with its paws: the mouth moves, a paw waves palm up with the phrases — `hold` (0.8…8) seconds (no voice)

The gestures rise first when the cat is on all fours, and drop back down at the end; once it stands (`standUpright`) they keep it up. Actions that
walk or sniff (walk, enter, exit …) drop to all fours first and rise again after. They are pet actions (PET_ACTS, close shot), measured by
`upright67` in tools/acting_check.py (`c67` of set3d careProbe) on top of the usual pet checks."""
from .util import fail, js

PETS = ('standUpright', 'dropToFours', 'walkUpright', 'pawPoint', 'crossArms', 'facepalm', 'pawTalk')
NUM = {'standUpright': ('hold', 0, 4, 0.4), 'walkUpright': ('distance', -600, 600, 200), 'pawPoint': ('hold', 0.6, 4, 1.2), 'crossArms': ('hold', 0.8, 6, 1.6),
       'facepalm': ('hold', 0.8, 4, 1.4), 'pawTalk': ('hold', 0.8, 8, 2)}
USAGE = {'standUpright': '["standUpright", 0.4]', 'dropToFours': '["dropToFours"]', 'walkUpright': '["walkUpright", 200]  (units, negative: backs up)',
         'pawPoint': '["pawPoint", 1.2]', 'crossArms': '["crossArms", 1.6]', 'facepalm': '["facepalm", 1.4]', 'pawTalk': '["pawTalk", 2]'}
PET_ASK = {'standUpright': 'Is the cat standing upright on its two hind legs like a person?',
           'dropToFours': 'Is the cat back on all four paws?',
           'walkUpright': 'Is the cat walking upright on its two hind legs, front paws swinging like arms?',
           'pawPoint': 'Is the cat standing on two legs and pointing ahead with one front paw?',
           'crossArms': 'Is the cat standing on two legs with its front paws folded across its chest, looking smug?',
           'facepalm': 'Is the cat standing on two legs with a paw over its face, head bowed?',
           'pawTalk': 'Is the cat standing on two legs, mouth open as if talking, gesturing with a front paw?'}
PET_FILLS = {name: 0.7 for name in PETS}
SHARED = ('crossArms', 'facepalm')          # cũng là động tác của NGƯỜI (cùng tên, cùng chữ trong kịch bản): người làm thì đi đường của người
STEP, STRIDE = 0.34, 26          # runtime/pet/upright67.js STEP67, STRIDE67


def pet_code(st, step, where, actor):
    """["standUpright" | … , số] → JS. Số trong khoảng. (Loài khác mèo: runtime báo lúc dựng.)"""
    names = st.names
    name = step if isinstance(step, str) else step[0]
    if not names[actor]['_pet']: fail(f'{where}: "{name}" is a cat\'s action, not a person\'s')
    args = [] if isinstance(step, str) else list(step[1:])
    if name == 'dropToFours':
        if args: fail(f'{where}: "dropToFours" takes {USAGE[name]} — got {js(step)}')
        return js(step)
    if len(args) > 1 or (args and not (isinstance(args[0], (int, float)) and not isinstance(args[0], bool))):
        fail(f'{where}: "{name}" takes {USAGE[name]} — got {js(step)}')
    label, lo, hi, default = NUM[name]
    if args and not lo <= args[0] <= hi: fail(f'{where}: "{name}" {label} must be {lo:g}…{hi:g} — got {js(args[0])}')
    return js(step)


def pet_plan(name, num, t0, t1):
    """Các lúc đo (đợt 67), TÍNH TỪ CUỐI BƯỚC `t1` — đầu bước có hay không có nhịp đứng lên (0,78 s) tuỳ con mèo đang đứng hay bốn chân."""
    if name == 'dropToFours': return {'down': [round(t1, 2)]}
    label, lo, hi, default = NUM[name]
    v = float(num) if isinstance(num, (int, float)) and not isinstance(num, bool) and lo <= num <= hi else default
    r = lambda a: round(t1 - a, 2)
    if name == 'standUpright': return {'up': [r(0.12)]}
    if name == 'walkUpright':
        n = max(2, round(abs(v) / STRIDE))
        return {'up': [r(0.45 + n * STEP * 0.5)], 'from': [r(0.45 + n * STEP)], 'to': [r(0.45)], 'distance': v}
    if name == 'facepalm': return {'up': [r(0.9 + v / 2)], 'palm': [r(1.0 + v * 0.8), r(0.9 + v / 2), r(0.85)]}
    hold = [r(0.55 + v * 0.8), r(0.55 + v / 2), r(0.6)]
    if name == 'pawTalk': hold = [r(0.55 + v * k) for k in (0.9, 0.7, 0.5, 0.3, 0.1)]
    return {'up': [hold[1]], 'hold': hold}
