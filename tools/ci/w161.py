"""Wave 161: the man walking over to stroke the dog keeps his medium shot (the street demo of wave 152, vertical).

The auto director's beat "anh + cho, medium, mid" runs from the woman making room, through his 358-unit walk from her side to the dog, to
the stroke. Its medium is framed at the middle of the beat (the action). The check for other people cut at the edge (`others114`) ran
over the WHOLE beat, though: while he still stood beside her she was "cut", no shift cleared her, and the shot that takes everyone whole
(`with131` / `wide135`) had to cover his whole walk. It ended at 1.74 × the full shot: three people 15 % of the vertical frame for almost
seven seconds, half of it sky.
- runtime/set3d.js `direct`: a `mid` beat checks the edges from the middle of the beat on, like its own medium. The camera holds the
  medium where the stroke happens: she walks out of the frame (~1.2 s) and he walks in.

One part: the demo — the beat keeps its medium (`how` "medium", under `MEDIUM_WIDE` of the full shot) and acting_check passes in full."""
from .common import *
from .w152 import STREET152


@case('midbeat161', parts=('midbeat161',), uses=('script', 'pets', 'acting_check'))
def midbeat161(work, problems, part):
    path = os.path.join(work, f'{part}.txt')
    open(path, 'w', encoding='utf-8').write(STREET152)
    done = subprocess.run([sys.executable, os.path.join(HERE, 'script.py'), path], capture_output=True, text=True)
    if done.returncode != 0: problems.append(f'{part}: the script does not build: ' + (done.stderr or done.stdout).strip()[-400:]); return
    folder = os.path.join(work, part)
    shots = page_eval(folder, "JSON.stringify((window.__set.shotLog || []).filter((e) => e.subjects.join() === 'anh,cho' && e.size === 'medium'))")
    if shots is None: problems.append(f'{part}: the page did not run'); return
    shots = json.loads(shots) if isinstance(shots, str) else shots
    if not shots: problems.append(f'{part}: no medium beat of anh and cho in the shot log')
    for shot in shots:
        if shot.get('how') != 'medium' or shot.get('final', 9) > 0.85:
            problems.append(f'{part}: the medium beat of anh walking over to the dog at {shot.get("t")} s became "{shot.get("how")}" at {shot.get("final")} × the full shot (want "medium", ≤ 0.85)')
    acted = subprocess.run([sys.executable, os.path.join(HERE, 'acting_check.py'), folder], capture_output=True, text=True)
    if 'acting_check:' not in acted.stdout: problems.append(f'{part}: acting_check did not run — {acted.stderr.strip()[-600:]}'); return
    bad = [line for line in acted.stdout.splitlines() if '✗' in line]
    if bad: problems.append(f'{part}: ' + '\n'.join(bad)[-900:])
