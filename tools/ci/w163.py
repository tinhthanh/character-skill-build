"""Wave 163: the vet's close shot keeps her chin in the frame (the clinic demo of wave 162, landscape: a vet, an owner and a cat on the table).

The vet says "Chị đừng lo, để tôi khám cho bé." (5.05–9.10 s) in a close shot. The cat on the exam table beside her peeked up at the
bottom of the frame, and the rule that lifts a close shot for whoever peeks up there (`frameOn`, the vertical pass) raised the camera
by 78 units. It checked only the close region, whose bottom is at 0.62 × the person's height. That sits ABOVE the chin of a chibi head
(the vet with her bun: chin 281, region bottom 325). Her whole line ran with her face pressed against the bottom edge, and her chin and
mouth were out of the frame.
- runtime/set3d.js `frameOn`: in a close shot, lifting or tightening the frame stops while the real bottom of the frame (less the slack
  for the camera's pitch) is still `CHIN163` × the head's height below the subject's chin. Otherwise the shot widens or shifts as for
  anyone else; here the cat is taken whole on the table beside her.

One part: the demo — over the vet's line her head box stays inside the frame (its bottom ≤ 95 % of the frame height) and acting_check
passes in full."""
from .common import *
from .w162 import CLINIC162


@case('vetchin163', parts=('vetchin163',), uses=('script', 'pets', 'acting_check'))
def vetchin163(work, problems, part):
    path = os.path.join(work, f'{part}.txt')
    open(path, 'w', encoding='utf-8').write(CLINIC162)
    done = subprocess.run([sys.executable, os.path.join(HERE, 'script.py'), path], capture_output=True, text=True)
    if done.returncode != 0: problems.append(f'{part}: the script does not build: ' + (done.stderr or done.stdout).strip()[-400:]); return
    folder = os.path.join(work, part)
    heads = page_eval(folder, "(() => { const tl = Object.values(window.__timelines)[0], set = window.__set, out = [];"
                              " for (let t = 5.3; t < 9.0; t += 0.5) { tl.seek(t, false); set.update();"
                              " const a = set.actingProbe().find((p) => p.name === 'bac_si'); out.push([+t.toFixed(1), a && a.headBox ? Math.round(a.headBox.y1) : null]); }"
                              " return JSON.stringify({ heads: out, H: innerHeight }); })()")
    if heads is None: problems.append(f'{part}: the page did not run'); return
    heads = json.loads(heads) if isinstance(heads, str) else heads
    for t, bottom in heads['heads']:
        if bottom is None: problems.append(f'{part}: the vet\'s head is not on screen at {t} s (her line, close shot)')
        elif bottom > 0.95 * heads['H']: problems.append(f'{part}: at {t} s the bottom of the vet\'s head is at {bottom} px of {heads["H"]} — her chin is out of the close shot')
    acted = subprocess.run([sys.executable, os.path.join(HERE, 'acting_check.py'), folder], capture_output=True, text=True)
    if 'acting_check:' not in acted.stdout: problems.append(f'{part}: acting_check did not run — {acted.stderr.strip()[-600:]}'); return
    bad = [line for line in acted.stdout.splitlines() if '✗' in line]
    if bad: problems.append(f'{part}: ' + '\n'.join(bad)[-900:])
