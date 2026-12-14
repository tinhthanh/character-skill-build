"""Wave 85: singing. `"sing": true` on a turn with a "say" line sings it — the step `sing` (runtime/person/sing85.js, runtime/pet/sing85.js)
instead of `explain`, for a person and for a cat, a dog or a rabbit: the mouth held open on each syllable (not shut between them as in
speech), the last word of a phrase a long trembling note with the eyes shut, the head swaying, music notes around the head; the captions show
the line with ♪. A person holding a microphone ("holds": "mic") sings into it. Three parts: a vertical scene (a girl with a microphone, a
singing cat); a landscape scene (a woman, a howling dog, a rabbit, an upright calico, a woman + cat duet in one "together" turn); the script
words "(hát)", "(hát, micro)" and the combo `singAlong` ("hát cùng mèo"). All pass acting_check's new "sings" rows."""
from .common import *


VERTICAL85 = {'id': 'vertical85', 'camera': 'auto', 'width': 1080, 'height': 1920, 'captions': 'tiktok', 'set': {'preset': 'living-room'},
              'characters': [{'name': 'Muop', 'species': 'cat', 'x': -250, 'z': -500}, {'name': 'be', 'id': 'girl', 'x': 50, 'z': -500, 'holds': 'mic'}],
              'script': [{'who': 'be', 'say': 'Một con vịt xòe ra hai cái cánh, nó kêu rằng!', 'sing': True},
                         {'who': 'Muop', 'say': 'Meo meo meo, meo meo meo!', 'sing': True},
                         {'who': 'be', 'say': 'Mướp hát hay quá!', 'mood': 'happy'}]}

LANDSCAPE85 = {'id': 'landscape85', 'camera': 'auto', 'set': {'preset': 'living-room'},
               'characters': [{'name': 'me', 'id': 'owner_woman', 'x': -420, 'z': -500}, {'name': 'meo', 'species': 'calico', 'x': -200, 'z': -500},
                              {'name': 'cho', 'species': 'dog', 'x': 200, 'z': -500}, {'name': 'tho', 'species': 'rabbit', 'x': 430, 'z': -500}],
               'script': [{'who': 'me', 'say': 'Chúc mừng sinh nhật, chúc mừng sinh nhật!', 'sing': True, 'mood': 'happy'},
                          {'who': 'cho', 'say': 'Gâu gâu gâu, gâu gâu!', 'sing': True},
                          {'who': 'tho', 'do': [['sing', None, 2]]},
                          {'who': 'meo', 'do': ['standUpright']},
                          {'who': 'meo', 'say': 'Meo meo, meo meo meo!', 'sing': True, 'dur': 3.2},
                          {'together': [{'who': 'me', 'say': 'La la la la!', 'sing': True}, {'who': 'meo', 'do': [['sing', None, 2.6]]}]}]}

WORDS85 = """bối cảnh: phòng khách
khung: tiktok
bé (girl) · Muop (cat)
bé (hát, micro): Một con vịt xòe ra hai cái cánh!
Muop (hát): Meo meo meo, meo meo!
bé → Muop: hát cùng mèo
"""

ROWS85 = ('singing through the whole line', 'the mouth stays open through the notes', 'a long note held', 'the head sways with the tune',
          'music notes float around it', 'stops after the line')


def _acting(folder, problems, part, singers, mics):
    done = subprocess.run([sys.executable, os.path.join(HERE, 'acting_check.py'), folder], capture_output=True, text=True)
    if done.returncode != 0: problems.append(f'{part}: ' + ('\n'.join(line for line in done.stdout.splitlines() if '✗' in line)[-900:] or done.stderr.strip()[-900:])); return
    rows = [line for line in done.stdout.splitlines() if ' sings — ' in line and '✓' in line]
    for row in ROWS85:
        got = sum(1 for line in rows if row in line)
        if got < singers: problems.append(f'{part}: acting_check measured "{row}" {got} times, want {singers}')
    got = sum(1 for line in rows if 'sings into the microphone' in line)
    if got < mics: problems.append(f'{part}: acting_check measured "sings into the microphone" {got} times, want {mics}')


@case('sing85', parts=('vertical85', 'landscape85', 'words85'), uses=('sing', 'singAlong', 'standUpright', 'mic', 'script', 'acting_check'))
def sing85(work, problems, part):
    if part == 'words85':
        path = os.path.join(work, 'words85.txt')
        open(path, 'w', encoding='utf-8').write(WORDS85)
        done = subprocess.run([sys.executable, os.path.join(HERE, 'script.py'), path], capture_output=True, text=True)
        if done.returncode != 0: problems.append('words85: the script does not build: ' + (done.stderr or done.stdout).strip()[-400:]); return
        scene = json.load(open(os.path.join(work, 'words85.scene.json'), encoding='utf-8'))
        girl = next((c for c in scene['characters'] if c['name'] == 'be'), {})
        if girl.get('holds') != 'mic': problems.append(f'words85: "(hát, micro)" does not give the girl a microphone — {girl}')
        sung = [t for t in scene['script'] if t.get('sing') is True]
        if [t['who'] for t in sung] != ['be', 'muop']: problems.append(f'words85: "(hát)" lines are not sung turns — {scene["script"][:2]}')
        together = [t['together'] for t in scene['script'] if 'together' in t]
        if not together or {e['who'] for e in together[0]} != {'be', 'muop'} or any(e['do'][0][0] != 'sing' for e in together[0]):
            problems.append(f'words85: "hát cùng mèo" is not the combo singAlong (the girl and the cat singing together) — {together}')
        _acting(os.path.join(work, 'words85'), problems, part, 4, 2)
        return
    scene, singers, mics = (VERTICAL85, 2, 1) if part == 'vertical85' else (LANDSCAPE85, 6, 0)
    path = os.path.join(os.path.dirname(STAGE), f'_check_{scratch(part)}.json')
    try:
        json.dump(scene, open(path, 'w', encoding='utf-8'), ensure_ascii=False)
        done = build(path, os.path.join(work, part))
    finally:
        if os.path.exists(path): os.remove(path)
    if done.returncode != 0: problems.append(f'{part}: the scene does not build: ' + done.stderr.strip()[-400:]); return
    _acting(os.path.join(work, part), problems, part, singers, mics)
