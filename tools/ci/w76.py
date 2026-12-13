"""Wave 76: a cat sits right on the laptop — `"sitOnLaptop"`. On the box it stands on (after `["jumpOnto", "counter"]`) it walks over to the laptop
cutout and sits down against it on the side the viewer sees, covering it; the 3D set moves it in depth while it walks. At the reception counter (the
receptionist typing behind it) and on the living-room sofa (a laptop facing the viewer) it builds and passes acting_check (sitting on the box top,
across the laptop, against it), then jumps back down; the combo laptopCat; the Vietnamese words ("[nhảy lên quầy]", "[ngồi lên laptop]") in a text
script that builds and passes (the receptionist stands behind the counter); wrong steps are refused."""
from .common import *


DESK76 = {'id': 'laptop76', 'camera': 'auto', 'set': {'preset': 'reception'},
          'characters': [{'name': 'le', 'id': 'receptionist', 'x': -300, 'z': -620}, {'name': 'meo', 'species': 'cat', 'x': -330, 'z': -330}],
          'script': [{'who': 'le', 'say': 'Để chị nhập hồ sơ cho bé nha.', 'dur': 1.6, 'do': [['typing', 1.6]]}, {'who': 'meo', 'do': [['jumpOnto', 'counter']]},
                     {'who': 'meo', 'do': ['sitOnLaptop']}, {'who': 'le', 'say': 'Ơ kìa, con ngồi lên máy của chị rồi!', 'dur': 1.8},
                     {'who': 'meo', 'do': ['jumpDown']}]}
SOFA76 = {'id': 'laptop76sofa', 'camera': 'auto',
          'set': {'preset': 'living-room', 'cutouts': [{'kind': 'laptop', 'name': 'laptop', 'x': -90, 'z': -900, 'y': 110, 'facing': 'viewer', 'height': 520}]},
          'characters': [{'name': 'ba', 'id': 'granny', 'on': 'sofa', 'seated': True, 'x': -420, 'z': -820}, {'name': 'meo', 'species': 'cat', 'x': -40, 'z': -560}],
          'script': [{'who': 'ba', 'say': 'Bà đọc tin tức chút nha.', 'dur': 1.6}, {'who': 'meo', 'do': [['jumpOnto', 'sofa']]}, {'who': 'meo', 'do': [['sitOnLaptop', 2]]},
                     {'who': 'ba', 'say': 'Trời đất, che hết màn hình của bà!', 'dur': 1.8}]}
COMBO76 = {'id': 'laptopcat76', 'camera': 'auto', 'set': {'preset': 'reception'},
           'characters': [{'name': 'le', 'id': 'receptionist', 'x': -300, 'z': -620}, {'name': 'meo', 'species': 'cat', 'x': -330, 'z': -330}],
           'script': [{'who': 'le', 'say': 'Chị đang làm việc nha.', 'dur': 1.4, 'do': [['typing', 1.4]]}, {'who': 'meo', 'do': [['laptopCat', 'counter']]},
                      {'who': 'le', 'say': 'Hết làm việc luôn rồi.', 'dur': 1.6, 'mood': 'sad'}]}

TEXT76 = ('bối cảnh: quầy lễ tân\nlễ tân (receptionist) · mèo (cat)\n\nlễ tân: Để chị nhập hồ sơ cho bé nha.\nmèo: [nhảy lên quầy]\nmèo: [ngồi lên laptop]\n'
          'lễ tân: Ơ kìa, con ngồi lên máy của chị rồi!\n')
WANT76 = [['jumpOnto', 'counter'], 'sitOnLaptop']

# Bước sai → lời báo phải có (đoạn chữ). Thêm bước nhảy lên trước bước sai khi cần đứng trên hộp.
UP = {'who': 'meo', 'do': [['jumpOnto', 'counter']]}
NO_LAPTOP = json.loads(json.dumps(SOFA76)); NO_LAPTOP['set'] = {'preset': 'living-room'}
BAD76 = [('on the floor', DESK76, [{'who': 'meo', 'do': ['sitOnLaptop']}], 'is on the floor'),
         ('no laptop on the box', NO_LAPTOP, [{'who': 'meo', 'do': [['jumpOnto', 'sofa']]}, {'who': 'meo', 'do': ['sitOnLaptop']}], 'there is no laptop on "sofa"'),
         ('a person', DESK76, [{'who': 'le', 'do': ['sitOnLaptop']}], "is a pet's action"),
         ('too short a sit', DESK76, [UP, {'who': 'meo', 'do': [['sitOnLaptop', 0.5]]}], 'takes "sitOnLaptop" or ["sitOnLaptop", seconds]'),
         ('a word for a hold', DESK76, [UP, {'who': 'meo', 'do': [['sitOnLaptop', 'long']]}], 'takes "sitOnLaptop" or ["sitOnLaptop", seconds]')]


def _build76(spec, work, tag):
    path = os.path.join(os.path.dirname(STAGE), f'_check_{scratch("laptop76_" + tag)}.json')
    try:
        json.dump(spec, open(path, 'w', encoding='utf-8'), ensure_ascii=False)
        return build(path, os.path.join(work, spec['id']))
    finally:
        if os.path.exists(path): os.remove(path)


def _acting(folder, problems, tag):
    done = subprocess.run([sys.executable, os.path.join(HERE, 'acting_check.py'), folder], capture_output=True, text=True)
    if done.returncode != 0: problems.append(f'{tag}: ' + '\n'.join(line for line in done.stdout.splitlines() if '✗' in line)[-900:] or done.stderr.strip()[-900:])
    elif 'sitOnLaptop — sits right on the laptop on' not in done.stdout: problems.append(f'{tag}: acting_check did not measure "sitOnLaptop — sits right on the laptop on"')


@case('laptop76', parts=('desk76', 'sofa76', 'combo76', 'words76', 'bad76'), uses=('sitOnLaptop', 'jumpOnto', 'jumpDown', 'laptopCat', 'typing', 'acting_check', 'script'))
def laptop76(work, problems, part):
    if part in ('desk76', 'sofa76', 'combo76'):
        spec = {'desk76': DESK76, 'sofa76': SOFA76, 'combo76': COMBO76}[part]
        done = _build76(spec, work, part)
        if done.returncode != 0: problems.append(f'{part}: the scene does not build: ' + done.stderr.strip()[-400:]); return
        folder = os.path.join(work, spec['id'])
        html = open(os.path.join(folder, 'index.html'), encoding='utf-8').read()
        for needle in ('["sitOnLaptop", { step: ', 'walks over to the laptop on', 'set.depth(meo, '):
            if needle not in html: problems.append(f'{part}: {needle} is not in the composition')
        if part == 'combo76' and ('laptopCat' in html or 'hold: 3 }' not in html):
            problems.append('combo76: the combo laptopCat was not unfolded into jumpOnto + ["sitOnLaptop", 3]')
        _acting(folder, problems, part)
    if part == 'words76':
        text = os.path.join(work, 'laptop76t.txt')
        open(text, 'w', encoding='utf-8').write(TEXT76)
        done = subprocess.run([sys.executable, os.path.join(HERE, 'script.py'), text], capture_output=True, text=True, cwd=work)
        if done.returncode != 0: problems.append('script.py laptop76: ' + (done.stderr or done.stdout).strip()[-400:]); return
        made = json.load(open(os.path.join(work, 'laptop76t.scene.json'), encoding='utf-8'))
        steps = [turn['do'][0] for turn in made['script'] if turn.get('do')]
        if steps != WANT76: problems.append(f'script.py laptop76: the steps are {steps}, want {WANT76}')
        staff = next((c for c in made['characters'] if c.get('id') == 'receptionist'), {})
        if staff.get('z') != -620: problems.append(f'script.py laptop76: the receptionist should stand behind the counter (z -620) when the cat takes the laptop — got z {staff.get("z")}')
        _acting(os.path.join(work, 'laptop76t'), problems, 'words76')
    if part == 'bad76':
        for n, (label, base, script, needle) in enumerate(BAD76):
            spec = json.loads(json.dumps(base))
            spec['script'] = script
            done = _build76(spec, os.path.join(work, f'bad{n}'), 'bad')
            if done.returncode == 0 or needle not in done.stderr: problems.append(f'bad76 ({label}): should be refused with "{needle}" — got: ' + (done.stderr.strip()[-240:] or 'no error'))
