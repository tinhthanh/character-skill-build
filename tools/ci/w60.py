"""Wave 60: after an operation, in the recovery ward — takePulse (two fingers on the pet's side, the other wrist's watch raised, counting),
checkGums (the chin held, the lip lifted — pink gums and teeth show; dogs and cats), coverBlanket (a folded blanket laid on the scruff and spread down
the back; it stays on the pet) and the combo recoveryCare. An exam scene with all three builds and passes acting_check; the combo builds and passes;
the Vietnamese words work in a text script that builds and passes; wrong steps are refused."""
from .common import *


SCENE60 = {'id': 'recovery60', 'camera': 'auto', 'set': {'preset': 'exam'},
           'characters': [{'name': 'bac_si', 'id': 'vet', 'x': -150, 'z': -480, 'faces': 'cho'},
                          {'name': 'cho', 'species': 'corgi', 'x': 100, 'z': -480, 'on': 'table', 'faces': 'bac_si'},
                          {'name': 'chu', 'id': 'owner_woman', 'x': 420, 'z': -380, 'faces': 'bac_si'}],
           'script': [{'who': 'bac_si', 'say': 'Bé tỉnh rồi, để cô kiểm tra nhé.', 'dur': 1.6},
                      {'who': 'bac_si', 'do': [['takePulse', '@cho']]},
                      {'who': 'bac_si', 'do': [['checkGums', '@cho']]},
                      {'who': 'bac_si', 'do': [['coverBlanket', '@cho']]}]}

COMBO60 = dict(SCENE60, id='care60', script=[{'who': 'bac_si', 'do': [['recoveryCare', '@cho']]}])

TEXT60 = ('bối cảnh: phòng khám\nbác sĩ (vet) · chó (corgi, trên bàn) · chủ (owner_woman)\n\nbác sĩ → chó: bắt mạch\nbác sĩ → chó: xem lợi\n'
          'bác sĩ → chó: đắp chăn\n')
WANT60 = [['takePulse', '@cho'], ['checkGums', '@cho'], ['coverBlanket', '@cho']]

RABBIT60 = json.loads(json.dumps(SCENE60))
RABBIT60['characters'][1]['species'] = 'rabbit'

# Bước sai → lời báo phải có (đoạn chữ).
BAD60 = [('a pulse counted too long', SCENE60, ['bac_si', ['takePulse', '@cho', {'hold': 9}]], 'hold must be'),
         ('gums checked too briefly', SCENE60, ['bac_si', ['checkGums', '@cho', {'hold': 0.2}]], 'hold must be'),
         ('an unknown option', SCENE60, ['bac_si', ['coverBlanket', '@cho', {'color': 'red'}]], 'takes ["coverBlanket"'),
         ('a rabbit\'s gums', RABBIT60, ['bac_si', ['checkGums', '@cho']], 'is a rabbit'),
         ('a pet taking a pulse', SCENE60, ['cho', ['takePulse', '@bac_si']], 'is done by a person')]


def _build60(spec, work, tag):
    path = os.path.join(os.path.dirname(STAGE), f'_check_{scratch("recovery60_" + tag)}.json')
    try:
        json.dump(spec, open(path, 'w', encoding='utf-8'), ensure_ascii=False)
        return build(path, os.path.join(work, spec['id']))
    finally:
        if os.path.exists(path): os.remove(path)


def _acting(folder, problems, tag):
    done = subprocess.run([sys.executable, os.path.join(HERE, 'acting_check.py'), folder], capture_output=True, text=True)
    if done.returncode != 0: problems.append(f'{tag}: ' + '\n'.join(line for line in done.stdout.splitlines() if '✗' in line)[-900:] or done.stderr.strip()[-900:])


@case('recovery60', parts=('scene60', 'combo60', 'words60', 'bad60'),
      uses=('takePulse', 'checkGums', 'coverBlanket', 'recoveryCare', 'acting_check', 'script'))
def recovery60(work, problems, part):
    if part in ('scene60', 'combo60'):
        spec = SCENE60 if part == 'scene60' else COMBO60
        done = _build60(spec, work, part)
        if done.returncode != 0: problems.append(f'{part}: the scene does not build: ' + done.stderr.strip()[-400:]); return
        folder = os.path.join(work, spec['id'])
        html = open(os.path.join(folder, 'index.html'), encoding='utf-8').read()
        for needle in ('["takePulse", set.target(bac_si, cho', '["checkGums", set.target(bac_si, cho', '["coverBlanket", set.target(bac_si, cho'):
            if needle not in html: problems.append(f'{part}: {needle} is not in the composition')
        if part == 'combo60' and 'recoveryCare' in html: problems.append('combo60: the combo name was left in the composition instead of its steps')
        _acting(folder, problems, part)
    if part == 'words60':
        text = os.path.join(work, 'recovery60t.txt')
        open(text, 'w', encoding='utf-8').write(TEXT60)
        done = subprocess.run([sys.executable, os.path.join(HERE, 'script.py'), text], capture_output=True, text=True, cwd=work)
        if done.returncode != 0: problems.append('script.py recovery60: ' + (done.stderr or done.stdout).strip()[-400:]); return
        made = json.load(open(os.path.join(work, 'recovery60t.scene.json'), encoding='utf-8'))
        steps = [turn.get('do', [[None]])[0] for turn in made['script'] if turn.get('do')]
        if steps != WANT60: problems.append(f'script.py recovery60: the steps are {steps}, want {WANT60}')
        _acting(os.path.join(work, 'recovery60t'), problems, 'words60')
    if part == 'bad60':
        for n, (label, base, (who, step), needle) in enumerate(BAD60):
            spec = json.loads(json.dumps(base))
            spec['script'] = [{'who': who, 'do': [step]}]
            done = _build60(spec, os.path.join(work, f'bad{n}'), 'bad')
            if done.returncode == 0 or needle not in done.stderr: problems.append(f'bad60 ({label}): should be refused with "{needle}" — got: ' + (done.stderr.strip()[-240:] or 'no error'))
