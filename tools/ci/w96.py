"""Wave 96: a mood still reads while the person talks (after the wave 95 demo — "Anh lại xem TV nữa hả?" said surprised showed a plain
face: brows a little up, the eyes and the mouth those of any line).

A spoken line's mood (`_tone`, runtime/person/speech.js) kept the brows, the mouth corners and a third of the eyelids. Now it also keeps
wide-open eyes whole (surprised, scared) and drooping lids at three quarters for moods that do not smile (tired, sleepy, crying, sad);
the head tilt and the gaze of the mood (thinking: head tilted, eyes up; confused: tilted the other way) as the centre the talking head
and eyes move around; tears, blush and the sweat drop; and the round open mouth of surprise between syllables.

One part: a girl in a vertical frame says the same line in each of the 16 moods, a close shot each. At 30 / 50 / 70 / 90 % of each line
(three of the four — a blink may fall on one) the face is measured through `set.careProbe()` (`c72`)."""
from .common import *


MOODS96 = ('happy', 'sad', 'surprised', 'angry', 'thinking', 'laughing', 'worried', 'confused', 'tired', 'crying', 'embarrassed', 'sleepy',
           'smug', 'scared', 'disgusted', 'smitten')
SCENE96 = {'id': 'moods96', 'camera': 'auto', 'width': 1080, 'height': 1920, 'set': {'preset': 'living-room'},
           'characters': [{'name': 'be', 'id': 'girl', 'x': -150, 'z': -500}],
           'script': [{'who': 'be', 'say': 'Một hai ba bốn năm sáu bảy tám.', 'mood': m, 'view': {'on': ['be'], 'size': 'close'}} for m in MOODS96]}
# Nét mặt → (điều kiện trên số đo c72, lời mô tả).
WANT96 = {'surprised': (lambda c: c['shut'] <= -0.1 and c['round'] >= 0.45 and c['open'] >= 0.2, 'the eyes wide open, the mouth round and open'),
          'scared': (lambda c: c['shut'] <= -0.1 and c['sweat'] >= 0.9, 'the eyes wide open, the sweat drop'),
          'crying': (lambda c: c['tears'] >= 0.9 and c['shut'] >= 0.4, 'tears, the eyes squeezed'),
          'embarrassed': (lambda c: c['blush'] >= 0.9 and c['sweat'] >= 0.9 and c['lookX'] >= 1, 'the blush, the sweat drop, a glance away'),
          'sleepy': (lambda c: c['shut'] >= 0.45, 'the eyelids drooping'),
          'tired': (lambda c: c['shut'] >= 0.3 and c['lookY'] >= 0.5, 'the eyelids drooping, the eyes down'),
          'sad': (lambda c: c['tilt'] >= 3 and c['lookY'] >= 1, 'the head bowed, the eyes down'),
          'thinking': (lambda c: c['tilt'] >= 3 and c['lookY'] <= -1 and c['lookX'] >= 1.5, 'the head tilted, the eyes up and aside'),
          'confused': (lambda c: c['tilt'] <= -4, 'the head tilted the other way'),
          'happy': (lambda c: c['shut'] <= 0.1, 'the eyes open (not squinting while talking)')}
PROBE = ("(() => { const tl = Object.values(window.__timelines)[0], lines = %s, out = [];"
         " for (const [a, b] of lines) out.push([0.3, 0.5, 0.7, 0.9].map((f) => { tl.seek(a + (b - a) * f, false); return window.__set.careProbe().be.c72; }));"
         " return out; })()")


@case('moods96', parts=('moods96',), uses=('speak', 'explain', 'mood', 'careProbe'))
def moods96(work, problems, part):
    path = os.path.join(os.path.dirname(STAGE), f'_check_{scratch(part)}.json')
    try:
        json.dump(SCENE96, open(path, 'w', encoding='utf-8'), ensure_ascii=False)
        done = build(path, os.path.join(work, part))
    finally:
        if os.path.exists(path): os.remove(path)
    if done.returncode != 0: problems.append(f'{part}: the scene does not build: ' + done.stderr.strip()[-400:]); return
    folder = os.path.join(work, part)
    lines = json.load(open(os.path.join(folder, 'timings.json'), encoding='utf-8'))['lines']
    if len(lines) != len(MOODS96): problems.append(f'{part}: {len(lines)} lines timed, want {len(MOODS96)}'); return
    got = page_eval(folder, PROBE % json.dumps([[line['start'], line['end']] for line in lines]))
    if not isinstance(got, list) or len(got) != len(MOODS96): problems.append(f'{part}: could not probe the faces — {str(got)[:300]}'); return
    for mood, samples in zip(MOODS96, got):
        if mood not in WANT96: continue
        test, what = WANT96[mood]
        good = sum(1 for c in samples if c and test(c))
        if good < 3:
            keys = ('shut', 'tilt', 'lookX', 'lookY', 'round', 'open', 'tears', 'blush', 'sweat')
            problems.append(f'{part}: talking {mood} does not show {what} ({good} of 4 moments) — ' + '; '.join(', '.join(f'{k} {c[k]}' for k in keys) for c in samples if c))
