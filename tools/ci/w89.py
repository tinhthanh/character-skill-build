"""Wave 89: Tết — wishing a happy new year and lucky money. A person bows with both palms pressed together in front of the chest (`bowWish`,
runtime/person/tet89.js); a red envelope (item "lixi") is given with both hands (`["giveLixi", "@be"]` — handOverBag / takeBag with the
envelope, tools/scenelib/tet89.py): the giver holds one (added for them), the receiver takes it with both hands and pockets it; an elder can
give a second envelope. Three parts: a vertical scene (a girl bows, her grandmother gives her an envelope, she bows again); a landscape scene
(a mother and a father each give a child an envelope, a three-bow wish); the script words "[chúc Tết]", "bà → bé: lì xì" and the
combo `tetGreeting` ("bé → bà: mừng tuổi", after a first envelope). All pass acting_check's new rows and the envelope pair rows."""
from .common import *


VERTICAL89 = {'id': 'vertical89', 'camera': 'auto', 'width': 1080, 'height': 1920, 'captions': 'tiktok', 'set': {'preset': 'living-room'},
              'characters': [{'name': 'ba', 'id': 'granny', 'x': -200, 'z': -500}, {'name': 'be', 'id': 'girl', 'x': 120, 'z': -500}],
              'script': [{'who': 'be', 'say': 'Con chúc bà năm mới sống lâu trăm tuổi!', 'mood': 'happy'},
                         {'who': 'be', 'do': [['bowWish', {'times': 2}]]},
                         {'who': 'ba', 'say': 'Ngoan quá, bà lì xì cho con nè!', 'mood': 'happy'},
                         {'who': 'ba', 'do': [['giveLixi', '@be']]},
                         {'who': 'be', 'say': 'Con cảm ơn bà!', 'mood': 'happy'},
                         {'who': 'be', 'do': ['bowWish']}]}

LANDSCAPE89 = {'id': 'landscape89', 'camera': 'auto', 'set': {'preset': 'living-room'},
               'characters': [{'name': 'trai', 'id': 'boy', 'x': -420, 'z': -500}, {'name': 'me', 'id': 'owner_woman', 'x': -170, 'z': -500},
                              {'name': 'bo', 'id': 'owner_man', 'x': 110, 'z': -500}, {'name': 'be', 'id': 'girl', 'x': 360, 'z': -500}],
               'script': [{'who': 'trai', 'do': [['bowWish', {'times': 3}]]},
                          {'who': 'me', 'do': [['giveLixi', '@trai']]},
                          {'who': 'bo', 'do': [['giveLixi', '@be']]}]}

WORDS89 = """bối cảnh: phòng khách
khung: tiktok
bà (granny) · bé (girl)
bé (vui): Con chúc bà năm mới sống lâu trăm tuổi!
bé: [chúc Tết]
bà (vui): Ngoan quá, bà lì xì cho con nè!
bà → bé: lì xì
bé → bà: mừng tuổi
"""

BOW_ROWS = ('palms pressed together', 'the hands in front of the chest', 'bows its head', 'as many bows as asked', 'lets the hands go afterwards')
GIVE_ROWS = ('both hold the bag', 'the bag passes hand to hand')


def _acting(folder, problems, part, bows, gives):
    done = subprocess.run([sys.executable, os.path.join(HERE, 'acting_check.py'), folder], capture_output=True, text=True)
    if done.returncode != 0: problems.append(f'{part}: ' + ('\n'.join(line for line in done.stdout.splitlines() if '✗' in line)[-900:] or done.stderr.strip()[-900:])); return
    lines = [line for line in done.stdout.splitlines() if '✓' in line]
    for rows, verb, want in ((BOW_ROWS, ' bowWish — ', bows), (GIVE_ROWS, ' handOverBag ', gives)):
        for row in rows:
            got = sum(1 for line in lines if verb in line and row in line)
            if got < want: problems.append(f'{part}: acting_check measured "{row}" ({verb.strip(" —")}) {got} times, want {want}')
    # Bao lì xì, không phải túi thuốc: món trong tay người đưa là phong bao đỏ (`data-lixi89`).
    got = page_eval(folder, "document.querySelectorAll('[data-lixi89]').length")
    if not got: problems.append(f'{part}: no red envelope ("lixi") is drawn in anyone\'s hand')


@case('tet89', parts=('vertical89', 'landscape89', 'words89'), uses=('bowWish', 'giveLixi', 'takeLixi', 'tetGreeting', 'handOverBag', 'script', 'acting_check'))
def tet89(work, problems, part):
    if part == 'words89':
        path = os.path.join(work, 'words89.txt')
        open(path, 'w', encoding='utf-8').write(WORDS89)
        done = subprocess.run([sys.executable, os.path.join(HERE, 'script.py'), path], capture_output=True, text=True)
        if done.returncode != 0: problems.append('words89: the script does not build: ' + (done.stderr or done.stdout).strip()[-400:]); return
        scene = json.load(open(os.path.join(work, 'words89.scene.json'), encoding='utf-8'))
        does = [(t.get('who'), step) for e in scene['script'] for t in (e.get('together') or [e]) for step in (t.get('do') or [])]
        if ('be', 'bowWish') not in does: problems.append(f'words89: "[chúc Tết]" is not the girl\'s bowWish — {does}')
        if ('ba', ['giveLixi', '@be']) not in does: problems.append(f'words89: "bà → bé: lì xì" is not ["giveLixi", "@be"] — {does}')
        if ('be', ['takeLixi', '@ba']) not in does or ('be', ['bowWish', {'times': 1}]) not in does:
            problems.append(f'words89: "bé → bà: mừng tuổi" is not the combo tetGreeting (bow, take the envelope, bow) — {does}')
        _acting(os.path.join(work, 'words89'), problems, part, 3, 2)
        return
    scene, bows, gives = (VERTICAL89, 2, 1) if part == 'vertical89' else (LANDSCAPE89, 1, 2)
    path = os.path.join(os.path.dirname(STAGE), f'_check_{scratch(part)}.json')
    try:
        json.dump(scene, open(path, 'w', encoding='utf-8'), ensure_ascii=False)
        done = build(path, os.path.join(work, part))
    finally:
        if os.path.exists(path): os.remove(path)
    if done.returncode != 0: problems.append(f'{part}: the scene does not build: ' + done.stderr.strip()[-400:]); return
    _acting(os.path.join(work, part), problems, part, bows, gives)
