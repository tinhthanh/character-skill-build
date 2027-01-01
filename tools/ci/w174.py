"""Wave 174: after its temperature is taken, the pet turns to whoever works on it next (a new clinic demo, vertical: a vet, a nurse,
a man and his rabbit on the exam table).

"y tá → thỏ: đo nhiệt độ" (takeTemp): the rabbit turns its tail to the nurse, on its right, and so faces the vet. After the turn it
"turns back to y_ta". Two lines later, "bác sĩ → thỏ: cho uống thuốc" (givePill): the vet, on its left, gave the pill to the back of
its head. acting_check "pill at the mouth" failed: 8.4 % of height from the lips (limit 2 %).
- tools/scenelib/script_turns.py `_step_back_after`: after takeTemp, the pet turns to the person in the first later entry that works
  on it (`_next_worker174`, skipping lines of talk). It turns back to the one who took the temperature only when nobody else does,
  or when the pet's own turn comes first.

Two parts: clinic174 — the rabbit turns to the vet, and the "pill at the mouth" row passes; lookahead174 — `_next_worker174` skips
talk, stops at the pet's own turn, and finds a worker inside a "together" group."""
from .common import *

CLINIC174 = """bối cảnh: phòng khám · khung: dọc
bác sĩ (vet) · y tá (nurse) · chú (owner_man) · thỏ (rabbit, trên bàn)
chú (lo lắng): Bác sĩ ơi, bé thỏ nhà tôi bỏ ăn mấy hôm rồi.
bác sĩ: Để tôi khám cho bé nhé.
bác sĩ → thỏ: nghe tim
y tá → thỏ: đo nhiệt độ
bác sĩ (cười): Bé chỉ bị đầy hơi nhẹ thôi, anh yên tâm.
bác sĩ → thỏ: cho uống thuốc
chú → thỏ: vuốt ve
chú (vui): Cảm ơn bác sĩ nhiều!
"""


@case('tempturn174', parts=('clinic174', 'lookahead174'), uses=('script', 'acting_check'))
def tempturn174(work, problems, part):
    if part == 'lookahead174':
        sys.path.insert(0, HERE)
        from scenelib.script_turns import _next_worker174
        names = {'vet': {'name': 'vet', '_pet': False}, 'nurse': {'name': 'nurse', '_pet': False}, 'dog': {'name': 'dog', '_pet': True}}
        talk = {'who': 'vet', 'say': 'Hi'}
        pill = {'who': 'vet', 'do': [['givePill', '@dog']]}
        for label, ahead, want in (('after talk', [talk, pill], 'vet'), ('nothing later', [talk], None),
                                   ('the pet acts first', [{'who': 'dog', 'do': ['wagTail']}, pill], None),
                                   ('in a together group', [{'together': [{'who': 'nurse', 'do': ['nod']}, {'who': 'vet', 'do': [['stroke', '@dog']]}]}], 'vet')):
            got = _next_worker174(ahead, names, 'dog')
            if (got['name'] if got else None) != want: problems.append(f'{part}: {label}: _next_worker174 gave {got and got["name"]}, want {want}')
        return
    path = os.path.join(work, f'{part}.txt')
    open(path, 'w', encoding='utf-8').write(CLINIC174)
    done = subprocess.run([sys.executable, os.path.join(HERE, 'script.py'), path], capture_output=True, text=True)
    if done.returncode != 0: problems.append(f'{part}: the script does not build: ' + (done.stderr or done.stdout).strip()[-400:]); return
    folder = os.path.join(work, part)
    html = open(os.path.join(folder, 'index.html'), encoding='utf-8').read()
    if "// tho turns to bac_si, who works on it next\n      [tho, ['face', bac_si]]" not in html: problems.append(f'{part}: after the temperature the rabbit does not turn to the vet, who gives it the pill next')
    if 'tho turns back to y_ta' in html: problems.append(f'{part}: the rabbit still turns back to the nurse')
    acted = subprocess.run([sys.executable, os.path.join(HERE, 'acting_check.py'), folder], capture_output=True, text=True)
    if 'acting_check:' not in acted.stdout: problems.append(f'{part}: acting_check did not run — {acted.stderr.strip()[-600:]}'); return
    if not any('givePill tho — pill at the mouth' in line and '✓' in line for line in acted.stdout.splitlines()): problems.append(f'{part}: the "pill at the mouth" row does not pass: ' + next((line for line in acted.stdout.splitlines() if 'pill at the mouth' in line), 'no row'))
