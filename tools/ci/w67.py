"""Wave 67: a cat standing on two legs like a person — standUpright (rises and stays up, a held stance), walkUpright (two-legged walk, arms
swinging), pawPoint, crossArms (paws folded across the chest), facepalm (a paw over the face), pawTalk (mouth moving, paw gestures), dropToFours;
the combo catLecture. A living-room scene with all of them passes acting_check; the Vietnamese words work in a TikTok text script (a cat's
"đứng hai chân" is standUpright, a rabbit's stays periscope, a person's "khoanh tay" stays the person's crossArms) that builds and passes; wrong
steps are refused."""
from .common import *


SCENE67 = {'id': 'home67', 'camera': 'auto', 'set': {'preset': 'living-room'},
           'characters': [{'name': 'chu', 'id': 'owner_woman', 'x': -250, 'z': -500, 'faces': 'meo'},
                          {'name': 'meo', 'species': 'calico', 'x': 60, 'z': -500, 'faces': 'chu'}],
           'script': [{'who': 'chu', 'say': 'Hôm nay bé mèo nói gì đây?', 'dur': 1.6},
                      {'who': 'meo', 'do': [['standUpright', 0.4]]},
                      {'who': 'meo', 'do': [['pawTalk', 2]]},
                      {'who': 'meo', 'do': [['pawPoint', 1.2]]},
                      {'who': 'meo', 'do': [['crossArms', 1.6]]},
                      {'who': 'chu', 'say': 'Trời ơi, con mèo này!', 'dur': 1.4},
                      {'who': 'meo', 'do': [['facepalm', 1.4]]},
                      {'who': 'meo', 'do': [['walkUpright', -120]]},
                      {'who': 'meo', 'do': ['dropToFours']}]}

TEXT67 = ('bối cảnh: phòng khách · khung: tiktok\nmèo (calico) · bé (boy) · thỏ (rabbit)\n\n'
          'mèo: [đứng hai chân]\nmèo: [khua tay]\nbé: Ủa, con mèo biết đứng kìa!\nmèo: [chỉ tay]\nmèo: [khoanh tay]\nbé: [khoanh tay]\nmèo: [ôm mặt]\n'
          'mèo: [đi hai chân]\nmèo: [về bốn chân]\nthỏ: [đứng hai chân]\nmèo: [mèo dạy đời]\n')
# (ai, bước): [mèo dạy đời] — combo catLecture trải ra năm bước.
WANT67 = [('meo', 'standUpright'), ('meo', 'pawTalk'), ('meo', 'pawPoint'), ('meo', 'crossArms'), ('be', 'crossArms'), ('meo', 'facepalm'), ('meo', 'walkUpright'),
          ('meo', 'dropToFours'), ('tho', 'periscope'), ('meo', 'standUpright'), ('meo', 'pawTalk'), ('meo', 'pawPoint'), ('meo', 'crossArms'), ('meo', 'dropToFours')]

# Bước sai → lời báo phải có (đoạn chữ).
BAD67 = [('a walk too far', ['meo', ['walkUpright', 900]], 'distance must be'),
         ('a point held too long', ['meo', ['pawPoint', 9]], 'hold must be'),
         ('a number for dropToFours', ['meo', ['dropToFours', 1]], 'takes ["dropToFours"]'),
         ('a word for a number', ['meo', ['pawTalk', 'lâu']], 'takes'),
         ('a dog standing up', ['cho', ['standUpright']], 'not for a dog'),
         ('a person walking upright', ['chu', ['walkUpright', 100]], "is a cat's action, not a person's")]


def _build67(spec, work, tag):
    path = os.path.join(os.path.dirname(STAGE), f'_check_{scratch("upright67_" + tag)}.json')
    try:
        json.dump(spec, open(path, 'w', encoding='utf-8'), ensure_ascii=False)
        return build(path, os.path.join(work, spec['id']))
    finally:
        if os.path.exists(path): os.remove(path)


def _acting(folder, problems, tag):
    done = subprocess.run([sys.executable, os.path.join(HERE, 'acting_check.py'), folder], capture_output=True, text=True)
    if done.returncode != 0: problems.append(f'{tag}: ' + '\n'.join(line for line in done.stdout.splitlines() if '✗' in line)[-900:] or done.stderr.strip()[-900:])


@case('upright67', parts=('scene67', 'words67', 'bad67'),
      uses=('standUpright', 'dropToFours', 'walkUpright', 'pawPoint', 'crossArms', 'facepalm', 'pawTalk', 'catLecture', 'acting_check', 'script'))
def upright67(work, problems, part):
    if part == 'scene67':
        done = _build67(SCENE67, work, part)
        if done.returncode != 0: problems.append(f'{part}: the scene does not build: ' + done.stderr.strip()[-400:]); return
        folder = os.path.join(work, SCENE67['id'])
        html = open(os.path.join(folder, 'index.html'), encoding='utf-8').read()
        names = {step[0] if isinstance(step, list) else step for turn in SCENE67['script'] for step in turn.get('do', [])}
        for name in names:
            if f'"{name}"' not in html: problems.append(f'{part}: "{name}" is not in the composition')
        _acting(folder, problems, part)
    if part == 'words67':
        text = os.path.join(work, 'upright67t.txt')
        open(text, 'w', encoding='utf-8').write(TEXT67)
        done = subprocess.run([sys.executable, os.path.join(HERE, 'script.py'), text], capture_output=True, text=True, cwd=work)
        if done.returncode != 0: problems.append('script.py upright67: ' + (done.stderr or done.stdout).strip()[-400:]); return
        made = json.load(open(os.path.join(work, 'upright67t.scene.json'), encoding='utf-8'))
        steps = [(turn['who'], (lambda st: st[0] if isinstance(st, list) else st)(turn['do'][0])) for turn in made['script'] if turn.get('do')]
        if steps != WANT67: problems.append(f'script.py upright67: the steps are {steps}, want {WANT67}')
        _acting(os.path.join(work, 'upright67t'), problems, 'words67')
    if part == 'bad67':
        for n, (label, (who, step), needle) in enumerate(BAD67):
            spec = json.loads(json.dumps(SCENE67))
            spec['characters'].append({'name': 'cho', 'species': 'corgi', 'x': 400, 'z': -500})
            spec['script'] = [{'who': who, 'do': [step]}]
            done = _build67(spec, os.path.join(work, f'bad{n}'), 'bad')
            if done.returncode == 0 or needle not in done.stderr: problems.append(f'bad67 ({label}): should be refused with "{needle}" — got: ' + (done.stderr.strip()[-240:] or 'no error'))
