"""Wave 106: a surprised face shows it (after the wave 104 demo — "Ủa, sao em ra nhanh vậy? Không tính, chơi lại!" said surprised: brows up,
eyes a little wide, but between syllables the mouth fell to 0.28 open — a thin line, the face of any plain line; nothing marked the surprise).

`surprised` (runtime/person/face72.js) gets a comic mark, channel `soc106`: six short "shock" strokes fanning out around the top of the head,
three on each side. Like the wave 72 / 105 marks it is held through a spoken line (`_tone`) and shows with `express('surprised')`. And the
round mouth of surprise (runtime/person/speech.js, wave 96) does not close below 0.6 between syllables, rounded to the face's full `chum`.

One part: a boy in a vertical frame says a line surprised, one happy, makes a surprised face without words, then a plain line. At 30 / 50 / 70 %
of each the face is measured (`set.careProbe()` → `c72`: `surprise`, `shock`, `open`, `round`)."""
from .common import *


SCENE106 = {'id': 'surprised106', 'camera': 'auto', 'width': 1080, 'height': 1920, 'set': {'preset': 'living-room'},
            'characters': [{'name': 'anh', 'id': 'boy', 'x': -150, 'z': -560}],
            'script': [{'who': 'anh', 'say': 'Ủa, sao em ra nhanh vậy? Không tính, chơi lại!', 'mood': 'surprised', 'view': {'on': ['anh'], 'size': 'close'}},
                       {'who': 'anh', 'say': 'Thôi được rồi, anh chịu thua em đó.', 'mood': 'happy', 'view': {'on': ['anh'], 'size': 'close'}},
                       {'who': 'anh', 'mood': 'surprised', 'view': {'on': ['anh'], 'size': 'close'}},
                       {'who': 'anh', 'say': 'Lần sau anh sẽ thắng cho coi.', 'view': {'on': ['anh'], 'size': 'close'}}]}
PROBE = ("(() => { const tl = Object.values(window.__timelines)[0], spans = window.__sceneTimings.turns.slice(0, 4), out = [];"
         " for (const [a, b] of spans) out.push([0.3, 0.5, 0.7].map((f) => { tl.seek(a + (b - a) * f, false); return window.__set.careProbe().anh.c72; }));"
         " return out; })()")


@case('surprised106', parts=('surprised106',), uses=('explain', 'express', 'mood', 'careProbe'))
def surprised106(work, problems, part):
    path = os.path.join(os.path.dirname(STAGE), f'_check_{scratch(part)}.json')
    try:
        json.dump(SCENE106, open(path, 'w', encoding='utf-8'), ensure_ascii=False)
        done = build(path, os.path.join(work, part))
    finally:
        if os.path.exists(path): os.remove(path)
    if done.returncode != 0: problems.append(f'{part}: the scene does not build: ' + done.stderr.strip()[-400:]); return
    folder = os.path.join(work, part)
    got = page_eval(folder, PROBE)
    if not isinstance(got, list) or len(got) != 4: problems.append(f'{part}: could not probe the face — {str(got)[:300]}'); return
    for what, surprised, samples in (('the surprised line', True, got[0]), ('the happy line', False, got[1]), ('the surprised face without words', True, got[2]), ('the plain line after it', False, got[3])):
        marked = [c for c in samples if c and (c.get('surprise') or 0) >= 0.9 and c.get('shock')]
        if surprised and len(marked) < 3:
            problems.append(f'{part}: {what} does not show the shock strokes ({len(marked)} of 3 moments) — ' + '; '.join(f'surprise {c.get("surprise")}, shock {bool(c.get("shock"))}' for c in samples if c))
        if surprised and any(c and ((c.get('open') or 0) < 0.55 or (c.get('round') or 0) < 0.55) for c in samples):
            problems.append(f'{part}: {what} — the mouth is not held round and open ({[(c.get("open"), c.get("round")) for c in samples if c]})')
        if not surprised and any(c and ((c.get('surprise') or 0) > 0.05 or c.get('shock')) for c in samples): problems.append(f'{part}: {what} shows the shock strokes')
