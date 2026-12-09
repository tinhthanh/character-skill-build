"""Wave 59: before an operation — fillSyringe (a vial held upside down, the needle through its cap, the syringe fills, a drop at the tip), shaveSpot
(the paw lifted, a small clipper down the front leg; a shaved patch stays), disinfect (an iodine swab in forceps dabbed on the leg; an iodine mark
stays), oxygenMask (a clear mask over the snout, breath fogging it, the pet calm with half-closed eyes — the mask does not stay) and the combo
surgeryPrep. An exam scene with all four builds and passes acting_check; the combo builds and passes; the Vietnamese words work in a text script that
builds and passes (the pet faces the vet there: the hand that is free during the mask must not cross its face); wrong steps are refused."""
from .common import *


SCENE59 = {'id': 'surgery59', 'camera': 'auto', 'set': {'preset': 'exam'},
           'characters': [{'name': 'bac_si', 'id': 'vet', 'x': -150, 'z': -480, 'faces': 'cho'},
                          {'name': 'cho', 'species': 'corgi', 'x': 100, 'z': -480, 'on': 'table', 'faces': 'bac_si'},
                          {'name': 'chu', 'id': 'owner_woman', 'x': 420, 'z': -380, 'faces': 'bac_si'}],
           'script': [{'who': 'bac_si', 'say': 'Mình chuẩn bị mổ cho bé nhé.', 'dur': 1.6},
                      {'who': 'bac_si', 'do': [['fillSyringe']]},
                      {'who': 'bac_si', 'do': [['shaveSpot', '@cho']]},
                      {'who': 'bac_si', 'do': [['disinfect', '@cho']]},
                      {'who': 'bac_si', 'do': [['oxygenMask', '@cho']]}]}

COMBO59 = dict(SCENE59, id='prep59', script=[{'who': 'bac_si', 'do': [['surgeryPrep', '@cho']]}])

TEXT59 = ('bối cảnh: phòng khám\nbác sĩ (vet) · chó (corgi, trên bàn) · chủ (owner_woman)\n\nbác sĩ: [rút thuốc]\nbác sĩ → chó: cạo lông chân\n'
          'bác sĩ → chó: sát trùng\nbác sĩ → chó: thở oxy\n')
WANT59 = ['fillSyringe', ['shaveSpot', '@cho'], ['disinfect', '@cho'], ['oxygenMask', '@cho']]

# Bước sai → lời báo phải có (đoạn chữ).
BAD59 = [('a shave too long', ['bac_si', ['shaveSpot', '@cho', {'hold': 9}]], 'hold must be'),
         ('a mask too short', ['bac_si', ['oxygenMask', '@cho', {'hold': 0.2}]], 'hold must be'),
         ('an unknown option', ['bac_si', ['disinfect', '@cho', {'drug': 'iodine'}]], 'takes ["disinfect"'),
         ('a pet filling a syringe', ['cho', ['fillSyringe']], 'is done by a person'),
         ('fillSyringe with a target', ['bac_si', ['fillSyringe', '@cho']], 'takes ["fillSyringe"')]


def _build59(spec, work, tag):
    path = os.path.join(os.path.dirname(STAGE), f'_check_{scratch("surgery59_" + tag)}.json')
    try:
        json.dump(spec, open(path, 'w', encoding='utf-8'), ensure_ascii=False)
        return build(path, os.path.join(work, spec['id']))
    finally:
        if os.path.exists(path): os.remove(path)


def _acting(folder, problems, tag):
    done = subprocess.run([sys.executable, os.path.join(HERE, 'acting_check.py'), folder], capture_output=True, text=True)
    if done.returncode != 0: problems.append(f'{tag}: ' + '\n'.join(line for line in done.stdout.splitlines() if '✗' in line)[-900:] or done.stderr.strip()[-900:])


@case('surgery59', parts=('scene59', 'combo59', 'words59', 'bad59'),
      uses=('fillSyringe', 'shaveSpot', 'disinfect', 'oxygenMask', 'surgeryPrep', 'acting_check', 'script'))
def surgery59(work, problems, part):
    if part in ('scene59', 'combo59'):
        spec = SCENE59 if part == 'scene59' else COMBO59
        done = _build59(spec, work, part)
        if done.returncode != 0: problems.append(f'{part}: the scene does not build: ' + done.stderr.strip()[-400:]); return
        folder = os.path.join(work, spec['id'])
        html = open(os.path.join(folder, 'index.html'), encoding='utf-8').read()
        for needle in ('["fillSyringe"]', '["shaveSpot", set.target(bac_si, cho', '["disinfect", set.target(bac_si, cho', '["oxygenMask", set.target(bac_si, cho'):
            if needle not in html: problems.append(f'{part}: {needle} is not in the composition')
        if part == 'combo59' and 'surgeryPrep' in html: problems.append('combo59: the combo name was left in the composition instead of its steps')
        _acting(folder, problems, part)
    if part == 'words59':
        text = os.path.join(work, 'surgery59t.txt')
        open(text, 'w', encoding='utf-8').write(TEXT59)
        done = subprocess.run([sys.executable, os.path.join(HERE, 'script.py'), text], capture_output=True, text=True, cwd=work)
        if done.returncode != 0: problems.append('script.py surgery59: ' + (done.stderr or done.stdout).strip()[-400:]); return
        made = json.load(open(os.path.join(work, 'surgery59t.scene.json'), encoding='utf-8'))
        steps = [turn.get('do', [[None]])[0] for turn in made['script'] if turn.get('do')]
        if steps != WANT59: problems.append(f'script.py surgery59: the steps are {steps}, want {WANT59}')
        _acting(os.path.join(work, 'surgery59t'), problems, 'words59')
    if part == 'bad59':
        for n, (label, (who, step), needle) in enumerate(BAD59):
            spec = json.loads(json.dumps(SCENE59))
            spec['script'] = [{'who': who, 'do': [step]}]
            done = _build59(spec, os.path.join(work, f'bad{n}'), 'bad')
            if done.returncode == 0 or needle not in done.stderr: problems.append(f'bad59 ({label}): should be refused with "{needle}" — got: ' + (done.stderr.strip()[-240:] or 'no error'))
