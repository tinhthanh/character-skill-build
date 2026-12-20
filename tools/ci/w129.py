"""Wave 129: a kneeling stroke after a fetch gets its own shot (wave 128's park demo, vertical: the girl throws the ball, the corgi runs out
and back — a medium shot of girl and dog widened ×2 to hold the run — then she kneels to stroke it, and the camera stayed on that wide shot:
two small figures in the middle of the park through the whole stroke).

runtime/set3d.js `direct`: a beat with the same subjects and size as the shot on screen kept it. A still beat (`mid`) now gets its own shot
when its own framing — by the core (head, shirt) — is tighter than `TIGHT129` (0.7) times the held one (rule log `loose129`). By the core,
because the box of the kneeling girl's leaning torso grows through the nested rotations (592 px for 342 px of drawing) and her plain medium
framing is as wide as the full shot.

One part: the park demo — acting_check passes; while the girl kneels and strokes the dog her head is at least 1.5 times as tall on screen
as during the fetch."""
from .common import *
from .w128 import PARK128

PROBE = ("(() => { try { const set = window.__set, tl = Object.values(window.__timelines)[0], turns = window.__sceneTimings.turns;"
         " const sample = (a, b) => { const out = []; for (let t = a; t < b; t += 0.25) { tl.seek(t, false); const p = set.actingProbe().find((x) => x.name === 'be');"
         "  if (p && p.headBox && p.core) out.push([+t.toFixed(2), p.headBox.y1 - p.headBox.y0, p.headBox.x1 - p.headBox.x0, p.core.x1 - p.core.x0]); } return out; };"
         " const fetch = turns[9], stroke = turns[10];"
         " return { fetch: sample(fetch[0] + 1.5, fetch[1] - 0.4), stroke: sample(stroke[0] + 1.5, stroke[1] - 1.2), loose: set.ruleLog.filter((r) => r.rule === 'loose129') }; } catch (e) { return String(e.stack); } })()")


@case('kneel129', parts=('kneel129',), uses=('camera', 'script', 'pets', 'acting_check'))
def kneel129(work, problems, part):
    path = os.path.join(work, f'{part}.txt')
    open(path, 'w', encoding='utf-8').write(PARK128)
    done = subprocess.run([sys.executable, os.path.join(HERE, 'script.py'), path], capture_output=True, text=True)
    if done.returncode != 0: problems.append(f'{part}: the script does not build: ' + (done.stderr or done.stdout).strip()[-400:]); return
    folder = os.path.join(work, part)
    acted = subprocess.run([sys.executable, os.path.join(HERE, 'acting_check.py'), folder], capture_output=True, text=True)
    if acted.returncode != 0: problems.append(f'{part}: ' + ('\n'.join(line for line in acted.stdout.splitlines() if '✗' in line)[-900:] or acted.stderr.strip()[-900:]))
    got = page_eval(folder, PROBE)
    if not isinstance(got, dict) or not got.get('fetch') or not got.get('stroke'): problems.append(f'{part}: could not probe the fetch and the stroke — {str(got)[:300]}'); return
    far = sorted(h for t, h, w, c in got['fetch'])[len(got['fetch']) // 2]
    for t, h, w, c in got['stroke']:
        if h < 1.5 * far: problems.append(f'{part}: at {t} s, stroking the dog, her head is {h:.0f} px tall — the fetch shot had {far:.0f} px (want ≥ ×1.5): the wide shot was kept'); break
