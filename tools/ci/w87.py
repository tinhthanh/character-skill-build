"""Wave 87: a birthday party. A person blows out the candles on a birthday cake (`blowCandles`, runtime/person/party87.js): the cake held up in
both hands, the candles burning, the eyes shut for a wish, a round-lipped blow — the flames go out, smoke curls up; pops a party popper
(`popConfetti`): a flash, coloured paper bursting up and fluttering down. "wears": "partyHat" puts a birthday cone hat on a person or a pet
(runtime/pet/party87.js). Three parts: a vertical scene (a girl and a cat in party hats, the popper, three candles); a landscape scene (a woman
with five candles and a long wish, a man's popper, a dog and a rabbit in party hats); the script words "[thổi nến]", "[bắn pháo giấy]",
"(…, mũ sinh nhật)" and the combo `birthdayParty` ("[tiệc sinh nhật]"). All pass acting_check's new rows."""
from .common import *


VERTICAL87 = {'id': 'vertical87', 'camera': 'auto', 'width': 1080, 'height': 1920, 'captions': 'tiktok', 'set': {'preset': 'living-room'},
              'characters': [{'name': 'Muop', 'species': 'cat', 'x': -250, 'z': -500, 'wears': 'partyHat'}, {'name': 'be', 'id': 'girl', 'x': 50, 'z': -500, 'wears': 'partyHat'}],
              'script': [{'who': 'be', 'say': 'Hôm nay sinh nhật mình nè!', 'mood': 'happy'},
                         {'who': 'be', 'do': ['popConfetti']},
                         {'who': 'Muop', 'say': 'Meo! Chúc mừng sinh nhật!'},
                         {'who': 'be', 'do': [['blowCandles', {'candles': 3}]]}]}

LANDSCAPE87 = {'id': 'landscape87', 'camera': 'auto', 'set': {'preset': 'living-room'},
               'characters': [{'name': 'me', 'id': 'owner_woman', 'x': -420, 'z': -500, 'wears': ['partyHat']}, {'name': 'cho', 'species': 'dog', 'x': -180, 'z': -500, 'wears': 'partyHat'},
                              {'name': 'bo', 'id': 'owner_man', 'x': 160, 'z': -500}, {'name': 'tho', 'species': 'rabbit', 'x': 430, 'z': -500, 'wears': 'partyHat'}],
               'script': [{'who': 'me', 'do': [['blowCandles', {'candles': 5, 'wish': 2}]]},
                          {'who': 'bo', 'do': ['popConfetti']},
                          {'who': 'me', 'do': [['blowCandles', {'candles': 1, 'wish': 0.5}]]}]}

WORDS87 = """bối cảnh: phòng khách
khung: tiktok
bé (girl, mũ sinh nhật) · Muop (cat, mũ sinh nhật)
bé: [bắn pháo giấy]
bé: [thổi nến]
Muop: Meo! Chúc mừng sinh nhật!
bé: [tiệc sinh nhật]
"""

ROWS87 = {'blowCandles': ('holds a birthday cake in both hands', 'the cake is held up just under the face', 'candles burning before the blow', 'the eyes shut for a wish',
                          'blows with rounded lips', 'every flame goes out', 'puts the cake away afterwards'),
          'popConfetti': ('holds a party popper up beside the face', 'pop! a flash', 'coloured paper bursts up out of it', 'and flutters down', 'puts the popper away')}


def _acting(folder, problems, part, blows, pops):
    done = subprocess.run([sys.executable, os.path.join(HERE, 'acting_check.py'), folder], capture_output=True, text=True)
    if done.returncode != 0: problems.append(f'{part}: ' + ('\n'.join(line for line in done.stdout.splitlines() if '✗' in line)[-900:] or done.stderr.strip()[-900:])); return
    for name, want in (('blowCandles', blows), ('popConfetti', pops)):
        rows = [line for line in done.stdout.splitlines() if f' {name} — ' in line and '✓' in line]
        for row in ROWS87[name]:
            got = sum(1 for line in rows if row in line)
            if got < want: problems.append(f'{part}: acting_check measured "{row}" ({name}) {got} times, want {want}')


def _hats(folder, problems, part, names):
    """Mũ sinh nhật hiện trên đầu những ai đội (`c87.hat` của set3d careProbe ở lúc mở cảnh)."""
    got = page_eval(folder, "(() => { const p = window.__set && window.__set.careProbe ? window.__set.careProbe() : {}; return Object.fromEntries(Object.entries(p).map(([k, v]) => [k, !!(v && v.c87 && v.c87.hat)])); })()")
    if got is None: problems.append(f'{part}: could not open the scene to look at the party hats'); return
    for name in names:
        if not got.get(name): problems.append(f'{part}: "{name}" wears "partyHat" but no party hat is drawn on the head — {got}')


@case('party87', parts=('vertical87', 'landscape87', 'words87'), uses=('blowCandles', 'popConfetti', 'birthdayParty', 'partyHat', 'script', 'acting_check'))
def party87(work, problems, part):
    if part == 'words87':
        path = os.path.join(work, 'words87.txt')
        open(path, 'w', encoding='utf-8').write(WORDS87)
        done = subprocess.run([sys.executable, os.path.join(HERE, 'script.py'), path], capture_output=True, text=True)
        if done.returncode != 0: problems.append('words87: the script does not build: ' + (done.stderr or done.stdout).strip()[-400:]); return
        scene = json.load(open(os.path.join(work, 'words87.scene.json'), encoding='utf-8'))
        hats = sorted(c['name'] for c in scene['characters'] if 'partyHat' in (c.get('wears') or []))
        if hats != ['be', 'muop']: problems.append(f'words87: "mũ sinh nhật" does not put a party hat on both — {hats}')
        does = [step for t in scene['script'] for step in (t.get('do') or [])]
        if does.count('popConfetti') < 2 or 'blowCandles' not in does or ['blowCandles', {'candles': 3}] not in does or 'cheer' not in does:
            problems.append(f'words87: "[thổi nến]", "[bắn pháo giấy]" and the combo "[tiệc sinh nhật]" (popConfetti, blowCandles, cheer) are not all in the script — {does}')
        _acting(os.path.join(work, 'words87'), problems, part, 2, 2)
        _hats(os.path.join(work, 'words87'), problems, part, ['be', 'muop'])
        return
    scene, blows, pops, hats = (VERTICAL87, 1, 1, ['be', 'Muop']) if part == 'vertical87' else (LANDSCAPE87, 2, 1, ['me', 'cho', 'tho'])
    path = os.path.join(os.path.dirname(STAGE), f'_check_{scratch(part)}.json')
    try:
        json.dump(scene, open(path, 'w', encoding='utf-8'), ensure_ascii=False)
        done = build(path, os.path.join(work, part))
    finally:
        if os.path.exists(path): os.remove(path)
    if done.returncode != 0: problems.append(f'{part}: the scene does not build: ' + done.stderr.strip()[-400:]); return
    _acting(os.path.join(work, part), problems, part, blows, pops)
    _hats(os.path.join(work, part), problems, part, hats)
