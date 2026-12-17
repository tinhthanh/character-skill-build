"""Wave 111: the rest moves in (after the wave 110 demo — the rest shot of "Ủa, sao em ra nhanh vậy?" became the whole room with both
people: well framed, but the speaker's face was small, his round surprised mouth hard to read, and the shot stood still for four seconds).

runtime/set3d.js: through a rest beat (`how: 'rest109'`) the camera now moves in slowly towards the speaker — as close as it can while
everybody stays whole in the frame (head with its marks, body; 3 % margin) and no more furniture is cut. The log gets `push111` (the end
distance / the start distance).

One part: the wave 104 demo script. Through the surprised line the speaker's face grows by at least 12 %, both people stay inside the frame
(wave 110's check, every 0.2 s), and acting_check passes."""
from .common import *
from .w109 import WORDS109


PROBE = ("(() => { const tl = Object.values(window.__timelines)[0], turns = window.__sceneTimings.turns, a = turns[3][0], b = Math.min(turns[3][1], turns[4][0]), out = [];"
         " for (let t = a + 0.3; t < b - 0.1; t += 0.2) { tl.seek(t, false); out.push({ t: +t.toFixed(2), people: window.__set.actingProbe().filter((p) => p.person && p.headBox && p.face)"
         ".map((p) => ({ name: p.name, x0: Math.min(p.headBox.x0, p.body.x0), x1: Math.max(p.headBox.x1, p.body.x1), face: p.face.y1 - p.face.y0 })) }); }"
         " return { W: document.querySelector('[data-set3d]').parentNode.clientWidth, shots: (window.__set.shotLog || []).map((s) => ({ t: s.t, how: s.how, push: s.push111 })), at: out }; })()")
GROW111 = 1.12


@case('push111', parts=('push111',), uses=('camera', 'acting_check', 'script', 'mood'))
def push111(work, problems, part):
    path = os.path.join(work, f'{part}.txt')
    open(path, 'w', encoding='utf-8').write(WORDS109)
    done = subprocess.run([sys.executable, os.path.join(HERE, 'script.py'), path], capture_output=True, text=True)
    if done.returncode != 0: problems.append(f'{part}: the script does not build: ' + (done.stderr or done.stdout).strip()[-400:]); return
    folder = os.path.join(work, part)
    acted = subprocess.run([sys.executable, os.path.join(HERE, 'acting_check.py'), folder], capture_output=True, text=True)
    if acted.returncode != 0: problems.append(f'{part}: ' + ('\n'.join(line for line in acted.stdout.splitlines() if '✗' in line)[-900:] or acted.stderr.strip()[-900:]))
    got = page_eval(folder, PROBE)
    if not isinstance(got, dict) or len(got.get('at') or []) < 5: problems.append(f'{part}: could not probe the scene — {str(got)[:300]}'); return
    rest = [s for s in got['shots'] if s['how'] == 'rest109']
    if not rest or not rest[0].get('push'): problems.append(f'{part}: the rest shot does not move in — {got["shots"]}')
    W = got['W']
    face = lambda moment: next((p['face'] for p in moment['people'] if p['name'] == 'anh'), None)
    first, last = face(got['at'][0]), face(got['at'][-1])
    if not first or not last or last < first * GROW111: problems.append(f'{part}: the speaker\'s face does not grow through the rest shot ({first} → {last} px, want ×{GROW111})')
    for moment in got['at']:
        inside = [p for p in moment['people'] if p['x1'] > 0 and p['x0'] < W]
        cut = [f'{p["name"]} ({p["x0"]:.0f}…{p["x1"]:.0f})' for p in inside if p['x0'] < -2 or p['x1'] > W + 2]
        if len(inside) < 2 or cut: problems.append(f'{part}: at {moment["t"]} s the moving rest shot loses someone — in frame {[p["name"] for p in inside]}' + (f', cut {", ".join(cut)}' if cut else '')); break
