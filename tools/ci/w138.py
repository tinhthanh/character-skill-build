"""Wave 138: a yawn while carrying a pet keeps the pet in the arms (wave 135's country-yard demo, vertical: the girl holds the cat and
yawns — "bé: [vươn vai]" — and acting_check failed: "both arms up over the head — 0 of 2 hands above the line", since her arms hold the cat).

runtime/person/presenter.js `yawnStretch`: carrying a pet (`s.om`), the arms do not rise (the stretch tweens fought the carry pose, and the
stowing of held items was wrong for a pet): only the yawn — rise, shoulders up, head back, mouth wide, eyes shut — with the pet in both
arms. runtime/set3d.js `actingProbe()` reports `cuddles` (carrying a pet) and `yawn` (how open the mouth is); tools/acting_check.py then asks
"yawns with the pet still in the arms" instead of "both arms up"; the vision question allows either.

One part: the demo — acting_check passes in full (wave 137 fixed the hug; this wave the yawn)."""
from .common import *
from .w135 import YARD135


@case('cuddleyawn138', parts=('cuddleyawn138',), uses=('script', 'pets', 'acting_check'))
def cuddleyawn138(work, problems, part):
    path = os.path.join(work, f'{part}.txt')
    open(path, 'w', encoding='utf-8').write(YARD135)
    done = subprocess.run([sys.executable, os.path.join(HERE, 'script.py'), path], capture_output=True, text=True)
    if done.returncode != 0: problems.append(f'{part}: the script does not build: ' + (done.stderr or done.stdout).strip()[-400:]); return
    folder = os.path.join(work, part)
    acted = subprocess.run([sys.executable, os.path.join(HERE, 'acting_check.py'), folder], capture_output=True, text=True)
    if acted.returncode != 0: problems.append(f'{part}: ' + ('\n'.join(line for line in acted.stdout.splitlines() if '✗' in line)[-900:] or acted.stderr.strip()[-900:])); return
    if 'yawns with the pet still in the arms' not in acted.stdout: problems.append(f'{part}: acting_check did not judge the yawn as one with the pet in the arms')
