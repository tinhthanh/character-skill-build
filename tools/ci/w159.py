"""Wave 159: the soothing stroke after a care step keeps off the pet's face (the spa text script of wave 56).

`_finish55` (runtime/person/clinic55.js) ends 18 care actions (spa56, clinic55, clinic71, surgery59, ward61, physio73, xray77) with two
strokes of the far hand along the pet's back or scruff. A pet that faces the person has its head between them and its back, so that
arm lay across its face: at the sprayPerfume moment (the coat sparkles) only 71 % of the poodle's head showed.
- `_strokeClear159`: when the forearm + hand of either stroke (the `c.arm` solution: wrist, direction) comes within `FACE159` of the
  face disc (centre between crown and chin), the hand strokes the CHEST instead, `CHEST159` below the middle of the collar (`neck56`).
  A pet that faces away, or a stroke that clears the face, keeps its back stroke.

One part: the text script. At the sprayPerfume moment the head shows at least `HEAD159` %; every pet moment keeps at least 70 %;
acting_check passes in full."""
from .common import *
from .w56 import TEXT56

HEAD159 = 78          # % of the poodle's head at the sprayPerfume (sparkle) moment — was 71, now 83


@case('strokeface159', parts=('strokeface159',), uses=('script', 'pets', 'acting_check'))
def strokeface159(work, problems, part):
    path = os.path.join(work, f'{part}.txt')
    open(path, 'w', encoding='utf-8').write(TEXT56)
    done = subprocess.run([sys.executable, os.path.join(HERE, 'script.py'), path], capture_output=True, text=True)
    if done.returncode != 0: problems.append(f'{part}: the script does not build: ' + (done.stderr or done.stdout).strip()[-400:]); return
    folder = os.path.join(work, part)
    acted = subprocess.run([sys.executable, os.path.join(HERE, 'acting_check.py'), folder], capture_output=True, text=True)
    if 'acting_check:' not in acted.stdout: problems.append(f'{part}: acting_check did not run — {acted.stderr.strip()[-600:]}'); return
    bad = [line for line in acted.stdout.splitlines() if '✗' in line]
    if bad: problems.append(f'{part}: ' + '\n'.join(bad)[-900:])
    moments = json.load(open(os.path.join(folder, 'moments.json'), encoding='utf-8'))
    spray = next((m['t'] for m in moments if m.get('what') == 'y_ta sprayPerfume cho'), None)
    heads = {float(t): int(h) for t, h in re.findall(r'cho in view at ([\d.]+) s — \d+ % of cho shows, head (\d+) %', acted.stdout)}
    if spray is None or spray not in heads: problems.append(f'{part}: no "cho in view" row at the sprayPerfume moment ({spray})'); return
    if heads[spray] < HEAD159: problems.append(f'{part}: at the sprayPerfume moment ({spray} s) only {heads[spray]} % of the poodle\'s head shows (least {HEAD159} %) — the stroking arm across its face?')
    low = {t: h for t, h in heads.items() if h < 70}
    if low: problems.append(f'{part}: the poodle\'s head shows under 70 % at {low}')
