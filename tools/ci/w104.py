"""Wave 104: a line that starts laughing laughs (after the wave 101 demo — "Ha ha, vậy là nó ghét anh rồi!" said laughing came out as a
mild smile: a talking face keeps only a part of its mood, the eyes squeezed 35 %).

`explain` (runtime/person/speech.js): a line in the laughing or happy mood that starts with two or more laughter syllables ("Ha ha",
"Hi hi", "Hì hì hì", "Hahaha", "Khà khà", "Hô hô" — `_laughHead`) plays them as laughter (`_laughBurst`, like `laugh()`): eyes
squeezed shut, the mouth wide open and closing on each "ha", the head back, the shoulders bouncing, the cheeks red; then the rest of the
line is spoken with the laughing face as before. One such syllable is not laughter ("Hà Nội đẹp quá!").

One part: a girl in a vertical frame says "Ha ha, …" laughing, "Hì hì hì, …" happy, the same words without the laughter laughing, and
"Hà Nội đẹp quá!" happy. The face is measured every 0.1 s (`set.careProbe()` → `c72`)."""
from .common import *


LINES104 = [('Ha ha, vậy là nó ghét anh rồi đó!', 'laughing', 2), ('Hì hì hì, em thắng anh rồi nha!', 'happy', 3),
            ('Vậy là nó ghét anh rồi đó!', 'laughing', 0), ('Hà Nội đẹp quá đi mất thôi!', 'happy', 0)]
SCENE104 = {'id': 'laugh104', 'camera': 'auto', 'width': 1080, 'height': 1920, 'set': {'preset': 'living-room'},
            'characters': [{'name': 'be', 'id': 'girl', 'x': -150, 'z': -560}],
            'script': [{'who': 'be', 'say': text, 'mood': mood, 'view': {'on': ['be'], 'size': 'close'}} for text, mood, _ in LINES104]}
PROBE = ("(() => { const tl = Object.values(window.__timelines)[0], lines = %s;"
         " return lines.map(([a, b]) => { const out = []; for (let t = a; t < b - 0.1; t += 0.1) { tl.seek(t, false); const c = window.__set.careProbe().be.c72; out.push([+(t - a).toFixed(2), c.shut, c.open, c.blush]); } return out; }); })()")


@case('laugh104', parts=('laugh104',), uses=('explain', 'mood', 'careProbe'))
def laugh104(work, problems, part):
    path = os.path.join(os.path.dirname(STAGE), f'_check_{scratch(part)}.json')
    try:
        json.dump(SCENE104, open(path, 'w', encoding='utf-8'), ensure_ascii=False)
        done = build(path, os.path.join(work, part))
    finally:
        if os.path.exists(path): os.remove(path)
    if done.returncode != 0: problems.append(f'{part}: the scene does not build: ' + done.stderr.strip()[-400:]); return
    folder = os.path.join(work, part)
    html = open(os.path.join(folder, 'index.html'), encoding='utf-8').read()
    if "['explain'" not in html: problems.append(f'{part}: the lines are not spoken with "explain"'); return
    lines = json.load(open(os.path.join(folder, 'timings.json'), encoding='utf-8'))['lines']
    if len(lines) != len(LINES104): problems.append(f'{part}: {len(lines)} lines timed, want {len(LINES104)}'); return
    got = page_eval(folder, PROBE % json.dumps([[line['start'], line['end']] for line in lines]))
    if not isinstance(got, list) or len(got) != len(LINES104): problems.append(f'{part}: could not probe the face — {str(got)[:300]}'); return
    for (text, mood, n), line, samples in zip(LINES104, lines, got):
        syll = (line['end'] - line['start']) / max(1, len(text.split()))      # ~ một âm tiết (giây)
        laugh = [c for c in samples if 0.15 <= c[0] <= n * syll - 0.1] if n else []
        talk = [c for c in samples if c[0] >= (n * syll + 0.4 if n else 0.4)]
        squeezed = [c for c in samples if c[1] >= 0.8]
        if n:
            if not laugh or sum(1 for c in laugh if c[1] >= 0.8) < 0.8 * len(laugh):
                problems.append(f'{part}: "{text}" — the eyes are not squeezed shut while laughing (eyelids {[c[1] for c in laugh]})')
            if laugh and (max(c[2] for c in laugh) < 0.8 or min(c[2] for c in laugh) > 0.75):
                problems.append(f'{part}: "{text}" — the mouth does not open wide and close on each laugh (mouth {[c[2] for c in laugh]})')
            if laugh and max(c[3] for c in laugh) < 0.6: problems.append(f'{part}: "{text}" — no red cheeks while laughing')
        if sum(1 for c in talk if c[1] >= 0.8) > 1:
            problems.append(f'{part}: "{text}" — the eyes stay squeezed {"after the laughter, " if n else ""}while talking ({sum(1 for c in talk if c[1] >= 0.8)} moments)')
        if not n and len(squeezed) > 1: problems.append(f'{part}: "{text}" ({mood}) has no laughter, yet the eyes squeeze shut ({len(squeezed)} moments)')
