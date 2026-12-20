"""Wave 121: a medium shot can be fixed for a person at its edge (wave 119's street demo, vertical: after handing the teddy bear over, the man
stands right beside the girl; in his line "Không có gì, lần sau giữ kỹ nha bé." 18–21 % of her head sat at the left edge for the whole line).

Wave 114's rule (`others114`) saw it and searched for a camera move that clears her — and refused every one: it wanted the subject "whole",
measured with `framing()`, and `framing()` reports the man cut by the BOTTOM edge — which is what a medium shot is (from the waist up). In a
medium shot no fix could ever be accepted: all three `others114` attempts of the demo said `fixed: false`. runtime/set3d.js: only the left,
right and top edges count against the subject. The demo's line is fixed by moving 48 and in to ×0.88.

One part: the street demo — through the man's line, every 0.2 s, the girl's head is wholly out of the frame or wholly in it, and the rule
log says that beat was fixed."""
from .common import *
from .w119 import WORDS119

PROBE = ("(() => { const set = window.__set, tl = Object.values(window.__timelines)[0], turns = window.__sceneTimings.turns, W = innerWidth, [a, b] = turns[turns.length - 2], out = [];"
         " for (let t = a + 0.2; t < b - 0.1; t += 0.2) { tl.seek(t, false); const g = set.actingProbe().find((p) => p.name === 'be'); out.push([+t.toFixed(2), g && g.headBox ? [g.headBox.x0, g.headBox.x1] : null]); }"
         " return { W, at: out, rule: set.ruleLog.filter((r) => r.rule === 'others114' && Math.abs(r.t - a) < 0.5) }; })()")


@case('edge121', parts=('edge121',), uses=('camera', 'script'))
def edge121(work, problems, part):
    path = os.path.join(work, f'{part}.txt')
    open(path, 'w', encoding='utf-8').write(WORDS119.format(frame='tiktok'))
    done = subprocess.run([sys.executable, os.path.join(HERE, 'script.py'), path], capture_output=True, text=True)
    if done.returncode != 0: problems.append(f'{part}: the script does not build: ' + (done.stderr or done.stdout).strip()[-400:]); return
    got = page_eval(os.path.join(work, part), PROBE)
    if not isinstance(got, dict) or len(got.get('at') or []) < 8: problems.append(f'{part}: could not probe the scene — {str(got)[:300]}'); return
    W = got['W']
    for t, h in got['at']:
        if not h or h[1] <= h[0]: continue
        seen = max(0.0, min(h[1], W) - max(h[0], 0)) / (h[1] - h[0])
        if 0.0 < seen < 0.97: problems.append(f'{part}: at {t} s, in the man\'s line, {seen:.0%} of the girl\'s head shows at the frame edge'); break
    if got['rule'] and not all(r.get('fixed') for r in got['rule']): problems.append(f'{part}: others114 found the girl at the edge and could not fix it — {got["rule"]}')
