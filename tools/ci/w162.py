"""Wave 162: at the clinic the cat being examined sits on the exam table (a new clinic demo, landscape: a vet, an owner and a cat).

tools/script.py:
- "mèo (cat)" with no place sat on the FLOOR beside the exam table. The vet then knelt down BEHIND the table to examine it, half her body
  hidden by the table top. At the clinic (`exam`), a pet that is examined or treated (`TABLE_CARE162`: "khám", "tiêm", "nghe tim",
  "cho thuốc"…) and has no place written now goes onto the exam table. Big dogs stay on the floor.
- Natural wordings the script did not know: "mèo: [kêu meo]" / "[meo meo]", "chó: [gâu gâu]", "→ mèo: cho ăn bánh thưởng" / "cho bánh
  thưởng" / "thưởng bánh".

Two parts: the demo — the cat is on the table, the steps come out right, acting_check passes in full; words — a cat only stroked stays on
the floor, a golden examined stays on the floor, a cat with its own place keeps it."""
from .common import *

CLINIC162 = """bối cảnh: phòng khám · khung: ngang
bác sĩ (vet) · chị (owner_woman) · mèo (cat)
chị (lo lắng): Bác sĩ ơi, bé Mướp bỏ ăn hai hôm rồi.
bác sĩ (cười): Chị đừng lo, để tôi khám cho bé.
bác sĩ → mèo: khám
bác sĩ → mèo: tiêm
mèo: [kêu meo]
bác sĩ → mèo: cho ăn bánh thưởng
chị → mèo: bế
chị (vui): Cảm ơn bác sĩ nhiều nha!
"""


def _made(work, name, text, problems, part):
    path = os.path.join(work, f'{name}.txt')
    open(path, 'w', encoding='utf-8').write(text)
    done = subprocess.run([sys.executable, os.path.join(HERE, 'script.py'), path, '--no-build'], capture_output=True, text=True)
    if done.returncode != 0: problems.append(f'{part}: {name} does not build: ' + (done.stderr or done.stdout).strip()[-300:]); return None
    return json.load(open(os.path.join(work, f'{name}.scene.json'), encoding='utf-8'))


@case('cliniccat162', parts=('clinic162', 'words162'), uses=('script', 'pets', 'acting_check'))
def cliniccat162(work, problems, part):
    if part == 'words162':
        for name, text, want in (('stroked', 'bối cảnh: phòng khám\nchị (owner_woman) · mèo (cat)\n\nchị → mèo: vuốt ve\n', None),
                                 ('golden', 'bối cảnh: phòng khám\nbác sĩ (vet) · cún (golden)\n\nbác sĩ → cún: khám\n', None),
                                 ('placed', 'bối cảnh: phòng khám\nbác sĩ (vet) · mèo (cat, trên bàn)\n\nbác sĩ → mèo: khám\n', 'table'),
                                 ('treated', 'bối cảnh: phòng khám\nbác sĩ (vet) · mèo (cat)\n\nbác sĩ → mèo: nghe tim\n', 'table')):
            made = _made(work, name, text, problems, part)
            if made is None: continue
            pet = next((c for c in made['characters'] if 'species' in c), {})
            if pet.get('on') != want: problems.append(f'{part}: {name}: the pet is on {pet.get("on")!r}, want {want!r}')
        made = _made(work, 'sounds', 'bối cảnh: phòng khách\nbé (girl) · mèo (cat) · chó (dog)\n\nmèo: [meo meo]\nchó: [gâu gâu]\nbé → chó: thưởng bánh\n', problems, part)
        if made is not None:
            steps = [t['do'][0] for t in made['script'] if isinstance(t, dict) and t.get('do')]
            if steps != ['meow', 'bark', ['giveTreat', '@cho']]: problems.append(f'{part}: sounds gave {steps}')
        return
    path = os.path.join(work, f'{part}.txt')
    open(path, 'w', encoding='utf-8').write(CLINIC162)
    done = subprocess.run([sys.executable, os.path.join(HERE, 'script.py'), path], capture_output=True, text=True)
    if done.returncode != 0: problems.append(f'{part}: the script does not build: ' + (done.stderr or done.stdout).strip()[-400:]); return
    made = json.load(open(os.path.join(work, f'{part}.scene.json'), encoding='utf-8'))
    cat = next((c for c in made['characters'] if c.get('name') == 'meo'), {})
    if cat.get('on') != 'table': problems.append(f'{part}: the cat is on {cat.get("on")!r}, not on the exam table')
    steps = [t['do'][0] for t in made['script'] if isinstance(t, dict) and t.get('do')]
    if steps != [['examine', '@meo'], ['inject', '@meo'], 'meow', ['giveTreat', '@meo'], ['carry', '@meo']]: problems.append(f'{part}: steps {steps}')
    acted = subprocess.run([sys.executable, os.path.join(HERE, 'acting_check.py'), os.path.join(work, part)], capture_output=True, text=True)
    if 'acting_check:' not in acted.stdout: problems.append(f'{part}: acting_check did not run — {acted.stderr.strip()[-600:]}'); return
    bad = [line for line in acted.stdout.splitlines() if '✗' in line]
    if bad: problems.append(f'{part}: ' + '\n'.join(bad)[-900:])
