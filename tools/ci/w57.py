"""Wave 57: at home — playWand (a feather wand danced in front of the pet's face, the pet bats at it), scoopLitter (squat by a litter tray, scoop a
clump, tip it into a bag), pickUpPoop (a bag over the hand, grab the poop, tie the bag); and four pet actions — vomit (dog, cat: retches, a puddle),
refuseFood (sniffs the bowl, turns away), useLitter (cat: a tray round its paws, squats, scratches the litter over), waitAtDoor (dog, cat: sits, ears
up). A living-room scene with all seven builds and passes acting_check; the same done facing left (the scoop in the other hand) passes; the Vietnamese
words work in a text script that builds and passes; wrong steps are refused."""
from .common import *


SCENE57 = {'id': 'home57', 'camera': 'auto', 'set': {'preset': 'living-room'},
           'characters': [{'name': 'chu', 'id': 'owner_woman', 'x': -250, 'z': -500, 'faces': 'meo'},
                          {'name': 'meo', 'species': 'cat', 'x': 60, 'z': -500, 'faces': 'chu'},
                          {'name': 'cho', 'species': 'corgi', 'x': 380, 'z': -500, 'faces': 'chu'}],
           'script': [{'who': 'chu', 'say': 'Một ngày ở nhà với hai bé.', 'dur': 1.6},
                      {'who': 'chu', 'do': [['playWand', '@meo', {'hold': 2}]]},
                      {'who': 'chu', 'do': [['scoopLitter', {'times': 2}]]},
                      {'who': 'chu', 'do': [['pickUpPoop']]},
                      {'who': 'meo', 'do': [['vomit', 2]]},
                      {'who': 'meo', 'do': [['refuseFood', 1.6]]},
                      {'who': 'meo', 'do': [['useLitter', 1.6]]},
                      {'who': 'cho', 'do': [['waitAtDoor', 2.4]]}]}

# Quay sang trái: tay gần là tay PHẢI cầm xẻng, tay trái cầm túi (số đo phải đọc xẻng, không đọc túi).
LEFT57 = {'id': 'left57', 'camera': 'auto', 'set': {'preset': 'living-room'},
          'characters': [{'name': 'chu', 'id': 'owner_man', 'x': 200, 'z': -400, 'faces': 'meo'},
                         {'name': 'meo', 'species': 'cat', 'x': -200, 'z': -400, 'faces': 'chu'}],
          'script': [{'who': 'chu', 'say': 'Dọn khay cát nào.', 'dur': 1.4},
                     {'who': 'chu', 'do': [['scoopLitter', {'times': 1}]]},
                     {'who': 'chu', 'do': [['pickUpPoop']]},
                     {'who': 'chu', 'do': [['playWand', '@meo', {'hold': 2}]]}]}

TEXT57 = ('bối cảnh: phòng khách\nchủ (owner_woman) · mèo (cat) · chó (corgi)\n\nchủ: Hai bé hôm nay sao vậy nhỉ?\n'
          'chủ → mèo: chơi cần câu\nchủ: [xúc cát]\nchủ: [nhặt phân]\nmèo: [nôn]\nmèo: [bỏ ăn]\nmèo: [đi vệ sinh]\nchó: [chờ ở cửa]\n')
WANT57 = [['playWand', '@meo'], 'scoopLitter', 'pickUpPoop', 'vomit', 'refuseFood', 'useLitter', 'waitAtDoor']

# Bước sai → lời báo phải có (đoạn chữ).
BAD57 = [('a hold too long', ['chu', ['playWand', '@meo', {'hold': 9}]], 'hold must be'),
         ('too many scoops', ['chu', ['scoopLitter', {'times': 7}]], 'times must be'),
         ('an option for pickUpPoop', ['chu', ['pickUpPoop', {'times': 2}]], 'takes ["pickUpPoop"]'),
         ('a pet scooping', ['meo', ['scoopLitter']], 'is done by a person'),
         ('a rabbit vomiting', ['tho', ['vomit', 2]], 'not for a rabbit'),
         ('a dog in the litter tray', ['cho', ['useLitter', 1.6]], 'not for a dog')]


def _build57(spec, work, tag):
    path = os.path.join(os.path.dirname(STAGE), f'_check_{scratch("home57_" + tag)}.json')
    try:
        json.dump(spec, open(path, 'w', encoding='utf-8'), ensure_ascii=False)
        return build(path, os.path.join(work, spec['id']))
    finally:
        if os.path.exists(path): os.remove(path)


def _acting(folder, problems, tag):
    done = subprocess.run([sys.executable, os.path.join(HERE, 'acting_check.py'), folder], capture_output=True, text=True)
    if done.returncode != 0: problems.append(f'{tag}: ' + '\n'.join(line for line in done.stdout.splitlines() if '✗' in line)[-900:] or done.stderr.strip()[-900:])


@case('home57', parts=('scene57', 'left57', 'words57', 'bad57'),
      uses=('playWand', 'scoopLitter', 'pickUpPoop', 'vomit', 'refuseFood', 'useLitter', 'waitAtDoor', 'acting_check', 'script'))
def home57(work, problems, part):
    if part in ('scene57', 'left57'):
        spec = SCENE57 if part == 'scene57' else LEFT57
        done = _build57(spec, work, part)
        if done.returncode != 0: problems.append(f'{part}: the scene does not build: ' + done.stderr.strip()[-400:]); return
        folder = os.path.join(work, spec['id'])
        html = open(os.path.join(folder, 'index.html'), encoding='utf-8').read()
        names = {step[0] if isinstance(step, list) else step for turn in spec['script'] for step in turn.get('do', [])}
        for name in names:
            if f'"{name}"' not in html: problems.append(f'{part}: "{name}" is not in the composition')
        _acting(folder, problems, part)
    if part == 'words57':
        text = os.path.join(work, 'home57t.txt')
        open(text, 'w', encoding='utf-8').write(TEXT57)
        done = subprocess.run([sys.executable, os.path.join(HERE, 'script.py'), text], capture_output=True, text=True, cwd=work)
        if done.returncode != 0: problems.append('script.py home57: ' + (done.stderr or done.stdout).strip()[-400:]); return
        made = json.load(open(os.path.join(work, 'home57t.scene.json'), encoding='utf-8'))
        steps = [turn.get('do', [[None]])[0] for turn in made['script'] if turn.get('do')]
        if steps != WANT57: problems.append(f'script.py home57: the steps are {steps}, want {WANT57}')
        _acting(os.path.join(work, 'home57t'), problems, 'words57')
    if part == 'bad57':
        for n, (label, (who, step), needle) in enumerate(BAD57):
            spec = json.loads(json.dumps(SCENE57))
            spec['characters'].append({'name': 'tho', 'species': 'rabbit', 'x': 600, 'z': -380})
            spec['script'] = [{'who': who, 'do': [step]}]
            done = _build57(spec, os.path.join(work, f'bad{n}'), 'bad')
            if done.returncode == 0 or needle not in done.stderr: problems.append(f'bad57 ({label}): should be refused with "{needle}" — got: ' + (done.stderr.strip()[-240:] or 'no error'))
