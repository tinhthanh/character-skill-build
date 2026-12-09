"""Wave 54: the front desk and the software screen — showScreen (a tablet held up, the other index finger on the spot to look at), signForm (a
signature on a clipboard / tablet), printReceipt (a receipt comes out of a printer, is torn off and kept for "handOver") and vaccineCard (the
booklet opened, the finger on the next date).

ITEMS. Each action needs its item in hand; `give_items` adds it, PUT AWAY, from the start of the scene when the person has none (like
shop50b.give_goods): a tablet (with the "screen" of the step) in the hand towards the listener for "showScreen", a clipboard in the left hand for
"signForm", a receipt in the hand towards the customer for "printReceipt" (and a put-away receipt in a free hand of the customer, so a later
["handOver", "@cashier"]… ["handOver", "@khach"] is taken), a booklet for "vaccineCard". The rig takes a put-away item out and puts it back.

PRINTER. "printReceipt" in a 3D set prints from a `printer` cutout (createProp kind "printer"); `add_printer` puts one on the counter box nearest
the person when the set has none (like the pay stand of wave 39 A). Without a counter the rig draws a small printer of its own beside the person."""
from .util import fail, js
from .shop50b import _put_in_hand

ACTIONS = ('showScreen', 'signForm', 'printReceipt', 'vaccineCard')
SCREENS = ('record', 'calendar', 'xray', 'sign')                 # runtime/desk54-items.js `TABLET_SCREENS54`
ITEM_OPTIONS = {'screen', 'next', 'total'}                       # tuỳ chọn của món đồ cầm (holds): màn hình máy tính bảng, ngày hẹn, dòng tổng
OPTIONS = {'showScreen': {'hold', 'screen'}, 'signForm': {'hold'}, 'printReceipt': {'total'}, 'vaccineCard': {'hold', 'next', 'keep'}}
USAGE = {'showScreen': '["showScreen", "@<listener>" (or leave it out), { "hold": 2, "screen": "record" | "calendar" | "xray" | "sign" }]',
         'signForm': '["signForm", "@<person who gave the form>" (or leave it out), { "hold": 1.4 }]',
         'printReceipt': '["printReceipt", "@<customer>" (or leave it out), { "total": "350.000đ" }]',
         'vaccineCard': '["vaccineCard", "@<listener>" (or leave it out), { "hold": 2, "next": "15/12", "keep": false }]'}
HOLDS = {'showScreen': (0.5, 8), 'signForm': (0.6, 4), 'vaccineCard': (0.5, 8)}
ITEM_OF = {'showScreen': 'tablet', 'printReceipt': 'receipt', 'vaccineCard': 'vaccineCard'}
# Nhịp của rig (runtime/person/desk54.js): khoe — tay chỉ tới lúc 0,55 (sổ tiêm 0,8) + 0,45 → chạm lần đầu; ký — bút bắt đầu 0,75; in — giấy ra 0,3…1,45,
# xé 1,75, tờ hoá đơn trước ngực 2,05…2,55.
PRESENT_TOUCH, CARD_TOUCH, SIGN_START = 1.0, 1.25, 0.75
PRINT_FEED, PRINT_TEAR = (0.3, 1.45), 1.75


def parts(step, where):
    """["showScreen"] · ["showScreen", { … }] · ["showScreen", "@ai" | null, { … }] → (người, tuỳ chọn)."""
    name = step[0]
    if len(step) > 1 and isinstance(step[1], dict): other, options, extra = None, step[1], step[2:]
    else: other, options, extra = (step[1] if len(step) > 1 else None), (step[2] if len(step) > 2 else {}), step[3:]
    if extra or not isinstance(options, dict) or set(options) - OPTIONS[name] - {'side'} or not (other is None or (isinstance(other, str) and other.startswith('@'))):
        fail(f'{where}: "{name}" takes {USAGE[name]} — got {js(step)}')
    if 'hold' in options:
        lo, hi = HOLDS[name]
        if not (isinstance(options['hold'], (int, float)) and not isinstance(options['hold'], bool) and lo <= options['hold'] <= hi): fail(f'{where}: "{name}" hold must be {lo:g}…{hi:g} seconds — got {js(options["hold"])}')
    if 'screen' in options and options['screen'] not in SCREENS: fail(f'{where}: "showScreen" screen must be {", ".join(js(s) for s in SCREENS)} — got {js(options["screen"])}')
    if 'next' in options and not (isinstance(options['next'], str) and __import__('re').fullmatch(r'\d{1,2}/\d{1,2}', options['next'])): fail(f'{where}: "vaccineCard" next must be a short date such as "15/12" — got {js(options["next"])}')
    if 'keep' in options and not isinstance(options['keep'], bool): fail(f'{where}: "vaccineCard" keep must be true (the booklet stays in hand) or false (put away) — got {js(options["keep"])}')
    if 'total' in options and not (isinstance(options['total'], str) and options['total'].strip() and len(options['total']) <= 14): fail(f'{where}: "printReceipt" total must be a short text (up to 14 characters) such as "350.000đ" — got {js(options["total"])}')
    return other, options


def _kind(item):
    return item if isinstance(item, str) else (item or {}).get('kind')


def _held_kinds(who):
    held = who.get('holds')
    return [_kind(item) for item in (held.values() if isinstance(held, dict) else [held] if held else [])]


def give_items(who, cast, scene_turns):
    """Trước khi đọc "holds": người làm động tác đợt 54 có sẵn món đồ ĐANG CẤT ở tay sẽ dùng (ghi tay ấy vào bước). Cần từ hai món trở lên (máy tính
    bảng, sổ tiêm, tờ hoá đơn — lễ tân khoe lịch hẹn, đưa sổ, in hoá đơn): một BỘ QUẦY (`deskKit`, cả ba món trong một tay — runtime chọn món theo
    động tác). Khách được in hoá đơn có sẵn một tờ hoá đơn đang cất ở tay rảnh (để nhận khi thu ngân đưa)."""
    if who.get('species'): return
    name = who.get('name')
    spots = {c.get('name'): c for c in cast if isinstance(c, dict)}
    mine = []                                                       # (lượt, chỉ số bước, tên, người kia, tuỳ chọn)
    for t in scene_turns:
        if not (isinstance(t, dict) and isinstance(t.get('do'), list)): continue
        for n, step in enumerate(t['do']):
            head = step if isinstance(step, str) else step[0] if isinstance(step, list) and step else None
            if head not in ACTIONS: continue
            where = f'"{t.get("who")}" {head}'
            other, options = parts(list(step) if isinstance(step, list) else [step], where)
            if t.get('who') == name: mine.append((t, n, head, other, options, where))
            elif head == 'vaccineCard' and other == '@' + str(name) and 'vaccineCard' not in _held_kinds(who) and _handed_later(scene_turns, t, t.get('who'), name):
                # Sổ tiêm người kia sẽ đưa cho mình (["handOver", "@mình"] sau đó): một cuốn đang cất ở tay phía họ — để `take` nhận.
                held = who.get('holds')
                held = {} if held is None else ({'R': held} if isinstance(held, str) else held)
                giver = spots.get(t.get('who'))
                near = 'L' if giver and 'x' in giver and 'x' in who and float(giver['x']) < float(who['x']) else 'R'
                if len(held) < 2:
                    hand = _put_in_hand(who, near if near not in held else ('L' if near == 'R' else 'R'), 'vaccineCard', where)
                    if options.get('next'): who['holds'][hand] = {'kind': 'vaccineCard', 'next': options['next']}
            elif head == 'printReceipt' and other == '@' + str(name) and 'receipt' not in _held_kinds(who):
                # Tờ hoá đơn khách sẽ nhận: tay PHÍA người in (nhận bằng tay kia thì cánh tay vắt ngang bụng, không với tới).
                held = who.get('holds')
                held = {} if held is None else ({'R': held} if isinstance(held, str) else held)
                cashier = spots.get(t.get('who'))
                near = 'L' if cashier and 'x' in cashier and 'x' in who and float(cashier['x']) < float(who['x']) else 'R'
                if len(held) < 2: _put_in_hand(who, near if near not in held else ('L' if near == 'R' else 'R'), 'receipt', where)
    if not mine: return
    for t, n, head, other, options, where in mine:
        # Bìa kẹp để ký: tay phía KIA người đưa giấy — tay gần họ cầm bút (và còn rảnh để nhận / đưa đồ).
        giver = spots.get(other[1:]) if other else None
        away = 'R' if giver and 'x' in giver and 'x' in who and float(giver['x']) < float(who['x']) else 'L'
        if head == 'signForm' and not {'clipboard', 'tablet', 'deskKit'} & set(_held_kinds(who)): _put_in_hand(who, away, 'clipboard', where)
    wanted = [ITEM_OF[head] for _, _, head, _, options, _ in mine if head in ITEM_OF and 'side' not in options]
    have = set(_held_kinds(who))
    missing = [kind for kind in dict.fromkeys(wanted) if kind not in have and 'deskKit' not in have]
    if not missing: return
    t0, _, head0, other0, _, where0 = next(m for m in mine if m[2] in ITEM_OF)
    partner = spots.get(other0[1:]) if other0 else None
    toward = 1 if not partner or 'x' not in partner or 'x' not in who or float(partner['x']) >= float(who['x']) else -1
    merged = {key: options[key] for _, _, h, _, options, _ in mine for key in ('screen', 'next', 'total') if key in options}
    kind = 'deskKit' if len(set(wanted)) > 1 else missing[0]
    side = _put_in_hand(who, 'R' if toward > 0 else 'L', kind, where0)
    if merged: who['holds'][side] = dict({'kind': kind}, **{key: value for key, value in merged.items() if kind == 'deskKit' or key == {'tablet': 'screen', 'vaccineCard': 'next', 'receipt': 'total'}[kind]})
    for t, n, head, other, options, where in mine:
        if head in ITEM_OF and 'side' not in options and (kind == 'deskKit' or ITEM_OF[head] == kind):
            options['side'] = side
            t['do'][n] = [head, other, options]


def _handed_later(scene_turns, turn, giver, name):
    """Sau lượt `turn`, `giver` trao ["handOver", "@name"] món ấy không — trước khi họ làm một động tác đợt 54 khác (in hoá đơn: thứ trao là tờ hoá đơn)."""
    later = scene_turns[scene_turns.index(turn) + 1:] if turn in scene_turns else []
    for t in later:
        if not (isinstance(t, dict) and t.get('who') == giver and isinstance(t.get('do'), list)): continue
        for step in t['do']:
            head = step if isinstance(step, str) else step[0] if isinstance(step, list) and step else None
            if head in ACTIONS: return False
            if head == 'handOver' and isinstance(step, list) and len(step) > 1 and step[1] == '@' + str(name): return True
    return False


def take_side(giver, receiver):
    """`take` công cụ tự thêm cho người nhận (emit.py): người trao vừa in hoá đơn / đưa xem sổ tiêm (`_desk54_last`) mà người nhận có món ấy đang cất ở
    một tay — ghi rõ tay ấy (", 'L'"); `take` tự chọn thì lấy tay phải trước (bìa kẹp đang cất ở đó)."""
    kind = giver.get('_desk54_last')
    held, hidden = receiver.get('holds'), receiver.get('holdsHidden')
    if not kind or not isinstance(held, dict) or len(held) < 2: return ''
    hand = next((side for side, item in held.items() if _kind(item) == kind and (hidden is True or (isinstance(hidden, list) and side in hidden))), None)
    return f", {js(hand)}" if hand else ''


def add_printer(stage_set, names, script):
    """Bối cảnh 3D có người "printReceipt" mà chưa có máy in: đặt một cutout `printer` lên MẶT QUẦY (hộp tên "counter") gần người ấy nhất — phía trong
    của đầu quầy gần họ, sát mép sau (phía thu ngân). Không có quầy: rig tự vẽ máy in nhỏ."""
    if stage_set is None or any(item.get('kind') == 'printer' for item in stage_set.get('cutouts', [])): return
    printers = [turn.get('who') for entry in script for turn in (entry.get('together', []) if isinstance(entry, dict) and isinstance(entry.get('together'), list) else [entry])
                if isinstance(turn, dict) and isinstance(turn.get('do'), list) for step in turn['do'] if (step if isinstance(step, str) else step[0] if isinstance(step, list) and step else None) == 'printReceipt']
    if not printers or printers[0] not in names: return
    counters = [box for box in stage_set.get('boxes', []) if 'counter' in str(box.get('name', ''))]
    if not counters: return
    who = names[printers[0]]
    box = min(counters, key=lambda b: max(0, float(b['x']) - float(who['x']), float(who['x']) - float(b['x']) - float(b['width'])))
    # Máy in cạnh người in, về phía giữa quầy (tay xé vươn sang được), ở mép quầy PHÍA người in (đứng sau quầy: mép sau — như `steps.desk_counter`).
    x = min(max(float(who['x']) + (60 if float(who['x']) < float(box['x']) + float(box['width']) / 2 else -60), float(box['x']) + 40), float(box['x']) + float(box['width']) - 40)
    behind = float(who.get('z', -300)) < float(box['z']) - float(box['depth']) / 2
    z = float(box['z']) - float(box['depth']) + 34 if behind else float(box['z']) - 34
    stage_set.setdefault('cutouts', []).append({'kind': 'printer', 'name': 'printer', 'x': round(x), 'z': round(z), 'y': float(box['height'])})


def _printer(st, who):
    """Mã JS điểm khe máy in gần người `who` nhất (cutout `printer` của bối cảnh 3D), hay None."""
    person_default, stage_set = st.take('person_default', 'stage_set')
    if stage_set is None: return None
    found = [(n, c) for n, c in enumerate(stage_set.get('cutouts', [])) if c.get('kind') == 'printer']
    if not found: return None
    n, c = min(found, key=lambda it: abs(float(it[1]['x']) - float(who['x'])))
    unit = float(c.get('height', round(person_default * 0.74))) / 470
    return f"set.targetPoint({who['name']}, [{float(c['x']):g} + (cutout{n + 1}Prop.slot.x - 200) * {unit:.5f}, {float(c.get('y', 0)):g} + (458 - cutout{n + 1}Prop.slot.y) * {unit:.5f}, {float(c['z']):g}])"


def step_code(st, step, where, actor):
    """[tên đợt 54, …] → JS; ghi một phép đo cho moments.json (tools/acting_check.py `desk54`)."""
    from .steps import desk_counter
    names = st.names
    if actor not in names or names[actor]['_pet']: fail(f'{where}: "{step[0]}" is done by a person, not a pet')
    step = list(step) if isinstance(step, list) else [step]
    name, who = step[0], names[actor]
    other, options = parts(step, where)
    if other is not None:
        if other[1:] not in names: fail(f'{where}: "{other}" refers to a character that is not in the scene')
        if names[other[1:]]['_pet']: fail(f'{where}: "{name}" is for a person — "{other[1:]}" is a pet' + (' (show the pet\'s owner)' if name != 'printReceipt' else ''))
        if other[1:] == actor: fail(f'{where}: "{name}" — "{other}" is the same character; leave it out')
    if name in ('printReceipt', 'signForm') and who.get('seated'): fail(f'{where}: "{actor}" is seated — "{name}" is done standing ("standUp" first)' if name == 'printReceipt' else f'{where}: "{actor}" is seated — sign standing ("standUp" first)')
    rig = {key: options[key] for key in ('hold', 'next', 'total', 'side', 'keep') if key in options}
    if name == 'printReceipt':
        printer = _printer(st, who)
        counter = desk_counter(st, who)
        extra = ', '.join(([f"printer: {printer}"] if printer else []) + ([f"top: {counter[1][1]}"] if counter and not printer else []) + [f"{key}: {js(value)}" for key, value in rig.items()])
        code = f"['printReceipt', {other[1:] if other else 'null'}, {{ {extra} }}]"
    else:
        code = f"[{js(name)}, {other[1:] if other else 'null'}, {js(rig)}]"
    if name in ('printReceipt', 'vaccineCard'): who['_desk54_last'] = ITEM_OF[name]          # `take_side`: món người này sẽ trao
    st.gear_ops.append({'turn': st.emitted[0], 'kind': 'desk54', 'name': name, 'who': actor, 'target': other[1:] if other else None,
                        'hold': float(options.get('hold', {'signForm': 1.4}.get(name, 2.0)))})
    return code


def plan(op, t0, duration):
    """Các lúc đo (tools/acting_check.py `desk54`) theo nhịp của rig, tính từ đầu bước `t0`."""
    r = lambda a: round(t0 + a, 2)
    who, name, hold, to = op['who'], op['name'], op.get('hold', 2.0), op.get('target')
    if name in ('showScreen', 'vaccineCard'):
        T1 = CARD_TOUCH if name == 'vaccineCard' else PRESENT_TOUCH
        T2 = T1 + max(0.55, hold * 0.5)
        check = {'point': [r(T1 + 0.05), r(T1 + (T2 - T1) * 0.5), r(T2 + 0.05)], 'shown': [r(T1 - 0.2), r(T2)]}
        times = [r(T1 - 0.2), r(T1 + (T2 - T1) * 0.5), r(T2 + 0.3)]
        ask = ([f'Is {who} holding a tablet up in front of the chest, its screen readable, and pointing at a spot on it with the other hand?'] if name == 'showScreen'
               else [f'Is {who} holding an open vaccination booklet up and pointing at a highlighted line with the other hand?'])
        if to: ask.append(f'Is {who} turned towards {to}, as if explaining?')
    elif name == 'signForm':
        check = {'pen': [r(SIGN_START + hold * f) for f in (0.15, 0.5, 0.85)], 'signed': [r(SIGN_START + hold + 0.4)]}          # còn trong tay (bìa đang cất thì cất lại sau đó)
        times = [r(SIGN_START + hold * 0.3), r(SIGN_START + hold * 0.7), r(SIGN_START + hold + 0.5)]
        ask = [f'Is {who} holding a clipboard (or a tablet) and signing it with a pen in the other hand?', 'Is a handwritten signature visible on the paper?']
    else:
        check = {'feed': [r(PRINT_FEED[0] + 0.6), r(PRINT_FEED[1] - 0.05)], 'grab': [r(PRINT_TEAR - 0.05)], 'held': [r(PRINT_TEAR + 0.5), r(duration - 0.05)]}
        times = [r(PRINT_FEED[1] - 0.05), r(PRINT_TEAR - 0.05), r(PRINT_TEAR + 0.7)]
        ask = [f'Does a paper receipt come out of a small printer on the counter beside {who}?', f'Does {who} tear the receipt off and hold it up?']
    return {'times': times, 'ask': ask, 'check': dict(check, kind='desk54', name=name, who=who, target=to, times=times)}
