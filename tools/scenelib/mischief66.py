"""Wave 66 — cat mischief, the clips owners film (cats only).

    ["knockOff", 2]          looks at you and pushes a cup off: `taps` (1…4) pats, then a shove — the cup tips over and spills; a cat standing "on" a
                             table / counter (any "on") knocks it off the edge instead (the scene tool adds { "fall": true })
    ["catchMouse", 1.2]      a wind-up toy mouse scurries in front; crouch, wiggle, pounce — both front paws on it; proud `hold` (0.6…4) seconds
    ["bringGift", 0]         trots with the toy mouse in its mouth (`distance` units ahead, 0: on the spot), drops it, sits and meows — a present
    ["startledJump", 1]      sniffing the floor, a cucumber appears behind it; a glance back, then a leap straight up, turning in the air; lands
                             facing it, arched and hissing `hold` (0.6…3) seconds
    ["scratchPost", 4]       stands up against a scratching post and claws down it `times` (2…8) — bits of sisal fly, claw marks stay

They are pet actions (PET_ACTS, close shot), measured by `mischief66` in tools/acting_check.py (`c66` of set3d careProbe) on top of the usual pet
checks."""
from .util import fail, js

PETS = ('knockOff', 'catchMouse', 'bringGift', 'startledJump', 'scratchPost')
NUM = {'knockOff': ('taps', 1, 4, 2), 'catchMouse': ('hold', 0.6, 4, 1.2), 'bringGift': ('distance', 0, 600, 0), 'startledJump': ('hold', 0.6, 3, 1),
       'scratchPost': ('times', 2, 8, 4)}
USAGE = {'knockOff': '["knockOff", 2]  (1…4 pats)', 'catchMouse': '["catchMouse", 1.2]', 'bringGift': '["bringGift", 0]  (units to trot, 0: on the spot)',
         'startledJump': '["startledJump", 1]', 'scratchPost': '["scratchPost", 4]  (2…8 strokes)'}
PET_ASK = {'knockOff': 'Does the cat look at the viewer while pushing a glass with its paw until it tips over?',
           'catchMouse': 'Does the cat pounce on a small grey toy mouse and hold it under its front paws?',
           'bringGift': 'Is the cat carrying a toy mouse in its mouth, then dropping it on the floor in front of it?',
           'startledJump': 'Is the cat leaping high into the air, fur on end, with a cucumber on the floor nearby?',
           'scratchPost': 'Is the cat standing up on its hind legs, front paws high on a scratching post?'}
PET_FILLS = {'knockOff': 0.8, 'catchMouse': 0.8, 'bringGift': 0.7, 'startledJump': 0.45, 'scratchPost': 0.62}
# Nhịp của rig (giây từ đầu bước, mèo đang ĐỨNG — mèo nghỉ ở dáng ngồi thì cộng 0,32 s đứng dậy) — runtime/pet/mischief66.js.
UP = 0.32


def pet_code(st, step, where, actor):
    """["knockOff" | … , số] → JS. Số trong khoảng; mèo đứng trên một hộp ("on") thì cái ly RƠI khỏi mép. (Loài khác mèo: runtime báo lúc dựng.)"""
    names = st.names
    name = step if isinstance(step, str) else step[0]
    who = names[actor]
    if not who['_pet']: fail(f'{where}: "{name}" is a cat\'s action, not a person\'s')
    args = [] if isinstance(step, str) else list(step[1:])
    if len(args) > 1 or (args and not (isinstance(args[0], (int, float)) and not isinstance(args[0], bool))):
        fail(f'{where}: "{name}" takes {USAGE[name]} — got {js(step)}')
    label, lo, hi, default = NUM[name]
    if args and not lo <= args[0] <= hi: fail(f'{where}: "{name}" {label} must be {lo:g}…{hi:g} — got {js(args[0])}')
    if name == 'knockOff' and who.get('on'):
        return '[' + ', '.join([js(name), js(args[0] if args else default), '{ fall: true }']) + ']'
    return js(step)


def pet_plan(name, num, t0, t1, up=True):
    """Các lúc đo của năm động tác (đợt 66) — thêm vào phép đo `petAct` (acting_check `check_mischief66`). `up`: mèo ngồi lúc bắt đầu (đứng dậy 0,32 s)."""
    label, lo, hi, default = NUM[name]
    v = float(num) if isinstance(num, (int, float)) and not isinstance(num, bool) and lo <= num <= hi else default
    u = UP if up else 0
    r = lambda a: round(t0 + u + a, 2)
    if name == 'knockOff':
        n = int(round(v)); push = 0.6 + 0.75 + n * 0.7
        return {'cup': [r(0.4), r(push - 0.1)], 'tap': [r(0.6 + 0.75 + i * 0.7 + 0.4) for i in range(n)], 'stare': [r(1.0), r(push + 1.9)],
                'tipped': [r(push + 0.85)], 'start': [r(0.35)]}
    if name == 'catchMouse':
        return {'mouse': [r(0.4), r(1.0)], 'pinned': [r(1.7), r(1.65 + v)], 'air': [r(1.38)]}
    if name == 'bringGift':
        trot = 0.35 + (max(3, round(v / 46)) if v else 4) * 0.4 + 0.2
        return {'mouth': [r(0.5), r(trot - 0.2)], 'dropped': [r(trot + 0.5), r(trot + 1.6)]}
    if name == 'startledJump':
        return {'cuke': [r(1.0), r(2.0)], 'air': [r(2.3)], 'ground': [r(0.5)], 'arched': [r(2.95), r(2.8 + v)]}
    n = int(round(v))
    return {'post': [r(0.4), r(0.75 + n * 0.4)], 'paws': [r(0.75 + 0.2 + i * 0.4) for i in range(n)], 'shred': [r(0.75 + 0.3), r(0.75 + n * 0.4 - 0.1)],
            'claw': [r(0.75 + n * 0.4 - 0.1)]}

