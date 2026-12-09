"""Wave 56 — the spa finish and the accessories: a ribbon bow on the head (`tieBow`), pet perfume (`sprayPerfume`), a bandana round the neck
(`putOnBandana`), a harness (`putOnHarness`), a little shirt (`dressPet`).

    ["tieBow", "@cho", { "color": "pink" }]          a bow set on the head between the ears; it stays on (dogs, cats, rabbits)
    ["sprayPerfume", "@cho", { "hold": 1.2 }]        three puffs of mist on its back; it squints, sneezes, the coat sparkles a moment
    ["putOnBandana", "@cho", { "color": "red" }]     a triangle bandana tied round the neck; it stays on (dogs, cats)
    ["putOnHarness", "@cho", { "color": "blue" }]    over the head, strap over the back, clipped under the chest; it stays on (dogs, cats)
    ["dressPet", "@cho", { "color": "yellow" }]      a little shirt over the head, pulled along the back, a paw through the sleeve (dogs, cats)

Colours: "pink", "red", "blue", "yellow", "green", "purple". A pet can also start with them: "wears": ["bow", "bandana", "harness", "shirt"].
All five are hands-on care (HANDS_ON_CARE, like `eyeDrops`): the person goes to the head end of the pet, the pet reads the person's channels."""
from .util import fail, js

SPA_56 = ('tieBow', 'sprayPerfume', 'putOnBandana', 'putOnHarness', 'dressPet')
COLORS = ('pink', 'red', 'blue', 'yellow', 'green', 'purple')
DEFAULT_COLOR = {'tieBow': 'pink', 'putOnBandana': 'red', 'putOnHarness': 'blue', 'dressPet': 'yellow'}
KIND = {'tieBow': 'bow', 'putOnBandana': 'bandana', 'putOnHarness': 'harness', 'dressPet': 'shirt'}
HOLD = {'sprayPerfume': (0.6, 3, 1.2)}                 # (ít nhất, nhiều nhất, mặc định) — runtime/person/spa56.js
OPTIONS = {'tieBow': {'color'}, 'sprayPerfume': {'hold'}, 'putOnBandana': {'color'}, 'putOnHarness': {'color'}, 'dressPet': {'color'}}
GAP = {'tieBow': 0.17, 'sprayPerfume': 0.15, 'putOnBandana': 0.17, 'putOnHarness': 0.15, 'dressPet': 0.15}      # đứng cách ĐẦU con vật bấy nhiêu chiều cao người
REACH = {'tieBow': 'face', 'sprayPerfume': 'body', 'putOnBandana': 'face', 'putOnHarness': 'body', 'dressPet': 'body'}
USAGE = {name: f'["{name}", "@pet", {{ "color": "{DEFAULT_COLOR[name]}" }}]' for name in DEFAULT_COLOR}
USAGE['sprayPerfume'] = '["sprayPerfume", "@pet", { "hold": 1.2 }]'
TOOL = {'tieBow': 66, 'sprayPerfume': 67, 'putOnBandana': 68, 'putOnHarness': 69, 'dressPet': 70}
NO_RABBIT = ('putOnBandana', 'putOnHarness', 'dressPet')
# Nhịp của rig (runtime/person/spa56.js), giây từ đầu bước: lúc món đồ chuyển sang con vật, lúc đeo xong.
ON = {'tieBow': 1.62, 'putOnBandana': 1.08, 'putOnHarness': 1.17, 'dressPet': 1.17}
DONE = {'tieBow': 1.62, 'putOnBandana': 1.65, 'putOnHarness': 1.87, 'dressPet': 1.95}
SPRAY_D0, SPRAY_PER = 0.75, 0.4


def _options(name, step, where):
    rest = list(step[2:])
    options = rest.pop(0) if rest and isinstance(rest[0], dict) else {}
    if rest or not isinstance(options, dict) or set(options) - OPTIONS[name]: fail(f'{where}: "{name}" takes {USAGE[name]} — got {js(step)}')
    if 'hold' in options:
        lo, hi, _ = HOLD[name]
        if not (isinstance(options['hold'], (int, float)) and not isinstance(options['hold'], bool) and lo <= options['hold'] <= hi): fail(f'{where}: "{name}" hold must be {lo:g}…{hi:g} seconds — got {js(options["hold"])}')
    if 'color' in options and options['color'] not in COLORS: fail(f'{where}: "{name}" color must be one of {", ".join(js(c) for c in COLORS)} — got {js(options["color"])}')
    return options


def care_code(st, step, where, actor):
    """["tieBow" | "sprayPerfume" | "putOnBandana" | "putOnHarness" | "dressPet", "@pet", {…}] → JS (đích: giữa mặt con vật, như đợt 38 A)."""
    names, stage_set = st.names, st.stage_set
    name = step[0]
    options = _options(name, step, where)
    pet = step[1][1:]
    other = names[pet]
    if name in NO_RABBIT and str(other.get('species', '')) == 'rabbit': fail(f'{where}: "{name}" — "{pet}" is a rabbit; {KIND[name]}s are for dogs and cats')
    # Một người — một con cho mỗi món (như `putCone`): món ấy của người này đã ở trên con khác.
    dressed = st.__dict__.setdefault('_dressed56', {})
    if name in KIND:
        had = dressed.get((actor, name))
        if had and had != pet: fail(f'{where}: "{actor}" already did "{name}" on "{had}" — one pet per person for each accessory (let another person do "{pet}")')
        dressed[(actor, name)] = pet
    if stage_set is not None and abs(float(other.get('z', -300)) - float(names[actor].get('z', -300))) > 15:
        st.reach_notes.append(f'{where}: "{actor}" {name} "{pet}" from z {float(names[actor].get("z", -300)):g}, "{pet}" is at z {float(other.get("z", -300)):g} — the hands reach it only in the same plane: give them the same z')
    walked = (float(other['x']) - float(other['_x0'])) / other['_unit'] if other.get('_unit') and other.get('_x0') is not None else 0
    at = f", {{ at: {round(walked, 1):g} }}" if abs(walked) > 0.5 else ''
    aim = f"set.target({actor}, {pet}, 'head'{at})" if stage_set is not None else pet
    return '[' + ', '.join([js(name), aim] + ([js(options)] if options else [])) + ']'


def care_plan(op, t0):
    """Các lúc đo (tools/acting_check.py `spa56`) của năm động tác, tính từ đầu bước `t0` theo nhịp của rig."""
    kind, who, pet = op['kind'], op['who'], op['target']
    r = lambda a: round(t0 + a, 2)
    every = lambda a, b, d=0.15: [r(a + d * n) for n in range(int(round((b - a) / d)) + 1)]
    color = op.get('color') or DEFAULT_COLOR.get(kind)
    if kind == 'sprayPerfume':
        hold = float(op.get('hold') or HOLD[kind][2])
        per = max(SPRAY_PER, hold / 3)
        mist = [r(SPRAY_D0 + i * per + 0.28) for i in range(3)]
        end = SPRAY_D0 + 3 * per + 0.15
        times = [mist[0], r(end + 0.5), r(end + 0.9)]
        check = {'tool': mist, 'mist': mist, 'fresh': [r(end + 0.5), r(end + 0.9)]}
        ask = [f'Is {who} spraying a small perfume bottle at the back of the animal ({pet}), a puff of white mist coming out?', f'Is the coat of {pet} sparkling afterwards?']
    else:
        on, done, item = ON[kind], DONE[kind], KIND[kind]
        times = [r(on - 0.25), r(done + 0.35), r(done + 0.8)]
        check = {'tool': [r(on - 0.25)], 'worn': [r(done + 0.35), r(done + 1.5)], 'item': item, 'color': color}
        where = {'bow': 'on top of its head', 'bandana': 'round its neck', 'harness': 'round its chest', 'shirt': 'on its body'}[item]
        ask = [f'Does the animal ({pet}) now wear a {color} {item} {where}?']
    gaze = [{'times': times[:2], 'aim': 'pet', 'on': pet, 'what': f'{pet} ({kind})'}]
    return {'times': times, 'gaze': gaze, 'check': dict(check, kind='spa56', name=kind, who=who, target=pet, times=times, gadget=TOOL[kind]), 'ask': ask}
