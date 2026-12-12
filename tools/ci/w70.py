"""Wave 70: dog tricks — playDead (on its back, legs stiff in the air, then up), balanceTreat (a biscuit on the nose, flipped up and caught),
dashAround (the zoomies: racing away and back to the same spot), stealFood (a drumstick snatched off a plate, gulped, then the guilty look) and
walkOnHindLegs (a dog waddling on its hind legs), and the combo dogTricks. A living-room scene with all of them builds and passes acting_check; a
poodle facing left with a man passes; the combo builds and passes; the Vietnamese words (a dog's "đi hai chân" is walkOnHindLegs, a cat's stays
walkUpright) work in a text script that builds and passes; wrong steps are refused."""
from .common import *


SCENE70 = {'id': 'tricks70', 'camera': 'auto', 'set': {'preset': 'living-room'}, 'characters': [{'name': 'be', 'id': 'boy', 'x': -260, 'z': -500, 'faces': 'cho'}, {'name': 'cho', 'species': 'corgi', 'x': 80, 'z': -500, 'faces': 'be'}], 'script': [{'who': 'be', 'say': 'Cún ơi, làm xiếc cho anh xem nào!', 'dur': 1.6}, {'who': 'cho', 'do': [['balanceTreat', 2]]}, {'who': 'cho', 'do': [['playDead', 2]]}, {'who': 'be', 'say': 'Ha ha, giả chết giỏi ghê!', 'dur': 1.4}, {'who': 'cho', 'do': [['walkOnHindLegs', 120]]}, {'who': 'cho', 'do': [['stealFood', 2]]}, {'who': 'cho', 'do': [['dashAround', 2]]}]}

# Quay sang trái, chó poodle, người đàn ông; đi hai chân lùi lại (quãng âm).
LEFT70 = {'id': 'left70', 'camera': 'auto', 'set': {'preset': 'living-room'}, 'characters': [{'name': 'anh', 'id': 'owner_man', 'x': 220, 'z': -400, 'faces': 'cun'}, {'name': 'cun', 'species': 'poodle', 'x': -60, 'z': -400, 'faces': 'anh'}], 'script': [{'who': 'anh', 'say': 'Nào, làm trò đi cún.', 'dur': 1.4}, {'who': 'cun', 'do': [['playDead', 1]]}, {'who': 'cun', 'do': [['balanceTreat', 1]]}, {'who': 'anh', 'say': 'Giỏi lắm!', 'dur': 1.0}, {'who': 'cun', 'do': [['stealFood', 1]]}, {'who': 'cun', 'do': [['walkOnHindLegs', -60]]}, {'who': 'cun', 'do': [['dashAround', 1]]}]}

COMBO70 = {'id': 'combo70', 'camera': 'auto', 'set': {'preset': 'living-room'}, 'characters': [{'name': 'be', 'id': 'boy', 'x': -260, 'z': -500, 'faces': 'cho'}, {'name': 'cho', 'species': 'corgi', 'x': -20, 'z': -500, 'faces': 'be'}], 'script': [{'who': 'be', 'say': 'Cún làm xiếc nè!', 'dur': 1.4}, {'who': 'cho', 'do': ['dogTricks']}]}

TEXT70 = 'bối cảnh: phòng khách\nbé (boy) · chó (corgi) · mèo (cat)\n\nbé: Cún ơi, biểu diễn đi!\nchó: [chó làm xiếc]\nbé: Giỏi quá!\nchó: [giữ bánh trên mũi]\nchó: [giả chết]\nchó: [ăn vụng]\nbé: Ơ, đùi gà của anh!\nchó: [chạy điên]\nmèo: [đi hai chân]\nchó: [đi hai chân]\n'
# [chó làm xiếc]: combo dogTricks trải ra ba bước; "[đi hai chân]" — mèo: walkUpright, chó: walkOnHindLegs.
WANT70 = ['balanceTreat', 'walkOnHindLegs', 'playDead', 'balanceTreat', 'playDead', 'stealFood', 'dashAround', 'walkUpright', 'walkOnHindLegs']

# Bước sai → lời báo phải có (đoạn chữ).
BAD70 = [('playing dead too long', ['cho', ['playDead', 9]], 'hold must be'),
         ('half a lap', ['cho', ['dashAround', 1.5]], 'laps must be'),
         ('no bites', ['cho', ['stealFood', 0]], 'bites must be'),
         ('walking too far', ['cho', ['walkOnHindLegs', 900]], 'distance must be'),
         ('a word for an option', ['cho', ['balanceTreat', 'long']], 'takes ["balanceTreat"'),
         ('a boy playing dead', ['be', ['playDead', 2]], "is a dog's trick")]
# Loài khác: runtime báo lúc dựng.
SPECIES70 = [('a cat balancing a treat', 'cat', ['balanceTreat', 2], 'not for a cat'), ('a rabbit stealing food', 'rabbit', ['stealFood', 1], 'not for a rabbit')]


def _build70(spec, work, tag):
    path = os.path.join(os.path.dirname(STAGE), f'_check_{scratch("tricks70_" + tag)}.json')
    try:
        json.dump(spec, open(path, 'w', encoding='utf-8'), ensure_ascii=False)
        return build(path, os.path.join(work, spec['id']))
    finally:
        if os.path.exists(path): os.remove(path)


def _acting(folder, problems, tag):
    done = subprocess.run([sys.executable, os.path.join(HERE, 'acting_check.py'), folder], capture_output=True, text=True)
    if done.returncode != 0: problems.append(f'{tag}: ' + '\n'.join(line for line in done.stdout.splitlines() if '✗' in line)[-900:] or done.stderr.strip()[-900:])


@case('tricks70', parts=('scene70', 'left70', 'combo70', 'words70', 'bad70'),
      uses=('playDead', 'balanceTreat', 'dashAround', 'stealFood', 'walkOnHindLegs', 'dogTricks', 'acting_check', 'script'))
def tricks70(work, problems, part):
    if part in ('scene70', 'left70', 'combo70'):
        spec = {'scene70': SCENE70, 'left70': LEFT70, 'combo70': COMBO70}[part]
        done = _build70(spec, work, part)
        if done.returncode != 0: problems.append(f'{part}: the scene does not build: ' + done.stderr.strip()[-400:]); return
        folder = os.path.join(work, spec['id'])
        html = open(os.path.join(folder, 'index.html'), encoding='utf-8').read()
        needles = ('["balanceTreat", 1.5]', '["walkOnHindLegs", 90]', '["playDead", 1.5]') if part == 'combo70' else \
                  ('["playDead", 1]', '["stealFood", 1]', '["walkOnHindLegs", -60]', '["dashAround", 1]') if part == 'left70' else \
                  ('["balanceTreat", 2]', '["playDead", 2]', '["walkOnHindLegs", 120]', '["stealFood", 2]', '["dashAround", 2]')
        for needle in needles:
            if needle not in html: problems.append(f'{part}: {needle} is not in the composition')
        if part == 'combo70' and 'dogTricks' in html: problems.append('combo70: the combo name was left in the composition instead of its steps')
        _acting(folder, problems, part)
    if part == 'words70':
        text = os.path.join(work, 'tricks70t.txt')
        open(text, 'w', encoding='utf-8').write(TEXT70)
        done = subprocess.run([sys.executable, os.path.join(HERE, 'script.py'), text], capture_output=True, text=True, cwd=work)
        if done.returncode != 0: problems.append('script.py tricks70: ' + (done.stderr or done.stdout).strip()[-400:]); return
        made = json.load(open(os.path.join(work, 'tricks70t.scene.json'), encoding='utf-8'))
        steps = [turn.get('do', [[None]])[0] for turn in made['script'] if turn.get('do')]
        steps = [step if isinstance(step, str) else step[0] for step in steps]
        if steps != WANT70: problems.append(f'script.py tricks70: the steps are {steps}, want {WANT70}')
        _acting(os.path.join(work, 'tricks70t'), problems, 'words70')
    if part == 'bad70':
        for n, (label, (who, step), needle) in enumerate(BAD70):
            spec = json.loads(json.dumps(SCENE70))
            spec['script'] = [{'who': who, 'do': [step]}]
            done = _build70(spec, os.path.join(work, f'bad{n}'), 'bad')
            if done.returncode == 0 or needle not in done.stderr: problems.append(f'bad70 ({label}): should be refused with "{needle}" — got: ' + (done.stderr.strip()[-240:] or 'no error'))
        for n, (label, species, step, needle) in enumerate(SPECIES70):
            spec = json.loads(json.dumps(SCENE70))
            spec['characters'][1]['species'] = species
            spec['script'] = [{'who': 'cho', 'do': [step]}]
            done = _build70(spec, os.path.join(work, f'sp{n}'), 'sp')
            if done.returncode == 0 or needle not in (done.stderr + done.stdout): problems.append(f'bad70 ({label}): should be refused with "{needle}" — got: ' + ((done.stderr + done.stdout).strip()[-240:] or 'no error'))
