"""Wave 56: the spa finish and the accessories — tieBow (a ribbon bow set on the head), sprayPerfume (puffs of mist on the back; it sneezes, the coat
sparkles), putOnBandana (a triangle bandana round the neck), putOnHarness (over the head, strap over the back, clipped under the chest), dressPet (a
little shirt pulled along the back) — each item STAYS on the pet in its colour; and the combo spaFinish (blow-dry → bow → perfume → a selfie with the
pet). An exam-table scene with all five builds and passes acting_check; the combo builds, passes, and its selfie is a medium shot of the groomer and the
pet; the Vietnamese words (with colours, and "đeo nơ" in the cast line) work in a text script that builds and passes; wrong steps are refused."""
from .common import *


SCENE56 = {'id': 'spa56', 'camera': 'auto', 'set': {'preset': 'exam'},
           'characters': [{'name': 'y_ta', 'id': 'nurse', 'x': -150, 'z': -480, 'faces': 'cho'},
                          {'name': 'cho', 'species': 'poodle', 'x': 100, 'z': -480, 'on': 'table', 'faces': 'y_ta'},
                          {'name': 'chu', 'id': 'owner_woman', 'x': 420, 'z': -380, 'faces': 'y_ta'}],
           'script': [{'who': 'y_ta', 'say': 'Bé tắm xong rồi, mình mặc đồ cho bé nhé.', 'dur': 1.8},
                      {'who': 'y_ta', 'do': [['dressPet', '@cho', {'color': 'yellow'}]]},
                      {'who': 'y_ta', 'do': [['putOnHarness', '@cho', {'color': 'blue'}]]},
                      {'who': 'y_ta', 'do': [['putOnBandana', '@cho', {'color': 'red'}]]},
                      {'who': 'y_ta', 'do': [['tieBow', '@cho', {'color': 'pink'}]]},
                      {'who': 'y_ta', 'do': [['sprayPerfume', '@cho']]}]}

COMBO56 = {**SCENE56, 'id': 'finish56', 'characters': [dict(SCENE56['characters'][0], holds='phone', holdsHidden=True)] + SCENE56['characters'][1:],
           'script': [{'who': 'y_ta', 'do': [['spaFinish', '@cho']]}]}

TEXT56 = ('bối cảnh: phòng khám\ny tá (nurse) · chó (poodle, trên bàn, đeo nơ) · chủ (owner_woman)\n\ny tá: Bé xong rồi chị ơi, em làm đẹp cho bé nhé.\n'
          'y tá → chó: mặc áo vàng\ny tá → chó: đeo yếm\ny tá → chó: đeo khăn cổ đỏ\ny tá → chó: thắt nơ tím\ny tá → chó: xịt thơm\n')
WANT56 = [['dressPet', '@cho', {'color': 'yellow'}], ['putOnHarness', '@cho'], ['putOnBandana', '@cho', {'color': 'red'}], ['tieBow', '@cho', {'color': 'purple'}], ['sprayPerfume', '@cho']]

# Bước sai → lời báo phải có (đoạn chữ).
BAD56 = [('a colour that is not offered', ['tieBow', '@cho', {'color': 'orange'}], 'color must be one of'),
         ('a hold too long', ['sprayPerfume', '@cho', {'hold': 9}], 'hold must be'),
         ('a shirt on a rabbit', ['dressPet', '@tho'], 'is a rabbit'),
         ('a harness on a rabbit', ['putOnHarness', '@tho'], 'is a rabbit'),
         ('an unknown option', ['putOnBandana', '@cho', {'size': 'L'}], 'takes ["putOnBandana"'),
         ('a colour for the perfume', ['sprayPerfume', '@cho', {'color': 'pink'}], 'takes ["sprayPerfume"')]


def _build56(spec, work, tag):
    path = os.path.join(os.path.dirname(STAGE), f'_check_{scratch("spa56_" + tag)}.json')
    try:
        json.dump(spec, open(path, 'w', encoding='utf-8'), ensure_ascii=False)
        return build(path, os.path.join(work, spec['id']))
    finally:
        if os.path.exists(path): os.remove(path)


def _acting(folder, problems, tag):
    done = subprocess.run([sys.executable, os.path.join(HERE, 'acting_check.py'), folder], capture_output=True, text=True)
    if done.returncode != 0: problems.append(f'{tag}: ' + '\n'.join(line for line in done.stdout.splitlines() if '✗' in line)[-900:] or done.stderr.strip()[-900:])


@case('spa56', parts=('scene56', 'combo56', 'words56', 'bad56'),
      uses=('tieBow', 'sprayPerfume', 'putOnBandana', 'putOnHarness', 'dressPet', 'spaFinish', 'takeSelfie', 'acting_check', 'script'))
def spa56(work, problems, part):
    if part == 'scene56':
        done = _build56(SCENE56, work, part)
        if done.returncode != 0: problems.append('scene56: the scene does not build: ' + done.stderr.strip()[-400:]); return
        folder = os.path.join(work, SCENE56['id'])
        html = open(os.path.join(folder, 'index.html'), encoding='utf-8').read()
        for needle in ('"dressPet"', '"putOnHarness"', '"putOnBandana"', '"tieBow"', '"sprayPerfume"', '{"color": "pink"}'):
            if needle not in html: problems.append(f'scene56: {needle} is not in the composition')
        _acting(folder, problems, 'scene56')
    if part == 'combo56':
        done = _build56(COMBO56, work, part)
        if done.returncode != 0: problems.append('combo56: the scene does not build: ' + done.stderr.strip()[-400:]); return
        folder = os.path.join(work, COMBO56['id'])
        html = open(os.path.join(folder, 'index.html'), encoding='utf-8').read()
        for needle in ('"blowDry"', '"tieBow"', '"sprayPerfume"', "['takeSelfie', 1.6, { with: cho }]"):
            if needle not in html: problems.append(f'combo56: {needle} is not in the composition')
        if 'spaFinish' in html: problems.append('combo56: the combo name was left in the composition instead of its steps')
        # Ảnh tự sướng cùng con vật: góc TRUNG có cả người chụp và con vật (trước đây góc toàn — hai hình nhỏ).
        shots = re.findall(r'subjects: \[([^\]]*)\], size: "(\w+)"', html)
        last = shots[-1] if shots else None
        if not last or last[1] != 'medium' or {x.strip() for x in last[0].split(',')} != {'y_ta', 'cho'}:
            problems.append(f'combo56: the selfie (last step) should be a medium shot of y_ta and cho — got {last}')
        _acting(folder, problems, 'combo56')
    if part == 'words56':
        text = os.path.join(work, 'spa56t.txt')
        open(text, 'w', encoding='utf-8').write(TEXT56)
        done = subprocess.run([sys.executable, os.path.join(HERE, 'script.py'), text], capture_output=True, text=True, cwd=work)
        if done.returncode != 0: problems.append('script.py spa56: ' + (done.stderr or done.stdout).strip()[-400:]); return
        made = json.load(open(os.path.join(work, 'spa56t.scene.json'), encoding='utf-8'))
        steps = [turn.get('do', [[None]])[0] for turn in made['script'] if turn.get('do')]
        if steps != WANT56: problems.append(f'script.py spa56: the steps are {steps}, want {WANT56}')
        dog = next((c for c in made['characters'] if c['name'] == 'cho'), {})
        if 'bow' not in (dog.get('wears') or []): problems.append(f'script.py spa56: "đeo nơ" in the cast line should give the dog "wears": ["bow"] — got {dog}')
        _acting(os.path.join(work, 'spa56t'), problems, 'words56')
    if part == 'bad56':
        for label, step, needle in BAD56:
            spec = json.loads(json.dumps(SCENE56))
            spec['characters'].append({'name': 'tho', 'species': 'rabbit', 'x': 600, 'z': -380})
            spec['script'] = [{'who': 'y_ta', 'do': [step]}]
            done = _build56(spec, work, 'bad')
            if done.returncode == 0 or needle not in done.stderr: problems.append(f'bad56 ({label}): should be refused with "{needle}" — got: ' + (done.stderr.strip()[-240:] or 'no error'))
