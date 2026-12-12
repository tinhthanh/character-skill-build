"""Wave 69: comic reactions — sigh (a puff of breath, shoulders sagging), sneeze (a person's "ah… CHOO!" with a spray), stompFeet (a tantrum with
steam off the head), faint (down on the floor, stars circling, then back up), the pets' stare (wide eyes, big pupils) and turnAway (a sulk, back
turned), and the combos tantrum and sulk. A living-room scene with all of them builds and passes acting_check; the same facing left, done by a man,
passes; the combos build and pass; the Vietnamese words work in a text script that builds and passes; wrong steps are refused."""
from .common import *


SCENE69 = {'id': 'react69', 'camera': 'auto', 'set': {'preset': 'living-room'},
           'characters': [{'name': 'me', 'id': 'owner_woman', 'x': -200, 'z': -500, 'faces': 'meo'},
                          {'name': 'meo', 'species': 'cat', 'x': 40, 'z': -500, 'faces': 'me'},
                          {'name': 'cho', 'species': 'corgi', 'x': -380, 'z': -560, 'faces': 'me'}],
           'script': [{'who': 'me', 'say': 'Trời ơi, mệt quá đi.', 'dur': 1.4},
                      {'who': 'me', 'do': [['sigh', {'hold': 1}]]},
                      {'who': 'me', 'do': [['sneeze', {'times': 2}]]},
                      {'who': 'me', 'do': [['stompFeet', {'stomps': 4}]]},
                      {'who': 'me', 'do': [['faint', {'hold': 1.5}]]},
                      {'who': 'meo', 'do': [['stare', 2]]},
                      {'who': 'meo', 'do': [['turnAway', 2]]},
                      {'who': 'cho', 'do': [['stare', 1.5]]},
                      {'who': 'cho', 'do': ['sneeze']}]}

# Quay sang trái, người đàn ông.
LEFT69 = {'id': 'left69', 'camera': 'auto', 'set': {'preset': 'living-room'},
          'characters': [{'name': 'anh', 'id': 'owner_man', 'x': 200, 'z': -400, 'faces': 'meo'},
                         {'name': 'meo', 'species': 'cat', 'x': -250, 'z': -400, 'faces': 'anh'}],
          'script': [{'who': 'anh', 'say': 'Hôm nay xui ghê.', 'dur': 1.4},
                     {'who': 'anh', 'do': [['sneeze', {'times': 1}]]},
                     {'who': 'anh', 'do': [['stompFeet', {'stomps': 2}]]},
                     {'who': 'anh', 'do': [['faint', {'hold': 1}]]},
                     {'who': 'anh', 'do': [['sigh', {'hold': 2}]]},
                     {'who': 'meo', 'do': [['turnAway', 1.5]]}]}

COMBO69 = {'id': 'combo69', 'camera': 'auto', 'set': {'preset': 'living-room'},
           'characters': [{'name': 'me', 'id': 'owner_woman', 'x': -200, 'z': -500, 'faces': 'meo'},
                          {'name': 'meo', 'species': 'cat', 'x': 40, 'z': -500, 'faces': 'me'}],
           'script': [{'who': 'me', 'say': 'Không chịu đâu!', 'dur': 1.4},
                      {'who': 'me', 'do': ['tantrum']},
                      {'who': 'me', 'say': 'Thôi được rồi.', 'dur': 1.2},
                      {'who': 'meo', 'do': ['sulk']}]}

TEXT69 = ('bối cảnh: phòng khách\nmẹ (owner_woman) · mèo (cat) · thỏ (rabbit)\n\n'
          'mẹ: [thở dài]\nmẹ: [hắt xì]\nmẹ: [dậm chân]\nmẹ: [ngất xỉu]\nmèo: [lườm]\nmèo: [dỗi]\nmèo: [hắt hơi]\nmẹ: [ăn vạ]\nthỏ: [giậm chân]\nmèo: [dỗi hờn]\n')
# [ăn vạ]: combo tantrum trải ra ba bước; [dỗi hờn]: combo sulk trải ra hai. (Thỏ "giậm chân" là `thump` của thú — cùng chữ, khác loài.)
WANT69 = ['sigh', 'sneeze', 'stompFeet', 'faint', 'stare', 'turnAway', 'sneeze', 'stompFeet', 'sigh', 'faint', 'thump', 'stare', 'turnAway']

# Bước sai → lời báo phải có (đoạn chữ).
BAD69 = [('too many sneezes', ['me', ['sneeze', {'times': 5}]], 'times must be'),
         ('a fraction of a stomp', ['me', ['stompFeet', {'stomps': 2.5}]], 'stomps must be'),
         ('sighing too long', ['me', ['sigh', {'hold': 9}]], 'hold must be'),
         ('an unknown option', ['me', ['faint', {'where': 'sofa'}]], 'takes ["faint"'),
         ('a cat fainting', ['meo', ['faint']], 'is done by a person'),
         ('a person staring', ['me', ['stare', 2]], "is a pet's action"),
         ('staring too long', ['meo', ['stare', 9]], 'hold must be')]


def _build69(spec, work, tag):
    path = os.path.join(os.path.dirname(STAGE), f'_check_{scratch("react69_" + tag)}.json')
    try:
        json.dump(spec, open(path, 'w', encoding='utf-8'), ensure_ascii=False)
        return build(path, os.path.join(work, spec['id']))
    finally:
        if os.path.exists(path): os.remove(path)


def _acting(folder, problems, tag):
    done = subprocess.run([sys.executable, os.path.join(HERE, 'acting_check.py'), folder], capture_output=True, text=True)
    if done.returncode != 0: problems.append(f'{tag}: ' + '\n'.join(line for line in done.stdout.splitlines() if '✗' in line)[-900:] or done.stderr.strip()[-900:])


@case('react69', parts=('scene69', 'left69', 'combo69', 'words69', 'bad69'),
      uses=('sigh', 'sneeze', 'stompFeet', 'faint', 'stare', 'turnAway', 'tantrum', 'sulk', 'acting_check', 'script'))
def react69(work, problems, part):
    if part in ('scene69', 'left69', 'combo69'):
        spec = {'scene69': SCENE69, 'left69': LEFT69, 'combo69': COMBO69}[part]
        done = _build69(spec, work, part)
        if done.returncode != 0: problems.append(f'{part}: the scene does not build: ' + done.stderr.strip()[-400:]); return
        folder = os.path.join(work, spec['id'])
        html = open(os.path.join(folder, 'index.html'), encoding='utf-8').read()
        needles = ('["stompFeet", {"stomps": 4}]', '["sigh", {"hold": 0.6}]', '["faint", {"hold": 1.2}]', '["stare", 1.6]', '["turnAway", 2]') if part == 'combo69' else \
                  ('["sneeze", {"times": 1}]', '["stompFeet", {"stomps": 2}]', '["faint", {"hold": 1}]', '["turnAway", 1.5]') if part == 'left69' else \
                  ('["sigh", {"hold": 1}]', '["sneeze", {"times": 2}]', '["stompFeet", {"stomps": 4}]', '["faint", {"hold": 1.5}]', '["stare", 2]', '["turnAway", 2]')
        for needle in needles:
            if needle not in html: problems.append(f'{part}: {needle} is not in the composition')
        if part == 'combo69' and ('tantrum' in html or '"sulk"' in html): problems.append('combo69: a combo name was left in the composition instead of its steps')
        _acting(folder, problems, part)
    if part == 'words69':
        text = os.path.join(work, 'react69t.txt')
        open(text, 'w', encoding='utf-8').write(TEXT69)
        done = subprocess.run([sys.executable, os.path.join(HERE, 'script.py'), text], capture_output=True, text=True, cwd=work)
        if done.returncode != 0: problems.append('script.py react69: ' + (done.stderr or done.stdout).strip()[-400:]); return
        made = json.load(open(os.path.join(work, 'react69t.scene.json'), encoding='utf-8'))
        steps = [turn.get('do', [[None]])[0] for turn in made['script'] if turn.get('do')]
        steps = [step if isinstance(step, str) else step[0] for step in steps]
        if steps != WANT69: problems.append(f'script.py react69: the steps are {steps}, want {WANT69}')
        _acting(os.path.join(work, 'react69t'), problems, 'words69')
    if part == 'bad69':
        for n, (label, (who, step), needle) in enumerate(BAD69):
            spec = json.loads(json.dumps(SCENE69))
            spec['script'] = [{'who': who, 'do': [step]}]
            done = _build69(spec, os.path.join(work, f'bad{n}'), 'bad')
            if done.returncode == 0 or needle not in done.stderr: problems.append(f'bad69 ({label}): should be refused with "{needle}" — got: ' + (done.stderr.strip()[-240:] or 'no error'))
