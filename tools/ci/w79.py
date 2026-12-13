"""Wave 79: chores in a Vietnamese country yard — scoopWater (a clay water jar, a coconut-shell ladle dipped into its mouth, the ladle full at the
mouth), scatterGrain (a flat basket of rice grain, handfuls flung out landing on the floor, two chicks coming to peck), carryYoke (a shoulder pole
lying level on the shoulder, a bucket of water hanging at each end) and the combo yardChores. A yard scene with all three builds and passes
acting_check; the same facing left, done by a man, passes; the combo builds and passes; the Vietnamese words work in a text script (also in a
TikTok frame) that builds and passes; wrong steps are refused."""
from .common import *


SCENE79 = {'id': 'yard79', 'camera': 'auto', 'set': {'preset': 'yard'},
           'characters': [{'name': 'ba', 'id': 'granny', 'x': -250, 'z': -560, 'faces': 'cho'},
                          {'name': 'cho', 'species': 'dog', 'x': 250, 'z': -560, 'faces': 'ba'}],
           'script': [{'who': 'ba', 'say': 'Trưa nắng quá.', 'dur': 1.4},
                      {'who': 'ba', 'do': [['scoopWater', {'sips': 2}]]},
                      {'who': 'ba', 'do': [['scatterGrain', {'throws': 3}]]},
                      {'who': 'ba', 'do': [['carryYoke', {'hold': 2}]]}]}

# Quay sang trái, người đàn ông: tay gần là tay PHẢI.
LEFT79 = {'id': 'left79', 'camera': 'auto', 'set': {'preset': 'yard'},
          'characters': [{'name': 'ong', 'id': 'owner_man', 'x': 250, 'z': -560, 'faces': 'meo'},
                         {'name': 'meo', 'species': 'cat', 'x': -300, 'z': -560, 'faces': 'ong'}],
          'script': [{'who': 'ong', 'say': 'Làm việc thôi.', 'dur': 1.4},
                     {'who': 'ong', 'do': [['carryYoke', {'hold': 1}]]},
                     {'who': 'ong', 'do': [['scatterGrain', {'throws': 2}]]},
                     {'who': 'ong', 'do': [['scoopWater', {'sips': 1}]]}]}

COMBO79 = {'id': 'chores79', 'camera': 'auto', 'set': {'preset': 'yard'},
           'characters': [{'name': 'ba', 'id': 'granny', 'x': -250, 'z': -560}],
           'script': [{'who': 'ba', 'say': 'Việc nhà quê đây.', 'dur': 1.4},
                      {'who': 'ba', 'do': ['yardChores']}]}

TEXT79 = ('bối cảnh: sân nhà{frame}\nbà (granny) · chó (dog)\n\nbà: Trưa nắng quá.\nbà: [múc nước]\nbà: [rải thóc]\nbà: [gánh nước]\n')
WANT79 = ['scoopWater', 'scatterGrain', 'carryYoke']

# Bước sai → lời báo phải có (đoạn chữ).
BAD79 = [('too many sips', ['ba', ['scoopWater', {'sips': 9}]], 'sips must be'),
         ('a single handful', ['ba', ['scatterGrain', {'throws': 1}]], 'throws must be'),
         ('carrying too long', ['ba', ['carryYoke', {'hold': 20}]], 'hold must be'),
         ('an unknown option', ['ba', ['scoopWater', {'jar': 'red'}]], 'takes ["scoopWater"'),
         ('a target', ['ba', ['carryYoke', '@cho']], 'takes ["carryYoke"'),
         ('a dog carrying', ['cho', ['carryYoke']], 'is done by a person')]


def _build79(spec, work, tag):
    path = os.path.join(os.path.dirname(STAGE), f'_check_{scratch("yard79_" + tag)}.json')
    try:
        json.dump(spec, open(path, 'w', encoding='utf-8'), ensure_ascii=False)
        return build(path, os.path.join(work, spec['id']))
    finally:
        if os.path.exists(path): os.remove(path)


def _acting(folder, problems, tag):
    done = subprocess.run([sys.executable, os.path.join(HERE, 'acting_check.py'), folder], capture_output=True, text=True)
    if done.returncode != 0: problems.append(f'{tag}: ' + '\n'.join(line for line in done.stdout.splitlines() if '✗' in line)[-900:] or done.stderr.strip()[-900:])
    else:
        for needle in ('the ladle is at the mouth', 'the grain stays on the floor', 'the shoulder pole lies level'):
            if tag != 'combo79' and needle not in done.stdout: problems.append(f'{tag}: acting_check did not measure "{needle}"')


@case('yard79', parts=('scene79', 'left79', 'combo79', 'words79', 'tiktok79', 'bad79'),
      uses=('scoopWater', 'scatterGrain', 'carryYoke', 'yardChores', 'yard', 'acting_check', 'script'))
def yard79(work, problems, part):
    if part in ('scene79', 'left79', 'combo79'):
        spec = {'scene79': SCENE79, 'left79': LEFT79, 'combo79': COMBO79}[part]
        done = _build79(spec, work, part)
        if done.returncode != 0: problems.append(f'{part}: the scene does not build: ' + done.stderr.strip()[-400:]); return
        folder = os.path.join(work, spec['id'])
        html = open(os.path.join(folder, 'index.html'), encoding='utf-8').read()
        needles = ('["scatterGrain", {"throws": 3}]', '["carryYoke", {"hold": 2}]', '["scoopWater", {"sips": 1}]') if part == 'combo79' else \
                  ('["carryYoke", {"hold": 1}]', '["scatterGrain", {"throws": 2}]', '["scoopWater", {"sips": 1}]') if part == 'left79' else \
                  ('["scoopWater", {"sips": 2}]', '["scatterGrain", {"throws": 3}]', '["carryYoke", {"hold": 2}]')
        for needle in needles:
            if needle not in html: problems.append(f'{part}: {needle} is not in the composition')
        if part == 'combo79' and 'yardChores' in html: problems.append('combo79: the combo name was left in the composition instead of its steps')
        _acting(folder, problems, part)
    if part in ('words79', 'tiktok79'):
        name = 'yard79t' if part == 'words79' else 'yard79v'
        text = os.path.join(work, name + '.txt')
        open(text, 'w', encoding='utf-8').write(TEXT79.format(frame='' if part == 'words79' else ' · khung: tiktok'))
        done = subprocess.run([sys.executable, os.path.join(HERE, 'script.py'), text], capture_output=True, text=True, cwd=work)
        if done.returncode != 0: problems.append(f'script.py {part}: ' + (done.stderr or done.stdout).strip()[-400:]); return
        made = json.load(open(os.path.join(work, name + '.scene.json'), encoding='utf-8'))
        steps = [turn['do'][0] for turn in made['script'] if turn.get('do')]
        if steps != WANT79: problems.append(f'script.py {part}: the steps are {steps}, want {WANT79}')
        _acting(os.path.join(work, name), problems, part)
    if part == 'bad79':
        for n, (label, (who, step), needle) in enumerate(BAD79):
            spec = json.loads(json.dumps(SCENE79))
            spec['script'] = [{'who': who, 'do': [step]}]
            done = _build79(spec, os.path.join(work, f'bad{n}'), 'bad')
            if done.returncode == 0 or needle not in done.stderr: problems.append(f'bad79 ({label}): should be refused with "{needle}" — got: ' + (done.stderr.strip()[-240:] or 'no error'))
