"""Wave 88: the camera frames a held prop. A person's solo turn of playGuitar, blowCandles or popConfetti (tools/scenelib/views.py
HANDHELD88; not the guitar in a vertical frame — its neck makes the medium shot as wide as the full one) gets a MEDIUM shot of them — not the default full shot, where the cake, the popper or the guitar is small — and the shot is
measured again with the prop in hand (`drawn80` beat, runtime/set3d.js): the medium shot of the line before was framed with empty hands
(the popper raised high, the TV cut at the right edge in the wave 87 demo), and a re-measured shot that cuts the furniture is nudged, or the
old shot kept. Two parts: a vertical living room (a girl talks, then pops a popper, blows the candles, plays the guitar, a line between
each); a landscape one (a man with a guitar, a woman with a cake). Every held-prop moment (but the vertical guitar) is in a medium shot of that person, and
acting_check's new rows pass ("the cake / popper / guitar is big and whole in the frame") with the furniture inside the frame."""
from .common import *


VERTICAL88 = {'id': 'vertical88', 'camera': 'auto', 'width': 1080, 'height': 1920, 'captions': 'tiktok', 'set': {'preset': 'living-room'},
              'characters': [{'name': 'Muop', 'species': 'cat', 'x': -250, 'z': -500}, {'name': 'be', 'id': 'girl', 'x': 50, 'z': -500, 'wears': 'partyHat'}],
              'script': [{'who': 'be', 'say': 'Hôm nay sinh nhật mình nè Mướp ơi!', 'mood': 'happy'},
                         {'who': 'be', 'do': ['popConfetti']},
                         {'who': 'Muop', 'say': 'Meo! Chúc mừng sinh nhật!'},
                         {'who': 'be', 'say': 'Để mình ước một điều nha.', 'mood': 'happy'},
                         {'who': 'be', 'do': [['blowCandles', {'candles': 3}]]},
                         {'who': 'be', 'say': 'Giờ mình đàn một bài nè!', 'mood': 'happy'},
                         {'who': 'be', 'do': [['playGuitar', {'bars': 2}]]}]}

LANDSCAPE88 = {'id': 'landscape88', 'camera': 'auto', 'set': {'preset': 'living-room'},
               'characters': [{'name': 'cho', 'species': 'dog', 'x': -400, 'z': -500}, {'name': 'bo', 'id': 'owner_man', 'x': -80, 'z': -500},
                              {'name': 'me', 'id': 'owner_woman', 'x': 240, 'z': -500}],
               'script': [{'who': 'bo', 'say': 'Cả nhà nghe bố đàn nhé!'},
                          {'who': 'bo', 'do': [['playGuitar', {'bars': 2, 'bpm': 100}]]},
                          {'who': 'me', 'say': 'Bánh tới rồi đây!', 'mood': 'happy'},
                          {'who': 'me', 'do': [['blowCandles', {'candles': 2, 'wish': 1}]]}]}

HELD88 = {'blowCandles': 'cake', 'popConfetti': 'popper', 'playGuitar': 'guitar'}


def _shots(folder, problems, part, moments, medium):
    """Each held-prop moment (moments.json) is in a medium shot of the person holding it (set3d `shotLog`: the medium shots made)."""
    shots = page_eval(folder, "JSON.stringify((window.__set && window.__set.shotLog) || [])")
    if shots is None: problems.append(f'{part}: could not open the scene to read the camera shots'); return
    shots = json.loads(shots) if isinstance(shots, str) else shots
    for m in [m for m in moments if m['name'] in medium]:
        on = [s for s in shots if s['t'] <= m['t'] + 1e-3 and m['t'] <= s['end'] + 1e-3]
        shot = on[-1] if on else None
        if not shot or shot.get('how') == 'full' or shot.get('subjects') != [m['who']]:
            problems.append(f'{part}: {m["who"]} {m["name"]} at {m["t"]:g} s is not in a medium shot of {m["who"]} — {shot}')


def _check(folder, problems, part, want, medium):
    moments = [dict(m['check'], t=m['t']) for m in json.load(open(os.path.join(folder, 'moments.json'), encoding='utf-8'))
               if (m.get('check') or {}).get('name') in HELD88]
    got = sorted(m['name'] for m in moments)
    if got != sorted(want): problems.append(f'{part}: held-prop moments {got}, want {sorted(want)}')
    _shots(folder, problems, part, moments, medium)
    done = subprocess.run([sys.executable, os.path.join(HERE, 'acting_check.py'), folder], capture_output=True, text=True)
    if done.returncode != 0: problems.append(f'{part}: ' + ('\n'.join(line for line in done.stdout.splitlines() if '✗' in line)[-900:] or done.stderr.strip()[-900:])); return
    for name in want:
        row = f'the {HELD88[name]} is big and whole in the frame'
        if not any(row in line and '✓' in line for line in done.stdout.splitlines()): problems.append(f'{part}: acting_check did not pass "{row}"')


@case('held88', parts=('vertical88', 'landscape88'), uses=('blowCandles', 'popConfetti', 'playGuitar', 'camera', 'acting_check'))
def held88(work, problems, part):
    # Khung dọc + đàn guitar: cần đàn chìa ngang — góc trung rộng bằng góc toàn, giữ góc toàn (views.beat_of); cây đàn vẫn phải trọn, đủ to.
    scene, want, medium = (VERTICAL88, ['popConfetti', 'blowCandles', 'playGuitar'], ['popConfetti', 'blowCandles']) if part == 'vertical88' else (LANDSCAPE88, ['playGuitar', 'blowCandles'], ['playGuitar', 'blowCandles'])
    path = os.path.join(os.path.dirname(STAGE), f'_check_{scratch(part)}.json')
    try:
        json.dump(scene, open(path, 'w', encoding='utf-8'), ensure_ascii=False)
        done = build(path, os.path.join(work, part))
    finally:
        if os.path.exists(path): os.remove(path)
    if done.returncode != 0: problems.append(f'{part}: the scene does not build: ' + done.stderr.strip()[-400:]); return
    _check(os.path.join(work, part), problems, part, want, medium)
