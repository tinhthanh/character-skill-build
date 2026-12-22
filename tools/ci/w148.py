"""Wave 148: the girl's high five and hug with the grandpa on the stone bench (wave 145's park demo, horizontal — acting_check "ong highFive
be — hand reaches — 9.7 %", "the hands meet, raised — palms 10.2 %, hands below the shoulders", "be hug ong — be's L hand 6.7 % outside
ong's body").

Cause: the two-person actions (runtime/person/pairs.js) measure both bodies ON SCREEN while the steps are BUILT. The girl walks over to her
seated grandpa into the plane in front of the bench (wave 141 `come141`), but that depth change is a tween (`set.depth`) that only plays
later — at build time she still stood at her old depth, nearer the camera (16 % bigger, lower): the two hands aimed at two different points.

- runtime/set3d.js `set.atDepth(rig, z)`: sets the depth AT ONCE (like `set.elevate`); `set.atDepth(rig)` puts back the depth it started at.
- runtime/person/stance.js `walk(steps, distance, { perch })`: `perch` is called each time the walk is built (like a pet's `jumpOnto`).
- tools/scenelib/approach.py `come141`: for a two-person action (not a stroke), the walk over sets the new depth for the steps built after
  it, and the depth goes back once the scene is built — the tween plays it.

One part: the demo — every row of acting_check passes (the high five's palms meet raised, the hug's four hands on the other's body)."""
from .common import *
from .w145 import PARK145


@case('benchpair148', parts=('benchpair148',), uses=('script', 'pets', 'acting_check'))
def benchpair148(work, problems, part):
    path = os.path.join(work, f'{part}.txt')
    open(path, 'w', encoding='utf-8').write(PARK145)
    done = subprocess.run([sys.executable, os.path.join(HERE, 'script.py'), path], capture_output=True, text=True)
    if done.returncode != 0: problems.append(f'{part}: the script does not build: ' + (done.stderr or done.stdout).strip()[-400:]); return
    folder = os.path.join(work, part)
    page = open(os.path.join(folder, 'index.html'), encoding='utf-8').read()
    if 'perch: () => set.atDepth(be,' not in page or 'set.atDepth(be);' not in page: problems.append(f'{part}: the girl\'s walk to her seated grandpa does not set her new depth while the steps are built')
    acted = subprocess.run([sys.executable, os.path.join(HERE, 'acting_check.py'), folder], capture_output=True, text=True)
    if 'acting_check:' not in acted.stdout: problems.append(f'{part}: acting_check did not run — {acted.stderr.strip()[-600:]}'); return
    pair = [line for line in acted.stdout.splitlines() if 'ong highFive be —' in line or 'be hug ong —' in line]
    if len(pair) < 3: problems.append(f'{part}: too few rows for the high five and the hug — {pair}')
    bad = [line for line in acted.stdout.splitlines() if '✗' in line]
    if bad: problems.append(f'{part}: ' + '\n'.join(bad)[-900:])
