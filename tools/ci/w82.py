"""Wave 82: a pet that talks. "say" on a pet's turn (and "voice" on a pet) is a line like a person's: the same step (`explain`, or `speakCues`
with a voice file), the mouth opening and closing with the words (RigThu `explain` / `speakCues`, runtime/pet/talk82.js), captions with the
karaoke word times of wave 81, and — in a vertical frame — a close shot of the talking pet. The voiced example examples/scene-talking-cat
(its voice files are committed — no voice-tts needed) builds and passes acting_check's new "talks" rows; a dog and a rabbit talk without a
voice in a landscape frame; script words: "Mướp: lời" is the cat's line, "[mèo đòi ăn]" the combo `catAsksForFood`."""
import re
from .common import *


EXAMPLE82 = os.path.join(ROOT, 'examples', 'scene-talking-cat', 'scene.json')

SILENT82 = {'id': 'silent82', 'camera': 'auto', 'set': {'preset': 'living-room'},
            'characters': [{'name': 'be', 'id': 'boy', 'x': -300, 'z': -500}, {'name': 'cho', 'species': 'corgi', 'x': 0, 'z': -500},
                           {'name': 'tho', 'species': 'rabbit', 'x': 300, 'z': -500}],
            'script': [{'who': 'be', 'say': 'Các bạn khỏe không?'},
                       {'who': 'cho', 'say': 'Khỏe re luôn! Đi chơi đi!', 'mood': 'happy'},
                       {'who': 'tho', 'say': 'Cho tớ củ cà rốt nha.'},
                       {'who': 'cho', 'do': ['wagTail']}]}

SCRIPT82 = """bối cảnh: phòng khách
khung: tiktok
me (owner_woman) · Muop (cat, giọng hamy)
me: Mướp ơi, ăn cơm chưa con?
Muop (buồn): Chưa! Con đói lắm rồi đó.
Muop: [mèo đòi ăn]
"""


def _talks(stdout):
    return [line for line in stdout.splitlines() if ' talks — ' in line]


@case('talk82', parts=('cat82', 'silent82', 'words82'), uses=('explain', 'speakCues', 'talk82', 'catAsksForFood', 'captions', 'acting_check'))
def talk82(work, problems, part):
    if part == 'words82':
        path = os.path.join(work, 'talk82.txt')
        open(path, 'w', encoding='utf-8').write(SCRIPT82)
        done = subprocess.run([sys.executable, os.path.join(HERE, 'script.py'), '--no-build', path], capture_output=True, text=True)
        if done.returncode != 0: problems.append('words82: a script with a pet\'s line does not convert: ' + (done.stderr or done.stdout).strip()[-400:]); return
        scene = json.load(open(os.path.join(work, 'talk82.scene.json'), encoding='utf-8'))
        turns = [t for t in scene['script'] if t.get('who') == 'muop']
        cat = next((c for c in scene['characters'] if c['name'] == 'muop'), {})
        if cat.get('voice') != 'hamy': problems.append(f'words82: the cat\'s "giọng hamy" is not its voice — {cat}')
        if not turns or turns[0].get('say') != 'Chưa! Con đói lắm rồi đó.' or turns[0].get('mood') != 'sad':
            problems.append(f'words82: "Muop (buồn): …" is not the cat\'s sad line — {turns[:1]}')
        steps = [t['do'][0] for t in turns[1:] if t.get('do')]
        if steps[:1] != ['standUpright'] or not any(isinstance(step, list) and step[0] == 'explain' for step in steps):
            problems.append(f'words82: "[mèo đòi ăn]" is not the combo catAsksForFood (stand up, say the line…) — {steps}')
        return
    if part == 'cat82':
        folder = os.path.join(work, 'talking-cat')
        done = build(EXAMPLE82, folder)
        if done.returncode != 0: problems.append('cat82: the talking-cat example does not build: ' + done.stderr.strip()[-400:]); return
        html = open(os.path.join(folder, 'index.html'), encoding='utf-8').read()
        if len(re.findall(r"\['speakCues', window\.VOICE_CUES\[\"muop_", html)) != 2: problems.append('cat82: the cat\'s two voiced lines are not `speakCues` steps')
        if not re.search(r'subjects: \[Muop\], size: "close", speech: true', html): problems.append('cat82: no close shot of the talking cat in the vertical frame')
        lines = json.load(open(os.path.join(folder, 'timings.json')))['lines']
        if not any(line['text'] == 'Chưa! Con đói lắm rồi đó.' for line in lines): problems.append(f'cat82: the cat\'s line is not in the captions — {[l["text"] for l in lines]}')
        for name in sorted(f for f in os.listdir(folder) if f.startswith('muop_') and f.endswith('.cues.js')):
            text = open(os.path.join(folder, name), encoding='utf-8').read()
            meta = json.loads(text[text.index('= ', text.index('VOICE_CUES[')) + 2:].strip().rstrip(';'))['metadata']
            if len(meta.get('words') or []) != len(meta['text'].split()): problems.append(f'cat82: {name} has no karaoke word time per word')
        want = 2
    else:
        path = os.path.join(os.path.dirname(STAGE), f'_check_{scratch("talk82_silent")}.json')
        try:
            json.dump(SILENT82, open(path, 'w', encoding='utf-8'), ensure_ascii=False)
            done = build(path, os.path.join(work, 'silent82'))
        finally:
            if os.path.exists(path): os.remove(path)
        if done.returncode != 0: problems.append('silent82: the scene does not build: ' + done.stderr.strip()[-400:]); return
        folder = os.path.join(work, 'silent82')
        want = 2
    done = subprocess.run([sys.executable, os.path.join(HERE, 'acting_check.py'), folder], capture_output=True, text=True)
    if done.returncode != 0: problems.append(f'{part}: ' + ('\n'.join(line for line in done.stdout.splitlines() if '✗' in line)[-900:] or done.stderr.strip()[-900:])); return
    rows = _talks(done.stdout)
    got = sum(1 for line in rows if 'the mouth opens and closes with the words' in line and '✓' in line)
    if got < want: problems.append(f'{part}: acting_check measured "the mouth opens and closes with the words" {got} times, want {want}')
