"""Wave 146: the grandpa on the stone bench strokes the corgi that came over to him (wave 145's park demo, horizontal — "ông → chó: vuốt
ve": acting_check "cho in view — 55 % of cho shows, head 12 %", "the hand rests on ong's own thigh / knee", "hand reaches — 8.2 %").

Two causes:
- tools/scenelib/approach.py `clear146`: the corgi came over to the seated grandpa where the girl stood (she had just hugged him, right in
  front of the bench) — it stopped behind her legs. A person standing where the pet is about to stop beside someone seated steps aside
  first, away from the seated one (`CLEAR146`, 0.45 × height), like the "make room" of a person walking up to a pet.
- the floor pet now stops 0.18 × the seated person's height from them (was 0.22): the corgi's head was just under the grandpa's knee, and
  his hand stopped on his own knee.

One part: the demo — every row of the grandpa's stroke passes (the corgi in view, the hand on it throughout, off his own lap); the girl
"makes room for cho by ong"."""
from .common import *
from .w145 import PARK145

KNOWN = ('at 13 s (cho reacts)', 'at 13.18 s (cho tugOfWar be)', 'ong highFive be', 'be hug ong')


@case('seatstroke146', parts=('seatstroke146',), uses=('script', 'pets', 'acting_check'))
def seatstroke146(work, problems, part):
    path = os.path.join(work, f'{part}.txt')
    open(path, 'w', encoding='utf-8').write(PARK145)
    done = subprocess.run([sys.executable, os.path.join(HERE, 'script.py'), path], capture_output=True, text=True)
    if done.returncode != 0: problems.append(f'{part}: the script does not build: ' + (done.stderr or done.stdout).strip()[-400:]); return
    folder = os.path.join(work, part)
    if 'be makes room for cho by ong' not in open(os.path.join(folder, 'index.html'), encoding='utf-8').read(): problems.append(f'{part}: the girl does not make room for the corgi by her grandpa')
    acted = subprocess.run([sys.executable, os.path.join(HERE, 'acting_check.py'), folder], capture_output=True, text=True)
    if 'acting_check:' not in acted.stdout: problems.append(f'{part}: acting_check did not run — {acted.stderr.strip()[-600:]}'); return
    stroke = [line for line in acted.stdout.splitlines() if 'ong stroke' in line or 'ong strokes' in line or "ong's hand" in line]
    if len(stroke) < 4: problems.append(f'{part}: too few rows for the grandpa\'s stroke — {stroke}')
    bad = [line for line in acted.stdout.splitlines() if '✗' in line and not any(k in line for k in KNOWN)]
    if bad: problems.append(f'{part}: ' + '\n'.join(bad)[-900:])
