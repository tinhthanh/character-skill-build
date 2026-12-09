"""Wave 58: reception and software — the customer's QR code scanned to check in, the desk phone, the queue-ticket kiosk, a label on the medicine bag.

    ["scanCustomerQR", "@khach", { "hold": 1 }]       a hand-held scanner aimed at the phone the customer holds out; red beam, "beep", a "✓ Check-in" card
    ["showQR", "@le_tan", { "hold": 1.6 }]            the customer's part: a QR code on the phone screen, held out towards the person (or "@…" left out)
    ["answerDeskPhone", "Phòng khám xin nghe ạ.", { "dur": 2.2, "rings": 2 }]   a desk phone on the counter rings; the handset is lifted to the ear
                                                      (the words are said into it; null or left out: listening, nodding); then put back
    ["takeQueueNumber", { "number": 12 }]             a ticket kiosk beside the person: press the red button, tear the ticket off, look at the number
    ["labelMedicine"]                                 a label stuck on the medicine bag in hand (it stays on it — ready for "handOverBag")

ITEMS (like desk54.give_items): the person scanned and the one doing "showQR" get a PUT-AWAY phone in the hand towards the other person when they
hold none; "labelMedicine" gets a put-away medicine bag. PAIR: ["scanCustomerQR", "@khach"] alone in a turn — the customer does "showQR" at the same
time (`partner_code`, like scanBarcode of wave 50 B). The checks are `desk58` in tools/acting_check.py (set3d careProbe → `c58`)."""
from .util import fail, js
from .shop50b import _put_in_hand

ACTIONS = ('scanCustomerQR', 'showQR', 'answerDeskPhone', 'takeQueueNumber', 'labelMedicine')
OPTIONS = {'scanCustomerQR': {'hold'}, 'showQR': {'hold'}, 'answerDeskPhone': {'dur', 'rings'}, 'takeQueueNumber': {'number'}, 'labelMedicine': set()}
USAGE = {'scanCustomerQR': '["scanCustomerQR", "@<customer>" (or leave it out), { "hold": 1 }]',
         'showQR': '["showQR", "@<person who scans>" (or leave it out), { "hold": 1.6 }]',
         'answerDeskPhone': '["answerDeskPhone", "words said into the phone" (or null / leave it out: listening), { "dur": 2.4, "rings": 2 }]',
         'takeQueueNumber': '["takeQueueNumber", { "number": 12 }]',
         'labelMedicine': '["labelMedicine"]'}
HOLDS = {'scanCustomerQR': (0.4, 4, 1.0), 'showQR': (0.6, 6, 1.6), 'answerDeskPhone': (0.8, 8, 2.4)}          # (ít nhất, nhiều nhất, mặc định)
# Nhịp của rig (giây từ đầu bước) — runtime/person/desk58.js.
SCAN_AT, QR_UP, SCAN_BEEP = 0.7, 0.55, 0.45          # SCAN_AT58, QR_UP58, RigSVG.SCAN_BEEP50B
RING0, RING_BEAT = 0.2, 0.5
SCAN_GAP = 0.42          # quét mã: hai người đứng cách nhau chừng ấy × chiều cao trung bình (điện thoại đưa ra + máy quét chĩa tới)
PAIR_EXTRA = 0.4          # khách giữ điện thoại lâu hơn tia quét chừng ấy (tia bật 0,7 — điện thoại tới 0,55)


def parts(step, where):
    """[tên, "@ai" | null | lời, { … }] → (người / lời, tuỳ chọn)."""
    name = step[0]
    if len(step) > 1 and isinstance(step[1], dict): other, options, extra = None, step[1], step[2:]
    else: other, options, extra = (step[1] if len(step) > 1 else None), (step[2] if len(step) > 2 else {}), step[3:]
    person = name in ('scanCustomerQR', 'showQR')
    ok_other = other is None or (isinstance(other, str) and (other.startswith('@') if person else name == 'answerDeskPhone' and other.strip() != ''))
    if extra or not isinstance(options, dict) or set(options) - OPTIONS[name] or not ok_other or (name in ('takeQueueNumber', 'labelMedicine') and other is not None):
        fail(f'{where}: "{name}" takes {USAGE[name]} — got {js(step)}')
    for key in ('hold', 'dur'):
        if key in options:
            lo, hi, _ = HOLDS[name]
            if not (isinstance(options[key], (int, float)) and not isinstance(options[key], bool) and lo <= options[key] <= hi): fail(f'{where}: "{name}" {key} must be {lo:g}…{hi:g} seconds — got {js(options[key])}')
    if 'rings' in options and not (isinstance(options['rings'], int) and not isinstance(options['rings'], bool) and 1 <= options['rings'] <= 4): fail(f'{where}: "answerDeskPhone" rings must be a whole number 1…4 — got {js(options["rings"])}')
    if 'number' in options and not (isinstance(options['number'], int) and not isinstance(options['number'], bool) and 1 <= options['number'] <= 999): fail(f'{where}: "takeQueueNumber" number must be a whole number 1…999 — got {js(options["number"])}')
    return other, options


def _kind(item):
    return item if isinstance(item, str) else (item or {}).get('kind')


def _held(who):
    held = who.get('holds')
    return {} if held is None else ({'R': held} if isinstance(held, str) else dict(held))


def give_items(who, cast, scene_turns):
    """Trước khi đọc "holds": khách được quét mã / người cho xem mã có sẵn một điện thoại ĐANG CẤT ở tay phía người kia (chưa cầm điện thoại);
    người dán nhãn có sẵn một túi thuốc đang cất (chưa cầm túi)."""
    if who.get('species'): return
    name = who.get('name')
    spots = {c.get('name'): c for c in cast if isinstance(c, dict)}

    def toward(other):
        o = spots.get(other)
        return 'L' if o and 'x' in o and 'x' in who and float(o['x']) < float(who['x']) else 'R'

    def give(kind, near, where):
        held = _held(who)
        mine = [side for side, item in held.items() if _kind(item) == kind]
        if mine and kind == 'phone' and near not in held and near not in mine:
            # Điện thoại ở tay XA người kia, tay gần rảnh: chuyển sang tay gần (đưa ra bằng tay xa là vắt ngang người — máy quét không tới).
            far = mine[0]
            held[near] = held.pop(far)
            hidden = who.get('holdsHidden')
            if isinstance(hidden, list): who['holdsHidden'] = sorted(near if side == far else side for side in hidden)
            who['holds'] = held
            return
        if mine: return
        if len(held) >= 2: fail(f'{where}: "{name}" has no free hand for the {kind} — both hands already hold other things ({js(held)})')
        bag = next((side for side, item in held.items() if _kind(item) == 'bag'), None)
        hidden = who.get('holdsHidden')
        if kind == 'phone' and bag is not None and (hidden is True or (isinstance(hidden, list) and bag in hidden)):
            # Túi thuốc cất sẵn để NHẬN sau ("handOverBag" tới người này): túi ở tay GẦN người kia (nhận không vắt tay qua người), điện thoại
            # ở tay xa — `showQR` đưa nó tới điểm gặp, cánh tay vắt qua trước ngực.
            far = 'R' if near == 'L' else 'L'
            who['holds'] = {near: held[bag], far: 'phone'}
            who['holdsHidden'] = True if hidden is True else [near, far]
            return
        _put_in_hand(who, near, kind, where)

    for t in scene_turns:
        if not (isinstance(t, dict) and isinstance(t.get('do'), list)): continue
        for step in t['do']:
            head = step if isinstance(step, str) else step[0] if isinstance(step, list) and step else None
            if head not in ACTIONS: continue
            step = list(step) if isinstance(step, list) else [step]
            where = f'"{t.get("who")}" {head}'
            other, _ = parts(step, where)
            if head == 'scanCustomerQR' and other == '@' + str(name): give('phone', toward(t.get('who')), where)
            elif head == 'showQR' and t.get('who') == name: give('phone', toward(other[1:]) if other else 'R', where)
            elif head == 'labelMedicine' and t.get('who') == name:
                # Túi ở tay PHÍA người sẽ nhận nó sau đó (["handOverBag", "@khach"]) — không thì tay trái.
                later = scene_turns[scene_turns.index(t) + 1:]
                to = next((s[1][1:] for u in later if isinstance(u, dict) and u.get('who') == name and isinstance(u.get('do'), list)
                           for s in u['do'] if isinstance(s, list) and len(s) > 1 and s[0] == 'handOverBag' and isinstance(s[1], str) and s[1].startswith('@')), None)
                held = _held(who)
                bag = next((side for side, item in held.items() if _kind(item) == 'bag'), None)
                hidden = who.get('holdsHidden')
                if bag is not None and hidden is not True and not (isinstance(hidden, list) and bag in hidden) and not _bag_used_before(scene_turns, t, name):
                    # Túi đang cầm (cho "handOverBag" sau đó) mà việc đầu tiên với nó là dán nhãn: CẤT nó từ đầu cảnh — rig lấy ra lúc dán.
                    who['holdsHidden'] = True if len(held) == 1 else sorted(set(hidden or []) | {bag})
                give('bag', toward(to) if to else 'L', where)



def _bag_used_before(scene_turns, turn, name):
    """Trước lượt `turn`, người `name` đã đưa túi thuốc (["handOverBag", …]) chưa."""
    for t in scene_turns[:scene_turns.index(turn)]:
        if isinstance(t, dict) and t.get('who') == name and isinstance(t.get('do'), list) and any(isinstance(step, list) and step and step[0] == 'handOverBag' for step in t['do']): return True
    return False


def step_code(st, step, where, actor):
    """[tên đợt 58, …] → JS; ghi một phép đo cho moments.json (tools/acting_check.py `desk58`)."""
    from .steps import desk_counter
    names = st.names
    step = list(step) if isinstance(step, list) else [step]
    name = step[0]
    if actor not in names or names[actor]['_pet']: fail(f'{where}: "{name}" is done by a person, not a pet')
    who = names[actor]
    other, options = parts(step, where)
    target = None
    if name in ('scanCustomerQR', 'showQR') and other is not None:
        target = other[1:]
        if target not in names: fail(f'{where}: "{other}" refers to a character that is not in the scene')
        if names[target]['_pet']: fail(f'{where}: "{name}" is for a person — "{target}" is a pet' + (' (scan the owner\'s phone)' if name == 'scanCustomerQR' else ''))
        if target == actor: fail(f'{where}: "{name}" — "{other}" is the same character; leave it out')
    if name == 'takeQueueNumber' and who.get('seated'): fail(f'{where}: "{actor}" is seated — "takeQueueNumber" is done standing ("standUp" first)')
    if name == 'showQR' and not any(_kind(item) == 'phone' for item in _held(who).values()):
        fail(f'{where}: "showQR" needs a phone in hand — give "{actor}" "holds": "phone" ("holdsHidden": true keeps it put away until then)')
    if name == 'scanCustomerQR':
        code = f"['scanCustomerQR', {target or 'null'}, {js(options)}]"
    elif name == 'showQR':
        code = f"['showQR', {target or 'null'}, {js(options)}]"
    elif name == 'answerDeskPhone':
        counter = desk_counter(st, who)
        rig = dict(options)
        extra = ', '.join([f"{key}: {js(value)}" for key, value in rig.items()] + ([f"top: {counter[1][1]}"] if counter else []))
        code = f"['answerDeskPhone', {js(other)}, {{ {extra} }}]"
    elif name == 'takeQueueNumber':
        code = f"['takeQueueNumber', {js(options)}]"
    else:
        code = "['labelMedicine']"
        who['_labelled58'] = True          # túi đã lấy ra, còn trong tay: ["handOverBag", "@khach"] sau đó được (steps.py)
    st.gear_ops.append({'turn': st.emitted[0], 'kind': 'desk58', 'name': name, 'who': actor, 'target': target,
                        'hold': float(options.get('hold', options.get('dur', HOLDS.get(name, (0, 0, 2.0))[2]))), 'rings': int(options.get('rings', 2)),
                        'number': int(options.get('number', 12)), 'talk': isinstance(other, str) and name == 'answerDeskPhone'})
    return code



def walk_up(emitted, st, turn, turns, who):
    """Trước lượt ["scanCustomerQR", "@khach"] (hay ["showQR", "@le_tan"]): KHÁCH bước tới cho đủ gần (lễ tân đứng yên sau quầy) — cách `SCAN_GAP`."""
    names = st.names
    for step in turn.get('do', []) if isinstance(turn.get('do'), list) else []:
        if not (isinstance(step, list) and len(step) > 1 and step[0] in ('scanCustomerQR', 'showQR') and isinstance(step[1], str) and step[1][1:] in names): continue
        other = names[step[1][1:]]
        if other['_pet'] or other is who: continue
        mover, still = (other, who) if step[0] == 'scanCustomerQR' else (who, other)
        if mover.get('seated'): continue
        gap = float(mover['x']) - float(still['x'])
        wanted = SCAN_GAP * (who['_host_height'] + other['_host_height']) / 2
        if abs(abs(gap) - wanted) <= 0.05 * who['_host_height']: continue
        move = (wanted - abs(gap)) * (1 if gap >= 0 else -1)
        turns.append((f'  // {mover["name"]} steps up to {still["name"]} for "{step[0]}"', f"[{mover['name']}, ['walk', 4, {round(move / mover['_unit'])}]]"))
        emitted[0] += 1
        mover['x'] = float(mover['x']) + move


def partner_code(code, entry, names, emitted):
    """Lượt RIÊNG ["scanCustomerQR", "@khach", …]: khách cho xem mã QR CÙNG LÚC (`showQR` về phía lễ tân, giữ lâu hơn tia quét một chút)."""
    scans = [step for step in entry.get('do', []) if isinstance(step, list) and len(step) > 1 and step[0] == 'scanCustomerQR' and isinstance(step[1], str) and step[1].startswith('@')]
    if not scans or 'say' in entry or not code.startswith('[') or len(entry.get('do', [])) != 1: return code
    other = names.get(scans[0][1][1:])
    if not other or other['_pet']: return code
    hold = scans[0][2].get('hold', HOLDS['scanCustomerQR'][2]) if len(scans[0]) > 2 and isinstance(scans[0][2], dict) else HOLDS['scanCustomerQR'][2]
    emitted[0] += 1
    return '{ together: [' + code + f", [{other['name']}, ['showQR', {names[entry['who']]['name']}, {{ hold: {min(6, hold + PAIR_EXTRA):g} }}]]] }}"


def plan(op, t0, duration):
    """Các lúc đo (tools/acting_check.py `desk58`) theo nhịp của rig, tính từ đầu bước `t0`."""
    r = lambda a: round(t0 + a, 2)
    who, name, hold, to = op['who'], op['name'], float(op.get('hold') or 1.0), op.get('target')
    if name == 'scanCustomerQR':
        beep = SCAN_AT + min(SCAN_BEEP, hold * 0.6)
        n = max(2, int((hold - 0.15) / 0.2))
        check = {'beam': [r(SCAN_AT + 0.1 + (hold - 0.2) * i / (n - 1)) for i in range(n)], 'beep': [r(beep + 0.15)]}
        times = [r(SCAN_AT + 0.1), r(beep + 0.15), r(SCAN_AT + hold + 0.3)]
        ask = [f'Is {who} aiming a hand-held scanner at a phone{" held out by " + to if to else ""}, a red scan line on its screen?',
               'Does a green "✓ Check-in" card pop up after the beep?']
        if to: ask.append(f'Does the phone of {to} show a QR code (a black-and-white square pattern)?')
    elif name == 'showQR':
        check = {'qr': [r(QR_UP + 0.1), r(QR_UP + hold - 0.1)]}
        times = [r(QR_UP + 0.1), r(QR_UP + hold * 0.5), r(QR_UP + hold - 0.1)]
        ask = [f'Is {who} holding out a phone whose screen shows a QR code (a black-and-white square pattern){" towards " + to if to else ""}?']
    elif name == 'answerDeskPhone':
        rings = int(op.get('rings') or 2)
        R1 = RING0 + rings * RING_BEAT
        at = R1 + 0.6
        check = {'ring': [r(RING0 + 0.05 + i * RING_BEAT) for i in range(rings)], 'ear': [r(at + 0.1), r(at + hold * 0.5), r(at + hold - 0.1)], 'back': [r(at + hold + 0.6)]}
        times = [r(RING0 + 0.1), r(at + hold * 0.5), r(at + hold + 0.6)]
        ask = [f'Is there a desk telephone on the counter beside {who}, ringing (shaking, ring marks around it)?',
               f'Is {who} holding the phone handset against the side of the head, ' + ('talking into it?' if op.get('talk') else 'listening?')]
    elif name == 'takeQueueNumber':
        check = {'kiosk': [r(0.5)], 'press': [r(0.82)], 'strip': [r(1.6)], 'ticket': [r(2.75), r(3.3)]}
        times = [r(0.82), r(1.6), r(2.9)]
        ask = [f'Is {who} pressing a red button on a ticket kiosk standing beside them?', f'Is {who} holding up a small paper queue ticket with the number {op.get("number", 12)} on it?']
    else:
        check = {'bag': [r(0.6)], 'sticker': [r(0.7)], 'label': [r(1.15), r(2.6)]}
        times = [r(0.7), r(1.2), r(2.2)]
        ask = [f'Is {who} holding a medicine bag up and sticking a white label on it with the other hand?', 'Is a label with writing stuck on the bag?']
    return {'times': times, 'ask': ask, 'check': dict(check, kind='desk58', name=name, who=who, target=to, times=times, number=op.get('number', 12))}
