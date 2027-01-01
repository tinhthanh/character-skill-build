"""Wave 173: a girl standing right next to the cat steps back before she strokes it (a new country-yard demo, landscape,
afternoon: a granny, a girl, a dog and a cat).

"bé → chó: cho ăn" (serveBowl) walks the girl round to the front of the dog. That stops her 47 units (0.08 × height) from the cat
beside it. "bé → mèo: vuốt ve" came next: stroking wants 0.24 × height. The walk up to a pet only walked closer, and the "too close:
step back" rule was for two people and for givePill. Kneeling so close, the cat sat in her hip and her arm folded back up over its
head: acting_check "hand on it throughout" had 4 of 13 moments with no contact.
- tools/scenelib/approach.py `walk_into_reach`: stroking a pet on the floor from closer than the reach less `STROKE_CLOSE173` ×
  height steps back to the reach first.

Two parts: yard173 — the girl steps back from the cat, acting_check passes in full; street173 — the wave 171 street demo, where the
boy walks UP to the cat to stroke it: no step back there."""
from .common import *
from .w171 import STREET171

YARD173 = """bối cảnh: sân nhà · ánh sáng: chiều · khung: ngang
bà (granny) · bé (girl) · chó (dog) · mèo (cat)
bà (cười): Cháu ra cho chó mèo ăn đi con.
bé (vui): Dạ, con đi liền!
bé → chó: cho ăn
bé → mèo: vuốt ve
mèo: [kêu meo]
chó: [vẫy đuôi]
bà → bé: xoa đầu
bé (vui): Bà ơi, tụi nó ngoan quá!
"""


@case('strokeback173', parts=('yard173', 'street173'), uses=('script', 'acting_check'))
def strokeback173(work, problems, part):
    path = os.path.join(work, f'{part}.txt')
    open(path, 'w', encoding='utf-8').write(YARD173 if part == 'yard173' else STREET171)
    done = subprocess.run([sys.executable, os.path.join(HERE, 'script.py'), path], capture_output=True, text=True)
    if done.returncode != 0: problems.append(f'{part}: the script does not build: ' + (done.stderr or done.stdout).strip()[-400:]); return
    folder = os.path.join(work, part)
    html = open(os.path.join(folder, 'index.html'), encoding='utf-8').read()
    if part == 'street173':
        if 'steps back from meo for "stroke"' in html: problems.append(f'{part}: the boy steps back from a cat he is not standing on')
        if 'steps closer to meo for "stroke"' not in html: problems.append(f'{part}: the boy no longer walks up to the cat to stroke it')
        return
    if not re.search(r'// be steps back from meo for "stroke"\n\s*\[be, \[\'walk\', 4, -\d+\]\]', html): problems.append(f'{part}: the girl does not step back from the cat before she strokes it')
    acted = subprocess.run([sys.executable, os.path.join(HERE, 'acting_check.py'), folder], capture_output=True, text=True)
    if 'acting_check:' not in acted.stdout: problems.append(f'{part}: acting_check did not run — {acted.stderr.strip()[-600:]}'); return
    lines = acted.stdout.splitlines()
    if not any('strokes meo — hand on it throughout' in line and '✓' in line for line in lines): problems.append(f'{part}: no passing "hand on it throughout" row at the stroke')
    bad = [line for line in lines if '✗' in line]
    if bad: problems.append(f'{part}: ' + '\n'.join(bad)[-900:])
