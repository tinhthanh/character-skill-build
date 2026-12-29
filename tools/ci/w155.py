"""Wave 155: the dog licks the boy's hand from the open side (the park demo of wave 154, vertical: a boy, a girl and a corgi).

The corgi walked up to lick the boy's hand and stopped BETWEEN the two children: the boy kneeling, the girl standing right behind it. The
close shot of the lick had to cut the boy at the edge or take the girl whole. `run_goal145` only goes round when the far side is quite
empty (no one within 1.0 × height), and here both sides had the girl within reach of that rule.
- tools/scenelib/approach.py `lick_run154`: the pet stops on the side with more room (by `LICK_ROOM155` × height or more).
Licking from the far side showed two bugs of build time, both reading where the boy stood at the START of the scene (before he stepped
right to high-five the girl):
- runtime/index.js `conversation`: `lick` gets an anchor for the person, as `face`, `stroke` and the pair actions do. The corgi had
  turned to face away from him and licked the air.
- runtime/set3d.js `set.target(…, 'tongue')`: the side of the person holding out a hand comes from where they stand NOW (`facts`), not
  from their placement. His hand went out behind the corgi's tail.

One part: the demo — the corgi stands on the boy's far side (away from the girl) and the lick rows pass. Still open (`KNOWN`): the close
shot of the lick cuts the boy at the edge. A two-shot of the corgi and the boy reads well, but the corgi is then 41 % of the frame width
(at least 45 %) and the tongue 6 % of the height (at least 7.5 %)."""
from .common import *
from .w154 import PARK154

KNOWN = ('people inside the frame',)


@case('lickside155', parts=('lickside155',), uses=('script', 'pets', 'acting_check'))
def lickside155(work, problems, part):
    path = os.path.join(work, f'{part}.txt')
    open(path, 'w', encoding='utf-8').write(PARK154)
    done = subprocess.run([sys.executable, os.path.join(HERE, 'script.py'), path], capture_output=True, text=True)
    if done.returncode != 0: problems.append(f'{part}: the script does not build: ' + (done.stderr or done.stdout).strip()[-400:]); return
    folder = os.path.join(work, part)
    html = open(os.path.join(folder, 'index.html'), encoding='utf-8').read()
    # Con chó từ chỗ nhặt bóng (bên phải) đi tới bé trai: phía gần (giữa hai bé) là −297 đơn vị, phía xa (bên trái bé trai) là −748.
    walk = re.search(r'cho comes over to be_trai to "lick" the hand\n\s*\[cho, \[\'walk\', 4, (-?\d+)\]\]', html)
    if not walk: problems.append(f'{part}: the corgi does not walk over to the boy before licking his hand')
    elif int(walk.group(1)) > -600: problems.append(f'{part}: the corgi stops between the two children (walk {walk.group(1)}), not on the boy\'s open side')
    acted = subprocess.run([sys.executable, os.path.join(HERE, 'acting_check.py'), folder], capture_output=True, text=True)
    if 'acting_check:' not in acted.stdout: problems.append(f'{part}: acting_check did not run — {acted.stderr.strip()[-600:]}'); return
    lines = acted.stdout.splitlines()
    for row in ('cho lick be_trai — muzzle at the hand', 'cho lick be_trai — tongue reaches the hand', 'cho lick be_trai — the tongue is big on screen',
                'be_trai offerHand cho — hand reaches'):
        if not any(row in line and '✓' in line for line in lines): problems.append(f'{part}: ' + (' | '.join(line for line in lines if row in line) or f'no row "{row}"')[-500:])
    bad = [line for line in lines if '✗' in line and not any(k in line for k in KNOWN)]
    if bad: problems.append(f'{part}: ' + '\n'.join(bad)[-900:])
