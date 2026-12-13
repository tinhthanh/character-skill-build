"""Wave 77 — an X-ray: position the pet on its side on the table (`xrayPosition`).

    ["xrayPosition", "@cho", { "hold": 2.4 }]   the pet lies on its side, one hand holds its front paw and the other its hind paw, the legs stretched
                                                out; held still `hold` seconds (1.5…6) — a short flash on the pet half way (the picture is taken) — then
                                                let go, the pet gets up, a stroke on its back

Hands-on care (HANDS_ON_CARE, like `useUltrasound`): the person goes to the head end of the pet, the pet reads the person's channels. In a 3D set
the pet must be up on a table ("on"). The film itself is the X-ray viewer of wave 35 (`["showXray", "@film"]` — combo "xrayVisit").

Medical guardrail: nothing here writes text on screen — the flash is a generic glow."""
from .util import fail, js

CARE_77 = ('xrayPosition',)
HOLD = {'xrayPosition': (1.5, 6, 2.4)}          # (ít nhất, nhiều nhất, mặc định) — runtime/person/xray77.js
OPTIONS = {'xrayPosition': {'hold'}}
GAP = {'xrayPosition': 0.0}                    # đứng cách ĐẦU con vật bấy nhiêu chiều cao người (như đợt 73)
REACH = {'xrayPosition': 'body'}
USAGE = '["xrayPosition", "@pet", { "hold": 2.4 }]'
# Nhịp của rig (runtime/person/xray77.js XRAY77), giây từ đầu bước.
READY, FLASH, LET_GO = 1.1, 0.5, 0.35


def care_code(st, step, where, actor):
    """["xrayPosition", "@pet", {…}] → JS (đích: giữa mặt con vật, như các động tác đợt 73)."""
    names, stage_set = st.names, st.stage_set
    name = step[0]
    rest = list(step[2:])
    options = rest.pop(0) if rest and isinstance(rest[0], dict) else {}
    if rest or not isinstance(options, dict) or set(options) - OPTIONS[name]: fail(f'{where}: "{name}" takes {USAGE} — got {js(step)}')
    if 'hold' in options:
        lo, hi, _ = HOLD[name]
        if not (isinstance(options['hold'], (int, float)) and not isinstance(options['hold'], bool) and lo <= options['hold'] <= hi): fail(f'{where}: "{name}" hold must be {lo:g}…{hi:g} seconds — got {js(options["hold"])}')
    pet = step[1][1:]
    other = names[pet]
    if stage_set is not None and not other.get('on'):
        fail(f'{where}: "xrayPosition" lays the pet on its side on a table — "{pet}" stands on the floor: give it "on": "table" (or carry it up first)')
    if stage_set is not None and abs(float(other.get('z', -300)) - float(names[actor].get('z', -300))) > 15:
        st.reach_notes.append(f'{where}: "{actor}" {name} "{pet}" from z {float(names[actor].get("z", -300)):g}, "{pet}" is at z {float(other.get("z", -300)):g} — the hands reach its paws only in the same plane: give them the same z')
    walked = (float(other['x']) - float(other['_x0'])) / other['_unit'] if other.get('_unit') and other.get('_x0') is not None else 0
    at = f", {{ at: {round(walked, 1):g} }}" if abs(walked) > 0.5 else ''
    aim = f"set.target({actor}, {pet}, 'head'{at})" if stage_set is not None else pet
    return '[' + ', '.join([js(name), aim] + ([js(options)] if options else [])) + ']'


def care_plan(op, t0):
    """Các lúc đo (tools/acting_check.py `xray77`), tính từ đầu bước `t0` theo nhịp của rig."""
    who, pet = op['who'], op['target']
    hold = float(op.get('hold') or HOLD['xrayPosition'][2])
    r = lambda a: round(t0 + a, 2)
    E = READY + hold
    shot = READY + hold * FLASH
    held = [r(READY + 0.45 + 0.3 * n) for n in range(int((hold - 0.55) / 0.3) + 1)]
    times = [r(READY + 0.45), r(shot + 0.03), r(E - 0.1)]
    check = {'held': held, 'flash': [r(shot + 0.08)], 'dark': [r(READY + 0.45), r(E - 0.1)], 'after': [r(E + 1.6)]}
    ask = [f'Is the animal ({pet}) lying on its side on the table while {who} holds its front paw and its hind paw, legs stretched out?',
           'Is there a short bright flash on the animal (the X-ray picture being taken)?']
    looks = times[:1]
    gaze = [{'times': looks, 'aim': 'pet', 'on': pet, 'what': f'{pet} (xrayPosition)'}]
    return {'times': times, 'gaze': gaze, 'check': dict(check, look=looks, kind='xray77', name='xrayPosition', who=who, target=pet, times=times, hold=hold), 'ask': ask}
