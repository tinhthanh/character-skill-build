"""Wave 153: adults' knees on the floor when they kneel (the street demo of wave 152 — acting_check "anh kneels to hold out a hand —
knees on the floor": his knee 7 % of his height above the pavement).

runtime/person/shared.js `KNEEL_SHIN` 0.55 → 0.8: the shin, pointed at the viewer when kneeling, is drawn shorter by this much and the
hips come down by just as much (`_lowered`, `_lowerBy`) — at 0.55 an adult's knee floated above the floor.
The deeper kneel showed two more things:
  · runtime/person/pairs.js `highFive`: the SEATED one (mum on the sofa) gives the high five sitting — reckoned as standing, `lowFor`
    had her kneel down off the sofa;
  · a person kneeling down to pat a little girl's shoulder (exam38) now ends lower, and her look back went to where his head was
    STANDING (she craned up 48°). `patShoulder`'s pose is worked out by `_patPlan` and `rig.patLow(other)` tells how far he goes down;
    `set.target(…, { patLow: true })` (tools/scenelib/emit.py, the partner of a pat on the shoulder) looks at his lowered head.

Two parts: the street demo — the kneel row passes (still open, `KNOWN`: the close shot of the dog licking his hand cuts him at the left
edge); exam38 — the girl's look back passes and the page asks for `patLow`."""
from .common import *
from .w152 import STREET152

KNOWN = ('people inside the frame',)

EXAM153 = {'id': 'exam153', 'camera': 'auto', 'set': {'preset': 'exam'}, 'characters': [
    {'name': 'nurse', 'id': 'nurse', 'x': -150, 'z': -560, 'holds': 'bag', 'faces': 'owner'}, {'name': 'owner', 'id': 'manager', 'x': 260, 'z': -580, 'faces': 'nurse'},
    {'name': 'girl', 'id': 'girl', 'x': 650, 'z': -580, 'height': 420, 'faces': 'owner'}],
    'script': [{'who': 'nurse', 'do': [['whisper', '@owner']]}, {'who': 'owner', 'say': 'Really? She is all better?', 'mood': 'surprised', 'dur': 1.8},
               {'who': 'owner', 'do': [['hug', '@nurse']]}, {'who': 'nurse', 'do': [['handOverBag', '@owner']]},
               {'who': 'nurse', 'say': 'Twice a day, after meals.', 'dur': 1.8, 'exit': 'left'}, {'who': 'owner', 'do': [['patShoulder', '@girl']]},
               {'who': 'owner', 'do': [['highFive', '@girl']]}, {'who': 'girl', 'do': [['whisper', '@owner']]}]}


def _acted(folder, part, problems):
    acted = subprocess.run([sys.executable, os.path.join(HERE, 'acting_check.py'), folder], capture_output=True, text=True)
    if 'acting_check:' not in acted.stdout: problems.append(f'{part}: acting_check did not run — {acted.stderr.strip()[-600:]}'); return None
    return acted.stdout.splitlines()


@case('kneel153', parts=('street153', 'exam153'), uses=('script', 'pets', 'acting_check'))
def kneel153(work, problems, part):
    folder = os.path.join(work, part)
    if part == 'street153':
        path = os.path.join(work, f'{part}.txt')
        open(path, 'w', encoding='utf-8').write(STREET152)
        done = subprocess.run([sys.executable, os.path.join(HERE, 'script.py'), path], capture_output=True, text=True)
        if done.returncode != 0: problems.append(f'{part}: the script does not build: ' + (done.stderr or done.stdout).strip()[-400:]); return
        lines = _acted(folder, part, problems)
        if lines is None: return
        if not any('kneels to hold out a hand' in line and 'knees on the floor' in line and '✓' in line for line in lines):
            problems.append(f'{part}: no passing "knees on the floor" row — ' + ' | '.join(line for line in lines if 'knees on the floor' in line)[-600:])
        bad = [line for line in lines if '✗' in line and not any(k in line for k in KNOWN)]
        if bad: problems.append(f'{part}: ' + '\n'.join(bad)[-900:])
        return
    path = os.path.join(work, f'_check_{part}.json')
    json.dump(EXAM153, open(path, 'w', encoding='utf-8'), ensure_ascii=False)
    done = build(path, folder)
    if done.returncode != 0: problems.append(f'{part}: the scene does not build: ' + done.stderr.strip()[-400:]); return
    html = open(os.path.join(folder, 'index.html'), encoding='utf-8').read()
    if not re.search(r"'lookAt', set\.target\(girl, owner, 'head', \{ (at: -?[\d.]+, )?patLow: true \}\)", html): problems.append(f'{part}: her look back does not ask for his lowered head (`patLow`)')
    lines = _acted(folder, part, problems)
    if lines is None: return
    if not any('girl looks back (patShoulder)' in line and '✓' in line for line in lines): problems.append(f'{part}: ' + ' | '.join(line for line in lines if 'girl looks back (patShoulder)' in line)[-600:])
    bad = [line for line in lines if '✗' in line]
    if bad: problems.append(f'{part}: ' + '\n'.join(bad)[-900:])
