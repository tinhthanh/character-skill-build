"""Wave 74: a pet jumps onto a sitting person's lap — `["carry", "@meo", { "jump": true }]`: the person pats their thigh twice, opens the arms, the
pet leaps up in an arc and is cuddled like a normal carry; `putDown` afterwards makes it hop back down. A sofa scene builds and passes acting_check
(the arc is measured); a child sitting on the floor with a rabbit; the combo lapCat; the Vietnamese words ("gọi lên đùi") in a text script that puts
the cat in the sofa plane, builds and passes; wrong steps are refused."""
from .common import *


SOFA74 = {'id': 'lap74', 'camera': 'auto', 'set': {'preset': 'living-room'},
          'characters': [{'name': 'ba', 'id': 'granny', 'z': -820, 'x': -300, 'on': 'sofa', 'seated': True}, {'name': 'meo', 'species': 'cat', 'z': -820, 'x': 200}],
          'script': [{'who': 'ba', 'say': 'Lên đây với bà nào.', 'dur': 1.4}, {'who': 'ba', 'do': [['carry', '@meo', {'jump': True}]]},
                     {'who': 'ba', 'do': [['idle', 1.5]]}, {'who': 'ba', 'do': ['putDown']}]}

FLOOR74 = {'id': 'lap74floor', 'camera': 'auto', 'set': {'preset': 'living-room'},
           'characters': [{'name': 'be', 'id': 'boy', 'z': -500, 'x': -200}, {'name': 'tho', 'species': 'rabbit', 'z': -500, 'x': 250}],
           'script': [{'who': 'be', 'do': ['sitOnFloor']}, {'who': 'be', 'say': 'Thỏ ơi, lại đây!', 'dur': 1.4}, {'who': 'be', 'do': [['carry', '@tho', {'jump': True}]]},
                      {'who': 'be', 'say': 'Hihi, nhột quá.', 'dur': 1.4}, {'who': 'be', 'do': ['putDown']}]}

COMBO74 = dict(SOFA74, id='lapcat74', script=[{'who': 'ba', 'say': 'Lên đây với bà nào.', 'dur': 1.4}, {'who': 'ba', 'do': [['lapCat', '@meo']]}])

TEXT74 = 'bối cảnh: phòng khách\nbà (granny, ngồi) · mèo (cat)\n\nbà: Lên đây với bà nào.\nbà → mèo: gọi lên đùi\nbà: Ngoan quá.\nbà: [thả xuống]\n'
WANT74 = [['carry', '@meo', {'jump': True}], 'putDown']

STAND74 = json.loads(json.dumps(SOFA74))
STAND74['characters'][0] = {'name': 'ba', 'id': 'granny', 'z': -820, 'x': -300}
# Bước sai → lời báo phải có (đoạn chữ).
BAD74 = [('jump not true / false', SOFA74, ['ba', ['carry', '@meo', {'jump': 'yes'}]], 'takes ["carry", "@pet"]'),
         ('an unknown option', SOFA74, ['ba', ['carry', '@meo', {'high': True}]], 'takes ["carry", "@pet"]'),
         ('a pet carrying', SOFA74, ['meo', ['carry', '@ba', {'jump': True}]], 'is done by a person'),
         ('a standing person', STAND74, ['ba', ['carry', '@meo', {'jump': True}]], 'the person must be sitting')]


def _build74(spec, work, tag):
    path = os.path.join(os.path.dirname(STAGE), f'_check_{scratch("lap74_" + tag)}.json')
    try:
        json.dump(spec, open(path, 'w', encoding='utf-8'), ensure_ascii=False)
        return build(path, os.path.join(work, spec['id']))
    finally:
        if os.path.exists(path): os.remove(path)


def _acting(folder, problems, tag):
    done = subprocess.run([sys.executable, os.path.join(HERE, 'acting_check.py'), folder], capture_output=True, text=True)
    if done.returncode != 0: problems.append(f'{tag}: ' + '\n'.join(line for line in done.stdout.splitlines() if '✗' in line)[-900:] or done.stderr.strip()[-900:])
    elif 'jumps onto the lap in an arc' not in done.stdout: problems.append(f'{tag}: acting_check did not measure the jump arc')


@case('lap74', parts=('sofa74', 'floor74', 'combo74', 'words74', 'bad74'), uses=('carry', 'putDown', 'lapCat', 'acting_check', 'script'))
def lap74(work, problems, part):
    if part in ('sofa74', 'floor74', 'combo74'):
        spec = {'sofa74': SOFA74, 'floor74': FLOOR74, 'combo74': COMBO74}[part]
        done = _build74(spec, work, part)
        if done.returncode != 0: problems.append(f'{part}: the scene does not build: ' + done.stderr.strip()[-400:]); return
        folder = os.path.join(work, spec['id'])
        html = open(os.path.join(folder, 'index.html'), encoding='utf-8').read()
        pet = 'tho' if part == 'floor74' else 'meo'
        if f'["carry", {pet}, {{"jump": true}}]' not in html: problems.append(f'{part}: the jump carry is not in the composition')
        if part == 'combo74' and ('lapCat' in html or '"smitten"' not in html): problems.append('combo74: the combo lapCat was not unfolded into its steps')
        moments = json.load(open(os.path.join(folder, 'moments.json'), encoding='utf-8'))
        if not any((m.get('check') or {}).get('jump74') for m in moments): problems.append(f'{part}: moments.json has no jump74 check for the carry')
        _acting(folder, problems, part)
    if part == 'words74':
        text = os.path.join(work, 'lap74t.txt')
        open(text, 'w', encoding='utf-8').write(TEXT74)
        done = subprocess.run([sys.executable, os.path.join(HERE, 'script.py'), text], capture_output=True, text=True, cwd=work)
        if done.returncode != 0: problems.append('script.py lap74: ' + (done.stderr or done.stdout).strip()[-400:]); return
        made = json.load(open(os.path.join(work, 'lap74t.scene.json'), encoding='utf-8'))
        steps = [turn['do'][0] for turn in made['script'] if turn.get('do')]
        if steps != WANT74: problems.append(f'script.py lap74: the steps are {steps}, want {WANT74}')
        cast = {c['name']: c for c in made['characters']}
        if cast['meo'].get('z') != cast['ba'].get('z'): problems.append(f'script.py lap74: the cat is not in the sofa plane (z {cast["meo"].get("z")}, granny z {cast["ba"].get("z")})')
        _acting(os.path.join(work, 'lap74t'), problems, 'words74')
    if part == 'bad74':
        for n, (label, base, (who, step), needle) in enumerate(BAD74):
            spec = json.loads(json.dumps(base))
            spec['script'] = [{'who': who, 'do': [step]}]
            done = _build74(spec, os.path.join(work, f'bad{n}'), 'bad')
            if done.returncode == 0 or needle not in done.stderr: problems.append(f'bad74 ({label}): should be refused with "{needle}" — got: ' + (done.stderr.strip()[-240:] or 'no error'))
