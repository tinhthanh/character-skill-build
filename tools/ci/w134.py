"""Wave 134: a pat on a person's head lands on the head (wave 133's living-room demo, landscape: "mẹ → bé: xoa đầu" — the mother's hand
stopped at the boy's ear, 130 px below the top of his head, hidden behind it: all one saw was an arm round his neck).

Two causes:
- tools/scenelib/steps.py: a stroke aimed at the middle of the face ('head'), as for a pet. The stroker stands a layer behind the person
  stroked, so the hand went behind that face. A stroke on a PERSON now aims at the top of the head ('crown').
- runtime/person/presenter.js `_reachLow`: the upper arm stopped at the shoulder line (95°). Chibi heads are big: the boy's crown is at his
  mother's eyes, above her shoulder, so the hand could not get there. Aimed at a person, the arm now rises up to `REACH_UP134` (165°).

One part: the demo — acting_check passes; through the middle of the pat the mother's stroking hand is up at the top of the boy's head (its
top no lower than 5 % of his head's height below the head's top) and over his head (it overlaps the head across)."""
from .common import *
from .w133 import HOME133

PROBE = ("(() => { try { const set = window.__set, tl = Object.values(window.__timelines)[0], turns = window.__sceneTimings.turns, out = [];"
         " const me = document.querySelector('[data-name=\"me\"]'); if (!me) return 'no mother'; const [a, b] = turns[turns.length - 1];"
         " for (let t = a + 0.8; t < b - 0.4; t += 0.25) { tl.seek(t, false); const head = (set.actingProbe().find((p) => p.name === 'be') || {}).headBox; if (!head) continue;"
         "  const mid = (head.x0 + head.x1) / 2, hands = [...me.querySelectorAll('[id$=\"-coTayL\"], [id$=\"-coTayR\"]')].map((el) => el.getBoundingClientRect()).filter((r) => r.width > 0);"
         "  if (!hands.length) continue; const h = hands.reduce((p, q) => Math.abs((q.left + q.right) / 2 - mid) < Math.abs((p.left + p.right) / 2 - mid) ? q : p);"
         "  out.push([+t.toFixed(2), h.top, h.left, h.right, head.y0, head.y1, head.x0, head.x1]); }"
         " return out; } catch (e) { return String(e.stack); } })()")


@case('pat134', parts=('pat134',), uses=('script', 'pets', 'acting_check'))
def pat134(work, problems, part):
    path = os.path.join(work, f'{part}.txt')
    open(path, 'w', encoding='utf-8').write(HOME133)
    done = subprocess.run([sys.executable, os.path.join(HERE, 'script.py'), path], capture_output=True, text=True)
    if done.returncode != 0: problems.append(f'{part}: the script does not build: ' + (done.stderr or done.stdout).strip()[-400:]); return
    folder = os.path.join(work, part)
    acted = subprocess.run([sys.executable, os.path.join(HERE, 'acting_check.py'), folder], capture_output=True, text=True)
    if acted.returncode != 0: problems.append(f'{part}: ' + ('\n'.join(line for line in acted.stdout.splitlines() if '✗' in line)[-900:] or acted.stderr.strip()[-900:]))
    got = page_eval(folder, PROBE)
    if not isinstance(got, list) or len(got) < 4: problems.append(f'{part}: could not probe the pat — {str(got)[:300]}'); return
    for t, top, left, right, y0, y1, x0, x1 in got:
        if top > y0 + 0.05 * (y1 - y0): problems.append(f'{part}: at {t} s the mother\'s hand is {top - y0:.0f} px below the top of the boy\'s head ({(top - y0) / (y1 - y0):.0%} of it) — not on his head'); return
        if right < x0 or left > x1: problems.append(f'{part}: at {t} s the mother\'s hand ({left:.0f}…{right:.0f}) is not over the boy\'s head ({x0:.0f}…{x1:.0f})'); return
