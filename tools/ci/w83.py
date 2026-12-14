"""Wave 83: a pet's close shot in a vertical living room keeps the TV whole or out — a fix from the wave 82 demo work. A cat standing on two
legs (`standUpright`, combo `catLecture`, a talking cat) got a close view that cut the wide TV behind it at the frame edge (acting_check
"furniture inside the frame" ✗, 56–80 % shown). Two parts: `set.frameOn` may now pull back up to 30 % for a pet-only close shot in a vertical
frame with a person nearby (estimate and real projection), keeping the pet near the middle (never pushed to the edge); and tools/script.py
puts the pet on the side away from the TV in a vertical living room (a close shot of a pet right in front of the TV cannot take it whole).
The JSON scene with the cat in front of the TV and the script scene with "[mèo dạy đời]" both pass acting_check."""
from .common import *


UPRIGHT83 = {'id': 'upright83', 'camera': 'auto', 'width': 1080, 'height': 1920, 'captions': 'tiktok', 'set': {'preset': 'living-room'},
             'characters': [{'name': 'me', 'id': 'owner_woman', 'x': -200, 'z': -500}, {'name': 'Muop', 'species': 'cat', 'x': 200, 'z': -500}],
             'script': [{'who': 'me', 'say': 'Mướp ơi, ăn cơm chưa con?'},
                        {'who': 'Muop', 'do': ['meow']},
                        {'who': 'Muop', 'do': ['standUpright']},
                        {'who': 'me', 'say': 'Ồ, đứng lên rồi kìa.'}]}

LECTURE83 = """bối cảnh: phòng khách
khung: tiktok
me (owner_woman) · Muop (cat)
Muop: [mèo dạy đời]
me (ngạc nhiên): Trời ơi, mèo giảng bài!
"""


def _acting(folder, problems, part):
    done = subprocess.run([sys.executable, os.path.join(HERE, 'acting_check.py'), folder], capture_output=True, text=True)
    if done.returncode != 0: problems.append(f'{part}: ' + ('\n'.join(line for line in done.stdout.splitlines() if '✗' in line)[-900:] or done.stderr.strip()[-900:])); return
    got = sum(1 for line in done.stdout.splitlines() if 'furniture inside the frame' in line and '✓' in line)
    if got < 3: problems.append(f'{part}: acting_check measured "furniture inside the frame" {got} times, want at least 3')


@case('tvclose83', parts=('upright83', 'lecture83'), uses=('frameOn', 'standUpright', 'catLecture', 'script', 'acting_check'))
def tvclose83(work, problems, part):
    if part == 'upright83':
        path = os.path.join(os.path.dirname(STAGE), f'_check_{scratch("tvclose83")}.json')
        try:
            json.dump(UPRIGHT83, open(path, 'w', encoding='utf-8'), ensure_ascii=False)
            done = build(path, os.path.join(work, 'upright83'))
        finally:
            if os.path.exists(path): os.remove(path)
        if done.returncode != 0: problems.append('upright83: the scene does not build: ' + done.stderr.strip()[-400:]); return
        _acting(os.path.join(work, 'upright83'), problems, part)
        return
    path = os.path.join(work, 'lecture83.txt')
    open(path, 'w', encoding='utf-8').write(LECTURE83)
    done = subprocess.run([sys.executable, os.path.join(HERE, 'script.py'), path], capture_output=True, text=True)
    if done.returncode != 0: problems.append('lecture83: the script does not build: ' + (done.stderr or done.stdout).strip()[-400:]); return
    scene = json.load(open(os.path.join(work, 'lecture83.scene.json'), encoding='utf-8'))
    x = {c['name']: c['x'] for c in scene['characters']}
    if not x['muop'] < x['me']: problems.append(f'lecture83: the cat should stand on the side away from the TV (left), the person nearer it — got {x}')
    _acting(os.path.join(work, 'lecture83'), problems, part)
