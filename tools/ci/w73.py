"""Wave 73: physiotherapy — flexLeg (the front paw held, the leg stretched out and bent back), massagePet (small circles on the scruff; the pet half
closes its eyes, relaxed curls by its head), laserTherapy (a laser pen just over its side, a glowing red spot) and the combo rehabSession. An exam
scene with all three builds and passes acting_check; the same on a cat and on a rabbit; the combo builds and passes; the Vietnamese words work in a
text script that builds and passes; wrong steps are refused."""
from .common import *


SCENE73 = {'id': 'physio73', 'camera': 'auto', 'set': {'preset': 'exam'},
           'characters': [{'name': 'bac_si', 'id': 'vet', 'x': -150, 'z': -480, 'faces': 'cho'},
                          {'name': 'cho', 'species': 'corgi', 'x': 100, 'z': -480, 'on': 'table', 'faces': 'bac_si'},
                          {'name': 'chu', 'id': 'owner_woman', 'x': 420, 'z': -380, 'faces': 'bac_si'}],
           'script': [{'who': 'bac_si', 'say': 'Mình tập cho chân bé khoẻ nhé.', 'dur': 1.6},
                      {'who': 'bac_si', 'do': [['flexLeg', '@cho', {'reps': 3}]]},
                      {'who': 'bac_si', 'do': [['massagePet', '@cho']]},
                      {'who': 'bac_si', 'do': [['laserTherapy', '@cho', {'hold': 2}]]}]}

SMALL73 = [{'who': 'bac_si', 'do': [['massagePet', '@cho', {'hold': 1.5}]]}, {'who': 'bac_si', 'do': [['flexLeg', '@cho', {'reps': 2}]]},
           {'who': 'bac_si', 'do': [['laserTherapy', '@cho', {'hold': 1}]]}]
CAT73 = json.loads(json.dumps(SCENE73))
CAT73['id'] = 'physio73cat'
CAT73['characters'][1]['species'] = 'cat'
CAT73['script'] = SMALL73
RABBIT73 = json.loads(json.dumps(CAT73))
RABBIT73['id'] = 'physio73rabbit'
RABBIT73['characters'][1]['species'] = 'rabbit'

COMBO73 = dict(SCENE73, id='rehab73', script=[{'who': 'bac_si', 'do': [['rehabSession', '@cho']]}])

TEXT73 = ('bối cảnh: phòng khám\nbác sĩ (vet) · chó (corgi, trên bàn) · chủ (owner_woman)\n\nbác sĩ → chó: gập duỗi chân\nbác sĩ → chó: xoa bóp\n'
          'bác sĩ → chó: chiếu laser\n')
WANT73 = [['flexLeg', '@cho'], ['massagePet', '@cho'], ['laserTherapy', '@cho']]

# Bước sai → lời báo phải có (đoạn chữ).
BAD73 = [('too many reps', SCENE73, ['bac_si', ['flexLeg', '@cho', {'reps': 9}]], 'reps must be'),
         ('half a rep', SCENE73, ['bac_si', ['flexLeg', '@cho', {'reps': 2.5}]], 'reps must be'),
         ('a massage too short', SCENE73, ['bac_si', ['massagePet', '@cho', {'hold': 0.2}]], 'hold must be'),
         ('a laser too long', SCENE73, ['bac_si', ['laserTherapy', '@cho', {'hold': 9}]], 'hold must be'),
         ('an unknown option', SCENE73, ['bac_si', ['massagePet', '@cho', {'color': 'red'}]], 'takes ["massagePet"'),
         ('a pet massaging', SCENE73, ['cho', ['massagePet', '@bac_si']], 'is done by a person')]


def _build73(spec, work, tag):
    path = os.path.join(os.path.dirname(STAGE), f'_check_{scratch("physio73_" + tag)}.json')
    try:
        json.dump(spec, open(path, 'w', encoding='utf-8'), ensure_ascii=False)
        return build(path, os.path.join(work, spec['id']))
    finally:
        if os.path.exists(path): os.remove(path)


def _acting(folder, problems, tag):
    done = subprocess.run([sys.executable, os.path.join(HERE, 'acting_check.py'), folder], capture_output=True, text=True)
    if done.returncode != 0: problems.append(f'{tag}: ' + '\n'.join(line for line in done.stdout.splitlines() if '✗' in line)[-900:] or done.stderr.strip()[-900:])


@case('physio73', parts=('scene73', 'cat73', 'rabbit73', 'combo73', 'words73', 'bad73'),
      uses=('flexLeg', 'massagePet', 'laserTherapy', 'rehabSession', 'acting_check', 'script'))
def physio73(work, problems, part):
    if part in ('scene73', 'cat73', 'rabbit73', 'combo73'):
        spec = {'scene73': SCENE73, 'cat73': CAT73, 'rabbit73': RABBIT73, 'combo73': COMBO73}[part]
        done = _build73(spec, work, part)
        if done.returncode != 0: problems.append(f'{part}: the scene does not build: ' + done.stderr.strip()[-400:]); return
        folder = os.path.join(work, spec['id'])
        html = open(os.path.join(folder, 'index.html'), encoding='utf-8').read()
        for needle in ('["flexLeg", set.target(bac_si, cho', '["massagePet", set.target(bac_si, cho', '["laserTherapy", set.target(bac_si, cho'):
            if needle not in html: problems.append(f'{part}: {needle} is not in the composition')
        if part == 'combo73' and 'rehabSession' in html: problems.append('combo73: the combo name was left in the composition instead of its steps')
        _acting(folder, problems, part)
    if part == 'words73':
        text = os.path.join(work, 'physio73t.txt')
        open(text, 'w', encoding='utf-8').write(TEXT73)
        done = subprocess.run([sys.executable, os.path.join(HERE, 'script.py'), text], capture_output=True, text=True, cwd=work)
        if done.returncode != 0: problems.append('script.py physio73: ' + (done.stderr or done.stdout).strip()[-400:]); return
        made = json.load(open(os.path.join(work, 'physio73t.scene.json'), encoding='utf-8'))
        steps = [turn.get('do', [[None]])[0] for turn in made['script'] if turn.get('do')]
        if steps != WANT73: problems.append(f'script.py physio73: the steps are {steps}, want {WANT73}')
        _acting(os.path.join(work, 'physio73t'), problems, 'words73')
    if part == 'bad73':
        for n, (label, base, (who, step), needle) in enumerate(BAD73):
            spec = json.loads(json.dumps(base))
            spec['script'] = [{'who': who, 'do': [step]}]
            done = _build73(spec, os.path.join(work, f'bad{n}'), 'bad')
            if done.returncode == 0 or needle not in done.stderr: problems.append(f'bad73 ({label}): should be refused with "{needle}" — got: ' + (done.stderr.strip()[-240:] or 'no error'))
