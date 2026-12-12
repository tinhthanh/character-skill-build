"""Wave 66: cat mischief — knockOff (paw taps a glass at the edge, then pushes it over: it tips and spills, or falls off the table the
cat stands on), catchMouse (a toy mouse: crouch, wiggle, pounce, pin it), bringGift (carries the mouse in its mouth, drops it, sits
proud), startledJump (a cucumber behind it: leaps straight up, lands arched and hissing), scratchPost (rears up at a post, claws
down it, shreds fall, claw marks stay); the combo catChaos. A living-room scene with all five passes acting_check; the cat on the
exam table knocks the glass off the edge (the table stays whole in the shot); the Vietnamese words work in a TikTok text script that
builds and passes; wrong steps are refused."""
from .common import *


SCENE66 = {'id': 'home66', 'camera': 'auto', 'set': {'preset': 'living-room'},
           'characters': [{'name': 'chu', 'id': 'owner_woman', 'x': -250, 'z': -500, 'faces': 'meo'},
                          {'name': 'meo', 'species': 'calico', 'x': 60, 'z': -500, 'faces': 'chu'}],
           'script': [{'who': 'chu', 'say': 'Một ngày với bé mèo nghịch.', 'dur': 1.6},
                      {'who': 'meo', 'do': [['catchMouse', 1.2]]},
                      {'who': 'meo', 'do': ['bringGift']},
                      {'who': 'meo', 'do': [['knockOff', 2]]},
                      {'who': 'meo', 'do': [['startledJump', 1]]},
                      {'who': 'meo', 'do': [['scratchPost', 4]]}]}

# Mèo đứng trên bàn khám: ly rơi khỏi mép bàn (bước dựng thành ["knockOff", 1, { fall: true }]); góc cận lỏng giữ trọn cái bàn.
TABLE66 = {'id': 'table66', 'camera': 'auto', 'set': {'preset': 'exam'},
           'characters': [{'name': 'bac_si', 'id': 'vet', 'x': 40, 'z': -560, 'faces': 'meo'},
                          {'name': 'meo', 'species': 'cat', 'x': 200, 'z': -560, 'on': 'table', 'faces': 'bac_si'}],
           'script': [{'who': 'bac_si', 'say': 'Bé ơi đừng nghịch.', 'dur': 1.4},
                      {'who': 'meo', 'do': [['knockOff', 1]]}]}

TEXT66 = ('bối cảnh: phòng khách · khung: tiktok\nmèo (calico) · bé (boy)\n\n'
          'mèo: [bắt chuột]\nmèo: [mang quà]\nbé: Ủa, chuột ở đâu ra vậy?\nmèo: [gạt ly]\nmèo: [giật mình nhảy dựng]\nmèo: [cào trụ]\nmèo: [mèo nghịch]\n')
WANT66 = ['catchMouse', 'bringGift', 'knockOff', 'startledJump', 'scratchPost', 'catchMouse', 'bringGift', 'knockOff']      # [mèo nghịch]: combo catChaos trải ra ba bước

# Bước sai → lời báo phải có (đoạn chữ).
BAD66 = [('too many taps', ['meo', ['knockOff', 9]], 'taps must be'),
         ('a hold too long', ['meo', ['catchMouse', 9]], 'hold must be'),
         ('too many strokes', ['meo', ['scratchPost', 20]], 'times must be'),
         ('a word for a number', ['meo', ['startledJump', 'cao']], 'takes'),
         ('a dog knocking a glass', ['cho', ['knockOff', 2]], 'not for a dog'),
         ('a person scratching the post', ['chu', ['scratchPost', 4]], "is a cat's action, not a person's")]


def _build66(spec, work, tag):
    path = os.path.join(os.path.dirname(STAGE), f'_check_{scratch("mischief66_" + tag)}.json')
    try:
        json.dump(spec, open(path, 'w', encoding='utf-8'), ensure_ascii=False)
        return build(path, os.path.join(work, spec['id']))
    finally:
        if os.path.exists(path): os.remove(path)


def _acting(folder, problems, tag):
    done = subprocess.run([sys.executable, os.path.join(HERE, 'acting_check.py'), folder], capture_output=True, text=True)
    if done.returncode != 0: problems.append(f'{tag}: ' + '\n'.join(line for line in done.stdout.splitlines() if '✗' in line)[-900:] or done.stderr.strip()[-900:])


@case('mischief66', parts=('scene66', 'table66', 'words66', 'bad66'),
      uses=('knockOff', 'catchMouse', 'bringGift', 'startledJump', 'scratchPost', 'catChaos', 'acting_check', 'script'))
def mischief66(work, problems, part):
    if part in ('scene66', 'table66'):
        spec = SCENE66 if part == 'scene66' else TABLE66
        done = _build66(spec, work, part)
        if done.returncode != 0: problems.append(f'{part}: the scene does not build: ' + done.stderr.strip()[-400:]); return
        folder = os.path.join(work, spec['id'])
        html = open(os.path.join(folder, 'index.html'), encoding='utf-8').read()
        names = {step[0] if isinstance(step, list) else step for turn in spec['script'] for step in turn.get('do', [])}
        for name in names:
            if f'"{name}"' not in html: problems.append(f'{part}: "{name}" is not in the composition')
        if part == 'table66' and not re.search(r'"knockOff",\s*1,\s*\{\s*"?fall"?:\s*true', html):
            problems.append('table66: a cat on the table should knock the glass OFF the edge (["knockOff", 1, { fall: true }])')
        _acting(folder, problems, part)
    if part == 'words66':
        text = os.path.join(work, 'mischief66t.txt')
        open(text, 'w', encoding='utf-8').write(TEXT66)
        done = subprocess.run([sys.executable, os.path.join(HERE, 'script.py'), text], capture_output=True, text=True, cwd=work)
        if done.returncode != 0: problems.append('script.py mischief66: ' + (done.stderr or done.stdout).strip()[-400:]); return
        made = json.load(open(os.path.join(work, 'mischief66t.scene.json'), encoding='utf-8'))
        steps = [turn.get('do', [[None]])[0] for turn in made['script'] if turn.get('do')]
        steps = [step[0] if isinstance(step, list) else step for step in steps]
        if steps != WANT66: problems.append(f'script.py mischief66: the steps are {steps}, want {WANT66}')
        _acting(os.path.join(work, 'mischief66t'), problems, 'words66')
    if part == 'bad66':
        for n, (label, (who, step), needle) in enumerate(BAD66):
            spec = json.loads(json.dumps(SCENE66))
            spec['characters'].append({'name': 'cho', 'species': 'corgi', 'x': 400, 'z': -500})
            spec['script'] = [{'who': who, 'do': [step]}]
            done = _build66(spec, os.path.join(work, f'bad{n}'), 'bad')
            if done.returncode == 0 or needle not in done.stderr: problems.append(f'bad66 ({label}): should be refused with "{needle}" — got: ' + (done.stderr.strip()[-240:] or 'no error'))
