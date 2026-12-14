"""Wave 84: pets dance to the beat (the TikTok dancing cat). `["dance", style, bars, { bpm }]` on a pet's turn — the same step and the same beat
times as a person's dance, so a person and a pet in one "together" turn bounce together. A cat stands up and dances on two legs (paws up one side
then the other, hips swaying, a final pose) and drops back down after; a dog or a rabbit dances on all fours (front hop / rabbit hop, a paw
lifted, tail wagging, a play bow); music notes float around the head (RigThu `dance`, runtime/pet/dance84.js). In a vertical frame the camera
takes the whole dancing pet, with no piece of a nearby person's head peeking in at the edge (acting_check now flags that in a vertical frame). Three parts: a vertical scene with a solo cat, a solo corgi and a boy dancing with the cat; a landscape scene with
a rabbit, an upright calico at 100 bpm and a dog at 150 bpm; the script words "[nhảy múa]" and the combo `danceWithPet` ("nhảy cùng mèo").
All pass acting_check's new "dances" rows."""
from .common import *


VERTICAL84 = {'id': 'vertical84', 'camera': 'auto', 'width': 1080, 'height': 1920, 'captions': 'tiktok', 'set': {'preset': 'living-room'},
              'characters': [{'name': 'Muop', 'species': 'cat', 'x': -250, 'z': -500}, {'name': 'be', 'id': 'boy', 'x': 50, 'z': -500},
                             {'name': 'Lu', 'species': 'corgi', 'x': 300, 'z': -500}],
              'script': [{'who': 'be', 'say': 'Mở nhạc lên nào, cả nhà ơi!'},
                         {'who': 'Muop', 'do': [['dance', 'happy', 2]]},
                         {'who': 'Lu', 'do': [['dance', 'happy', 2, {'bpm': 140}]]},      # demo đợt 84: góc cận chó nhảy để ló mẩu đầu bé ở mép trái
                         {'who': 'be', 'say': 'Giờ nhảy chung nha Mướp!'},
                         {'together': [{'who': 'be', 'do': [['dance', 'happy', 2]]}, {'who': 'Muop', 'do': [['dance', 'happy', 2]]}]},
                         {'who': 'be', 'do': ['cheer']}]}

LANDSCAPE84 = {'id': 'landscape84', 'camera': 'auto', 'set': {'preset': 'living-room'},
               'characters': [{'name': 'tho', 'species': 'rabbit', 'x': -300, 'z': -500}, {'name': 'meo', 'species': 'calico', 'x': 0, 'z': -500},
                              {'name': 'cho', 'species': 'dog', 'x': 300, 'z': -500}],
               'script': [{'who': 'tho', 'do': [['dance', 'happy', 1]]},
                          {'who': 'meo', 'do': ['standUpright', ['dance', 'gentle', 2, {'bpm': 100}]]},
                          {'who': 'cho', 'do': [['dance', 'happy', 3, {'bpm': 150}]]}]}

WORDS84 = """bối cảnh: phòng khách
khung: tiktok
be (boy) · Muop (cat)
be: Mở nhạc lên nào!
Muop: [nhảy múa]
be → Muop: nhảy cùng mèo
"""

ROWS84 = ('music notes float around it', 'sways side to side on the beat', 'bounces on the beat', 'stops after the dance, back as it was')


def _acting(folder, problems, part, dancers):
    done = subprocess.run([sys.executable, os.path.join(HERE, 'acting_check.py'), folder], capture_output=True, text=True)
    if done.returncode != 0: problems.append(f'{part}: ' + ('\n'.join(line for line in done.stdout.splitlines() if '✗' in line)[-900:] or done.stderr.strip()[-900:])); return
    rows = [line for line in done.stdout.splitlines() if ' dances — ' in line and '✓' in line]
    for row in ROWS84:
        got = sum(1 for line in rows if row in line)
        if got < dancers: problems.append(f'{part}: acting_check measured "{row}" {got} times, want {dancers}')


@case('dance84', parts=('vertical84', 'landscape84', 'words84'), uses=('dance', 'danceWithPet', 'standUpright', 'script', 'acting_check'))
def dance84(work, problems, part):
    if part == 'words84':
        path = os.path.join(work, 'words84.txt')
        open(path, 'w', encoding='utf-8').write(WORDS84)
        done = subprocess.run([sys.executable, os.path.join(HERE, 'script.py'), path], capture_output=True, text=True)
        if done.returncode != 0: problems.append('words84: the script does not build: ' + (done.stderr or done.stdout).strip()[-400:]); return
        scene = json.load(open(os.path.join(work, 'words84.scene.json'), encoding='utf-8'))
        solo = [t['do'] for t in scene['script'] if t.get('who') == 'muop']
        together = [t['together'] for t in scene['script'] if 'together' in t]
        if solo[:1] != [['dance']]: problems.append(f'words84: "Muop: [nhảy múa]" is not the cat\'s dance — {solo}')
        if not together or {e['who'] for e in together[0]} != {'be', 'muop'} or any(e['do'][0][0] != 'dance' for e in together[0]):
            problems.append(f'words84: "nhảy cùng mèo" is not the combo danceWithPet (the boy and the cat dancing together) — {together}')
        _acting(os.path.join(work, 'words84'), problems, part, 2)
        return
    scene, dancers = (VERTICAL84, 3) if part == 'vertical84' else (LANDSCAPE84, 3)
    path = os.path.join(os.path.dirname(STAGE), f'_check_{scratch(part)}.json')
    try:
        json.dump(scene, open(path, 'w', encoding='utf-8'), ensure_ascii=False)
        done = build(path, os.path.join(work, part))
    finally:
        if os.path.exists(path): os.remove(path)
    if done.returncode != 0: problems.append(f'{part}: the scene does not build: ' + done.stderr.strip()[-400:]); return
    _acting(os.path.join(work, part), problems, part, dancers)
