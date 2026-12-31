"""Wave 165: the receptionist gives the corgi its treat face to face, and her hand shows (the reception demo of wave 164, vertical: a
receptionist, a man and his corgi).

The corgi faced right (no `faces`). The receptionist walked over from her desk on the left, knelt at its TAIL and reached over its back.
Her hand with the treat was hidden behind its head (acting_check: 25 % of the hand shows, at least 70 %), and the treat itself went into
a 3.8 × wide insert.
- tools/scenelib/approach.py `face165` / `turns165`: a person who reaches for the FACE of a pet on the floor (treat, examine, pill…) from
  its tail end makes the pet turn to them first (`[pet, ['face', person]]`). They stand farther off by the reach from the middle of its
  body to its head (`PILL_HEAD`, as for a pill), or its turned head sits right in front of their chest.
- tools/scenelib/steps.py + runtime/set3d.js `set.target(…, { facing })`: at build time the pet still has its old facing, so the hand went
  to the end of its body where its head USED to be (the tail). The emitter passes the facing it turns to.
- runtime/set3d.js layer order: the rule "a person is drawn in front of a pet beside them" was only ever compared between NEIGHBOURS of
  the sort. With a third person at the same depth between them in the order (the man, far from the dog), the receptionist and the corgi
  were never compared and the corgi, placed last, was drawn over her hand. A pass after the sort moves the pet just behind the first
  person beside it.

One part: the demo — the corgi turns to her, the target carries the facing, her hand and the corgi both show at the treat, acting_check
passes in full. (Until wave 166 two rows were open: the man stroking the corgi (15.1 s) and the beat of her walk over to it (21.3 s)
kept the full shot. Both kneel by a pet on the floor, so the full shot is their medium shot — `kneelpet166`.)"""
from .common import *
from .w164 import DESK164

KNOWN = ()          # đợt 166: hai nhịp người quỳ cạnh con chó — góc toàn là góc trung của họ (`kneelpet166`)


@case('treatface165', parts=('treatface165',), uses=('script', 'pets', 'acting_check'))
def treatface165(work, problems, part):
    path = os.path.join(work, f'{part}.txt')
    open(path, 'w', encoding='utf-8').write(DESK164)
    done = subprocess.run([sys.executable, os.path.join(HERE, 'script.py'), path], capture_output=True, text=True)
    if done.returncode != 0: problems.append(f'{part}: the script does not build: ' + (done.stderr or done.stdout).strip()[-400:]); return
    folder = os.path.join(work, part)
    html = open(os.path.join(folder, 'index.html'), encoding='utf-8').read()
    turn = html.find("[cun, ['face', co_le_tan]]"); treat = html.find('["giveTreat", set.target(co_le_tan, cun')
    if turn < 0 or treat < 0 or turn > treat: problems.append(f'{part}: the corgi does not turn to the receptionist before the treat')
    if "set.target(co_le_tan, cun, 'head', { facing: -1 })" not in html: problems.append(f'{part}: the treat target does not carry the facing the corgi turns to')
    acted = subprocess.run([sys.executable, os.path.join(HERE, 'acting_check.py'), folder], capture_output=True, text=True)
    if 'acting_check:' not in acted.stdout: problems.append(f'{part}: acting_check did not run — {acted.stderr.strip()[-600:]}'); return
    lines = acted.stdout.splitlines()
    for row in ("co_le_tan's hand on cun in view", 'cun in view at', "co_le_tan's hand rests on cun", 'co_le_tan giveTreat cun — hand reaches'):
        if not any(row in line and '✓' in line for line in lines): problems.append(f'{part}: ' + (' | '.join(line for line in lines if row in line) or f'no row "{row}"')[-500:])
    bad = [line for line in lines if '✗' in line and not any(k in line for k in KNOWN)]
    if bad: problems.append(f'{part}: ' + '\n'.join(bad)[-900:])
