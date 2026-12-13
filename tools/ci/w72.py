"""Wave 72: four more expressions — smug (a sparkle by the eye, arms folded), scared (blue lines on the forehead, trembling), disgusted (the lower
face goes green, a hand up), smitten (heart eyes, little hearts floating up) — usable as a turn's "mood" (held through a spoken line) or with
"express"; a person's cough (a puff from the mouth at each cough); the combos fallInLove and bitterMedicine. A living-room scene with all of them
builds and passes acting_check; the combos build and pass; the Vietnamese words work in a text script that builds and passes; wrong steps are
refused; a pet's "cough" stays the pet action."""
from .common import *


CAST72 = [{'name': 'me', 'id': 'owner_woman', 'x': -120, 'z': -420, 'faces': 'be'},
          {'name': 'be', 'id': 'boy', 'x': 150, 'z': -420, 'faces': 'me'}]
SCENE72 = {'id': 'face72', 'camera': 'auto', 'set': {'preset': 'living-room'}, 'characters': CAST72,
           'script': [{'who': 'be', 'say': 'Con được mười điểm đó mẹ!', 'mood': 'smug', 'dur': 1.8},
                      {'who': 'me', 'say': 'Ôi con trai giỏi quá!', 'mood': 'smitten', 'dur': 1.6},
                      {'who': 'be', 'do': [['cough', {'times': 2}]]},
                      {'who': 'me', 'say': 'Con ốm à? Uống thuốc nhé!', 'mood': 'scared', 'dur': 1.8},
                      {'who': 'be', 'mood': 'disgusted'},
                      {'who': 'be', 'say': 'Thuốc đắng lắm!', 'mood': 'disgusted', 'dur': 1.4}]}

COMBO72 = {'id': 'combo72', 'camera': 'auto', 'set': {'preset': 'living-room'}, 'characters': CAST72,
           'script': [{'who': 'be', 'say': 'Mẹ ơi con ho quá.', 'dur': 1.6}, {'who': 'be', 'do': ['bitterMedicine']},
                      {'who': 'me', 'say': 'Ngoan nào!', 'dur': 1.2}, {'who': 'me', 'do': ['fallInLove']}]}

# Chữ: tâm trạng mới trong ngoặc tròn (có lời) và trong ngoặc vuông (không lời); "[ho]" của người; một con chó ho kiểu chó.
TEXT72 = ('bối cảnh: phòng khách\nmẹ (owner_woman) · bé (boy) · cún (corgi)\n\n'
          'bé (tự đắc): Con được mười điểm đó mẹ!\nmẹ (mê mẩn): Ôi con trai giỏi quá!\nbé: [ho]\nmẹ (sợ): Con ốm à?\nbé: [ghê tởm]\ncún: [ho]\n')
WANT72 = {'moods': ['smug', 'smitten', 'scared', 'disgusted'], 'steps': ['cough', 'cough']}

PET72 = {'id': 'pet72', 'camera': 'auto', 'set': {'preset': 'living-room'},
         'characters': [dict(CAST72[0], faces='cun'), {'name': 'cun', 'species': 'corgi', 'x': 150, 'z': -420}], 'script': []}

# Bước sai → lời báo phải có (đoạn chữ).
BAD72 = [('too many coughs', SCENE72, ['be', ['cough', {'times': 9}]], 'times must be'),
         ('half a cough', SCENE72, ['be', ['cough', {'times': 1.5}]], 'times must be'),
         ('an unknown option', SCENE72, ['be', ['cough', {'hold': 2}]], 'takes ["cough"'),
         ('an unknown mood', SCENE72, {'who': 'be', 'mood': 'grumpy'}, 'smitten')]


def _build72(spec, work, tag):
    path = os.path.join(os.path.dirname(STAGE), f'_check_{scratch("face72_" + tag)}.json')
    try:
        json.dump(spec, open(path, 'w', encoding='utf-8'), ensure_ascii=False)
        return build(path, os.path.join(work, spec['id']))
    finally:
        if os.path.exists(path): os.remove(path)


def _acting(folder, problems, tag):
    done = subprocess.run([sys.executable, os.path.join(HERE, 'acting_check.py'), folder], capture_output=True, text=True)
    if done.returncode != 0: problems.append(f'{tag}: ' + '\n'.join(line for line in done.stdout.splitlines() if '✗' in line)[-900:] or done.stderr.strip()[-900:])


@case('face72', parts=('scene72', 'combo72', 'words72', 'pet72', 'bad72'),
      uses=('express', 'smug', 'scared', 'disgusted', 'smitten', 'cough', 'fallInLove', 'bitterMedicine', 'acting_check', 'script'))
def face72(work, problems, part):
    if part in ('scene72', 'combo72'):
        spec = SCENE72 if part == 'scene72' else COMBO72
        done = _build72(spec, work, part)
        if done.returncode != 0: problems.append(f'{part}: the scene does not build: ' + done.stderr.strip()[-400:]); return
        folder = os.path.join(work, spec['id'])
        html = open(os.path.join(folder, 'index.html'), encoding='utf-8').read()
        needles = ('mood: "smug"', 'mood: "smitten"', 'mood: "scared"', "'express', \"disgusted\"", '["cough", {"times": 2}]') if part == 'scene72' else \
                  ('["cough", {"times": 2}]', '["express", "disgusted", 1.4]', '["express", "smitten", 1.8]', '"fingerHeart"')
        for needle in needles:
            if needle not in html: problems.append(f'{part}: {needle} is not in the composition')
        if part == 'combo72' and ('fallInLove' in html or 'bitterMedicine' in html): problems.append('combo72: a combo name was left in the composition instead of its steps')
        moments = json.load(open(os.path.join(folder, 'moments.json'), encoding='utf-8'))
        if part == 'scene72':
            got = sorted({(m.get('check') or {}).get('name') for m in moments if (m.get('check') or {}).get('kind') == 'face72'})
            if got != sorted(['cough', 'disgusted', 'scared', 'smitten', 'smug']): problems.append(f'scene72: measured {got}, want the four moods and the cough')
        _acting(folder, problems, part)
    if part == 'words72':
        text = os.path.join(work, 'face72t.txt')
        open(text, 'w', encoding='utf-8').write(TEXT72)
        done = subprocess.run([sys.executable, os.path.join(HERE, 'script.py'), text], capture_output=True, text=True, cwd=work)
        if done.returncode != 0: problems.append('script.py face72: ' + (done.stderr or done.stdout).strip()[-400:]); return
        made = json.load(open(os.path.join(work, 'face72t.scene.json'), encoding='utf-8'))
        moods = [turn['mood'] for turn in made['script'] if turn.get('mood')]
        steps = [s if isinstance(s, str) else s[0] for turn in made['script'] for s in turn.get('do') or []]
        if moods != WANT72['moods'] or [s for s in steps if s == 'cough'] != WANT72['steps']: problems.append(f'script.py face72: moods {moods}, steps {steps}; want {WANT72}')
        folder = os.path.join(work, 'face72t')
        html = open(os.path.join(folder, 'index.html'), encoding='utf-8').read()
        if 'cun.cough(' not in html and '[cun, ["cough"' not in html and '"cough"' not in html: problems.append('words72: the dog does not cough')
        _acting(folder, problems, 'words72')
    if part == 'pet72':
        # Thú "cough" vẫn là động tác của thú (số lần, không phải { times }).
        spec = dict(PET72, script=[{'who': 'cun', 'do': [['cough', 3]]}])
        done = _build72(spec, work, part)
        if done.returncode != 0: problems.append('pet72: a dog\'s cough does not build: ' + done.stderr.strip()[-400:]); return
        moments = json.load(open(os.path.join(work, spec['id'], 'moments.json'), encoding='utf-8'))
        if any((m.get('check') or {}).get('kind') == 'face72' for m in moments): problems.append('pet72: a dog\'s cough is measured as a person\'s cough')
    if part == 'bad72':
        for n, (label, base, item, needle) in enumerate(BAD72):
            spec = json.loads(json.dumps(base))
            spec['script'] = [item] if isinstance(item, dict) else [{'who': item[0], 'do': [item[1]]}]
            done = _build72(spec, os.path.join(work, f'bad{n}'), 'bad')
            if done.returncode == 0 or needle not in done.stderr: problems.append(f'bad72 ({label}): should be refused with "{needle}" — got: ' + (done.stderr.strip()[-240:] or 'no error'))
