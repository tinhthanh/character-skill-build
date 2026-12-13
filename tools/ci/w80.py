"""Wave 80: the camera frames the things a person draws around itself — the stove, the potted plant, the washing line (wave 68), the water
jar, the grain and chicks, the buckets on the shoulder pole (wave 79). Their layers carry `data-in-frame`, `set.frameOn` widens a medium shot
of a person to take them in (across and down to the floor), and a turn's own "view" with such a step is measured through the whole turn (the
things only appear while it works). In a TikTok frame, turns with "view": "medium" on the yard chores and on cooking / hanging the washing
build and pass acting_check's new "the things drawn are inside the frame"; so does the automatic camera."""
from .common import *


YARD80 = {'id': 'yard80', 'camera': 'auto', 'width': 1080, 'height': 1920, 'captions': 'tiktok', 'set': {'preset': 'yard'},
          'characters': [{'name': 'ba', 'id': 'granny', 'x': -300, 'z': -560}, {'name': 'be', 'id': 'boy', 'x': 0, 'z': -560},
                         {'name': 'cho', 'species': 'dog', 'x': 300, 'z': -560}],
          'script': [{'who': 'ba', 'say': 'Trưa nắng quá.', 'dur': 1.4},
                     {'who': 'ba', 'do': [['scatterGrain', {'throws': 2}]], 'view': 'medium'},
                     {'who': 'be', 'say': 'Gà con kìa bà!', 'dur': 1.4},
                     {'who': 'ba', 'do': [['carryYoke', {'hold': 2}]], 'view': 'medium'},
                     {'who': 'ba', 'do': [['scoopWater', {'sips': 1}]], 'view': 'medium'}]}

HOME80 = {'id': 'home80', 'camera': 'auto', 'width': 1080, 'height': 1920, 'captions': 'tiktok', 'set': {'preset': 'living-room'},
          'characters': [{'name': 'me', 'id': 'owner_woman', 'x': -200, 'z': -500}, {'name': 'meo', 'species': 'cat', 'x': 200, 'z': -500}],
          'script': [{'who': 'me', 'say': 'Nấu cơm rồi phơi đồ.', 'dur': 1.4},
                     {'who': 'me', 'do': [['cook', {'times': 2}]], 'view': 'medium'},
                     {'who': 'me', 'do': [['waterPlants', {'hold': 1}]], 'view': 'medium'},
                     {'who': 'me', 'do': [['hangLaundry', {'items': 1}]], 'view': 'medium'}]}

AUTO80 = json.loads(json.dumps(YARD80))
AUTO80['id'] = 'auto80'
for turn in AUTO80['script']: turn.pop('view', None)


def _build80(spec, work, tag):
    path = os.path.join(os.path.dirname(STAGE), f'_check_{scratch("frame80_" + tag)}.json')
    try:
        json.dump(spec, open(path, 'w', encoding='utf-8'), ensure_ascii=False)
        return build(path, os.path.join(work, spec['id']))
    finally:
        if os.path.exists(path): os.remove(path)


@case('frame80', parts=('yard80', 'home80', 'auto80'), uses=('frameOn', 'scatterGrain', 'carryYoke', 'scoopWater', 'cook', 'waterPlants', 'hangLaundry', 'acting_check'))
def frame80(work, problems, part):
    spec = {'yard80': YARD80, 'home80': HOME80, 'auto80': AUTO80}[part]
    done = _build80(spec, work, part)
    if done.returncode != 0: problems.append(f'{part}: the scene does not build: ' + done.stderr.strip()[-400:]); return
    folder = os.path.join(work, spec['id'])
    done = subprocess.run([sys.executable, os.path.join(HERE, 'acting_check.py'), folder], capture_output=True, text=True)
    if done.returncode != 0: problems.append(f'{part}: ' + '\n'.join(line for line in done.stdout.splitlines() if '✗' in line)[-900:] or done.stderr.strip()[-900:]); return
    want = 3
    got = sum(1 for line in done.stdout.splitlines() if 'the things drawn are inside the frame' in line and '✓' in line)
    if got < want: problems.append(f'{part}: acting_check measured "the things drawn are inside the frame" {got} times, want {want}')
