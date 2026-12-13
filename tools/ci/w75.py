"""Wave 75: a pet jumps onto a piece of furniture and back down — `["jumpOnto", "sofa"]`, `"jumpDown"`. The rig runs up, crouches and leaps; the 3D
set lifts it to the top of the box (`set.lift`) and moves it in depth while it is in the air. A cat onto the coffee table and down builds and passes
acting_check (in the air mid-leap, lands on the top / the floor); a corgi and a rabbit onto the sofa; the combo tableCat (jump up, push a glass off
the edge, jump down); the Vietnamese words ("[nhảy lên sofa]", "[nhảy xuống]") in a text script that builds and passes; wrong steps are refused."""
from .common import *


def _scene(id_, species, box, x=-200, extra=None):
    return {'id': id_, 'camera': 'auto', 'set': {'preset': 'living-room'},
            'characters': [{'name': 'ba', 'id': 'granny', 'z': -560, 'x': 350}, {'name': 'pet', 'species': species, 'z': -560, 'x': x}],
            'script': [{'who': 'ba', 'say': 'Lên đó nằm cho mát nè.', 'dur': 1.6}, {'who': 'pet', 'do': [['jumpOnto', box]]}, *(extra or []),
                       {'who': 'ba', 'say': 'Ngoan quá ta.', 'dur': 1.4}, {'who': 'pet', 'do': ['jumpDown']}, {'who': 'ba', 'say': 'Xuống rồi à?', 'dur': 1.2}]}


TABLE75 = _scene('perch75', 'cat', 'coffee-table', x=160)
DOG75 = _scene('perch75dog', 'corgi', 'sofa')
RABBIT75 = _scene('perch75rabbit', 'rabbit', 'sofa')
COMBO75 = {'id': 'tablecat75', 'camera': 'auto', 'set': {'preset': 'living-room'},
           'characters': [{'name': 'be', 'id': 'boy', 'z': -560, 'x': 250}, {'name': 'meo', 'species': 'cat', 'z': -560, 'x': -300}],
           'script': [{'who': 'be', 'say': 'Mướp, đừng có leo lên ghế nha!', 'dur': 1.8}, {'who': 'meo', 'do': [['tableCat', 'sofa']]},
                      {'who': 'be', 'say': 'Trời ơi, cái ly của mẹ!', 'dur': 1.6, 'mood': 'scared'}]}

TEXT75 = ('bối cảnh: phòng khách\nbé (boy) · mèo (cat)\n\nbé: Mướp, đừng có leo lên ghế nha!\nmèo: [nhảy lên sofa]\nmèo: [gạt ly]\nmèo: [nhảy xuống]\n'
          'bé: Trời ơi, cái ly của mẹ!\n')
WANT75 = [['jumpOnto', 'sofa'], 'knockOff', 'jumpDown']

TALL75 = json.loads(json.dumps(TABLE75))
TALL75['set'] = {'preset': 'living-room', 'boxes': [{'name': 'shelf', 'x': -500, 'z': -700, 'width': 200, 'depth': 60, 'height': 420}]}
# Bước sai → lời báo phải có (đoạn chữ).
BAD75 = [('no such box', TABLE75, ['pet', ['jumpOnto', 'fridge']], 'needs a named box'),
         ('jumpOnto without a box', TABLE75, ['pet', 'jumpOnto'], 'takes ["jumpOnto", "<box name>"]'),
         ('jumpDown on the floor', TABLE75, ['pet', 'jumpDown'], 'is on the floor'),
         ('jumpDown to the back', TABLE75, ['pet', ['jumpDown', 'back']], 'takes "jumpDown" or'),
         ('a person jumping onto', TABLE75, ['ba', ['jumpOnto', 'sofa']], "is a pet's action"),
         ('too high', TALL75, ['pet', ['jumpOnto', 'shelf']], 'too high for a cat')]


def _build75(spec, work, tag):
    path = os.path.join(os.path.dirname(STAGE), f'_check_{scratch("perch75_" + tag)}.json')
    try:
        json.dump(spec, open(path, 'w', encoding='utf-8'), ensure_ascii=False)
        return build(path, os.path.join(work, spec['id']))
    finally:
        if os.path.exists(path): os.remove(path)


def _acting(folder, problems, tag):
    done = subprocess.run([sys.executable, os.path.join(HERE, 'acting_check.py'), folder], capture_output=True, text=True)
    if done.returncode != 0: problems.append(f'{tag}: ' + '\n'.join(line for line in done.stdout.splitlines() if '✗' in line)[-900:] or done.stderr.strip()[-900:])
    else:
        for needle in ('jumpOnto — in the air mid-leap', 'jumpOnto — lands standing on the top of', 'jumpDown — lands standing on the floor'):
            if needle not in done.stdout: problems.append(f'{tag}: acting_check did not measure "{needle}"')


@case('perch75', parts=('table75', 'dog75', 'rabbit75', 'combo75', 'words75', 'bad75'), uses=('jumpOnto', 'jumpDown', 'tableCat', 'knockOff', 'acting_check', 'script'))
def perch75(work, problems, part):
    if part in ('table75', 'dog75', 'rabbit75', 'combo75'):
        spec = {'table75': TABLE75, 'dog75': DOG75, 'rabbit75': RABBIT75, 'combo75': COMBO75}[part]
        done = _build75(spec, work, part)
        if done.returncode != 0: problems.append(f'{part}: the scene does not build: ' + done.stderr.strip()[-400:]); return
        folder = os.path.join(work, spec['id'])
        html = open(os.path.join(folder, 'index.html'), encoding='utf-8').read()
        for needle in ('["jumpOnto", {', '["jumpDown", {', 'set.lift(', 'set.elevate('):
            if needle not in html: problems.append(f'{part}: {needle} is not in the composition')
        if part == 'combo75' and ('tableCat' in html or '"knockOff", 2, { fall: true }' not in html.replace("'", '"')):
            problems.append('combo75: the combo tableCat was not unfolded, or the glass does not fall off the edge of the sofa ({ fall: true })')
        _acting(folder, problems, part)
    if part == 'words75':
        text = os.path.join(work, 'perch75t.txt')
        open(text, 'w', encoding='utf-8').write(TEXT75)
        done = subprocess.run([sys.executable, os.path.join(HERE, 'script.py'), text], capture_output=True, text=True, cwd=work)
        if done.returncode != 0: problems.append('script.py perch75: ' + (done.stderr or done.stdout).strip()[-400:]); return
        made = json.load(open(os.path.join(work, 'perch75t.scene.json'), encoding='utf-8'))
        steps = [turn['do'][0] for turn in made['script'] if turn.get('do')]
        if steps != WANT75: problems.append(f'script.py perch75: the steps are {steps}, want {WANT75}')
        _acting(os.path.join(work, 'perch75t'), problems, 'words75')
    if part == 'bad75':
        for n, (label, base, (who, step), needle) in enumerate(BAD75):
            spec = json.loads(json.dumps(base))
            spec['script'] = [{'who': who, 'do': [step]}]
            done = _build75(spec, os.path.join(work, f'bad{n}'), 'bad')
            if done.returncode == 0 or needle not in done.stderr: problems.append(f'bad75 ({label}): should be refused with "{needle}" — got: ' + (done.stderr.strip()[-240:] or 'no error'))
