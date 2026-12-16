"""Wave 98: a close shot of one person in a vertical frame is a face (after the wave 97 demo — a chibi head with its pigtails is about
0.6 of the body's height wide, so a close shot keeping the whole head in the frame's width was 78–84 % of the full shot, the size of the
medium shot: cutting from a plain line to a strong-mood line, the camera did not seem to move in).

`set.frameOn(…, 'close')` of one person in a vertical frame takes the width of the FACE (the skin of the head — `el.khuon`; pigtails,
ears and spiky hair may leave the frame at the sides) and lets the region (shoulders to above the head) fill 55 % of the frame's height
(`FACE98`). Landscape close shots, close shots of a person with a pet, pets alone: as before.

One part: the wave 97 demo script (two children quarrelling over the TV — strong moods, four close beats since wave 103): each close shot is at most
72 % of the full shot, clearly tighter than the medium shots of the same scene."""
from .common import *


WORDS98 = """bối cảnh: phòng khách
khung: tiktok
bé (girl) · anh (boy)
bé (vui): Anh ơi, tới giờ em coi hoạt hình rồi!
anh (giận): Không được, anh đang coi bóng đá mà!
bé (khóc): Hu hu, anh lúc nào cũng giành TV hết!
anh (lo lắng): Thôi thôi, đừng khóc, mẹ nghe thấy bây giờ.
bé (suy nghĩ): Vậy mình chia nhau coi mỗi người một nửa nha?
anh (ngượng): Ừ... cũng được, anh xin lỗi em nha.
bé (cười): Hi hi, anh hai là nhất!
"""
CLOSE98 = 0.72      # góc cận ≤ 72 % góc toàn (đợt 97: 78–84 %)


@case('face98', parts=('words98',), uses=('camera', 'acting_check', 'script', 'mood'))
def face98(work, problems, part):
    path = os.path.join(work, 'words98.txt')
    open(path, 'w', encoding='utf-8').write(WORDS98)
    done = subprocess.run([sys.executable, os.path.join(HERE, 'script.py'), path], capture_output=True, text=True)
    if done.returncode != 0: problems.append('words98: the script does not build: ' + (done.stderr or done.stdout).strip()[-400:]); return
    folder = os.path.join(work, 'words98')
    acted = subprocess.run([sys.executable, os.path.join(HERE, 'acting_check.py'), folder], capture_output=True, text=True)
    if acted.returncode != 0: problems.append('words98: ' + ('\n'.join(line for line in acted.stdout.splitlines() if '✗' in line)[-900:] or acted.stderr.strip()[-900:]))
    got = page_eval(folder, '({ close: window.__set.closeLog || [], medium: window.__set.shotLog || [] })')
    if not isinstance(got, dict): problems.append(f'words98: could not probe the scene — {got}'); return
    closes = [s for s in got['close'] if s.get('how') == 'close']
    if len(closes) < 4: problems.append(f'words98: {len(closes)} close shots, want 4 — {got["close"]}')      # đợt 103: câu lo lắng — góc cận thứ ba liền nhau — là góc trung
    for shot in closes:
        if shot.get('final', 1) > CLOSE98: problems.append(f'words98: the close shot of {shot["subjects"]} at {shot["t"]} s is {shot.get("final", 1) * 100:.0f} % of the full shot (at most {CLOSE98 * 100:g} %)')
    # Đợt 104: góc cận 3c thay góc trung (`how: close` trong shotLog — người đứng trước TV) là một góc CẬN, không đem so như góc trung.
    mediums = [s.get('final', s.get('ratio')) for s in got['medium'] if s.get('how') not in ('full', 'held93', 'bow90', 'gesture', 'furniture95', 'close')]
    if closes and mediums and max(s.get('final', 1) for s in closes) >= min(mediums) - 0.05:
        problems.append(f'words98: the close shots ({[s.get("final") for s in closes]}) are not clearly tighter than the medium shots ({mediums})')
