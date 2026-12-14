"""Wave 86: playing music. A person plays the guitar (`playGuitar`, runtime/person/music86.js): an acoustic guitar held across the belly, one hand
on the neck, the other strumming over the sound hole on every beat; a cat, dog or rabbit plays a toy piano (`playPiano`, runtime/pet/music86.js):
a keyboard on the floor at its front paws, the paws tapping a key on every beat, the key lighting up. Both on the beat times of a dance, music
notes around the head. Three parts: a vertical scene (a girl's guitar, a cat's piano, both together); a landscape scene (a woman's guitar, a dog
and a rabbit at the piano, an upright calico that gets down to play, the woman's guitar with the dog's piano in one "together" turn); the script
words "[đàn guitar]", "[đàn]" (a person: guitar, a pet: piano) and the combo `jamSession` ("đàn cùng mèo"). All pass acting_check's new rows."""
from .common import *


VERTICAL86 = {'id': 'vertical86', 'camera': 'auto', 'width': 1080, 'height': 1920, 'captions': 'tiktok', 'set': {'preset': 'living-room'},
              'characters': [{'name': 'Muop', 'species': 'cat', 'x': -250, 'z': -500}, {'name': 'be', 'id': 'girl', 'x': 50, 'z': -500}],
              'script': [{'who': 'be', 'say': 'Mướp ơi, nghe mình đàn nè!', 'mood': 'happy'},
                         {'who': 'be', 'do': [['playGuitar', {'bars': 2}]]},
                         {'who': 'Muop', 'say': 'Meo! Tới lượt con!'},
                         {'who': 'Muop', 'do': [['playPiano', {'bars': 2, 'bpm': 132}]]},
                         {'who': 'be', 'say': 'Mình cùng đàn nha!', 'mood': 'happy'},
                         {'together': [{'who': 'be', 'do': [['playGuitar', {'bars': 2}]]}, {'who': 'Muop', 'do': [['playPiano', {'bars': 2}]]}], 'view': {'on': ['be', 'Muop'], 'size': 'full'}}]}

LANDSCAPE86 = {'id': 'landscape86', 'camera': 'auto', 'set': {'preset': 'living-room'},
               'characters': [{'name': 'me', 'id': 'owner_woman', 'x': -420, 'z': -500}, {'name': 'meo', 'species': 'calico', 'x': -200, 'z': -500},
                              {'name': 'cho', 'species': 'dog', 'x': 60, 'z': -500}, {'name': 'tho', 'species': 'rabbit', 'x': 470, 'z': -500}],
               'script': [{'who': 'me', 'do': [['playGuitar', {'bars': 2, 'bpm': 100}]]},
                          {'who': 'cho', 'do': [['playPiano', {'bars': 2}]]},
                          {'who': 'tho', 'do': [['playPiano', {'bars': 1}]]},
                          {'who': 'meo', 'do': ['standUpright']},
                          {'who': 'meo', 'do': [['playPiano', {'bars': 2}]]},
                          {'together': [{'who': 'me', 'do': [['playGuitar', {'bars': 2}]]}, {'who': 'cho', 'do': [['playPiano', {'bars': 2}]]}], 'view': {'on': ['me', 'cho'], 'size': 'full'}}]}

WORDS86 = """bối cảnh: phòng khách
khung: tiktok
bé (girl) · Muop (cat)
bé: [đàn guitar]
Muop: [đàn]
bé → Muop: đàn cùng mèo
"""

ROWS86 = {'playGuitar': ('holds a guitar across the body', 'the strumming hand is over the strings', 'the other hand holds the neck',
                         'strums on the beat', 'a strum on every beat', 'music notes float around it', 'puts the guitar away afterwards'),
          'playPiano': ('a toy piano right at its front paws', 'sits at the keyboard', 'a key lights up on every beat', 'taps the keys with its front paws in turn',
                        'a key on every beat', 'music notes float around it', 'puts the piano away afterwards')}


def _acting(folder, problems, part, guitars, pianos):
    done = subprocess.run([sys.executable, os.path.join(HERE, 'acting_check.py'), folder], capture_output=True, text=True)
    if done.returncode != 0: problems.append(f'{part}: ' + ('\n'.join(line for line in done.stdout.splitlines() if '✗' in line)[-900:] or done.stderr.strip()[-900:])); return
    for name, want, verb in (('playGuitar', guitars, ' plays the guitar — '), ('playPiano', pianos, ' plays the piano — ')):
        rows = [line for line in done.stdout.splitlines() if verb in line and '✓' in line]
        for row in ROWS86[name]:
            got = sum(1 for line in rows if row in line)
            if got < want: problems.append(f'{part}: acting_check measured "{row}" ({name}) {got} times, want {want}')


@case('music86', parts=('vertical86', 'landscape86', 'words86'), uses=('playGuitar', 'playPiano', 'jamSession', 'standUpright', 'script', 'acting_check'))
def music86(work, problems, part):
    if part == 'words86':
        path = os.path.join(work, 'words86.txt')
        open(path, 'w', encoding='utf-8').write(WORDS86)
        done = subprocess.run([sys.executable, os.path.join(HERE, 'script.py'), path], capture_output=True, text=True)
        if done.returncode != 0: problems.append('words86: the script does not build: ' + (done.stderr or done.stdout).strip()[-400:]); return
        scene = json.load(open(os.path.join(work, 'words86.scene.json'), encoding='utf-8'))
        does = [(t.get('who'), t.get('do')) for t in scene['script'] if 'do' in t]
        if ('be', ['playGuitar']) not in does: problems.append(f'words86: "[đàn guitar]" is not the girl\'s playGuitar — {does}')
        if ('muop', ['playPiano']) not in does: problems.append(f'words86: "[đàn]" of a cat is not playPiano — {does}')
        together = [t['together'] for t in scene['script'] if 'together' in t]
        steps = sorted((e['who'], e['do'][0][0] if isinstance(e['do'][0], list) else e['do'][0]) for e in (together[0] if together else []))
        if steps != [('be', 'playGuitar'), ('muop', 'playPiano')]: problems.append(f'words86: "đàn cùng mèo" is not the combo jamSession (guitar + piano together) — {together}')
        _acting(os.path.join(work, 'words86'), problems, part, 2, 2)
        return
    scene, guitars, pianos = (VERTICAL86, 2, 2) if part == 'vertical86' else (LANDSCAPE86, 2, 4)
    path = os.path.join(os.path.dirname(STAGE), f'_check_{scratch(part)}.json')
    try:
        json.dump(scene, open(path, 'w', encoding='utf-8'), ensure_ascii=False)
        done = build(path, os.path.join(work, part))
    finally:
        if os.path.exists(path): os.remove(path)
    if done.returncode != 0: problems.append(f'{part}: the scene does not build: ' + done.stderr.strip()[-400:]); return
    _acting(os.path.join(work, part), problems, part, guitars, pianos)
