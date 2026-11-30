"""After wave 53 — the auto camera and a pet lifted from the floor. (1) A beat that lifts a pet (`carry`, `weigh`, into a cage / carrier;
not on the first turn) changes the shot after 1 s like a beat where someone walks: the medium shot of the line before used to hold 2.5 s, so
the pet on the floor was out of the frame while the holder bent down (acting_check "the pet stays in the frame" 0 %). (2) The nudge of a
pet's close view (`realNudge44b`) keeps the pets of the shot whole in the frame: it used to move the camera 160 units to take the whole TV and
push the cat right out of its own close view. The scene: a girl speaks, picks the dog up straight away and puts it down, then the cat reacts
in its close view; it builds and passes acting_check."""
from .common import *


SCENE53B = {'id': 'carrycam53b', 'camera': 'auto', 'set': {'preset': 'living-room'},
            'characters': [{'name': 'chi', 'id': 'girl', 'x': -380, 'z': -560, 'faces': 'cun'},
                           {'name': 'cun', 'species': 'dog', 'x': -220, 'z': -560, 'faces': 'chi'},
                           {'name': 'meo', 'species': 'cat', 'x': 140, 'z': -560}],
            'script': [{'who': 'chi', 'say': 'Cả nhà cún đây!', 'dur': 1.6}, {'who': 'chi', 'do': [['carry', '@cun']]}, {'who': 'chi', 'do': ['putDown']},
                       {'who': 'meo', 'do': [['wagTail']]}]}


@case('carrycam53b', uses=('dog', 'cat'))
def carrycam53b(work, problems):
    path = os.path.join(os.path.dirname(STAGE), f'_check_{scratch("carrycam53b")}.json')
    try:
        json.dump(SCENE53B, open(path, 'w', encoding='utf-8'), ensure_ascii=False)
        done = build(path, os.path.join(work, SCENE53B['id']))
    finally:
        if os.path.exists(path): os.remove(path)
    if done.returncode != 0: problems.append('carrycam53b: the scene does not build: ' + done.stderr.strip()[-400:]); return
    folder = os.path.join(work, SCENE53B['id'])
    html = open(os.path.join(folder, 'index.html'), encoding='utf-8').read()
    if 'subjects: [chi, cun], size: "medium", move: true' not in html: problems.append('carrycam53b: the carry beat does not change the shot early ("move: true")')
    done = subprocess.run([sys.executable, os.path.join(HERE, 'acting_check.py'), folder], capture_output=True, text=True)
    if done.returncode != 0: problems.append('carrycam53b: ' + (done.stdout.strip() or done.stderr.strip())[-900:])
