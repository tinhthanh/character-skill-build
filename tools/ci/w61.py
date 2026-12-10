"""Wave 61: the inpatient ward — hangDrip (an IV stand behind the pet's shoulders, the bag hung on the hook, the line taped to the front leg; all three
stay), bottleFeed (the chin held, a small milk bottle's teat in the mouth, the pet sucking with half-closed eyes), testMilk (alone: a drop of milk on
the inside of the other wrist) and the combo wardRound. An exam scene with all three builds and passes acting_check; the combo builds and passes; the
Vietnamese words work in a text script that builds and passes; wrong steps are refused."""
from .common import *


SCENE61 = {'id': 'ward61', 'camera': 'auto', 'set': {'preset': 'exam'},
           'characters': [{'name': 'bac_si', 'id': 'vet', 'x': -150, 'z': -480, 'faces': 'cho'},
                          {'name': 'cho', 'species': 'corgi', 'x': 100, 'z': -480, 'on': 'table', 'faces': 'bac_si'},
                          {'name': 'chu', 'id': 'owner_woman', 'x': 420, 'z': -380, 'faces': 'bac_si'}],
           'script': [{'who': 'bac_si', 'say': 'Bé ở lại theo dõi nhé.', 'dur': 1.4},
                      {'who': 'bac_si', 'do': [['testMilk']]},
                      {'who': 'bac_si', 'do': [['bottleFeed', '@cho']]},
                      {'who': 'bac_si', 'do': [['hangDrip', '@cho']]}]}

COMBO61 = dict(SCENE61, id='round61', script=[{'who': 'bac_si', 'do': [['wardRound', '@cho']]}])

TEXT61 = ('bối cảnh: phòng khám\nbác sĩ (vet) · chó (corgi, trên bàn) · chủ (owner_woman)\n\nbác sĩ: [thử sữa]\nbác sĩ → chó: cho bú bình\n'
          'bác sĩ → chó: truyền dịch\n')
WANT61 = ['testMilk', ['bottleFeed', '@cho'], ['hangDrip', '@cho']]

# Bước sai → lời báo phải có (đoạn chữ).
BAD61 = [('a feed too long', ['bac_si', ['bottleFeed', '@cho', {'hold': 9}]], 'hold must be'),
         ('a milk test too short', ['bac_si', ['testMilk', {'hold': 0.1}]], 'hold must be'),
         ('an unknown option', ['bac_si', ['hangDrip', '@cho', {'bag': 'saline'}]], 'takes ["hangDrip"'),
         ('a pet testing the milk', ['cho', ['testMilk']], 'is done by a person'),
         ('testMilk with a target', ['bac_si', ['testMilk', '@cho']], 'takes ["testMilk"')]


def _build61(spec, work, tag):
    path = os.path.join(os.path.dirname(STAGE), f'_check_{scratch("ward61_" + tag)}.json')
    try:
        json.dump(spec, open(path, 'w', encoding='utf-8'), ensure_ascii=False)
        return build(path, os.path.join(work, spec['id']))
    finally:
        if os.path.exists(path): os.remove(path)


def _acting(folder, problems, tag):
    done = subprocess.run([sys.executable, os.path.join(HERE, 'acting_check.py'), folder], capture_output=True, text=True)
    if done.returncode != 0: problems.append(f'{tag}: ' + '\n'.join(line for line in done.stdout.splitlines() if '✗' in line)[-900:] or done.stderr.strip()[-900:])


@case('ward61', parts=('scene61', 'combo61', 'words61', 'bad61'),
      uses=('hangDrip', 'bottleFeed', 'testMilk', 'wardRound', 'acting_check', 'script'))
def ward61(work, problems, part):
    if part in ('scene61', 'combo61'):
        spec = SCENE61 if part == 'scene61' else COMBO61
        done = _build61(spec, work, part)
        if done.returncode != 0: problems.append(f'{part}: the scene does not build: ' + done.stderr.strip()[-400:]); return
        folder = os.path.join(work, spec['id'])
        html = open(os.path.join(folder, 'index.html'), encoding='utf-8').read()
        for needle in ('["testMilk"]', '["bottleFeed", set.target(bac_si, cho', '["hangDrip", set.target(bac_si, cho'):
            if needle not in html: problems.append(f'{part}: {needle} is not in the composition')
        if part == 'combo61' and 'wardRound' in html: problems.append('combo61: the combo name was left in the composition instead of its steps')
        _acting(folder, problems, part)
    if part == 'words61':
        text = os.path.join(work, 'ward61t.txt')
        open(text, 'w', encoding='utf-8').write(TEXT61)
        done = subprocess.run([sys.executable, os.path.join(HERE, 'script.py'), text], capture_output=True, text=True, cwd=work)
        if done.returncode != 0: problems.append('script.py ward61: ' + (done.stderr or done.stdout).strip()[-400:]); return
        made = json.load(open(os.path.join(work, 'ward61t.scene.json'), encoding='utf-8'))
        steps = [turn.get('do', [[None]])[0] for turn in made['script'] if turn.get('do')]
        if steps != WANT61: problems.append(f'script.py ward61: the steps are {steps}, want {WANT61}')
        _acting(os.path.join(work, 'ward61t'), problems, 'words61')
    if part == 'bad61':
        for n, (label, (who, step), needle) in enumerate(BAD61):
            spec = json.loads(json.dumps(SCENE61))
            spec['script'] = [{'who': who, 'do': [step]}]
            done = _build61(spec, os.path.join(work, f'bad{n}'), 'bad')
            if done.returncode == 0 or needle not in done.stderr: problems.append(f'bad61 ({label}): should be refused with "{needle}" — got: ' + (done.stderr.strip()[-240:] or 'no error'))
