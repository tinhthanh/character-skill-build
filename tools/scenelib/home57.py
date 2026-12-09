"""Wave 57 — looking after a pet at home, and the symptoms owners film.

People:
    ["playWand", "@meo", { "hold": 2 }]       a feather wand danced in front of the pet's face; it bats at it with a front paw (any pet; cats love it)
    ["scoopLitter", { "times": 2 }]           squat by a litter tray (drawn by the person), scoop clumps out, sift, tip them into a bag
    ["pickUpPoop"]                            a bag over the hand, squat, grab the poop on the floor (drawn by the person), stand, tie the bag
Pets:
    ["vomit", 2]          dog, cat: retches `times` (1…4), then a puddle on the floor in front of the mouth; licks its lips, tired
    ["refuseFood", 1.6]   dog, cat, rabbit: sniffs the bowl (a "bowl" prop in front, as for "eat") and turns away, sits down sad
    ["useLitter", 1.6]    cat: a litter tray round its paws, squats `hold` seconds, then scratches the litter over
    ["waitAtDoor", 2.4]   dog, cat: sits facing the door, ears up, tail sweeping, perks up at a sound

"playWand" is hands-on care (HANDS_ON_CARE, like "sprayPerfume"): the person goes to the head end of the pet, the pet reads the person's channels.
The other two are done alone; their check is `home57` in tools/acting_check.py, like the pet actions (`c57` of set3d careProbe)."""
from .util import fail, js

WAND = ('playWand',)
SOLO = ('scoopLitter', 'pickUpPoop')
PETS = ('vomit', 'refuseFood', 'useLitter', 'waitAtDoor')
HOLD = {'playWand': (1, 6, 2)}                 # (ít nhất, nhiều nhất, mặc định) — runtime/person/home57.js
OPTIONS = {'playWand': {'hold'}}
GAP = {'playWand': 0.4}                       # đứng cách ĐẦU con vật bấy nhiêu chiều cao người: cần câu dài, tay không cần với tới
REACH = {'playWand': 'face'}
SOLO_USAGE = {'scoopLitter': '["scoopLitter", { "times": 2 }]  (1…4 scoops)', 'pickUpPoop': '["pickUpPoop"]'}
PET_ASK = {'vomit': 'Is the animal vomiting — neck stretched, head low, mouth wide open, a puddle on the floor in front of its mouth?',
           'refuseFood': 'Does the animal sniff its food bowl and then turn its head away from it, ears down, looking sad?',
           'useLitter': 'Is the cat squatting in a litter tray, tail up — then scratching the litter with its front paws?',
           'waitAtDoor': 'Is the animal sitting still, ears up, looking ahead as if waiting at the door for someone?'}
PET_FILLS = {'vomit': 0.8, 'refuseFood': 0.8, 'useLitter': 0.8, 'waitAtDoor': 0.75}
# Nhịp của rig (giây từ đầu bước) — runtime/pet/home57.js, runtime/person/home57.js.
VOMIT_BEAT = 0.55
WAND_D0, WAND_PER = 0.6, 0.4
SCOOP_ROUND = 1.5


def _num(value, lo, hi, default):
    return float(value) if isinstance(value, (int, float)) and not isinstance(value, bool) and lo <= value <= hi else default


def care_code(st, step, where, actor):
    """["playWand", "@pet", { "hold": 2 }] → JS (đích: giữa mặt con vật, như đợt 56)."""
    names, stage_set = st.names, st.stage_set
    name = step[0]
    rest = list(step[2:])
    options = rest.pop(0) if rest and isinstance(rest[0], dict) else {}
    if rest or not isinstance(options, dict) or set(options) - OPTIONS[name]: fail(f'{where}: "{name}" takes ["{name}", "@pet", {{ "hold": 2 }}] — got {js(step)}')
    if 'hold' in options:
        lo, hi, _ = HOLD[name]
        if not (isinstance(options['hold'], (int, float)) and not isinstance(options['hold'], bool) and lo <= options['hold'] <= hi): fail(f'{where}: "{name}" hold must be {lo:g}…{hi:g} seconds — got {js(options["hold"])}')
    pet = step[1][1:]
    other = names[pet]
    if stage_set is not None and abs(float(other.get('z', -300)) - float(names[actor].get('z', -300))) > 15:
        st.reach_notes.append(f'{where}: "{actor}" {name} "{pet}" from z {float(names[actor].get("z", -300)):g}, "{pet}" is at z {float(other.get("z", -300)):g} — the wand reaches it only in the same plane: give them the same z')
    walked = (float(other['x']) - float(other['_x0'])) / other['_unit'] if other.get('_unit') and other.get('_x0') is not None else 0
    at = f", {{ at: {round(walked, 1):g} }}" if abs(walked) > 0.5 else ''
    aim = f"set.target({actor}, {pet}, 'head'{at})" if stage_set is not None else pet
    return '[' + ', '.join([js(name), aim] + ([js(options)] if options else [])) + ']'


def care_plan(op, t0):
    """Các lúc đo (tools/acting_check.py `home57`) của `playWand`, tính từ đầu bước `t0` theo nhịp của rig."""
    who, pet = op['who'], op['target']
    r = lambda a: round(t0 + a, 2)
    hold = float(op.get('hold') or HOLD['playWand'][2])
    n = max(3, round(hold / WAND_PER))
    feather = [r(WAND_D0 + i * WAND_PER + WAND_PER * 0.85) for i in range(n)]
    lows = [r(WAND_D0 + i * WAND_PER + WAND_PER * 0.35 + 0.13) for i in range(n) if [-10, 4, 10, -6, 12, -12][i % 6] > 0]
    times = [feather[0], feather[len(feather) // 2], feather[-1]]
    check = {'feather': feather, 'swipe': lows, 'rest': [r(0.1)]}
    gaze = [{'times': times[:2], 'aim': 'pet', 'on': pet, 'what': f'{pet} (playWand)'}]
    ask = [f'Is {who} dangling a feather wand in front of the face of {pet}?', f'Does {pet} bat at the feather with a front paw?']
    return {'times': times, 'gaze': gaze, 'check': dict(check, kind='home57', name='playWand', who=who, target=pet, times=times, gadget=71), 'ask': ask}


def solo_code(st, step, where, actor):
    """["scoopLitter", { "times": 2 }] · ["pickUpPoop"] → JS; ghi một phép đo cho moments.json (tools/acting_check.py `home57`)."""
    names = st.names
    if actor not in names or names[actor]['_pet']: fail(f'{where}: "{step if isinstance(step, str) else step[0]}" is done by a person, not a pet')
    step = list(step) if isinstance(step, list) else [step]
    name = step[0]
    options = step[1] if len(step) > 1 else {}
    if len(step) > 2 or not isinstance(options, dict) or set(options) - ({'times'} if name == 'scoopLitter' else set()):
        fail(f'{where}: "{name}" takes {SOLO_USAGE[name]} — got {js(step)}')
    if 'times' in options and not (isinstance(options['times'], int) and not isinstance(options['times'], bool) and 1 <= options['times'] <= 4):
        fail(f'{where}: "scoopLitter" times must be a whole number 1…4 — got {js(options["times"])}')
    who = names[actor]
    if who.get('seated'): fail(f'{where}: "{actor}" is seated — "{name}" is done from standing ("standUp" first)')
    st.gear_ops.append({'turn': st.emitted[0], 'kind': 'home57', 'name': name, 'who': actor, 'target': None, 'times': int(options.get('times', 2))})
    return f"[{js(name)}" + (f", {js(options)}" if name == 'scoopLitter' else '') + ']'


def solo_plan(op, t0, duration):
    """Các lúc đo (tools/acting_check.py `home57`) của xúc cát / nhặt phân, tính từ đầu bước `t0`."""
    r = lambda a: round(t0 + a, 2)
    who, name = op['who'], op['name']
    if name == 'scoopLitter':
        n = int(op.get('times') or 2)
        dig = [r(1.0 + i * SCOOP_ROUND + 0.4) for i in range(n)]
        clump = [r(1.0 + i * SCOOP_ROUND + 0.9) for i in range(n)]
        check = {'tray': [r(0.5), r(1.0 + n * SCOOP_ROUND - 0.1)], 'dig': dig, 'clump': clump, 'bagged': [r(1.0 + n * SCOOP_ROUND - 0.1)], 'gadget': 72}
        times = [dig[0], clump[0], r(1.0 + n * SCOOP_ROUND - 0.1)]
        ask = [f'Is {who} squatting by a cat litter tray, scooping the litter with a small scoop?', f'Does {who} tip a clump from the scoop into a bag held in the other hand?']
    else:
        check = {'poop': [r(0.3), r(0.95)], 'grab': [r(1.02)], 'gone': [r(1.3), r(2.5)], 'knot': [r(2.45), r(3.0)], 'gadget': 73}
        times = [r(1.02), r(1.6), r(2.45)]
        ask = [f'Does {who} squat and pick up dog poop from the floor with a plastic bag over the hand?', f'Does {who} then tie the bag closed?']
    return {'times': times, 'ask': ask, 'check': dict(check, kind='home57', name=name, who=who, target=None, times=times)}


def pet_plan(name, num, t0, t1):
    """Các lúc đo của bốn động tác thú (đợt 57) — thêm vào phép đo `petAct` (acting_check `check_home57_pet`)."""
    r = lambda a: round(t0 + (0.32 if name in ('vomit', 'refuseFood', 'useLitter') else 0) + a, 2)          # rig: đứng dậy / đợi 0,32 s trước (`_even57`)
    if name == 'vomit':
        n = int(_num(num, 1, 4, 2))
        heave = [r(0.35 + i * VOMIT_BEAT + VOMIT_BEAT * 0.6) for i in range(n)]
        out = 0.35 + n * VOMIT_BEAT
        return {'heave': heave, 'pool': [r(out + 0.6), r(out + 1.5)], 'before': [round(t0 + 0.05, 2)]}
    if name == 'refuseFood':
        return {'sniff': [r(0.55)], 'away': [r(1.55), r(2.1)]}
    if name == 'useLitter':
        h = _num(num, 0.8, 6, 1.6)
        return {'tray': [r(0.5), r(0.7 + h)], 'squat': [r(0.75), r(0.7 + h * 0.8)], 'sand': [r(1.15 + h), r(1.5 + h)]}
    if name == 'waitAtDoor':
        return {'sitting': [r(0.6), round((t0 + t1) / 2, 2), round(t1 - 0.6, 2)]}
    return {}
