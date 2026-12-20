"""Wave 115: an O is as tall as it is wide-ish (the round mouth of surprise, after waves 106–108: it stayed open, kept talking and was arched
into an O shape — but it was still a wide oval lying down, height / width 0.44 at the median, the mouth of someone saying "e").

runtime/rig-svg.js `_drawMouth`: pursed lips (`chum`) narrow the mouth more and open it deeper — width × (1 − 0.8·chum) instead of
(1 − 0.55·chum), opening × (1 + 0.9·chum) instead of (1 + 0.55·chum). A mouth without `chum` is drawn exactly as before.

Wave 108's scene: a boy says a line surprised, then one happy. Where the mouth is open, its height / width (`c72.oval`) has a median of at
least 0.6 in the surprised line; the happy line's mouth stays a wide smile (median ≤ 0.35)."""
from .common import *
from .w108 import SCENE108


PROBE = ("(() => { const tl = Object.values(window.__timelines)[0], spans = window.__sceneTimings.turns.slice(0, 2), out = [];"
         " for (const [a, b] of spans) { const row = []; for (let t = a + (b - a) * 0.1; t <= a + (b - a) * 0.85; t += 0.1) { tl.seek(t, false); const c = window.__set.careProbe().anh.c72;"
         " if (c.open > 0.3 && c.oval != null) row.push(c.oval); } out.push(row.sort((x, y) => x - y)); } return out; })()")
O115 = 0.6


@case('o115', parts=('o115',), uses=('explain', 'mood', 'careProbe'))
def o115(work, problems, part):
    path = os.path.join(os.path.dirname(STAGE), f'_check_{scratch(part)}.json')
    try:
        json.dump(dict(SCENE108, id='o115'), open(path, 'w', encoding='utf-8'), ensure_ascii=False)
        done = build(path, os.path.join(work, part))
    finally:
        if os.path.exists(path): os.remove(path)
    if done.returncode != 0: problems.append(f'{part}: the scene does not build: ' + done.stderr.strip()[-400:]); return
    got = page_eval(os.path.join(work, part), PROBE)
    if not isinstance(got, list) or len(got) != 2 or not all(isinstance(r, list) and len(r) >= 10 for r in got): problems.append(f'{part}: could not probe the mouth — {str(got)[:300]}'); return
    sur, happy = (row[len(row) // 2] for row in got)
    if sur < O115: problems.append(f'{part}: the surprised mouth is a wide oval, not an O — height / width {sur} at the median (want ≥ {O115})')
    if happy > 0.35: problems.append(f'{part}: the happy line\'s mouth changed shape — height / width {happy} at the median (want ≤ 0.35)')
