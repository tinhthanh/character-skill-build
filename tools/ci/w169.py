"""Wave 169: the mother makes room when the girl goes round to feed the rabbit (a new living-room demo, vertical: a mother, a girl and
a rabbit).

The mother stands at x 0, the girl at 300, the rabbit at −300 facing them. "bé → thỏ: cho ăn" (serveBowl) walks the girl round to the
front of the rabbit's mouth — to x ≈ 42, right where the mother stands: the girl stopped over the mother, half her face hidden, for the
whole bowl. The generic walk up to a pet (`approach.walk_into_reach`) already asks a person standing on the new spot to step aside;
`feed50c.walk_up` (the bowl and the carrier door) did not.
- tools/scenelib/feed50c.py `walk_up`: another standing person at the same depth within `ROOM169` × height of the spot steps aside,
  away from the bowl / carrier. When the walker comes from that very side (stepping aside first would stop them right beside the
  walker) the two swap places in one "together" turn.

Two parts: room169 — the swap is in the timeline, the mother ends where the girl started, acting_check passes in full; apart169 — the
same scene with the girl standing nearest the rabbit: nobody is in her way, so no one makes room."""
from .common import *

ROOM169 = """bối cảnh: phòng khách · khung: dọc
mẹ (mother) · bé (girl) · thỏ (rabbit)
bé (vui): Mẹ ơi, con cho bé Bông ăn cà rốt nha!
mẹ (cười): Ừ, con cho ăn từ từ thôi.
bé → thỏ: cho ăn
thỏ: [nhai]
bé → thỏ: vuốt ve
mẹ → bé: xoa đầu
bé (vui): Bông ngoan quá mẹ ơi!
"""


@case('makeroom169', parts=('room169', 'apart169'), uses=('script', 'acting_check'))
def makeroom169(work, problems, part):
    text = ROOM169 if part == 'room169' else ROOM169.replace('mẹ (mother) · bé (girl) · thỏ (rabbit)', 'bé (girl) · mẹ (mother) · thỏ (rabbit)')
    path = os.path.join(work, f'{part}.txt')
    open(path, 'w', encoding='utf-8').write(text)
    done = subprocess.run([sys.executable, os.path.join(HERE, 'script.py'), path], capture_output=True, text=True)
    if done.returncode != 0: problems.append(f'{part}: the script does not build: ' + (done.stderr or done.stdout).strip()[-400:]); return
    folder = os.path.join(work, part)
    page = open(os.path.join(folder, 'index.html'), encoding='utf-8').read()
    if part == 'apart169':
        if 'makes room' in page or 'swaps places' in page: problems.append(f'{part}: someone makes room though nobody stands in the girl\'s way')
        return
    swap = re.search(r"\{ together: \[\[be, \['walk', 4, (-?\d+)\]\], \[me, \['walk', 4, (-?\d+)\]\]\] \}", page)
    if not swap: problems.append(f'{part}: the mother does not swap places with the girl as she goes round to the rabbit\'s bowl'); return
    girl, mother = int(swap.group(1)), int(swap.group(2))
    if not (girl < 0 < mother and abs(girl + mother) <= 3): problems.append(f'{part}: the swap walks are {girl} / {mother} — the mother should end where the girl started')
    acted = subprocess.run([sys.executable, os.path.join(HERE, 'acting_check.py'), folder], capture_output=True, text=True)
    if 'acting_check:' not in acted.stdout: problems.append(f'{part}: acting_check did not run — {acted.stderr.strip()[-600:]}'); return
    bad = [line for line in acted.stdout.splitlines() if '✗' in line]
    if bad: problems.append(f'{part}: ' + '\n'.join(bad)[-900:])
