"""Wave 113: a close shot keeps the face's mark (after a night demo for wave 112 — "Ủa, thiệt hả? Để anh ra xem thử!" said surprised, framed
close: the shock strokes around the top of the head (wave 106) were cut by both edges of the frame, up to 86 px past the left edge).

runtime/set3d.js `frameOn`: the measure of a person now includes the marks layer on the face (`data-face72`: shock strokes, anger vein,
fear lines… — the floating hearts stay out, as in wave 101), and a close or medium region of one person is widened to hold it (4 % pad
each side, 3 % of the body above). A face without marks is framed as before.

One part, at night in the living room, vertical: the surprised line (close) — every 0.4 s the shock strokes are inside the frame; the
scared close before it still shows the girl's face big; acting_check passes."""
from .common import *


WORDS113 = """bối cảnh: phòng khách
khung: tiktok
ánh sáng: tối
bé (girl) · anh (boy)
bé (sợ hãi): Anh ơi, ngoài cửa sổ có tiếng gì kìa!
anh: Chắc là con mèo nhà bên thôi, em đừng sợ.
bé (lo lắng): Nhưng mà em nghe tiếng bước chân mà.
anh (ngạc nhiên): Ủa, thiệt hả? Để anh ra xem thử!
"""
PROBE = ("(() => { const tl = Object.values(window.__timelines)[0], turns = window.__sceneTimings.turns, out = [];"
         " const strokes = () => { for (const e of document.querySelectorAll('[data-shock106]')) { const L = e.closest('[data-face72]'); if (e.style.display === 'none' || !L || L.style.display === 'none') continue;"
         " const r = e.getBoundingClientRect(); if (r.width > 0) return [r.left, r.right, r.top]; } return null; };"
         " const [a, b] = turns[3]; for (let t = a + 0.4; t < b - 0.1; t += 0.4) { tl.seek(t, false); out.push({ t: +t.toFixed(2), strokes: strokes() }); }"
         " const [c, d] = turns[0]; tl.seek((c + d) / 2, false); const girl = window.__set.actingProbe().find((p) => p.name === 'be');"
         " return { W: innerWidth, at: out, girlFace: girl && girl.face ? girl.face.x1 - girl.face.x0 : null }; })()")


@case('marks113', parts=('marks113',), uses=('camera', 'acting_check', 'script', 'mood'))
def marks113(work, problems, part):
    path = os.path.join(work, f'{part}.txt')
    open(path, 'w', encoding='utf-8').write(WORDS113)
    done = subprocess.run([sys.executable, os.path.join(HERE, 'script.py'), path], capture_output=True, text=True)
    if done.returncode != 0: problems.append(f'{part}: the script does not build: ' + (done.stderr or done.stdout).strip()[-400:]); return
    folder = os.path.join(work, part)
    acted = subprocess.run([sys.executable, os.path.join(HERE, 'acting_check.py'), folder], capture_output=True, text=True)
    if acted.returncode != 0: problems.append(f'{part}: ' + ('\n'.join(line for line in acted.stdout.splitlines() if '✗' in line)[-900:] or acted.stderr.strip()[-900:]))
    got = page_eval(folder, PROBE)
    if not isinstance(got, dict) or len(got.get('at') or []) < 4: problems.append(f'{part}: could not probe the scene — {str(got)[:300]}'); return
    W = got['W']
    shown = [m for m in got['at'] if m['strokes']]
    if len(shown) < len(got['at']) - 1: problems.append(f'{part}: the shock strokes are missing through the surprised line ({len(shown)} of {len(got["at"])} moments)')
    cut = [f'{m["t"]} s ({m["strokes"][0]:.0f}…{m["strokes"][1]:.0f}, top {m["strokes"][2]:.0f})' for m in shown if m['strokes'][0] < -2 or m['strokes'][1] > W + 2 or m['strokes'][2] < -2]
    if cut: problems.append(f'{part}: the close shot cuts the shock strokes at the frame edge — {"; ".join(cut[:4])}; frame {W} px')
    if not got.get('girlFace') or got['girlFace'] < 0.6 * W: problems.append(f'{part}: the scared close shot of the girl lost its size — face {got.get("girlFace")} px wide of {W}')
