"""Wave 170: a selfie with someone shows both people whole, side by side (a new park demo, landscape, afternoon: a man, a woman and a
corgi).

"chị → anh: selfie" walked the man up beside the woman, 0.3 × their height away, and the camera took its own medium shot of the two
(0.5 × the full shot). The medium shot cut them at the hips: 69 % of the man in the frame, and acting_check fails "anh in the shot
beside them" (least 90 %). And at 0.3 the two big chibi heads overlap, so the woman's head, in front, hid half the man's face.
- tools/scenelib/script_turns.py: a beat with a selfie taken with another person is a full shot of the two (`selfie170`), the way
  run / jump / dance are.
- tools/scenelib/approach.py `join_selfie`: the person who joins stands `SELFIE_GAP170` (0.45) × height away. A pet still stands 0.3
  × height away: it is small and lower than the face of the person taking the selfie.

Two parts: park170 — the demo: the selfie beat is a full shot of the two, acting_check passes in full, including the selfie row;
gap170 — `join_selfie` stands a person 0.45 × height away, a pet 0.3."""
from .common import *

PARK170 = """bối cảnh: công viên · ánh sáng: chiều · khung: ngang
anh (owner_man) · chị (owner_woman) · cún (corgi)
anh (vui): Chào chị, chị cũng dắt chó đi dạo à?
chị (cười): Ừ, bé cún nhà em dễ thương quá!
chị → cún: vuốt ve
cún: [vẫy đuôi]
anh → cún: cho bánh
chị → anh: selfie
anh (vui): Hẹn gặp lại chị nhé!
chị → anh: vẫy tay
"""


@case('selfie170', parts=('park170', 'gap170'), uses=('script', 'acting_check'))
def selfie170(work, problems, part):
    if part == 'gap170':
        sys.path.insert(0, HERE)
        from scenelib.approach import join_selfie, SELFIE_GAP170
        for label, pet, want in (('a person', False, SELFIE_GAP170), ('a pet', True, 0.3)):
            who = {'name': 'chi', 'x': 0.0, '_host_height': 400.0, '_unit': 1.0, '_pet': False}
            mate = {'name': 'anh', 'x': -300.0, '_host_height': 400.0, '_unit': 1.0, '_pet': pet}
            turns, emitted = [], [0]
            join_selfie(emitted, {'chi': who, 'anh': mate}, {'who': 'chi', 'do': [['takeSelfie', 1.6, {'with': '@anh'}]]}, turns, who)
            if abs(mate['x'] + want * 400) > 1: problems.append(f'{part}: {label} joining a selfie stands at x {mate["x"]:g}, want {-want * 400:g} ({want:g} × height away)')
        return
    path = os.path.join(work, f'{part}.txt')
    open(path, 'w', encoding='utf-8').write(PARK170)
    done = subprocess.run([sys.executable, os.path.join(HERE, 'script.py'), path], capture_output=True, text=True)
    if done.returncode != 0: problems.append(f'{part}: the script does not build: ' + (done.stderr or done.stdout).strip()[-400:]); return
    folder = os.path.join(work, part)
    page = open(os.path.join(folder, 'index.html'), encoding='utf-8').read()
    if not re.search(r'subjects: \[(chi, anh|anh, chi)\], size: "full"', page): problems.append(f'{part}: the selfie beat is not a full shot of the two')
    acted = subprocess.run([sys.executable, os.path.join(HERE, 'acting_check.py'), folder], capture_output=True, text=True)
    if 'acting_check:' not in acted.stdout: problems.append(f'{part}: acting_check did not run — {acted.stderr.strip()[-600:]}'); return
    lines = acted.stdout.splitlines()
    if not any('in the shot beside them' in line and '✓' in line for line in lines): problems.append(f'{part}: no passing "anh in the shot beside them" row at the selfie')
    bad = [line for line in lines if '✗' in line]
    if bad: problems.append(f'{part}: ' + '\n'.join(bad)[-900:])
