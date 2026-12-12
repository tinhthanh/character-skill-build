"""Wave 68: daily life in a Vietnamese home — eatWithChopsticks (a rice bowl under the chin, the chopstick tips at the mouth), cook (a mini gas stove,
the spatula in the pan, the food jumping), sweepFloor (a long broom on the floor in both hands, a pile of dirt pushed along), fanSelf (a hand fan by
the cheek), waterPlants (a watering can tipped over a potted plant, water falling, the plant perking up), hangLaundry (shirts from a basket onto a
washing line) and the combo familyMeal. A living-room scene with all six builds and passes acting_check; the same facing left, done by a man (the
broom held higher up its handle), passes; the combo builds and passes; the Vietnamese words work in a text script that builds and passes; wrong
steps are refused."""
from .common import *


SCENE68 = {'id': 'home68', 'camera': 'auto', 'set': {'preset': 'living-room'},
           'characters': [{'name': 'me', 'id': 'owner_woman', 'x': -200, 'z': -500, 'faces': 'meo'},
                          {'name': 'meo', 'species': 'cat', 'x': 200, 'z': -500, 'faces': 'me'}],
           'script': [{'who': 'me', 'say': 'Một ngày ở nhà.', 'dur': 1.4},
                      {'who': 'me', 'do': [['eatWithChopsticks', {'bites': 2}]]},
                      {'who': 'me', 'do': [['cook', {'times': 2}]]},
                      {'who': 'me', 'do': [['sweepFloor', {'strokes': 3}]]},
                      {'who': 'me', 'do': [['fanSelf', {'hold': 2}]]},
                      {'who': 'me', 'do': [['waterPlants', {'hold': 2}]]},
                      {'who': 'me', 'do': [['hangLaundry', {'items': 2}]]}]}

# Quay sang trái, người đàn ông (tay ngắn so với thân — nắm cao hơn trên cán chổi): tay gần là tay PHẢI.
LEFT68 = {'id': 'left68', 'camera': 'auto', 'set': {'preset': 'living-room'},
          'characters': [{'name': 'anh', 'id': 'owner_man', 'x': 200, 'z': -400, 'faces': 'meo'},
                         {'name': 'meo', 'species': 'cat', 'x': -250, 'z': -400, 'faces': 'anh'}],
          'script': [{'who': 'anh', 'say': 'Việc nhà thôi.', 'dur': 1.4},
                     {'who': 'anh', 'do': [['cook', {'times': 1}]]},
                     {'who': 'anh', 'do': [['sweepFloor', {'strokes': 2}]]},
                     {'who': 'anh', 'do': [['fanSelf', {'hold': 1}]]},
                     {'who': 'anh', 'do': [['waterPlants', {'hold': 1}]]},
                     {'who': 'anh', 'do': [['hangLaundry', {'items': 1}]]},
                     {'who': 'anh', 'do': [['eatWithChopsticks', {'bites': 1}]]}]}

COMBO68 = {'id': 'meal68', 'camera': 'auto', 'set': {'preset': 'living-room'},
           'characters': [{'name': 'me', 'id': 'owner_woman', 'x': -120, 'z': -500, 'faces': 'meo'},
                          {'name': 'meo', 'species': 'cat', 'x': 160, 'z': -500, 'faces': 'me'}],
           'script': [{'who': 'me', 'say': 'Cả nhà ăn cơm thôi.', 'dur': 1.4},
                      {'who': 'me', 'do': [['familyMeal', '@meo']]}]}

TEXT68 = ('bối cảnh: phòng khách\nmẹ (owner_woman) · mèo (cat)\n\nmẹ: [ăn cơm]\nmẹ: [nấu ăn]\nmẹ: [quét nhà]\nmẹ: [quạt]\nmẹ: [tưới cây]\nmẹ: [phơi đồ]\n')
WANT68 = ['eatWithChopsticks', 'cook', 'sweepFloor', 'fanSelf', 'waterPlants', 'hangLaundry']

# Bước sai → lời báo phải có (đoạn chữ).
BAD68 = [('too many bites', ['me', ['eatWithChopsticks', {'bites': 9}]], 'bites must be'),
         ('a fraction of a stir', ['me', ['cook', {'times': 1.5}]], 'times must be'),
         ('one broom stroke', ['me', ['sweepFloor', {'strokes': 1}]], 'strokes must be'),
         ('fanning too long', ['me', ['fanSelf', {'hold': 20}]], 'hold must be'),
         ('an unknown option', ['me', ['waterPlants', {'can': 'red'}]], 'takes ["waterPlants"'),
         ('a target', ['me', ['hangLaundry', '@meo']], 'takes ["hangLaundry"'),
         ('a cat cooking', ['meo', ['cook']], 'is done by a person')]


def _build68(spec, work, tag):
    path = os.path.join(os.path.dirname(STAGE), f'_check_{scratch("home68_" + tag)}.json')
    try:
        json.dump(spec, open(path, 'w', encoding='utf-8'), ensure_ascii=False)
        return build(path, os.path.join(work, spec['id']))
    finally:
        if os.path.exists(path): os.remove(path)


def _acting(folder, problems, tag):
    done = subprocess.run([sys.executable, os.path.join(HERE, 'acting_check.py'), folder], capture_output=True, text=True)
    if done.returncode != 0: problems.append(f'{tag}: ' + '\n'.join(line for line in done.stdout.splitlines() if '✗' in line)[-900:] or done.stderr.strip()[-900:])


@case('home68', parts=('scene68', 'left68', 'combo68', 'words68', 'bad68'),
      uses=('eatWithChopsticks', 'cook', 'sweepFloor', 'fanSelf', 'waterPlants', 'hangLaundry', 'familyMeal', 'acting_check', 'script'))
def home68(work, problems, part):
    if part in ('scene68', 'left68', 'combo68'):
        spec = {'scene68': SCENE68, 'left68': LEFT68, 'combo68': COMBO68}[part]
        done = _build68(spec, work, part)
        if done.returncode != 0: problems.append(f'{part}: the scene does not build: ' + done.stderr.strip()[-400:]); return
        folder = os.path.join(work, spec['id'])
        html = open(os.path.join(folder, 'index.html'), encoding='utf-8').read()
        needles = ('["eatWithChopsticks", {"bites": 2}]', '["giveTreat", set.target(me, meo') if part == 'combo68' else \
                  ('["cook", {"times": 1}]', '["sweepFloor", {"strokes": 2}]', '["hangLaundry", {"items": 1}]') if part == 'left68' else \
                  ('["eatWithChopsticks", {"bites": 2}]', '["cook", {"times": 2}]', '["sweepFloor", {"strokes": 3}]', '["fanSelf", {"hold": 2}]', '["waterPlants", {"hold": 2}]', '["hangLaundry", {"items": 2}]')
        for needle in needles:
            if needle not in html: problems.append(f'{part}: {needle} is not in the composition')
        if part == 'combo68' and 'familyMeal' in html: problems.append('combo68: the combo name was left in the composition instead of its steps')
        _acting(folder, problems, part)
    if part == 'words68':
        text = os.path.join(work, 'home68t.txt')
        open(text, 'w', encoding='utf-8').write(TEXT68)
        done = subprocess.run([sys.executable, os.path.join(HERE, 'script.py'), text], capture_output=True, text=True, cwd=work)
        if done.returncode != 0: problems.append('script.py home68: ' + (done.stderr or done.stdout).strip()[-400:]); return
        made = json.load(open(os.path.join(work, 'home68t.scene.json'), encoding='utf-8'))
        steps = [turn.get('do', [[None]])[0] for turn in made['script'] if turn.get('do')]
        if steps != WANT68: problems.append(f'script.py home68: the steps are {steps}, want {WANT68}')
        _acting(os.path.join(work, 'home68t'), problems, 'words68')
    if part == 'bad68':
        for n, (label, (who, step), needle) in enumerate(BAD68):
            spec = json.loads(json.dumps(SCENE68))
            spec['script'] = [{'who': who, 'do': [step]}]
            done = _build68(spec, os.path.join(work, f'bad{n}'), 'bad')
            if done.returncode == 0 or needle not in done.stderr: problems.append(f'bad68 ({label}): should be refused with "{needle}" — got: ' + (done.stderr.strip()[-240:] or 'no error'))
