"""Wave 167: a person holding a pet puts it down before a hug (a new yard demo, landscape: grandpa, a boy, a dog and a cat).

"ông → mèo: bế" then "bé → ông: ôm": the boy hugged his grandpa while grandpa still held the cat. The cat was squeezed between them and
grandpa's arms, holding the cat, could not go round the boy (acting_check: "arms round each other" failed at all 4 moments).
- tools/script.py `put_down_to_hug167`: before a hug between two people, whichever of them holds a pet ("bế", passed over with
  "trao") puts it down first (`putDown`).

Two parts: the demo — grandpa puts the cat down before the hug, and acting_check passes in full (the hug, the put-down); words — the one
hugged puts down too, a pet passed over goes with it, nobody holding a pet adds nothing."""
from .common import *

YARD167 = """bối cảnh: sân nhà quê · khung: ngang
ông (grandpa) · bé (boy) · chó (dog) · mèo (cat)
ông (vui): Cháu về chơi với ông à?
bé (vui): Dạ! Con nhớ ông với con Vàng lắm.
chó: [vẫy đuôi]
bé → chó: xoa đầu
mèo: [kêu meo]
ông → mèo: bế
bé → ông: ôm
ông (cười): Vào nhà ăn cơm thôi cháu!
"""


@case('hugdown167', parts=('yard167', 'words167'), uses=('script', 'pets', 'acting_check'))
def hugdown167(work, problems, part):
    if part == 'words167':
        for name, text, want in (('hugger', 'bối cảnh: phòng khách\nmẹ (mother) · bé (girl) · mèo (cat)\n\nbé → mèo: bế\nbé → mẹ: ôm\n',
                                  [[['carry', '@meo']], ['putDown'], [['hug', '@me']]]),
                                 ('passed', 'bối cảnh: phòng khách\nmẹ (mother) · bé (girl) · mèo (cat)\n\nmẹ → mèo: bế\nmẹ → bé: trao\nmẹ → bé: ôm\n',
                                  [[['carry', '@meo']], [['handOverPet', '@be']], ['putDown'], [['hug', '@be']]]),
                                 ('empty', 'bối cảnh: phòng khách\nmẹ (mother) · bé (girl) · mèo (cat)\n\nbé → mẹ: ôm\nbé → mèo: bế\n',
                                  [[['hug', '@me']], [['carry', '@meo']]])):
            path = os.path.join(work, f'{name}.txt')
            open(path, 'w', encoding='utf-8').write(text)
            done = subprocess.run([sys.executable, os.path.join(HERE, 'script.py'), path, '--no-build'], capture_output=True, text=True)
            if done.returncode != 0: problems.append(f'{part}: {name} does not build: ' + (done.stderr or done.stdout).strip()[-300:]); continue
            made = json.load(open(os.path.join(work, f'{name}.scene.json'), encoding='utf-8'))
            got = [t['do'] for t in made['script'] if isinstance(t, dict) and t.get('do')]
            if got != want: problems.append(f'{part}: {name} gave {got}, want {want}')
        # "trao": the one who now holds the cat puts it down before the hug
        made = json.load(open(os.path.join(work, 'passed.scene.json'), encoding='utf-8')) if os.path.exists(os.path.join(work, 'passed.scene.json')) else None
        if made and not any(t.get('who') == 'be' and t.get('do') == ['putDown'] for t in made['script'] if isinstance(t, dict)): problems.append(f'{part}: passed: the girl (holding the cat now) does not put it down')
        return
    path = os.path.join(work, f'{part}.txt')
    open(path, 'w', encoding='utf-8').write(YARD167)
    done = subprocess.run([sys.executable, os.path.join(HERE, 'script.py'), path], capture_output=True, text=True)
    if done.returncode != 0: problems.append(f'{part}: the script does not build: ' + (done.stderr or done.stdout).strip()[-400:]); return
    made = json.load(open(os.path.join(work, f'{part}.scene.json'), encoding='utf-8'))
    turns = [t for t in made['script'] if isinstance(t, dict)]
    down = next((n for n, t in enumerate(turns) if t.get('who') == 'ong' and t.get('do') == ['putDown']), None)
    hug = next((n for n, t in enumerate(turns) if t.get('do') == [['hug', '@ong']]), None)
    if down is None or hug is None or down > hug: problems.append(f'{part}: grandpa does not put the cat down before the hug ({[t.get("do") for t in turns]})')
    folder = os.path.join(work, part)
    acted = subprocess.run([sys.executable, os.path.join(HERE, 'acting_check.py'), folder], capture_output=True, text=True)
    if 'acting_check:' not in acted.stdout: problems.append(f'{part}: acting_check did not run — {acted.stderr.strip()[-600:]}'); return
    lines = acted.stdout.splitlines()
    for row in ('be hug ong — arms round each other', 'ong putDown meo — the pet stays in the frame'):
        if not any(row in line and '✓' in line for line in lines): problems.append(f'{part}: ' + (' | '.join(line for line in lines if row in line) or f'no row "{row}"')[-500:])
    bad = [line for line in lines if '✗' in line]
    if bad: problems.append(f'{part}: ' + '\n'.join(bad)[-900:])
