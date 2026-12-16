"""Wave 108: a round mouth is an O (after the wave 107 frames — "Ủa, sao em ra nhanh vậy?" said surprised: the mouth now stayed open and kept
talking, but it was drawn as a half moon — the upper lip flat, the bottom curved, a band of teeth across the top. That reads "talking", not "O").

runtime/rig-svg.js `_drawMouth`: pursed lips (`chum` — the round mouth of surprise, the "ô/u" mouth shape) lift the upper lip into an arch
(`nhac` = mo·(0.26 + 0.34·chum)), so the mouth corners sit near the middle of the opening, and they cover most of the teeth (the teeth band ×
(1 − 0.75·chum)). A mouth without `chum` is drawn as before.

The shape is measured on the drawing (`set.careProbe()` → `c72.corners`: where the mouth corners sit on the opening's height — 0 at the top,
a "D" lying down; 0.5 in the middle, an "O"). One part: a boy says a line surprised, then one happy; the mouth is sampled every 0.1 s from
10 % to 85 % of each line, wherever it is open."""
from .common import *


SCENE108 = {'id': 'oval108', 'camera': 'auto', 'width': 1080, 'height': 1920, 'set': {'preset': 'living-room'},
            'characters': [{'name': 'anh', 'id': 'boy', 'x': -150, 'z': -560}],
            'script': [{'who': 'anh', 'say': 'Ủa, sao em ra nhanh vậy? Không tính, chơi lại!', 'mood': 'surprised', 'view': {'on': ['anh'], 'size': 'close'}},
                       {'who': 'anh', 'say': 'Thôi được rồi, lần này anh chịu thua em vậy.', 'mood': 'happy', 'view': {'on': ['anh'], 'size': 'close'}}]}
PROBE = ("(() => { const tl = Object.values(window.__timelines)[0], spans = window.__sceneTimings.turns.slice(0, 2), out = [];"
         " for (const [a, b] of spans) { const row = []; for (let t = a + (b - a) * 0.1; t <= a + (b - a) * 0.85; t += 0.1) { tl.seek(t, false); const c = window.__set.careProbe().anh.c72;"
         " if (c.open > 0.3 && c.corners != null) row.push(c.corners); } out.push(row); } return out; })()")
O108 = 0.38              # the round mouth's corners sit at least this far down the opening (the old drawing: about 0.26 at most)


@case('oval108', parts=('oval108',), uses=('explain', 'mood', 'careProbe'))
def oval108(work, problems, part):
    path = os.path.join(os.path.dirname(STAGE), f'_check_{scratch(part)}.json')
    try:
        json.dump(SCENE108, open(path, 'w', encoding='utf-8'), ensure_ascii=False)
        done = build(path, os.path.join(work, part))
    finally:
        if os.path.exists(path): os.remove(path)
    if done.returncode != 0: problems.append(f'{part}: the scene does not build: ' + done.stderr.strip()[-400:]); return
    got = page_eval(os.path.join(work, part), PROBE)
    if not isinstance(got, list) or len(got) != 2 or not all(isinstance(r, list) and len(r) >= 10 for r in got): problems.append(f'{part}: could not probe the mouth — {str(got)[:300]}'); return
    sur, happy = got
    flat = [c for c in sur if c < O108]
    if flat: problems.append(f'{part}: the surprised mouth is a half moon, not an O — corners at {sorted(flat)[:6]} of the opening (want ≥ {O108})')
    if sorted(happy)[len(happy) // 2] > 0.2: problems.append(f'{part}: the happy line\'s mouth changed shape (corners {sorted(happy)}) — only pursed lips should round it')
