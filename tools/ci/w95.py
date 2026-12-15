"""Wave 95: the shot log tells the truth about the camera, and a child in front of the TV gets a close-up (after the wave 94 demo).

After a medium shot is chosen, the camera is nudged once more for furniture at the frame edges — and that last nudge can move it back
×1.45. The shot log (and acting_check) kept the ratio from before it: the boy's spoken medium shot was logged at 81 % of the full shot
and filmed at 98 %; a mooncake close-up logged at 84 % and filmed at 121 %. Now the first medium shot is judged as nudged, the log
carries `final` (the ratio after the last nudge) and acting_check reads it; a medium beat the last nudge widens past 85 % is the full
shot. A girl alone in a vertical frame standing in front of the TV (every medium shot cuts the TV) gets a close-up whose head fills the
width of the frame — the TV behind her may be cut at the edge, the camera only moves sideways.

Two parts: a vertical scene (the girl at x 200 in front of the TV, the boy at -160 — she speaks, then waves) and the wave 94 demo script
(two lanterns, mooncakes, the combo): every medium beat narrower than 85 % of the full shot where the camera really is."""
from .common import *


TVKID95 = {'id': 'tvkid95', 'camera': 'auto', 'width': 1080, 'height': 1920, 'captions': 'tiktok', 'set': {'preset': 'living-room'},
           'characters': [{'name': 'be', 'id': 'girl', 'x': 200, 'z': -500}, {'name': 'anh', 'id': 'boy', 'x': -160, 'z': -500}],
           'script': [{'who': 'be', 'say': 'Trung thu rồi, đi rước đèn thôi!', 'mood': 'happy'}, {'who': 'be', 'do': ['wave']}]}

WORDS95 = """bối cảnh: phòng khách
khung: tiktok
bé (girl) · anh (boy)
bé (vui): Trung thu rồi! Anh ơi, đi rước đèn thôi!
bé: [rước đèn]
anh (vui): Đợi anh với, anh cũng có đèn nè!
anh: [rước đèn]
anh (vui): Nhưng ăn bánh trung thu trước đã!
anh: [ăn bánh trung thu]
bé (ngạc nhiên): Anh ăn hết bánh của em rồi!
anh (vui): Thôi mà, mình cùng vui trung thu nha!
anh: [trung thu]
"""

# Mỗi góc trung: khoảng cách máy THẬT ở giữa góc (tua tới đó) so với khoảng cách nhật ký ghi.
PROBE = ("(() => { const tl = Object.values(window.__timelines)[0], log = window.__set.shotLog || [];"
         " return log.map((s) => { const t = s.then ? (s.t + s.then.t) / 2 : (s.t + s.end) / 2; tl.seek(t, false); window.__set.update();"
         " return { ...s, tries: undefined, real: window.__set.camera.distance }; }); })()")


@case('honest95', parts=('tvkid95', 'words95'), uses=('camera', 'acting_check', 'script'))
def honest95(work, problems, part):
    folder = os.path.join(work, part)
    if part == 'words95':
        path = os.path.join(work, 'words95.txt')
        open(path, 'w', encoding='utf-8').write(WORDS95)
        done = subprocess.run([sys.executable, os.path.join(HERE, 'script.py'), path], capture_output=True, text=True)
    else:
        path = os.path.join(os.path.dirname(STAGE), f'_check_{scratch(part)}.json')
        try:
            json.dump(TVKID95, open(path, 'w', encoding='utf-8'), ensure_ascii=False)
            done = build(path, folder)
        finally:
            if os.path.exists(path): os.remove(path)
    if done.returncode != 0: problems.append(f'{part}: the scene does not build: ' + (done.stderr or done.stdout).strip()[-400:]); return
    acted = subprocess.run([sys.executable, os.path.join(HERE, 'acting_check.py'), folder], capture_output=True, text=True)
    if acted.returncode != 0: problems.append(f'{part}: ' + ('\n'.join(line for line in acted.stdout.splitlines() if '✗' in line)[-900:] or acted.stderr.strip()[-900:]))
    shots = page_eval(folder, PROBE)
    if not isinstance(shots, list) or not shots: problems.append(f'{part}: no medium shots logged — {shots}'); return
    for shot in shots:
        if 'final' not in shot: problems.append(f'{part}: the shot at {shot["t"]} s has no ratio after the last nudge — {shot}'); continue
        if abs(shot['real'] - shot['distance']) > 0.5: problems.append(f'{part}: the shot at {shot["t"]} s is logged at distance {shot["distance"]}, the camera is at {shot["real"]:.1f}')
        if shot['how'] not in ('full', 'held93', 'bow90', 'gesture', 'furniture95') and shot['final'] >= 0.85:
            problems.append(f'{part}: the medium shot at {shot["t"]} s is {shot["final"] * 100:.0f} % as wide as the full shot where the camera really is')
    if part == 'tvkid95':
        first = shots[0]
        if first['subjects'] != ['be'] or first['how'] != 'close' or first['final'] >= 0.85:
            problems.append(f'tvkid95: the girl in front of the TV has no close-up for her line — {first}')
