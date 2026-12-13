"""Wave 77: an X-ray — xrayPosition (the pet laid on its side on the table, one hand on its front paw and the other on its hind paw, legs stretched,
a flash when the picture is taken, then let up) and the combo xrayVisit. An exam scene builds and passes acting_check; the same on a cat and on a
rabbit; the combo builds and passes; the Vietnamese words work in a text script that builds and passes; wrong steps are refused."""
from .common import *


SCENE77 = {'id': 'xray77', 'camera': 'auto', 'set': {'preset': 'exam'},
           'characters': [{'name': 'bac_si', 'id': 'vet', 'x': -150, 'z': -480, 'faces': 'cho'},
                          {'name': 'cho', 'species': 'corgi', 'x': 100, 'z': -480, 'on': 'table', 'faces': 'bac_si'},
                          {'name': 'chu', 'id': 'owner_woman', 'x': 420, 'z': -380, 'faces': 'bac_si'}],
           'script': [{'who': 'bac_si', 'say': 'Mình chụp phim X-quang cho bé nhé.', 'dur': 1.6},
                      {'who': 'bac_si', 'do': [['xrayPosition', '@cho']]},
                      {'who': 'chu', 'say': 'Bé ngoan quá.', 'dur': 1.2}]}
CAT77 = json.loads(json.dumps(SCENE77))
CAT77['id'] = 'xray77cat'
CAT77['characters'][1]['species'] = 'cat'
CAT77['script'][1]['do'] = [['xrayPosition', '@cho', {'hold': 1.5}]]
RABBIT77 = json.loads(json.dumps(CAT77))
RABBIT77['id'] = 'xray77rabbit'
RABBIT77['characters'][1]['species'] = 'rabbit'

COMBO77 = dict(SCENE77, id='xrayvisit77', script=[{'who': 'bac_si', 'do': [['xrayVisit', '@cho']]}])

TEXT77 = ('bối cảnh: phòng khám\nbác sĩ (vet) · chó (corgi, trên bàn) · chủ (owner_woman)\n\nbác sĩ: Mình chụp phim cho bé nhé.\nbác sĩ → chó: đặt tư thế chụp\n'
          'chủ: Bé có sao không bác sĩ?\nbác sĩ → chó: chụp x-quang\n')
WANT77 = [['xrayPosition', '@cho'], ['xrayPosition', '@cho', {'hold': 3}], 'nod']

FLOOR77 = json.loads(json.dumps(SCENE77))
FLOOR77['characters'][1].pop('on')
FLOOR77['characters'][1]['z'] = -480
# Bước sai → lời báo phải có (đoạn chữ).
BAD77 = [('too short a hold', SCENE77, ['bac_si', ['xrayPosition', '@cho', {'hold': 0.5}]], 'hold must be'),
         ('too long a hold', SCENE77, ['bac_si', ['xrayPosition', '@cho', {'hold': 9}]], 'hold must be'),
         ('an unknown option', SCENE77, ['bac_si', ['xrayPosition', '@cho', {'side': 'left'}]], 'takes ["xrayPosition"'),
         ('a pet on the floor', FLOOR77, ['bac_si', ['xrayPosition', '@cho']], 'stands on the floor'),
         ('a pet positioning', SCENE77, ['cho', ['xrayPosition', '@bac_si']], 'is done by a person')]


def _build77(spec, work, tag):
    path = os.path.join(os.path.dirname(STAGE), f'_check_{scratch("xray77_" + tag)}.json')
    try:
        json.dump(spec, open(path, 'w', encoding='utf-8'), ensure_ascii=False)
        return build(path, os.path.join(work, spec['id']))
    finally:
        if os.path.exists(path): os.remove(path)


def _acting(folder, problems, tag):
    done = subprocess.run([sys.executable, os.path.join(HERE, 'acting_check.py'), folder], capture_output=True, text=True)
    if done.returncode != 0: problems.append(f'{tag}: ' + '\n'.join(line for line in done.stdout.splitlines() if '✗' in line)[-900:] or done.stderr.strip()[-900:])
    else:
        for needle in ('one hand holds the front paw, the other the hind paw', 'a flash shows on it when the picture is taken'):
            if needle not in done.stdout: problems.append(f'{tag}: acting_check did not measure "{needle}"')


@case('xray77', parts=('scene77', 'cat77', 'rabbit77', 'combo77', 'words77', 'bad77'), uses=('xrayPosition', 'xrayVisit', 'acting_check', 'script'))
def xray77(work, problems, part):
    if part in ('scene77', 'cat77', 'rabbit77', 'combo77'):
        spec = {'scene77': SCENE77, 'cat77': CAT77, 'rabbit77': RABBIT77, 'combo77': COMBO77}[part]
        done = _build77(spec, work, part)
        if done.returncode != 0: problems.append(f'{part}: the scene does not build: ' + done.stderr.strip()[-400:]); return
        folder = os.path.join(work, spec['id'])
        html = open(os.path.join(folder, 'index.html'), encoding='utf-8').read()
        if '["xrayPosition", set.target(bac_si, cho' not in html: problems.append(f'{part}: ["xrayPosition", set.target(bac_si, cho … is not in the composition')
        if part == 'combo77' and 'xrayVisit' in html: problems.append('combo77: the combo name was left in the composition instead of its steps')
        _acting(folder, problems, part)
    if part == 'words77':
        text = os.path.join(work, 'xray77t.txt')
        open(text, 'w', encoding='utf-8').write(TEXT77)
        done = subprocess.run([sys.executable, os.path.join(HERE, 'script.py'), text], capture_output=True, text=True, cwd=work)
        if done.returncode != 0: problems.append('script.py xray77: ' + (done.stderr or done.stdout).strip()[-400:]); return
        made = json.load(open(os.path.join(work, 'xray77t.scene.json'), encoding='utf-8'))
        steps = [step for turn in made['script'] if turn.get('do') for step in turn['do']]
        if steps != WANT77: problems.append(f'script.py xray77: the steps are {steps}, want {WANT77}')
        _acting(os.path.join(work, 'xray77t'), problems, 'words77')
    if part == 'bad77':
        for n, (label, base, (who, step), needle) in enumerate(BAD77):
            spec = json.loads(json.dumps(base))
            spec['script'] = [{'who': who, 'do': [step]}]
            done = _build77(spec, os.path.join(work, f'bad{n}'), 'bad')
            if done.returncode == 0 or needle not in done.stderr: problems.append(f'bad77 ({label}): should be refused with "{needle}" — got: ' + (done.stderr.strip()[-240:] or 'no error'))
