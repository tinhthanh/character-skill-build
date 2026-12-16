"""Wave 97: a person's close shot stays close (after the wave 96 demo — the boy, standing in front of the TV, said two lines in strong
moods (embarrassed, worried) meant for close shots; the last nudge for furniture at the frame edges backed the camera off ×1.45 to keep
the TV whole, and he came out small, almost the full shot — no log kept the close shots, nothing checked them).

Now each close beat of people goes in `set.closeLog` with its ratio to the full shot where the camera really stands (`final`), and
acting_check judges it like a medium shot (narrower than 85 % of the full shot). A close beat of a plain spoken line (`talk95` — no
action, no song, no gesture: no moment is looked at in it) is only moved sideways by the last nudge — the TV behind may be cut at the
edge, as in any close shot; a close shot the nudge still widens to ≥ 85 % of the full shot is the full shot (`furniture97`).

One part: the wave 96 demo script (a quarrel over a mooncake — strong moods for both)."""
from .common import *


WORDS97 = """bối cảnh: phòng khách
khung: tiktok
bé (girl) · anh (boy)
bé (vui): Anh ơi, bánh trung thu của em đâu rồi?
anh (ngượng): À... ờ... anh không biết nữa.
bé (suy nghĩ): Hôm qua em để trên bàn mà ta.
anh (bối rối): Chắc... chắc con mèo ăn rồi đó em.
bé (ngạc nhiên): Mèo mà biết ăn bánh trung thu hả anh?
anh (ngượng): Thôi được rồi, anh ăn đó. Anh xin lỗi!
bé (khóc): Hu hu, cái bánh thập cẩm của em!
anh (lo lắng): Đừng khóc, mai anh mua cho em hai cái nha!
bé (vui): Thật hả anh? Hứa rồi đó nha!
"""

# Mỗi nhịp cận: khoảng cách máy THẬT ở giữa nhịp so với khoảng cách sổ ghi.
PROBE = ("(() => { const tl = Object.values(window.__timelines)[0], log = window.__set.closeLog || [];"
         " return log.map((s) => { tl.seek((s.t + s.end) / 2, false); window.__set.update(); return { ...s, real: window.__set.camera.distance }; }); })()")


@case('close97', parts=('words97',), uses=('camera', 'acting_check', 'script', 'mood'))
def close97(work, problems, part):
    path = os.path.join(work, 'words97.txt')
    open(path, 'w', encoding='utf-8').write(WORDS97)
    done = subprocess.run([sys.executable, os.path.join(HERE, 'script.py'), path], capture_output=True, text=True)
    if done.returncode != 0: problems.append('words97: the script does not build: ' + (done.stderr or done.stdout).strip()[-400:]); return
    folder = os.path.join(work, 'words97')
    acted = subprocess.run([sys.executable, os.path.join(HERE, 'acting_check.py'), folder], capture_output=True, text=True)
    if acted.returncode != 0: problems.append('words97: ' + ('\n'.join(line for line in acted.stdout.splitlines() if '✗' in line)[-900:] or acted.stderr.strip()[-900:]))
    rows = [line for line in acted.stdout.splitlines() if '✓' in line and ' close shot of ' in line]
    shots = page_eval(folder, PROBE)
    if not isinstance(shots, list): problems.append(f'words97: could not probe the scene — {shots}'); return
    # Ngượng, ngượng, khóc, lo lắng, ngạc nhiên: năm câu nét mặt mạnh — năm nhịp cận, cả năm được chấm. Đợt 103: câu khóc là góc cận thứ ba
    # liền nhau (ngạc nhiên, ngượng, khóc) — thành góc trung: bốn nhịp cận.
    if len(shots) < 4: problems.append(f'words97: {len(shots)} close beats logged, want 4 — {shots}')
    if len(rows) < len(shots): problems.append(f'words97: acting_check judged {len(rows)} close shots of {len(shots)}')
    for shot in shots:
        if 'final' not in shot: problems.append(f'words97: the close shot at {shot["t"]} s has no ratio after the last nudge — {shot}'); continue
        if abs(shot['real'] - shot['distance']) > 0.5: problems.append(f'words97: the close shot at {shot["t"]} s is logged at distance {shot["distance"]}, the camera is at {shot["real"]:.1f}')
        if shot['how'] == 'close' and shot['final'] >= 0.85: problems.append(f'words97: the close shot of {shot["subjects"]} at {shot["t"]} s is {shot["final"] * 100:.0f} % as wide as the full shot')
    if not any(s['how'] == 'close' and s['subjects'] == ['anh'] and s['t'] > 19 and s['final'] < 0.85 for s in shots):
        problems.append(f'words97: the boy\'s embarrassed / worried lines in front of the TV have no real close shot — {shots}')
