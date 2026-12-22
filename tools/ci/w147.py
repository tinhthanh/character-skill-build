"""Wave 147: the corgi's tug of war with the girl is shot close without cutting the grandpa on the bench (wave 145's park demo,
horizontal — acting_check "furniture inside the frame at 13.18 s (cho tugOfWar be) — bench cut by the right edge (53 % shown)",
"people inside the frame — ong 48 % (right edge)").

Cause: tools/scenelib/moments.py — "chó → bé: chạy tới" stopped the corgi on the side it came from, between the girl and her grandpa on
the stone bench just behind her. Its close shot (the tug of war, then its reaction) caught the grandpa and the bench halfway at the right
edge — and avoiding them could only push the frame so that he lost his head. Now a pet running up to someone goes round to the other side
when the near side has another person close to it (`SIDE_CROWD147`, 1.0 × that one's height) and the other side is free.

One part: the demo — the corgi walks left of the girl, and every row of the tug of war's shot passes (nobody, no furniture cut). Still
open (`KNOWN`): the seated grandpa's high five and hug."""
from .common import *
from .w145 import PARK145

KNOWN = ('ong highFive be', 'be hug ong')


@case('tugside147', parts=('tugside147',), uses=('script', 'pets', 'acting_check'))
def tugside147(work, problems, part):
    path = os.path.join(work, f'{part}.txt')
    open(path, 'w', encoding='utf-8').write(PARK145)
    done = subprocess.run([sys.executable, os.path.join(HERE, 'script.py'), path], capture_output=True, text=True)
    if done.returncode != 0: problems.append(f'{part}: the script does not build: ' + (done.stderr or done.stdout).strip()[-400:]); return
    folder = os.path.join(work, part)
    page = open(os.path.join(folder, 'index.html'), encoding='utf-8').read()
    walk = re.search(r'\[cho, \["walk", 4, (-?\d+)\]\]', page)
    if not walk or int(walk.group(1)) > -300: problems.append(f'{part}: the corgi does not go round to the girl\'s far side — {walk and walk.group(0)}')
    acted = subprocess.run([sys.executable, os.path.join(HERE, 'acting_check.py'), folder], capture_output=True, text=True)
    if 'acting_check:' not in acted.stdout: problems.append(f'{part}: acting_check did not run — {acted.stderr.strip()[-600:]}'); return
    shot = [line for line in acted.stdout.splitlines() if 'inside the frame' in line and 'cho tugOfWar be' in line]
    if len(shot) < 2: problems.append(f'{part}: too few frame rows for the tug of war — {shot}')
    bad = [line for line in acted.stdout.splitlines() if '✗' in line and not any(k in line for k in KNOWN)]
    if bad: problems.append(f'{part}: ' + '\n'.join(bad)[-900:])
