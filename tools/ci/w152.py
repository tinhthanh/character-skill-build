"""Wave 152: the woman looks back at the man who pats her on the shoulder (a new street demo, vertical — acting_check "chi looks back
(patShoulder) — ray from the face misses the target by at most 86 % of the face height": her head turned LEFT, he stood on her right).

tools/scenelib/emit.py: the partner of a pat on the shoulder looks at the one patting (`['lookAt', set.target(chi, anh, 'head'), …]`).
`conversation` builds each person's steps on their own: when her look is built, his rig is still where it stood at the start (`s.x` 0 —
he has since walked 405 units over to the dog and back beside her). `set.target` now gets `{ at }` — where he stands AT THIS TURN, in his
frame units — like the other targets of tools/scenelib/steps.py.

One part: the demo — the look-back row passes and the page gives her look the `at`. Still open (`KNOWN`): the close shot of the dog licking
the kneeling man's hand cuts him at the left edge; his knees 7 % off the floor while kneeling (adults' kneel)."""
from .common import *

STREET152 = """bối cảnh: đường phố · khung: dọc
anh (owner_man) · chị (owner_woman) · chó (golden)
anh (vui): Chào chị, chó nhà chị dễ thương quá!
chị (cười): Cảm ơn anh, nó tên Vàng đó.
anh → chó: vuốt ve
chó → anh: liếm tay
chị → anh: bắt tay
anh → chị: vỗ vai
chó: [sủa]
"""

KNOWN = ('people inside the frame', 'kneels to hold out a hand')


@case('lookback152', parts=('lookback152',), uses=('script', 'pets', 'acting_check'))
def lookback152(work, problems, part):
    path = os.path.join(work, f'{part}.txt')
    open(path, 'w', encoding='utf-8').write(STREET152)
    done = subprocess.run([sys.executable, os.path.join(HERE, 'script.py'), path], capture_output=True, text=True)
    if done.returncode != 0: problems.append(f'{part}: the script does not build: ' + (done.stderr or done.stdout).strip()[-400:]); return
    folder = os.path.join(work, part)
    html = open(os.path.join(folder, 'index.html'), encoding='utf-8').read()
    if not re.search(r"'lookAt', set\.target\(chi, anh, 'head', \{ at: \d", html): problems.append(f'{part}: her look back at him has no `at` (where he stands at that turn)')
    acted = subprocess.run([sys.executable, os.path.join(HERE, 'acting_check.py'), folder], capture_output=True, text=True)
    if 'acting_check:' not in acted.stdout: problems.append(f'{part}: acting_check did not run — {acted.stderr.strip()[-600:]}'); return
    if not any('chi looks back (patShoulder)' in line and '✓' in line for line in acted.stdout.splitlines()): problems.append(f'{part}: no passing row for her look back')
    bad = [line for line in acted.stdout.splitlines() if '✗' in line and not any(k in line for k in KNOWN)]
    if bad: problems.append(f'{part}: ' + '\n'.join(bad)[-900:])
