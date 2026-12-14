"""Wave 84 — a pet dances to the beat.

    ["dance", "happy", 2]                   a pet dances: `style` "happy" | "gentle", `bars` 1…8 (4 beats each), { "bpm": 60…180 } (default 120)
    ["dance", "gentle", 4, { "bpm": 100 }]  — the same step and the same beat times as a person's dance, so a person and a pet dancing in one
                                             "together" turn bounce together. A cat dances on two legs (stands up in the first beats if needed,
                                             back down after); dogs and rabbits on all fours. Music notes float around the head.

Its check is `dance84` in tools/acting_check.py (`c84` of set3d careProbe)."""
from .util import fail, js

LEAD = 0.25            # runtime/pet/dance84.js LEAD84 (= a person's DANCE_LEAD_42D)
READY = 0.75           # … a cat on all fours is up by then (0.15 + RISE84)
ASK = 'Is {who} dancing to a beat (a cat on its hind legs, paws up; a dog or rabbit bouncing, tail wagging), music notes floating around it?'


def pet_code(st, step, where, actor):
    """["dance", style, bars, { bpm }] của một con vật → JS; ghi một phép đo cho moments.json (tools/acting_check.py `dance84`)."""
    args = list(step[1:]) if isinstance(step, list) else []
    num = lambda v: isinstance(v, (int, float)) and not isinstance(v, bool)
    if (len(args) > 3 or (args and args[0] not in ('happy', 'gentle')) or (len(args) > 1 and not (isinstance(args[1], int) and not isinstance(args[1], bool) and 1 <= args[1] <= 8))
            or (len(args) > 2 and not (isinstance(args[2], dict) and set(args[2]) <= {'bpm'} and num(args[2].get('bpm', 120)) and 60 <= args[2].get('bpm', 120) <= 180))):
        fail(f'{where}: ["dance", "happy" | "gentle", bars 1…8, {{ "bpm": 60…180 }}] — got {js(step)}')
    style = args[0] if args else 'happy'
    bars = args[1] if len(args) > 1 else 2
    bpm = float(args[2].get('bpm', 120)) if len(args) > 2 else 120.0
    st.gear_ops.append({'turn': st.emitted[0], 'kind': 'dance84', 'name': 'dance', 'who': actor, 'target': None,
                        'bars': bars, 'bpm': bpm})
    return js(['dance', style, bars] + ([{'bpm': args[2]['bpm']}] if len(args) > 2 and 'bpm' in args[2] else []))


def plan(op, t0, duration):
    """Các lúc đo, tính từ đầu bước `t0` theo phách của rig: đỉnh mỗi phách (người dạt sang một bên), đáy / giữa phách (nhún), nốt nhạc,
    sau bước."""
    B = 60 / float(op['bpm']); total = int(op['bars']) * 4
    beat = lambda n: LEAD + n * B
    r = lambda a: round(t0 + a, 2)
    first = next(n for n in range(total) if beat(n) >= READY - 1e-6)          # mèo đang bốn chân: đã đứng lên (loài nào thì acting_check đo `up`)
    moves = [n for n in range(first, total - 1)]
    sway = [r(beat(n) + B * 0.45) for n in moves]
    bob = [[r(beat(n) + B * 0.3), r(beat(n) + B * 0.85)] for n in moves[:6]]
    paws = [r(beat(n) + B * 0.45) for n in moves if (n // 4) % 2 == 0 and n % 2 == 1]
    notes = [r(beat(first) + 0.3), r(beat(total // 2)), r(beat(total - 1))]
    times = [r(beat(first) + B * 0.45), r(beat(total // 2) + B * 0.45), r(beat(total - 1) + B * 0.4)]
    check = {'kind': 'dance84', 'name': 'dance', 'who': op['who'], 'target': None, 'times': times, 'sway': sway, 'bob': [t for pair in bob for t in pair],
             'pairs': bob, 'paws': paws, 'notes': notes, 'start': [r(0.02)], 'after': [r(duration - 0.03)]}
    return {'times': times, 'ask': [ASK.format(who=op['who'])], 'check': check}
