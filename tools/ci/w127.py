"""Wave 127: a close shot of a seated person takes the head and chest (wave 125's living-room demo, vertical: the close shot of the grandmother
on the sofa — "Ngày nào bà cũng cho nó ăn ba bữa mà." — was pressed against the top of her face: her head filled the frame, her hair went
out at the left edge, and the upper half of the frame was wall).

runtime/set3d.js `frameOn`: the bottom of a close shot was 0.62 of the person's height above their feet. A seated person is shorter while the
head stays the same, so 0.62 fell in the middle of the face (the region's bottom 259 above the chin at 211). For a seated person it is now
taken from the head: 0.45 of the head height below the chin (`CLOSE127`) — standing people are framed as before.

One part: the living-room demo — acting_check passes; through the grandmother's close shot her whole head is in the frame, and the shot is
wider than 0.35 of the full shot."""
from .common import *
from .w125 import HOME125

PROBE = ("(() => { const set = window.__set, tl = Object.values(window.__timelines)[0], W = innerWidth, H = innerHeight, out = [];"
         " const c = set.closeLog.find((s) => s.subjects.join() === 'ba'); if (!c) return { none: set.closeLog };"
         " for (let t = c.t + 0.3; t < c.end - 0.4; t += 0.5) { tl.seek(t, false); const p = set.actingProbe().find((a) => a.name === 'ba'); if (p && p.headBox) out.push([+t.toFixed(2), p.headBox.x0, p.headBox.x1, p.headBox.y0, p.headBox.y1]); }"
         " return { W, H, ratio: c.ratio, out }; })()")


@case('seatclose127', parts=('seatclose127',), uses=('camera', 'script', 'seated', 'acting_check'))
def seatclose127(work, problems, part):
    path = os.path.join(work, f'{part}.txt')
    open(path, 'w', encoding='utf-8').write(HOME125)
    done = subprocess.run([sys.executable, os.path.join(HERE, 'script.py'), path], capture_output=True, text=True)
    if done.returncode != 0: problems.append(f'{part}: the script does not build: ' + (done.stderr or done.stdout).strip()[-400:]); return
    folder = os.path.join(work, part)
    acted = subprocess.run([sys.executable, os.path.join(HERE, 'acting_check.py'), folder], capture_output=True, text=True)
    if acted.returncode != 0: problems.append(f'{part}: ' + ('\n'.join(line for line in acted.stdout.splitlines() if '✗' in line)[-900:] or acted.stderr.strip()[-900:]))
    got = page_eval(folder, PROBE)
    if not isinstance(got, dict) or not got.get('out'): problems.append(f'{part}: could not probe the grandmother\'s close shot — {str(got)[:300]}'); return
    W, H = got['W'], got['H']
    if got['ratio'] < 0.35: problems.append(f'{part}: the close shot is {got["ratio"]:.0%} of the full shot — pressed against the face')
    for t, x0, x1, y0, y1 in got['out']:
        if x0 < -2 or x1 > W + 2 or y0 < -2 or y1 > H + 2: problems.append(f'{part}: at {t} s her head is cut by the frame ({x0:.0f}…{x1:.0f} × {y0:.0f}…{y1:.0f} in {W}×{H})'); return
