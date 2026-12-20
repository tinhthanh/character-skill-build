"""Wave 126: a skirt covers the lap when sitting turned (wave 125's living-room demo, vertical: the grandmother sits on the sofa turned three
quarters, and her long skirt was a blade from the waist down to the knee — "thighs like a plank").

Sitting turned (`sideSit`), both thighs fold level the same way, so the skirt's two hem corners — one at the outer edge of each thigh — sit
far apart in height and the waist-to-hem quad slants across under the thighs. runtime/rig-svg.js: sitting turned, the skirt goes from the
waist along the TOP of the thighs to the knee, rounds over it, falls to the hem (down the shins when it is longer than the thigh) and comes
back under the thighs to the seat. `actingProbe()` reports `skirt`: the share of points along both thighs (hip → knee) inside the skirt.

One part: the living-room demo — acting_check passes; through the scene the grandmother sits and her skirt covers her thighs (`skirt` ≥ 0.9
at every moment probed)."""
from .common import *
from .w125 import HOME125

PROBE = ("(() => { const set = window.__set, tl = Object.values(window.__timelines)[0], out = [];"
         " for (let t = 0.5; t < window.__sceneTimings.duration - 0.5; t += 1.5) { tl.seek(t, false); const p = set.actingProbe().find((a) => a.name === 'ba'); if (p) out.push([+t.toFixed(2), p.seated, p.skirt]); }"
         " return out; })()")


@case('skirt126', parts=('skirt126',), uses=('script', 'seated', 'acting_check'))
def skirt126(work, problems, part):
    path = os.path.join(work, f'{part}.txt')
    open(path, 'w', encoding='utf-8').write(HOME125)
    done = subprocess.run([sys.executable, os.path.join(HERE, 'script.py'), path], capture_output=True, text=True)
    if done.returncode != 0: problems.append(f'{part}: the script does not build: ' + (done.stderr or done.stdout).strip()[-400:]); return
    folder = os.path.join(work, part)
    acted = subprocess.run([sys.executable, os.path.join(HERE, 'acting_check.py'), folder], capture_output=True, text=True)
    if acted.returncode != 0: problems.append(f'{part}: ' + ('\n'.join(line for line in acted.stdout.splitlines() if '✗' in line)[-900:] or acted.stderr.strip()[-900:]))
    got = page_eval(folder, PROBE)
    if not isinstance(got, list) or len(got) < 8: problems.append(f'{part}: could not probe the scene — {str(got)[:300]}'); return
    for t, seated, skirt in got:
        if not seated: problems.append(f'{part}: at {t} s the grandmother is not sitting'); return
        if skirt is None or skirt < 0.9: problems.append(f'{part}: at {t} s her skirt covers {skirt} of her thighs — want ≥ 0.9 (a blade across, not over the lap)'); return
