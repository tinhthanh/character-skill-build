"""Wave 101: wave 72's moods get a close shot (after the wave 100 demo — the boy's smug line "Hộp sữa chua đó anh ăn từ hồi trưa rồi."
was a medium shot, distance 544: the sparkle by the eye was a dot and the face read as an ordinary smile).

The auto director frames the speaker alone, close, for the strong moods (`STRONG`, tools/scenelib/views.py). Wave 72's four moods
— smug, scared, disgusted, smitten, whose marks are small things on the face (the sparkle, the blue lines on the forehead, the green
round the mouth, the heart eyes) — are strong moods now.

Two parts, the wave 100 demo script (a girl finds her brother ate her yoghurt — he says a line smug, one scared, one disgusted), in a
vertical and in a landscape frame: each of the three is a close beat of the boy alone (`set.closeLog`, how `close`), narrower than 85 %
of the full shot, and acting_check passes. A third part, the wave 101 demo script: the girl's smitten line opens it, a close shot of
her face; the little hearts floating above her head no longer count as the top of the head (her chin left the frame) — acting_check passes."""
from .common import *


WORDS101 = """bối cảnh: phòng khách
khung: tiktok
bé (girl) · anh (boy)
bé (vui): Anh ơi, mẹ mua sữa chua dâu để trong tủ lạnh nè!
anh (tự đắc): Hộp sữa chua đó anh ăn từ hồi trưa rồi.
bé (ngạc nhiên): Cái gì? Anh ăn hết luôn hả?
anh (sợ hãi): Ơ... em đừng méc mẹ nha, anh sợ bị đánh đòn lắm!
bé (suy nghĩ): Vậy anh phải đền em hai hộp mới được.
anh (ghê tởm): Ăn xong anh mới thấy, hộp đó hết hạn từ tuần trước rồi!
bé (cười): Hi hi, đáng đời anh hai tham ăn!
"""
LINES101 = {1: 'smug', 3: 'scared', 5: 'disgusted'}      # số thứ tự câu (timings) → nét mặt
# Demo đợt 101: câu MÊ MẨN mở đầu, góc cận mặt — mấy trái tim bay trên đầu được tính vào chiều cao của đầu, cằm bé ra ngoài mép dưới.
SMITTEN101 = """bối cảnh: phòng khách
khung: tiktok
bé (girl) · anh (boy)
bé (mê mẩn): Anh ơi, con mèo con nhà bên dễ thương quá trời luôn!
anh (tự đắc): Hồi sáng nó chỉ chịu cho anh bế thôi đó nha.
bé (ngạc nhiên): Thật hả? Sao nó không cho em bế?
anh (ghê tởm): Tại vì lúc đó nó vừa tè lên áo anh xong.
bé (cười): Ha ha, vậy là nó ghét anh rồi!
anh (sợ hãi): Chết rồi, nó đang chạy vô nhà mình kìa!
"""


@case('moods101', parts=('tall101', 'wide101', 'smitten101'), uses=('camera', 'acting_check', 'script', 'mood'))
def moods101(work, problems, part):
    path = os.path.join(work, f'{part}.txt')
    open(path, 'w', encoding='utf-8').write(SMITTEN101 if part == 'smitten101' else WORDS101 if part == 'tall101' else WORDS101.replace('khung: tiktok\n', ''))
    done = subprocess.run([sys.executable, os.path.join(HERE, 'script.py'), path], capture_output=True, text=True)
    if done.returncode != 0: problems.append(f'{part}: the script does not build: ' + (done.stderr or done.stdout).strip()[-400:]); return
    folder = os.path.join(work, part)
    acted = subprocess.run([sys.executable, os.path.join(HERE, 'acting_check.py'), folder], capture_output=True, text=True)
    if acted.returncode != 0: problems.append(f'{part}: ' + ('\n'.join(line for line in acted.stdout.splitlines() if '✗' in line)[-900:] or acted.stderr.strip()[-900:]))
    if part == 'smitten101': return      # acting_check: mặt bé trong khung ở cả ba khoảnh khắc mê mẩn
    closes = page_eval(folder, 'window.__set.closeLog || []')
    if not isinstance(closes, list): problems.append(f'{part}: could not probe the scene — {closes}'); return
    lines = json.load(open(os.path.join(folder, 'timings.json'), encoding='utf-8'))['lines']
    for n, mood in LINES101.items():
        start = lines[n]['start']
        shot = min((s for s in closes if s['t'] - 0.6 <= start < s['end']), key=lambda s: abs(s['t'] - start), default=None)      # nhịp cận câu trước có khi chồng sang đầu câu
        if not shot: problems.append(f'{part}: the boy\'s {mood} line at {start:g} s has no close beat — {closes}'); continue
        if shot['subjects'] != ['anh'] or shot['how'] != 'close' or shot.get('final', 1) >= 0.85:
            problems.append(f'{part}: the boy\'s {mood} line at {start:g} s is framed {shot["how"]} on {shot["subjects"]}, {shot.get("final", 1) * 100:.0f} % of the full shot — want a close shot of him alone')
