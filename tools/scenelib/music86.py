"""Wave 86 — playing music: a person plays the guitar, a pet plays a toy piano.

    ["playGuitar", { "bars": 2, "bpm": 120 }]   a person (standing) holds an acoustic guitar across the belly, one hand on the neck, the other
                                                strumming over the sound hole — down on every beat, up between beats; the head nods, notes float
    ["playPiano", { "bars": 2, "bpm": 120 }]    a cat, dog or rabbit sits behind a toy keyboard on the floor (drawn by the pet) and taps the keys
                                                with its front paws in turn, one key on every beat — the key lights up; notes float around the head

`bars` 1…8 (4 beats each, default 2), `bpm` 60…180 (default 120). Both play on the beat times of a dance (beat n at 0.25 + n × 60 / bpm from
the start of the step), so a guitar, a piano and a dancing pet in one "together" turn keep in time. Their check is `music86` in
tools/acting_check.py (`c86` of set3d careProbe)."""
from .util import fail, js

PERSON = ('playGuitar',)
PETS = ('playPiano',)
STEPS = PERSON + PETS
LEAD = 0.25            # runtime/person/music86.js, runtime/pet/music86.js LEAD86
ASK = {'playGuitar': 'Is {who} playing an acoustic guitar — held across the body, one hand on the neck, the other strumming over the sound hole?',
       'playPiano': 'Is {who} playing a toy piano keyboard on the floor with its front paws, a key lighting up, music notes around its head?'}


def code(st, step, where, actor):
    """["playGuitar" | "playPiano", { "bars": 2, "bpm": 120 }] → JS; ghi một phép đo cho moments.json (tools/acting_check.py `music86`)."""
    names = st.names
    name = step if isinstance(step, str) else step[0]
    pet = bool(names[actor]['_pet'])
    if name == 'playGuitar' and pet: fail(f'{where}: "playGuitar" is a person\'s action — a pet plays the piano ("playPiano")')
    if name == 'playPiano' and not pet: fail(f'{where}: "playPiano" is a pet\'s action (a cat, dog or rabbit at a toy keyboard) — a person plays the guitar ("playGuitar")')
    step = list(step) if isinstance(step, list) else [step]
    usage = f'["{name}", {{ "bars": 1…8, "bpm": 60…180 }}]'
    if len(step) > 2 or (len(step) == 2 and not isinstance(step[1], dict)): fail(f'{where}: "{name}" takes {usage} — got {js(step)}')
    options = step[1] if len(step) == 2 else {}
    if set(options) - {'bars', 'bpm'}: fail(f'{where}: "{name}" takes {usage} — got {js(step)}')
    bars, bpm = options.get('bars', 2), options.get('bpm', 120)
    if not (isinstance(bars, int) and not isinstance(bars, bool) and 1 <= bars <= 8): fail(f'{where}: "{name}" bars is a whole number 1…8 — got {js(bars)}')
    if not (isinstance(bpm, (int, float)) and not isinstance(bpm, bool) and 60 <= bpm <= 180): fail(f'{where}: "{name}" bpm is 60…180 — got {js(bpm)}')
    if not pet and names[actor].get('seated'): fail(f'{where}: "{actor}" is seated — "playGuitar" is played standing ("standUp" first)')
    st.gear_ops.append({'turn': st.emitted[0], 'kind': 'music86', 'name': name, 'who': actor, 'target': None, 'pet': pet, 'bars': bars, 'bpm': float(bpm)})
    return f"[{js(name)}" + (f", {js(options)}" if options else '') + ']'


def plan(op, t0, duration):
    """Các lúc đo, tính từ đầu bước `t0` theo phách của rig: đúng phách (gẩy xuống / chân đập phím), giữa hai phách (tay gẩy lên / chân nhấc),
    nốt nhạc, sau bước."""
    B = 60 / float(op['bpm']); total = int(op['bars']) * 4
    beat = lambda n: LEAD + n * B
    r = lambda a: round(t0 + a, 2)
    hits = [r(beat(n) + 0.03) for n in range(total)]
    pairs = [[r(beat(n) + 0.03), r(beat(n) + B * 0.62)] for n in range(min(total, 8))] if op['name'] == 'playGuitar' else \
            [[r(beat(n) + 0.03), r(beat(n + 1) - min(0.16, B * 0.35) * 0.4 - 0.06)] for n in range(min(total - 1, 8))]
    notes = [r(beat(1)), r(beat(total // 2)), r(beat(total - 1))]
    times = [r(beat(1) + 0.03), r(beat(total // 2) + 0.03), r(beat(total - 1) + 0.03)]
    check = {'kind': 'music86', 'name': op['name'], 'who': op['who'], 'target': None, 'times': times, 'hits': hits, 'pairs': pairs, 'swing': [t for p in pairs for t in p],
             'notes': notes, 'after': [r(duration - 0.03)], 'pet': op.get('pet'), 'beats': total}
    return {'times': times, 'ask': [ASK[op['name']].format(who=op['who'])], 'check': check}
