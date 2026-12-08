"""Wave 55: vet procedures — drawBlood (the needle at the front leg, blood up the syringe), oralSyringe (a needle-free syringe at the corner of the
mouth, the pet licks its lips after), spotOn (drops on the scruff, a wet mark stays), putMuzzle / removeMuzzle (a basket muzzle on the snout, off
again), rapidTest (a test kit: one line C = negative, C + T = positive, no diagnosis words) and the combo bloodTestVisit. An exam scene with all six
builds and passes acting_check; the combo builds and passes; the Vietnamese words work in a text script that builds and passes; wrong steps are refused."""
from .common import *


SCENE55 = {'id': 'clinic55', 'camera': 'auto', 'set': {'preset': 'exam'},
           'characters': [{'name': 'bac_si', 'id': 'vet', 'x': -150, 'z': -480, 'faces': 'cho'},
                          {'name': 'cho', 'species': 'corgi', 'x': 100, 'z': -480, 'on': 'table', 'faces': 'bac_si'},
                          {'name': 'chu', 'id': 'owner_woman', 'x': 420, 'z': -380, 'faces': 'bac_si'}],
           'script': [{'who': 'bac_si', 'say': 'Mình lấy chút máu xét nghiệm nhé.', 'dur': 1.8},
                      {'who': 'bac_si', 'do': [['drawBlood', '@cho']]},
                      {'who': 'bac_si', 'do': [['rapidTest', '@chu', {'result': 'neg'}]]},
                      {'who': 'bac_si', 'do': [['oralSyringe', '@cho']]},
                      {'who': 'bac_si', 'do': [['spotOn', '@cho']]},
                      {'who': 'bac_si', 'do': [['putMuzzle', '@cho']]},
                      {'who': 'bac_si', 'do': [['removeMuzzle', '@cho']]}]}

COMBO55 = dict(SCENE55, id='visit55', script=[{'who': 'bac_si', 'do': [['bloodTestVisit', '@cho', '@chu']]}])

TEXT55 = ('bối cảnh: phòng khám\nbác sĩ (vet) · chó (corgi, trên bàn) · chủ (owner_woman)\n\nbác sĩ → chó: lấy máu\nbác sĩ → chủ: test nhanh\nbác sĩ → chó: bơm thuốc\n'
          'bác sĩ → chó: nhỏ gáy\nbác sĩ → chó: đeo rọ mõm\nbác sĩ → chó: tháo rọ mõm\nbác sĩ: [test nhanh dương tính]\n')
WANT55 = [['drawBlood', '@cho'], ['rapidTest', '@chu'], ['oralSyringe', '@cho'], ['spotOn', '@cho'], ['putMuzzle', '@cho'], ['removeMuzzle', '@cho'], ['rapidTest', {'result': 'pos'}]]

# Bước sai → lời báo phải có (đoạn chữ). `hands`: người làm test đang cầm hai món.
BAD55 = [('a hold too long', ['drawBlood', '@cho', {'hold': 9}], 'hold must be', None),
         ('a result that is no result', ['rapidTest', '@chu', {'result': 'x'}], 'result must be', None),
         ('a test hold too short', ['rapidTest', {'hold': 0.2}], 'hold must be', None),
         ('a muzzle on a rabbit', ['putMuzzle', '@tho'], 'is a rabbit', None),
         ('a muzzle taken off that was never on', ['removeMuzzle', '@cho'], 'not wearing a muzzle', None),
         ('a test with both hands full', ['rapidTest', '@chu'], 'needs both hands', 'hands'),
         ('a pet shown the test', ['rapidTest', '@cho'], 'is a pet', None),
         ('an unknown option', ['spotOn', '@cho', {'drops': 3}], 'takes ["spotOn"', None)]


def _build55(spec, work, tag):
    path = os.path.join(os.path.dirname(STAGE), f'_check_{scratch("clinic55_" + tag)}.json')
    try:
        json.dump(spec, open(path, 'w', encoding='utf-8'), ensure_ascii=False)
        return build(path, os.path.join(work, spec['id']))
    finally:
        if os.path.exists(path): os.remove(path)


def _acting(folder, problems, tag):
    done = subprocess.run([sys.executable, os.path.join(HERE, 'acting_check.py'), folder], capture_output=True, text=True)
    if done.returncode != 0: problems.append(f'{tag}: ' + (done.stdout.strip() or done.stderr.strip())[-900:])


@case('clinic55', parts=('scene55', 'combo55', 'words55', 'bad55'),
      uses=('drawBlood', 'oralSyringe', 'spotOn', 'putMuzzle', 'removeMuzzle', 'rapidTest', 'bloodTestVisit', 'acting_check', 'script'))
def clinic55(work, problems, part):
    if part == 'scene55':
        done = _build55(SCENE55, work, part)
        if done.returncode != 0: problems.append('scene55: the scene does not build: ' + done.stderr.strip()[-400:]); return
        folder = os.path.join(work, SCENE55['id'])
        html = open(os.path.join(folder, 'index.html'), encoding='utf-8').read()
        for needle in ('"drawBlood"', '"oralSyringe"', '"spotOn"', '"putMuzzle"', '"removeMuzzle"', '"rapidTest", chu, {"result": "neg"}'):
            if needle not in html: problems.append(f'scene55: {needle} is not in the composition')
        _acting(folder, problems, 'scene55')
    if part == 'combo55':
        done = _build55(COMBO55, work, part)
        if done.returncode != 0: problems.append('combo55: the scene does not build: ' + done.stderr.strip()[-400:]); return
        folder = os.path.join(work, COMBO55['id'])
        html = open(os.path.join(folder, 'index.html'), encoding='utf-8').read()
        for needle in ('"drawBlood"', '"rapidTest", chu', '"explain"'):
            if needle not in html: problems.append(f'combo55: {needle} is not in the composition')
        if 'bloodTestVisit' in html: problems.append('combo55: the combo name was left in the composition instead of its steps')
        _acting(folder, problems, 'combo55')
    if part == 'words55':
        text = os.path.join(work, 'clinic55t.txt')
        open(text, 'w', encoding='utf-8').write(TEXT55)
        done = subprocess.run([sys.executable, os.path.join(HERE, 'script.py'), text], capture_output=True, text=True, cwd=work)
        if done.returncode != 0: problems.append('script.py clinic55: ' + (done.stderr or done.stdout).strip()[-400:]); return
        made = json.load(open(os.path.join(work, 'clinic55t.scene.json'), encoding='utf-8'))
        steps = [turn.get('do', [[None]])[0] for turn in made['script'] if turn.get('do')]
        if steps != WANT55: problems.append(f'script.py clinic55: the steps are {steps}, want {WANT55}')
        # Phòng khám, con vật trên bàn: nó quay mặt về bác sĩ (bên trái bàn), chủ đứng BÊN KIA bàn — không sau lưng bác sĩ.
        cast = {c['name']: c for c in made['characters']}
        vet, dog, owner = cast.get('bac_si', {}), cast.get('cho', {}), cast.get('chu', {})
        if dog.get('on') != 'table' or dog.get('faces') != 'bac_si': problems.append(f'script.py clinic55: the dog should be on the table facing the vet: {dog}')
        if not (vet.get('x', 0) < dog.get('x', 0) < owner.get('x', 0)): problems.append(f'script.py clinic55: want vet, dog, owner from left to right — x {vet.get("x")}, {dog.get("x")}, {owner.get("x")}')
        _acting(os.path.join(work, 'clinic55t'), problems, 'words55')
    if part == 'bad55':
        for label, step, needle, extra in BAD55:
            spec = json.loads(json.dumps(SCENE55))
            spec['characters'].append({'name': 'tho', 'species': 'rabbit', 'x': 600, 'z': -380})
            if extra == 'hands': spec['characters'][0]['holds'] = {'L': 'clipboard', 'R': 'phone'}
            spec['script'] = [{'who': 'bac_si', 'do': [step]}]
            done = _build55(spec, work, 'bad')
            if done.returncode == 0 or needle not in done.stderr: problems.append(f'bad55 ({label}): should be refused with "{needle}" — got: ' + (done.stderr.strip()[-240:] or 'no error'))
