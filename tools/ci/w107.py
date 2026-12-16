"""Wave 107: the round mouth of surprise keeps talking (after wave 106's own demo frames — "Ủa, sao em ra nhanh vậy? Không tính, chơi lại!" said
surprised).

Two faults of the round mouth (runtime/person/speech.js `_tone().mouth`, `_khauHinh`):
- every fifth syllable is a short breath (`giam` 0.35), and the 0.35 was applied AFTER the round mouth's floor, so the surprised mouth fell to
  0.21 open mid-line — a slit, for a fifth of a second, every five syllables;
- the floor was a `max`, so every mouth shape opening less than 0.6 became 0.6: the mouth stood still for about 1.5 s mid-line, not talking.
Now the round mouth maps each shape onto [0.6, 1] (0 → 0.6, 1 → 1) and the breath syllable does not close below the shape between syllables.

One part: a boy in a vertical frame says a long line surprised, then a plain line. The mouth is sampled every 0.05 s from 10 % to 85 % of
each line (`set.careProbe()` → `c72.open`)."""
from .common import *


SCENE107 = {'id': 'round107', 'camera': 'auto', 'width': 1080, 'height': 1920, 'set': {'preset': 'living-room'},
            'characters': [{'name': 'anh', 'id': 'boy', 'x': -150, 'z': -560}],
            'script': [{'who': 'anh', 'say': 'Ủa, sao em ra nhanh vậy? Không tính, chơi lại! Anh còn chưa kịp nhìn thấy gì hết trơn mà.', 'mood': 'surprised', 'view': {'on': ['anh'], 'size': 'close'}},
                       {'who': 'anh', 'say': 'Thôi được rồi, lần này anh chịu thua em vậy.', 'view': {'on': ['anh'], 'size': 'close'}}]}
PROBE = ("(() => { const tl = Object.values(window.__timelines)[0], spans = window.__sceneTimings.turns.slice(0, 2), out = [];"
         " for (const [a, b] of spans) { const row = []; for (let t = a + (b - a) * 0.1; t <= a + (b - a) * 0.85; t += 0.05) { tl.seek(t, false); row.push(window.__set.careProbe().anh.c72.open); } out.push(row); }"
         " return out; })()")
FLOOR107 = 0.58          # the round mouth never closes below this mid-line (ROUND106 0.6, a little slack for the tween)
STILL107 = 0.8           # seconds: no stretch this long with the mouth standing still …
MOVE107 = 0.05           # … (moving less than this)


@case('round107', parts=('round107',), uses=('explain', 'mood', 'careProbe'))
def round107(work, problems, part):
    path = os.path.join(os.path.dirname(STAGE), f'_check_{scratch(part)}.json')
    try:
        json.dump(SCENE107, open(path, 'w', encoding='utf-8'), ensure_ascii=False)
        done = build(path, os.path.join(work, part))
    finally:
        if os.path.exists(path): os.remove(path)
    if done.returncode != 0: problems.append(f'{part}: the scene does not build: ' + done.stderr.strip()[-400:]); return
    got = page_eval(os.path.join(work, part), PROBE)
    if not isinstance(got, list) or len(got) != 2 or not all(isinstance(r, list) and len(r) > 30 for r in got): problems.append(f'{part}: could not probe the mouth — {str(got)[:300]}'); return
    sur, plain = got
    low = min(sur)
    if low < FLOOR107: problems.append(f'{part}: the surprised mouth falls to {low} open mid-line (a slit) — it should stay round, ≥ {FLOOR107}')
    n = int(STILL107 / 0.05)
    still = [i for i in range(len(sur) - n) if max(sur[i:i + n + 1]) - min(sur[i:i + n + 1]) < MOVE107]
    if still: problems.append(f'{part}: the surprised mouth stands still for {STILL107} s from sample {still[0]} ({sur[still[0]:still[0] + n + 1]}) — it does not talk')
    if min(plain) > 0.3: problems.append(f'{part}: the plain line never closes its mouth (lowest {min(plain)}) — the round floor leaked into a line without a mood')
