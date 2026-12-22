"""Wave 140: the medium shot of the pharmacist listening to the corgi is a real medium shot (wave 139's pharmacy demo, horizontal: acting_check
"medium shot of duoc_si, cho at 9.5 s not kept as the full shot — the medium one was 94 % as wide (tried: loose 94 %; moment 92 %; single 100 %)").

Two causes, both needed:
- runtime/set3d.js `importantProp`: the counter was "furniture in use" because the grandpa (and the kneeling pharmacist) stood on the floor
  40 units IN FRONT of it — `front140`: a person standing (or kneeling) on the floor in front of a box's face does not use it. The medium
  shot no longer has to back up or shift to keep the counter whole.
- tools/scenelib/approach.py `walk_into_reach` (make room): the grandpa stepped aside 0.4 × height — still inside a medium shot of the
  pharmacist with the dog, his head cut by the top edge, so the shot widened to take his head in (0.76 → 0.92 of the full shot). He now
  steps 0.6 × height aside.

One part: the demo — acting_check passes in full, with no medium shot kept as the full shot."""
from .common import *
from .w139 import SHOP139


@case('listenshot140', parts=('listenshot140',), uses=('script', 'pets', 'acting_check'))
def listenshot140(work, problems, part):
    path = os.path.join(work, f'{part}.txt')
    open(path, 'w', encoding='utf-8').write(SHOP139)
    done = subprocess.run([sys.executable, os.path.join(HERE, 'script.py'), path], capture_output=True, text=True)
    if done.returncode != 0: problems.append(f'{part}: the script does not build: ' + (done.stderr or done.stdout).strip()[-400:]); return
    folder = os.path.join(work, part)
    acted = subprocess.run([sys.executable, os.path.join(HERE, 'acting_check.py'), folder], capture_output=True, text=True)
    bad = [line for line in acted.stdout.splitlines() if '✗' in line]
    if bad or 'acting_check:' not in acted.stdout: problems.append(f'{part}: ' + ('\n'.join(bad)[-900:] or acted.stderr.strip()[-900:])); return
    if '0 medium shots kept as the full shot' not in acted.stdout: problems.append(f'{part}: a medium shot was kept as the full shot')
