"""Wave 136: a full shot backs up at most ×1.6 to take furniture in, not ×1.6 per piece (wave 135's country-yard demo, vertical: the full
shot of the girl walking over to hug her granny backed up 1157 → 1830 → 2314 → 2537 — the people a quarter of the frame high, the lower
half empty floor).

runtime/set3d.js `frameOn`, furniture: a full shot may back up to take a cut piece of furniture whole — ×1.6 (vertical) / ×1.35. Each piece,
then each pass over all of them, then the search for the place with fewest cuts, measured that limit from the distance the step BEFORE had
reached, so it compounded (×2.2 here). Now every step measures it from the distance before the furniture block (`furniture136`).

Wave 135's full shot of the girl, the cat and the granny then came out tighter and left the girl — nearer the camera than the granny —
with her head cut at the left edge (the frame is fitted flat). Rule `wide135` now backs that shot up in steps (to ×1.32) until everyone is
whole.

One part: the demo — acting_check passes but for wave 135's two known faults; through the hug beat the girl's head is at least 10 % of the
frame height (was 7.7–9.7 %); the girl-and-cat shots still take the granny whole (wave 135)."""
from .common import *
from .w135 import YARD135, KNOWN, PROBE as GRANNY

PROBE = ("(() => { try { const set = window.__set, tl = Object.values(window.__timelines)[0], turns = window.__sceneTimings.turns, H = innerHeight, out = [];"
         " for (let t = turns[2][0] + 0.4; t < turns[4][1] - 0.3; t += 0.4) { tl.seek(t, false); const p = set.actingProbe().find((a) => a.name === 'be');"
         "  if (p && p.headBox) out.push([+t.toFixed(2), +((p.headBox.y1 - p.headBox.y0) / H).toFixed(3)]); }"
         " return out; } catch (e) { return String(e.stack); } })()")


@case('backup136', parts=('backup136',), uses=('camera', 'script', 'pets', 'acting_check'))
def backup136(work, problems, part):
    path = os.path.join(work, f'{part}.txt')
    open(path, 'w', encoding='utf-8').write(YARD135)
    done = subprocess.run([sys.executable, os.path.join(HERE, 'script.py'), path], capture_output=True, text=True)
    if done.returncode != 0: problems.append(f'{part}: the script does not build: ' + (done.stderr or done.stdout).strip()[-400:]); return
    folder = os.path.join(work, part)
    acted = subprocess.run([sys.executable, os.path.join(HERE, 'acting_check.py'), folder], capture_output=True, text=True)
    bad = [line for line in acted.stdout.splitlines() if '✗' in line and not any(k in line for k in KNOWN)]
    if bad or 'acting_check:' not in acted.stdout: problems.append(f'{part}: ' + ('\n'.join(bad)[-900:] or acted.stderr.strip()[-900:]))
    got = page_eval(folder, PROBE)
    if not isinstance(got, list) or len(got) < 6: problems.append(f'{part}: could not probe the hug beat — {str(got)[:300]}'); return
    for t, share in got:
        if share < 0.1: problems.append(f'{part}: at {t} s, in the full shot of the hug, the girl\'s head is {share:.1%} of the frame height — want ≥ 10 % (the camera backed up too far)'); return
    seen = page_eval(folder, GRANNY)
    if not isinstance(seen, dict) or not seen.get('out'): problems.append(f'{part}: could not probe the girl-and-cat shots — {str(seen)[:300]}'); return
    W = seen['W']
    for t, x0, x1, how in seen['out']:
        if not ((x0 >= -2 and x1 <= W + 2) or x1 <= 2 or x0 >= W - 2): problems.append(f'{part}: at {t} s the granny\'s head is cut by the frame edge ({x0:.0f}…{x1:.0f} in {W}) — shot "{how}"'); return
