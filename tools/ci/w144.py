"""Wave 144: acting_check judges a reach in depth too. Wave 141's fault — the mother on the bench (z −808) "patting" the boy who stood at z
−380, her hand on her own lap — passed "hand reaches", because in the flat picture her hand lay over his body.

tools/acting_check.py: next to "— hand reaches", the row "— within reach in depth": at the moment asked about, the person reaching and the
one reached (not a pet being carried) stand at most `DEPTH_REACH144` (150) units of depth apart — a hand only reaches in its own plane.
When one stands behind a counter and the other does not (`counter44b`: handing a bag of medicine across the counter, 240 units), the limit is
`COUNTER_REACH144` (320).

Two parts:
- the reception demo of wave 141 as built: every reach row passes (with the "in depth" rows there);
- the same page with the boy's walk into the mother's plane taken out (his `set.depth` goes to his own plane): acting_check fails
  "me stroke be — within reach in depth"."""
from .common import *
from .w141 import DESK141


@case('depthreach144', parts=('built', 'flat'), uses=('script', 'pets', 'acting_check'))
def depthreach144(work, problems, part):
    path = os.path.join(work, f'{part}.txt')
    open(path, 'w', encoding='utf-8').write(DESK141)
    done = subprocess.run([sys.executable, os.path.join(HERE, 'script.py'), path], capture_output=True, text=True)
    if done.returncode != 0: problems.append(f'{part}: the script does not build: ' + (done.stderr or done.stdout).strip()[-400:]); return
    folder = os.path.join(work, part)
    if part == 'flat':
        page = os.path.join(folder, 'index.html')
        html = open(page, encoding='utf-8').read()
        # Đợt 150: chỗ đứng trước mặt hộp đổi (`SEATED_FRONT137` 50 → 8: −758 → −800) — tìm chiều sâu ấy, không ghi cứng.
        walk = re.search(r'set\.depth\(be, -(7[0-9][0-9]|8[0-4][0-9])\b', html)
        if not walk: problems.append(f'{part}: the page has no walk of the boy into the mother\'s plane (set.depth(be, −7xx/−8xx …))'); return
        open(page, 'w', encoding='utf-8').write(html.replace(walk.group(0), 'set.depth(be, -380'))
    acted = subprocess.run([sys.executable, os.path.join(HERE, 'acting_check.py'), folder], capture_output=True, text=True)
    rows = [line for line in acted.stdout.splitlines() if 'within reach in depth' in line]
    if 'acting_check:' not in acted.stdout: problems.append(f'{part}: acting_check did not run — {acted.stderr.strip()[-600:]}'); return
    if part == 'built':
        bad = [line for line in acted.stdout.splitlines() if '✗' in line]
        if bad: problems.append(f'{part}: ' + '\n'.join(bad)[-900:])
        if not any('me stroke be' in line for line in rows): problems.append(f'{part}: no "within reach in depth" row for the mother\'s pat — rows: {rows}')
    else:
        if not any('✗' in line and 'me stroke be — within reach in depth' in line for line in rows):
            problems.append(f'{part}: the pat across 378 units of depth was not failed — rows: {rows}')
