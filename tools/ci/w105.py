"""Wave 105: an angry face shows it (after the wave 104 demo — "Anh ăn gian! Thua thì phải chịu chứ!" said angry: the brows a little down,
the mouth flat — while talking the anger did not read; the angry face had no mark at all, unlike wave 72's four moods).

`angry` (runtime/person/face72.js) gets a comic mark, channel `gian105`: a red anger vein (four separate arcs bowing to the centre, the
"💢" sign) at the corner of the forehead, and a red forehead just above the brows. Like the wave 72 marks it is held through a spoken
line (`_tone`) and shows with `express('angry')`.

One part: a girl in a vertical frame says a line angry, one happy, and makes an angry face without words. At 30 / 50 / 70 % of each the
face is measured (`set.careProbe()` → `c72`: `anger`, `vein`, `brows`)."""
from .common import *


SCENE105 = {'id': 'angry105', 'camera': 'auto', 'width': 1080, 'height': 1920, 'set': {'preset': 'living-room'},
            'characters': [{'name': 'be', 'id': 'girl', 'x': -150, 'z': -560}],
            'script': [{'who': 'be', 'say': 'Anh ăn gian! Thua thì phải chịu chứ!', 'mood': 'angry', 'view': {'on': ['be'], 'size': 'close'}},
                       {'who': 'be', 'say': 'Thôi được rồi, mình chơi lại nha!', 'mood': 'happy', 'view': {'on': ['be'], 'size': 'close'}},
                       {'who': 'be', 'mood': 'angry', 'view': {'on': ['be'], 'size': 'close'}},
                       {'who': 'be', 'say': 'Lần này em không nhường nữa đâu.', 'view': {'on': ['be'], 'size': 'close'}}]}
PROBE = ("(() => { const tl = Object.values(window.__timelines)[0], spans = window.__sceneTimings.turns.slice(0, 4), out = [];"
         " for (const [a, b] of spans) out.push([0.3, 0.5, 0.7].map((f) => { tl.seek(a + (b - a) * f, false); return window.__set.careProbe().be.c72; }));"
         " return out; })()")


@case('angry105', parts=('angry105',), uses=('explain', 'express', 'mood', 'careProbe'))
def angry105(work, problems, part):
    path = os.path.join(os.path.dirname(STAGE), f'_check_{scratch(part)}.json')
    try:
        json.dump(SCENE105, open(path, 'w', encoding='utf-8'), ensure_ascii=False)
        done = build(path, os.path.join(work, part))
    finally:
        if os.path.exists(path): os.remove(path)
    if done.returncode != 0: problems.append(f'{part}: the scene does not build: ' + done.stderr.strip()[-400:]); return
    folder = os.path.join(work, part)
    got = page_eval(folder, PROBE)
    if not isinstance(got, list) or len(got) != 4: problems.append(f'{part}: could not probe the face — {str(got)[:300]}'); return
    for what, angry, samples in (('the angry line', True, got[0]), ('the happy line', False, got[1]), ('the angry face without words', True, got[2]), ('the plain line after it', False, got[3])):
        marked = [c for c in samples if c and (c.get('anger') or 0) >= 0.9 and c.get('vein')]
        if angry and len(marked) < 3:
            problems.append(f'{part}: {what} does not show the anger vein ({len(marked)} of 3 moments) — ' + '; '.join(f'anger {c.get("anger")}, vein {bool(c.get("vein"))}, brows {c.get("brows")}' for c in samples if c))
        if angry and any(c and (c.get('brows') or 0) > -0.5 for c in samples): problems.append(f'{part}: {what} — the brows are not drawn down ({[c.get("brows") for c in samples if c]})')
        if not angry and any(c and ((c.get('anger') or 0) > 0.05 or c.get('vein')) for c in samples): problems.append(f'{part}: {what} shows the anger vein')
