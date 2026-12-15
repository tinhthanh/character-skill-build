"""Wave 93: the Mid-Autumn festival (Trung thu). A person holds up a red star lantern on a bamboo stick (`carryLantern`,
runtime/person/moon93.js — held tool 104): beside the head, a candle glowing inside, swaying from side to side; and eats a mooncake
(`eatMooncake` — held tool 105): brought to the open mouth, a bite (a notch in the cake), chewing. Both are held props (wave 88): a medium
shot that cuts straight in (no glide — mid-glide the lantern was cut by the frame edge). Three parts: a vertical scene (a girl with a
lantern, a boy eating a mooncake); a landscape scene (a woman with a lantern for 5 s, a man taking 3 bites); the script words
"[rước đèn]", "[ăn bánh trung thu]" and the combo "[trung thu]" (midAutumn). All pass acting_check's new rows."""
from .common import *


VERTICAL93 = {'id': 'vertical93', 'camera': 'auto', 'width': 1080, 'height': 1920, 'captions': 'tiktok', 'set': {'preset': 'living-room'},
              'characters': [{'name': 'be', 'id': 'girl', 'x': -200, 'z': -500}, {'name': 'anh', 'id': 'boy', 'x': 160, 'z': -500}],
              'script': [{'who': 'be', 'say': 'Trung thu rồi, đi rước đèn thôi!', 'mood': 'happy'},
                         {'who': 'be', 'do': [['carryLantern', {'secs': 3}]]},
                         {'who': 'anh', 'do': [['eatMooncake', {'bites': 2}]]}]}

LANDSCAPE93 = {'id': 'landscape93', 'camera': 'auto', 'set': {'preset': 'living-room'},
               'characters': [{'name': 'me', 'id': 'owner_woman', 'x': -260, 'z': -500}, {'name': 'bo', 'id': 'owner_man', 'x': 220, 'z': -500}],
               'script': [{'who': 'me', 'do': [['carryLantern', {'secs': 5}]]},
                          {'who': 'bo', 'do': [['eatMooncake', {'bites': 3}]]}]}

WORDS93 = """bối cảnh: phòng khách
khung: tiktok
bé (girl) · anh (boy)
bé (vui): Trung thu rồi, đi rước đèn thôi!
bé: [rước đèn]
anh (vui): Còn anh thì ăn bánh trung thu!
anh: [ăn bánh trung thu]
bé: [trung thu]
"""

ROWS93 = {'carryLantern': ('holds a star lantern up at the height of the head', 'the lantern is big and whole in the frame', 'a candle glows inside it',
                           'the lantern sways from side to side', 'the eyes look up at it', 'puts the lantern down afterwards'),
          'eatMooncake': ('holds a mooncake below the face', 'the mooncake is big and whole in the frame', 'brings it to the open mouth',
                          '— the cake gets a notch each time', 'chews — the mouth opens and shuts', 'puts the mooncake away afterwards')}


def _acting(folder, problems, part, lanterns, cakes):
    done = subprocess.run([sys.executable, os.path.join(HERE, 'acting_check.py'), folder], capture_output=True, text=True)
    if done.returncode != 0: problems.append(f'{part}: ' + ('\n'.join(line for line in done.stdout.splitlines() if '✗' in line)[-900:] or done.stderr.strip()[-900:])); return
    lines = [line for line in done.stdout.splitlines() if '✓' in line]
    for name, want in (('carryLantern', lanterns), ('eatMooncake', cakes)):
        for row in ROWS93[name]:
            got = sum(1 for line in lines if f' {name} — ' in line and row in line)
            if got < want: problems.append(f'{part}: acting_check measured "{row}" ({name}) {got} times, want {want}')


@case('moon93', parts=('vertical93', 'landscape93', 'words93'), uses=('carryLantern', 'eatMooncake', 'midAutumn', 'script', 'acting_check', 'camera'))
def moon93(work, problems, part):
    if part == 'words93':
        path = os.path.join(work, 'words93.txt')
        open(path, 'w', encoding='utf-8').write(WORDS93)
        done = subprocess.run([sys.executable, os.path.join(HERE, 'script.py'), path], capture_output=True, text=True)
        if done.returncode != 0: problems.append('words93: the script does not build: ' + (done.stderr or done.stdout).strip()[-400:]); return
        scene = json.load(open(os.path.join(work, 'words93.scene.json'), encoding='utf-8'))
        does = [(t.get('who'), step) for e in scene['script'] for t in (e.get('together') or [e]) for step in (t.get('do') or [])]
        if ('be', 'carryLantern') not in does: problems.append(f'words93: "[rước đèn]" is not the girl\'s carryLantern — {does}')
        if ('anh', 'eatMooncake') not in does: problems.append(f'words93: "[ăn bánh trung thu]" is not the boy\'s eatMooncake — {does}')
        if ('be', ['carryLantern', {'secs': 3}]) not in does or ('be', ['eatMooncake', {'bites': 2}]) not in does or ('be', 'cheer') not in does:
            problems.append(f'words93: "[trung thu]" is not the combo midAutumn (lantern, mooncake, cheer) — {does}')
        _acting(os.path.join(work, 'words93'), problems, part, 2, 2)
        return
    scene = VERTICAL93 if part == 'vertical93' else LANDSCAPE93
    path = os.path.join(os.path.dirname(STAGE), f'_check_{scratch(part)}.json')
    try:
        json.dump(scene, open(path, 'w', encoding='utf-8'), ensure_ascii=False)
        done = build(path, os.path.join(work, part))
    finally:
        if os.path.exists(path): os.remove(path)
    if done.returncode != 0: problems.append(f'{part}: the scene does not build: ' + done.stderr.strip()[-400:]); return
    _acting(os.path.join(work, part), problems, part, 1, 1)
