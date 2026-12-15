"""Wave 89 — Tết: wishing a happy new year and lucky money (people).

    ["bowWish", { "times": 2 }]   chắp tay vái — both palms pressed together in front of the chest, a bow (1…3 times), a smile; "bowWish"
                                  alone is two bows. Done standing; things held are put away and taken out again.
    ["giveLixi", "@be"]           give a red envelope (lì xì) with BOTH HANDS — the giver has one put away in each hand (added for you when they
                                  hold nothing; taken out as the give starts, from the hand near the other person — wave 90),
                                  the other person takes it with both hands in the same turn (added for you, like "handOverBag" / "takeBag",
                                  which these two steps become). ["takeLixi", "@ba"] is the receiver's part, for a "together" turn.

Their checks: `tet89` in tools/acting_check.py (`c89` of set3d careProbe) for bowWish; the pair check of handOverBag for the envelope
("both hold the bag", "the bag passes hand to hand")."""
from .util import fail, js

SOLO = ('bowWish',)
LIXI = {'giveLixi': 'handOverBag', 'takeLixi': 'takeBag'}
# Nhịp của rig (runtime/person/tet89.js), giây từ đầu bước.
B0, BOW, DIP = 0.55, 0.9, 0.35
BOTH = {'R': 'lixi', 'L': 'lixi'}
lixi = lambda held: held == 'lixi' or held == BOTH
ASK = {'bowWish': 'Is {who} bowing with both palms pressed together in front of the chest (a New Year greeting)?'}


def rewrite(scene):
    """["giveLixi", "@x"] → ["handOverBag", "@x"], ["takeLixi", "@x"] → ["takeBag", "@x"]; người đưa có hai bao cất sẵn (mỗi tay một), người nhận có một bao
    đang cất (nhận vào đó) — nếu họ chưa cầm gì. Chạy sau khi mở combo (tools/scenelib/load.py)."""
    script, cast = scene.get('script'), scene.get('characters')
    if not isinstance(script, list) or not isinstance(cast, list): return
    people = {c.get('name'): c for c in cast if isinstance(c, dict) and not c.get('species')}
    givers, takers = set(), set()
    for index, entry in enumerate(script):
        group = entry['together'] if isinstance(entry, dict) and isinstance(entry.get('together'), list) else [entry]
        for turn in group:
            steps = turn.get('do') if isinstance(turn, dict) and isinstance(turn.get('do'), list) else []
            for n, step in enumerate(steps):
                name = step if isinstance(step, str) else step[0] if isinstance(step, list) and step else None
                if name not in LIXI: continue
                if not (isinstance(step, list) and len(step) == 2 and isinstance(step[1], str) and step[1].startswith('@') and step[1][1:] in people and step[1][1:] != turn.get('who')):
                    fail(f'script[{index}]: "{name}" needs the other person: ["{name}", "@<person name>"] — got {js(step)}')
                if turn.get('who') not in people: fail(f'script[{index}]: "{name}" is done by a person — "{turn.get("who")}" is not one')
                steps[n] = [LIXI[name], step[1]]
                giver, taker = (turn['who'], step[1][1:]) if name == 'giveLixi' else (step[1][1:], turn['who'])
                givers.add(giver); takers.add(taker)
    for name in givers:
        who = people[name]
        # ĐỢT 90: bao lì xì CẤT SẴN — chỉ lấy ra lúc trao (handOverBag lấy bao đang cất ra), không cầm lộ từ đầu cảnh (demo đợt 89);
        # MỘT BAO Ở MỖI TAY: trao bằng tay gần người nhận (lần trao sau sang phía bên kia — tay xa vươn chéo qua người không tới).
        if 'holds' not in who: who['holds'], who['holdsHidden'] = dict(BOTH), True
        elif not lixi(who.get('holds')): fail(f'character "{name}": "giveLixi" hands over a red envelope held in hand — "{name}" already holds {js(who["holds"])} (give them "holds": "lixi")')
    for name in takers:
        who = people[name]
        if 'holds' not in who: who['holds'], who['holdsHidden'] = 'lixi', True
        elif not lixi(who.get('holds')) or not who.get('holdsHidden'): fail(f'character "{name}": "takeLixi" receives a red envelope with both hands — "{name}" already holds {js(who["holds"])}')


# ĐỢT 90: người ĐỨNG SÁT BÊN người vái (người được chúc) — vào cùng góc trung (tools/scenelib/views.py `beat_of`); xa hơn thì vái một mình.
BESIDE_X, BESIDE_Z = 360, 200


def beside(names, who):
    """[tên người gần nhất cách người vái không quá BESIDE_X ngang, BESIDE_Z sâu] — hoặc [] nếu không ai sát bên. Con vật không tính."""
    at = lambda c: (float(c.get('x') or 0), float(c.get('z') or 0))
    x, z = at(who)
    near = sorted((abs(at(c)[0] - x), c['name']) for c in names.values() if c is not who and not c['_pet'] and abs(at(c)[0] - x) <= BESIDE_X and abs(at(c)[1] - z) <= BESIDE_Z)
    return [near[0][1]] if near else []


def solo_code(st, step, where, actor):
    """["bowWish", { "times": 2 }] / "bowWish" → JS; ghi một phép đo cho moments.json (tools/acting_check.py `tet89`)."""
    names = st.names
    if actor not in names or names[actor]['_pet']: fail(f'{where}: "bowWish" is done by a person, not a pet')
    step = list(step) if isinstance(step, list) else [step]
    usage = '"bowWish" or ["bowWish", { "times": 1…3 }]'
    if len(step) > 2 or (len(step) == 2 and not isinstance(step[1], dict)): fail(f'{where}: "bowWish" takes {usage} — got {js(step)}')
    options = step[1] if len(step) == 2 else {}
    if set(options) - {'times'}: fail(f'{where}: "bowWish" takes {usage} — got {js(step)}')
    times = options.get('times', 2)
    if not (isinstance(times, int) and not isinstance(times, bool) and 1 <= times <= 3): fail(f'{where}: "bowWish" times is a whole number 1…3 — got {js(times)}')
    if names[actor].get('seated'): fail(f'{where}: "{actor}" is seated — "bowWish" is done standing ("standUp" first)')
    st.gear_ops.append({'turn': st.emitted[0], 'kind': 'tet89', 'name': 'bowWish', 'who': actor, 'target': None, 'times': times})
    return '["bowWish"' + (f", {js(options)}" if options else '') + ']'


def solo_plan(op, t0, duration):
    """Các lúc đo (tools/acting_check.py `tet89`): chắp tay đứng thẳng (trước lần vái đầu), đáy mỗi lần vái, sau cùng."""
    r = lambda a: round(t0 + a, 2)
    n = int(op['times'])
    up = [r(B0 - 0.05)] + [r(B0 + k * BOW + 0.85) for k in range(n - 1)]
    down = [r(B0 + k * BOW + DIP + 0.05) for k in range(n)]
    times = [up[0], down[0], down[-1]]
    check = {'up': up, 'down': down, 'after': [r(duration - 0.03)]}
    return {'times': times, 'ask': [ASK['bowWish'].format(who=op['who'])],
            'check': dict(check, kind='tet89', name='bowWish', who=op['who'], target=None, times=times, bows=n)}
