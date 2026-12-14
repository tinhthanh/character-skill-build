"""Wave 87 — a birthday party (people, alone; a party hat for anyone).

    ["blowCandles", { "candles": 3, "wish": 1.2 }]   a birthday cake held up in both hands, candles burning (1…5); the eyes shut for a wish
                                                    (0.5…4 s), then a big round-lipped blow — the flames go out one by one, smoke curls up
    "popConfetti"                                   a party popper held up, the string pulled — pop! a burst of coloured paper flutters down

Both are done standing; things held are put away and taken out again. "wears": "partyHat" puts a striped birthday cone hat on a person or
a pet for the whole scene. Their check is `party87` in tools/acting_check.py (`c87` of set3d careProbe)."""
from .util import fail, js

SOLO = ('blowCandles', 'popConfetti')
# Nhịp của rig (runtime/person/party87.js), giây từ đầu bước.
W0, LEAN, CLOSE = 0.55, 0.35, 1.35
POP, FLY = 0.85, 1.7
ASK = {'blowCandles': 'Is {who} blowing out the candles on a birthday cake held in both hands?',
       'popConfetti': 'Did {who} pop a party popper — coloured paper bursting out and fluttering down?'}


def blow_times(candles, wish):
    b0 = W0 + wish + LEAN
    return b0, b0 + 0.35 + 0.22 * candles


def solo_code(st, step, where, actor):
    """["blowCandles", { "candles": 3, "wish": 1.2 }] / "popConfetti" → JS; ghi một phép đo cho moments.json (tools/acting_check.py `party87`)."""
    names = st.names
    name = step if isinstance(step, str) else step[0]
    if actor not in names or names[actor]['_pet']: fail(f'{where}: "{name}" is done by a person, not a pet (a pet can wear a party hat: "wears": "partyHat")')
    step = list(step) if isinstance(step, list) else [step]
    usage = '["blowCandles", { "candles": 1…5, "wish": 0.5…4 }]' if name == 'blowCandles' else '"popConfetti"'
    if len(step) > 2 or (len(step) == 2 and not isinstance(step[1], dict)) or (name == 'popConfetti' and len(step) > 1): fail(f'{where}: "{name}" takes {usage} — got {js(step)}')
    options = step[1] if len(step) == 2 else {}
    if set(options) - {'candles', 'wish'}: fail(f'{where}: "{name}" takes {usage} — got {js(step)}')
    candles, wish = options.get('candles', 3), options.get('wish', 1.2)
    if not (isinstance(candles, int) and not isinstance(candles, bool) and 1 <= candles <= 5): fail(f'{where}: "blowCandles" candles is a whole number 1…5 — got {js(candles)}')
    if not (isinstance(wish, (int, float)) and not isinstance(wish, bool) and 0.5 <= wish <= 4): fail(f'{where}: "blowCandles" wish is 0.5…4 seconds — got {js(wish)}')
    if names[actor].get('seated'): fail(f'{where}: "{actor}" is seated — "{name}" is done standing ("standUp" first)')
    st.gear_ops.append({'turn': st.emitted[0], 'kind': 'party87', 'name': name, 'who': actor, 'target': None, 'candles': candles, 'wish': float(wish)})
    return f"[{js(name)}" + (f", {js(options)}" if options else '') + ']'


def solo_plan(op, t0, duration):
    """Các lúc đo (tools/acting_check.py `party87`), tính từ đầu bước `t0` theo nhịp của rig."""
    r = lambda a: round(t0 + a, 2)
    if op['name'] == 'blowCandles':
        b0, e = blow_times(int(op['candles']), float(op['wish']))
        check = {'hold': [r(0.5), r(W0 + float(op['wish']) / 2), r(b0 + 0.1), r(e + 0.2)], 'wish': [r(W0 + 0.35 + k * (float(op['wish']) - 0.4) / 2) for k in range(3)],
                 'lit': [r(0.5), r(b0 - 0.05)], 'blow': [r(b0 + 0.08), r((b0 + e) / 2)], 'out': [r(e + 0.1)], 'after': [r(duration - 0.03)]}
        times = [r(W0 + float(op['wish']) / 2), r(b0 + 0.1), r(e + 0.2)]
    else:
        check = {'raise': [r(POP - 0.2)], 'flash': [r(POP + 0.05)], 'burst': [r(POP + 0.35)], 'fall': [r(POP + 1.35)], 'after': [r(duration - 0.03)]}
        times = [r(POP - 0.2), r(POP + 0.35), r(POP + 1.35)]
    return {'times': times, 'ask': [ASK[op['name']].format(who=op['who'])],
            'check': dict(check, kind='party87', name=op['name'], who=op['who'], target=None, times=times, candles=op.get('candles'))}
