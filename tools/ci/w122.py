"""Wave 122: hidden parts are not measured (wave 119's street demo, vertical: in the girl's last line "Dạ, con cảm ơn chú!" wave 114's rule
`others114` reported the man "cut" at the frame edge ten times — nothing of him showed — and refused every camera move, and in his own line
a fix was only accepted by luck).

A person's drawing keeps parts hidden by opacity — the hand item put away or given away (`itemL` / `itemR`: the teddy bear after the
hand-over), seven spare hand shapes (`data-tay`), tears, sweat. getBoundingClientRect counts them all: the man's body measured 150 px wider
than he is drawn, and in a medium shot 1300 px wide on a 1080 px frame. runtime/set3d.js: `drawnRect(el, true)` leaves them out —
`framing()` and the new `core` box of `actingProbe()` (head + torso as drawn) use it; `others114` does not count a person whose loose shot box
(`body`) is at the edge while nothing of their drawing is in the frame, and its subject is "whole" while their HEAD is in the frame (a speaker's
hand swung past the edge is what a medium shot is).

One part: the street demo — every `others114` entry of the scene is fixed; through the girl's last line nothing of the man (head or drawn
body) is cut by the frame edge; after the hand-over the man's drawn body is no wider than his loose shot box."""
from .common import *
from .w119 import WORDS119

PROBE = ("(() => { const set = window.__set, tl = Object.values(window.__timelines)[0], turns = window.__sceneTimings.turns, W = innerWidth, [a, b] = turns[turns.length - 1], out = [];"
         " for (let t = a + 0.2; t < b - 0.1; t += 0.2) { tl.seek(t, false); const c = set.actingProbe().find((p) => p.name === 'chu'); out.push([+t.toFixed(2), c && c.core ? [c.core.x0, c.core.x1] : null, c && c.headBox ? [c.headBox.x0, c.headBox.x1] : null, c && c.body ? [c.body.x0, c.body.x1] : null]); }"
         " return { W, at: out, rule: set.ruleLog.filter((r) => r.rule === 'others114') }; })()")


@case('hidden122', parts=('hidden122',), uses=('camera', 'script'))
def hidden122(work, problems, part):
    path = os.path.join(work, f'{part}.txt')
    open(path, 'w', encoding='utf-8').write(WORDS119.format(frame='tiktok'))
    done = subprocess.run([sys.executable, os.path.join(HERE, 'script.py'), path], capture_output=True, text=True)
    if done.returncode != 0: problems.append(f'{part}: the script does not build: ' + (done.stderr or done.stdout).strip()[-400:]); return
    got = page_eval(os.path.join(work, part), PROBE)
    if not isinstance(got, dict) or len(got.get('at') or []) < 8: problems.append(f'{part}: could not probe the scene — {str(got)[:300]}'); return
    W = got['W']
    if not all(r.get('fixed') for r in got['rule']): problems.append(f'{part}: others114 found someone at the edge and could not fix it — {got["rule"]}')
    if any(row[1] is None for row in got['at']): problems.append(f'{part}: actingProbe has no `core` box for the man'); return
    for t, core, head, body in got['at']:
        for what, box in (('drawn body', core), ('head', head)):
            if not box or box[1] <= box[0]: continue
            seen = max(0.0, min(box[1], W) - max(box[0], 0)) / (box[1] - box[0])
            if 0.02 < seen < 0.97: problems.append(f'{part}: at {t} s, in the girl\'s last line, {seen:.0%} of the man\'s {what} shows at the frame edge'); return
        if body and core[1] - core[0] > 1.05 * (body[1] - body[0]): problems.append(f'{part}: at {t} s the man\'s drawn body {core[1] - core[0]:.0f} px is wider than his shot box {body[1] - body[0]:.0f} px — hidden parts measured'); return
