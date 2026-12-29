"""Wave 156: the shot of a pet licking a person's hand shows them both, whole (park of wave 154, street of wave 152).

The lick had the pet's own close shot (`alone`, fill 0.66). The person kneeling right beside it to hold out a hand was cut in half at
the edge: the boy 32 % at the right edge of the park, the man 41 % at the left edge of the street. A medium or close shot of the two
cut the pet and left a piece of the boy's head at the edge.
- tools/scenelib/emit.py: in a VERTICAL frame, a lick of a person's HAND (not the cheek of the person carrying the pet) is a two-shot:
  `{"on": [pet, person], "size": "full", "pair": true}`. Landscape keeps the pet's close shot (wide enough; pets35 / living40).
- `"pair": true` (new view key; schema / views / timeline): measured across the turn, and frameOn gets `pair156`. That skips the lamp
  and furniture steps: on the street they moved the camera and backed it up ×1.6 to take the lamp post whole, so the man and the dog
  were 64 % of the frame width, off to the left.
- tools/acting_check.py `two_shot156` / `LICK_TWO156`: when the licked person is whole in the frame, the pet must be ≥ 38 % of the
  frame width (not 45 %) and the tongue ≥ 5.5 % of its height (not 7.5 %). The lick reads in the two-shot because the held-out hand
  and the person are in it too.

Two parts, each built from its text script: acting_check passes in full (no KNOWN rows), and the lick turn has the two-shot."""
from .common import *
from .w152 import STREET152
from .w154 import PARK154

SCRIPTS156 = {'park156': (PARK154, 'cho', 'be_trai'), 'street156': (STREET152, 'cho', 'anh')}


@case('pairlick156', parts=tuple(SCRIPTS156), uses=('script', 'pets', 'acting_check'))
def pairlick156(work, problems, part):
    text, pet, person = SCRIPTS156[part]
    path = os.path.join(work, f'{part}.txt')
    open(path, 'w', encoding='utf-8').write(text)
    done = subprocess.run([sys.executable, os.path.join(HERE, 'script.py'), path], capture_output=True, text=True)
    if done.returncode != 0: problems.append(f'{part}: the script does not build: ' + (done.stderr or done.stdout).strip()[-400:]); return
    folder = os.path.join(work, part)
    html = open(os.path.join(folder, 'index.html'), encoding='utf-8').read()
    if not re.search(rf'frameAt\([^)]*\[{pet}, {person}\], "full", \{{ span: [^}}]*pair156: true \}}', html):
        problems.append(f'{part}: the lick of {person}\'s hand is not a two-shot of {pet} and {person} ("full", pair156)')
    acted = subprocess.run([sys.executable, os.path.join(HERE, 'acting_check.py'), folder], capture_output=True, text=True)
    if 'acting_check:' not in acted.stdout: problems.append(f'{part}: acting_check did not run — {acted.stderr.strip()[-600:]}'); return
    lines = acted.stdout.splitlines()
    for row in (f'{pet} lick — big enough in the frame', f'{pet} lick {person} — the tongue is big on screen', f'{pet} lick {person} — tongue reaches the hand'):
        if not any(row in line and '✓' in line for line in lines): problems.append(f'{part}: ' + (' | '.join(line for line in lines if row in line) or f'no row "{row}"')[-500:])
    if not any('two-shot with ' + person in line for line in lines): problems.append(f'{part}: acting_check did not judge the lick as a two-shot with {person} (whole in the frame)')
    bad = [line for line in lines if '✗' in line]
    if bad: problems.append(f'{part}: ' + '\n'.join(bad)[-900:])
