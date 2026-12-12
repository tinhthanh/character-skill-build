"""Wave 71: the follow-up visit — cleanWound (a gauze pad dabs a red wound on the pet's side until the dirt is gone), removeStitches (scissors snip the
blue stitches of a healed cut one by one), dentalScale (the lip lifted, a scaler scrapes yellow tartar off the teeth; dogs and cats) and the combo
followUpVisit. An exam scene with all three builds and passes acting_check; the same on a cat; the combo builds and passes; the Vietnamese words work in
a text script that builds and passes; wrong steps are refused."""
from .common import *


SCENE71 = {'id': 'clinic71', 'camera': 'auto', 'set': {'preset': 'exam'},
           'characters': [{'name': 'bac_si', 'id': 'vet', 'x': -150, 'z': -480, 'faces': 'cho'},
                          {'name': 'cho', 'species': 'corgi', 'x': 100, 'z': -480, 'on': 'table', 'faces': 'bac_si'},
                          {'name': 'chu', 'id': 'owner_woman', 'x': 420, 'z': -380, 'faces': 'bac_si'}],
           'script': [{'who': 'bac_si', 'say': 'Để cô xem vết thương của bé nhé.', 'dur': 1.6},
                      {'who': 'bac_si', 'do': [['cleanWound', '@cho']]},
                      {'who': 'bac_si', 'do': [['removeStitches', '@cho', {'stitches': 4}]]},
                      {'who': 'bac_si', 'do': [['dentalScale', '@cho', {'strokes': 3}]]}]}

CAT71 = json.loads(json.dumps(SCENE71))
CAT71['id'] = 'clinic71cat'
CAT71['characters'][1]['species'] = 'cat'
CAT71['script'] = [{'who': 'bac_si', 'do': [['cleanWound', '@cho', {'hold': 1}]]}, {'who': 'bac_si', 'do': [['removeStitches', '@cho', {'stitches': 2}]]},
                   {'who': 'bac_si', 'do': [['dentalScale', '@cho']]}]

COMBO71 = dict(SCENE71, id='visit71', script=[{'who': 'bac_si', 'do': [['followUpVisit', '@cho']]}])

TEXT71 = ('bối cảnh: phòng khám\nbác sĩ (vet) · chó (corgi, trên bàn) · chủ (owner_woman)\n\nbác sĩ → chó: rửa vết thương\nbác sĩ → chó: cắt chỉ\n'
          'bác sĩ → chó: cạo vôi răng\n')
WANT71 = [['cleanWound', '@cho'], ['removeStitches', '@cho'], ['dentalScale', '@cho']]

RABBIT71 = json.loads(json.dumps(SCENE71))
RABBIT71['characters'][1]['species'] = 'rabbit'

# Bước sai → lời báo phải có (đoạn chữ).
BAD71 = [('a wound cleaned too long', SCENE71, ['bac_si', ['cleanWound', '@cho', {'hold': 9}]], 'hold must be'),
         ('too many stitches', SCENE71, ['bac_si', ['removeStitches', '@cho', {'stitches': 8}]], 'stitches must be'),
         ('half a stroke', SCENE71, ['bac_si', ['dentalScale', '@cho', {'strokes': 2.5}]], 'strokes must be'),
         ('an unknown option', SCENE71, ['bac_si', ['cleanWound', '@cho', {'color': 'red'}]], 'takes ["cleanWound"'),
         ('a rabbit\'s teeth', RABBIT71, ['bac_si', ['dentalScale', '@cho']], 'is a rabbit'),
         ('a pet cleaning a wound', SCENE71, ['cho', ['cleanWound', '@bac_si']], 'is done by a person')]


def _build71(spec, work, tag):
    path = os.path.join(os.path.dirname(STAGE), f'_check_{scratch("clinic71_" + tag)}.json')
    try:
        json.dump(spec, open(path, 'w', encoding='utf-8'), ensure_ascii=False)
        return build(path, os.path.join(work, spec['id']))
    finally:
        if os.path.exists(path): os.remove(path)


def _acting(folder, problems, tag):
    done = subprocess.run([sys.executable, os.path.join(HERE, 'acting_check.py'), folder], capture_output=True, text=True)
    if done.returncode != 0: problems.append(f'{tag}: ' + '\n'.join(line for line in done.stdout.splitlines() if '✗' in line)[-900:] or done.stderr.strip()[-900:])


@case('clinic71', parts=('scene71', 'cat71', 'combo71', 'words71', 'bad71'),
      uses=('cleanWound', 'removeStitches', 'dentalScale', 'followUpVisit', 'acting_check', 'script'))
def clinic71(work, problems, part):
    if part in ('scene71', 'cat71', 'combo71'):
        spec = {'scene71': SCENE71, 'cat71': CAT71, 'combo71': COMBO71}[part]
        done = _build71(spec, work, part)
        if done.returncode != 0: problems.append(f'{part}: the scene does not build: ' + done.stderr.strip()[-400:]); return
        folder = os.path.join(work, spec['id'])
        html = open(os.path.join(folder, 'index.html'), encoding='utf-8').read()
        needles = ('["cleanWound", set.target(bac_si, cho', '["removeStitches", set.target(bac_si, cho') + (() if part == 'combo71' else ('["dentalScale", set.target(bac_si, cho',))
        for needle in needles:
            if needle not in html: problems.append(f'{part}: {needle} is not in the composition')
        if part == 'combo71' and 'followUpVisit' in html: problems.append('combo71: the combo name was left in the composition instead of its steps')
        _acting(folder, problems, part)
    if part == 'words71':
        text = os.path.join(work, 'clinic71t.txt')
        open(text, 'w', encoding='utf-8').write(TEXT71)
        done = subprocess.run([sys.executable, os.path.join(HERE, 'script.py'), text], capture_output=True, text=True, cwd=work)
        if done.returncode != 0: problems.append('script.py clinic71: ' + (done.stderr or done.stdout).strip()[-400:]); return
        made = json.load(open(os.path.join(work, 'clinic71t.scene.json'), encoding='utf-8'))
        steps = [turn.get('do', [[None]])[0] for turn in made['script'] if turn.get('do')]
        if steps != WANT71: problems.append(f'script.py clinic71: the steps are {steps}, want {WANT71}')
        _acting(os.path.join(work, 'clinic71t'), problems, 'words71')
    if part == 'bad71':
        for n, (label, base, (who, step), needle) in enumerate(BAD71):
            spec = json.loads(json.dumps(base))
            spec['script'] = [{'who': who, 'do': [step]}]
            done = _build71(spec, os.path.join(work, f'bad{n}'), 'bad')
            if done.returncode == 0 or needle not in done.stderr: problems.append(f'bad71 ({label}): should be refused with "{needle}" — got: ' + (done.stderr.strip()[-240:] or 'no error'))
