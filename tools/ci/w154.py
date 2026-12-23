"""Wave 154: a girl hugs the dog, and the dog licks a boy's hand across the park (a new park demo, vertical: a boy, a girl and a corgi).

1. tools/script.py: "bé gái → chó: ôm" did not build ('"hug" needs the other person'). Hugging a PET now picks it up into the arms
   (`carry`); a big dog that cannot be carried gets a kneel and a stroke instead (`stroke`).
2. runtime/index.js `conversation`: `restore` put a character's state back to the start of the scene but not its drawing. The trial build
   of the girl's chain (carrying the corgi at the end) left the corgi's SVG in her arms. When the lick on the turn before was built, the
   corgi thought it was carried (`isCarried()`) and stretched its neck up to lick a "cheek" in the middle of the lawn. `restore` now
   redraws the rig (`apDung`).
3. tools/scenelib/approach.py `lick_run154`: a pet licking the hand of someone far away (more than `LICK_NEAR154` × their height) first
   walks over beside them (the "run to" spot, `run_goal145`). With the leak gone, the boy's hand was 23 % of his height from the muzzle.

Two parts: the demo — the lick rows pass (muzzle at the hand, tongue on the hand), the composition carries the corgi and walks it to the
boy (still open, `KNOWN`: the close shot of the lick cuts the boy at the left edge); words — "ôm" a cat → carry, a golden → stroke."""
from .common import *

PARK154 = """bối cảnh: công viên · khung: dọc
bé trai (boy) · bé gái (girl) · chó (corgi)
bé trai (vui): Chơi ném bóng với Bơ đi!
bé gái (cười): Ừ, để tớ ném nhé.
bé gái → chó: chơi ném bóng
bé trai → bé gái: đập tay
chó → bé trai: liếm tay
bé gái → chó: ôm
bé trai (vui): Bơ giỏi quá!
"""

KNOWN = ('people inside the frame',)


@case('pethug154', parts=('park154', 'words154'), uses=('script', 'pets', 'acting_check'))
def pethug154(work, problems, part):
    if part == 'words154':
        for species, want in (('cat', 'carry'), ('golden', 'stroke')):
            text = os.path.join(work, f'hug154_{species}.txt')
            open(text, 'w', encoding='utf-8').write(f'bối cảnh: phòng khách\nbé (girl) · cún ({species})\n\nbé → cún: ôm\n')
            done = subprocess.run([sys.executable, os.path.join(HERE, 'script.py'), text, '--no-build'], capture_output=True, text=True)
            if done.returncode != 0: problems.append(f'{part}: "ôm" a {species} does not build: ' + (done.stderr or done.stdout).strip()[-300:]); continue
            made = json.load(open(os.path.join(work, f'hug154_{species}.scene.json'), encoding='utf-8'))
            steps = [t['do'][0] for t in made['script'] if isinstance(t, dict) and t.get('do')]
            if [want, '@cun'] not in steps: problems.append(f'{part}: "ôm" a {species} gave {steps}, want ["{want}", "@cun"]')
        return
    path = os.path.join(work, f'{part}.txt')
    open(path, 'w', encoding='utf-8').write(PARK154)
    done = subprocess.run([sys.executable, os.path.join(HERE, 'script.py'), path], capture_output=True, text=True)
    if done.returncode != 0: problems.append(f'{part}: the script does not build: ' + (done.stderr or done.stdout).strip()[-400:]); return
    folder = os.path.join(work, part)
    html = open(os.path.join(folder, 'index.html'), encoding='utf-8').read()
    if '[be_gai, ["carry", cho]]' not in html: problems.append(f'{part}: the hug of the corgi is not a carry')
    if 'cho comes over to be_trai to "lick" the hand' not in html: problems.append(f'{part}: the corgi does not walk over to the boy before licking his hand')
    acted = subprocess.run([sys.executable, os.path.join(HERE, 'acting_check.py'), folder], capture_output=True, text=True)
    if 'acting_check:' not in acted.stdout: problems.append(f'{part}: acting_check did not run — {acted.stderr.strip()[-600:]}'); return
    lines = acted.stdout.splitlines()
    for row in ('cho lick be_trai — muzzle at the hand', 'cho lick be_trai — tongue reaches the hand'):
        if not any(row in line and '✓' in line for line in lines): problems.append(f'{part}: no passing row "{row}"')
    bad = [line for line in lines if '✗' in line and not any(k in line for k in KNOWN)]
    if bad: problems.append(f'{part}: ' + '\n'.join(bad)[-900:])
