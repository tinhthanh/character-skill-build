"""Wave 93 — the Mid-Autumn festival (Trung thu), people, alone.

    ["carryLantern", { "secs": 3 }]   a red star lantern (đèn ông sao) on a bamboo stick held up high, a candle glowing inside, swaying from side
                                      to side for 1.5…6 s; the eyes look up at it; "carryLantern" alone is 3 s. Held on the side away from the
                                      nearest character ("side": "left" / "right" to choose — wave 94)
    ["eatMooncake", { "bites": 2 }]   a round mooncake held in one hand, brought to the mouth — a bite (a notch in the cake), chewing, a happy
                                      face; 1…3 bites; "eatMooncake" alone is two bites

Both are done standing; things held are put away and taken out again. Their check is `moon93` in tools/acting_check.py (`c93` of set3d
careProbe)."""
from .util import fail, js

SOLO = ('carryLantern', 'eatMooncake')
# Nhịp của rig (runtime/person/moon93.js), giây từ đầu bước.
S0, SWING = 0.6, 0.6
B0, BITE = 0.6, 1.7
ASK = {'carryLantern': 'Is {who} holding up a red star-shaped lantern on a stick, glowing and swaying?',
       'eatMooncake': 'Is {who} eating a round mooncake — bringing it to the mouth and taking a bite?'}
OPTIONS = {'carryLantern': ('secs', 3, '["carryLantern", { "secs": 1.5…6, "side": "left" | "right" }]'), 'eatMooncake': ('bites', 2, '["eatMooncake", { "bites": 1…3 }]')}


def swings(secs):
    return max(2, round(secs / SWING))


def solo_code(st, step, where, actor):
    """["carryLantern", { "secs": 3 }] / ["eatMooncake", { "bites": 2 }] (hay chỉ tên) → JS; ghi một phép đo cho moments.json (tools/acting_check.py `moon93`)."""
    names = st.names
    name = step if isinstance(step, str) else step[0]
    if actor not in names or names[actor]['_pet']: fail(f'{where}: "{name}" is done by a person, not a pet')
    step = list(step) if isinstance(step, list) else [step]
    key, default, usage = OPTIONS[name]
    usage = f'"{name}" or {usage}'
    if len(step) > 2 or (len(step) == 2 and not isinstance(step[1], dict)): fail(f'{where}: "{name}" takes {usage} — got {js(step)}')
    options = step[1] if len(step) == 2 else {}
    if set(options) - {key} - ({'side'} if name == 'carryLantern' else set()): fail(f'{where}: "{name}" takes {usage} — got {js(step)}')
    if 'side' in options and options['side'] not in ('left', 'right'): fail(f'{where}: "carryLantern" side is "left" or "right" — got {js(options["side"])}')
    value = options.get(key, default)
    if name == 'carryLantern' and 'side' not in options:
        # ĐỢT 94: giơ đèn ở phía KHÔNG có ai đứng gần — đèn chìa về phía người bên cạnh thì góc trung phải lấy cả họ (demo đợt 93: thành góc
        # hai người nhỏ xíu). Người / con vật gần nhất ở bên phải thì giơ bên trái, và ngược lại.
        me = float(names[actor].get('x') or 0)
        near = min(((abs(float(c.get('x') or 0) - me), float(c.get('x') or 0)) for n, c in names.items() if n != actor), default=None)
        if near is not None: options = dict(options, side='left' if near[1] > me else 'right')
    if name == 'carryLantern' and not (isinstance(value, (int, float)) and not isinstance(value, bool) and 1.5 <= value <= 6): fail(f'{where}: "carryLantern" secs is 1.5…6 seconds — got {js(value)}')
    if name == 'eatMooncake' and not (isinstance(value, int) and not isinstance(value, bool) and 1 <= value <= 3): fail(f'{where}: "eatMooncake" bites is a whole number 1…3 — got {js(value)}')
    if names[actor].get('seated'): fail(f'{where}: "{actor}" is seated — "{name}" is done standing ("standUp" first)')
    st.gear_ops.append({'turn': st.emitted[0], 'kind': 'moon93', 'name': name, 'who': actor, 'target': None, key: value, **({'side': options['side']} if 'side' in options else {})})
    return f"[{js(name)}" + (f", {js(options)}" if options else '') + ']'


def solo_plan(op, t0, duration):
    """Các lúc đo (tools/acting_check.py `moon93`), tính từ đầu bước `t0` theo nhịp của rig."""
    r = lambda a: round(t0 + a, 2)
    if op['name'] == 'carryLantern':
        n = swings(float(op['secs']))
        # Hai đầu mỗi lần đung đưa (cán lệch hẳn sang một bên): lúc S0 + (i + 1) · SWING.
        check = {'up': [r(S0 + 0.1), r(S0 + n * SWING / 2), r(S0 + n * SWING - 0.1)], 'sway': [r(S0 + (i + 1) * SWING - 0.02) for i in range(min(n, 4))],
                 'after': [r(duration - 0.03)]}
        times = [r(S0 + 0.1), r(S0 + n * SWING / 2), r(S0 + n * SWING - 0.1)]
    else:
        n = int(op['bites'])
        check = {'hold': [r(0.5)] + [r(B0 + i * BITE + 1.0) for i in range(n)], 'mouth': [r(B0 + i * BITE + 0.34) for i in range(n)],
                 'bitten': [r(B0 + i * BITE + 0.9) for i in range(n)], 'chew': [r(B0 + i * BITE + d) for i in range(n) for d in (0.72, 0.87, 1.02, 1.17)],
                 'after': [r(duration - 0.03)]}
        times = [r(0.5), r(B0 + 0.34), r(B0 + (n - 1) * BITE + 0.9)]
    return {'times': times, 'ask': [ASK[op['name']].format(who=op['who'])],
            'check': dict(check, kind='moon93', name=op['name'], who=op['who'], target=None, times=times, secs=op.get('secs'), bites=op.get('bites'))}
