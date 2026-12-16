"""Wave 110: the rest is the room (after the wave 109 demo — "Ủa, sao em ra nhanh vậy?" got its rest shot, but the speaker's own full shot was
nudged for the TV until his body was 4 px from the left edge; as his head moved while talking, the shock strokes of surprise (wave 106)
stuck out past the edge).

The rest beat (`rest103`, wave 109) in a vertical frame is now the full shot of everybody in the room, like the opening shot
(runtime/set3d.js, `how: 'rest109'`): the speaker sits away from the edges, and the listener's reaction is seen. The shock strokes are also
gathered towards the top of the head (±26…58° instead of ±34…78°), so they no longer stick out level with the sides of the head.

One part: the wave 104 demo script. During the surprised line, every 0.2 s: both people are in the frame, and nobody's head — with its
marks — is cut by the left / right edge (`set.actingProbe()` `headBox`)."""
from .common import *
from .w109 import WORDS109


PROBE = ("(() => { const tl = Object.values(window.__timelines)[0], turns = window.__sceneTimings.turns, a = turns[3][0], b = Math.min(turns[3][1], turns[4][0]), out = [];"
         " for (let t = a + 0.3; t < b - 0.1; t += 0.2) { tl.seek(t, false); out.push({ t: +t.toFixed(2), people: window.__set.actingProbe().filter((p) => p.person && p.headBox)"
         ".map((p) => ({ name: p.name, x0: p.headBox.x0, x1: p.headBox.x1 })) }); }"
         " return { W: document.querySelector('[data-set3d]').parentNode.clientWidth, shots: (window.__set.shotLog || []).map((s) => ({ t: s.t, how: s.how })), at: out }; })()")


@case('room110', parts=('room110',), uses=('camera', 'acting_check', 'script', 'mood'))
def room110(work, problems, part):
    path = os.path.join(work, f'{part}.txt')
    open(path, 'w', encoding='utf-8').write(WORDS109)
    done = subprocess.run([sys.executable, os.path.join(HERE, 'script.py'), path], capture_output=True, text=True)
    if done.returncode != 0: problems.append(f'{part}: the script does not build: ' + (done.stderr or done.stdout).strip()[-400:]); return
    folder = os.path.join(work, part)
    acted = subprocess.run([sys.executable, os.path.join(HERE, 'acting_check.py'), folder], capture_output=True, text=True)
    if acted.returncode != 0: problems.append(f'{part}: ' + ('\n'.join(line for line in acted.stdout.splitlines() if '✗' in line)[-900:] or acted.stderr.strip()[-900:]))
    got = page_eval(folder, PROBE)
    if not isinstance(got, dict) or not got.get('at'): problems.append(f'{part}: could not probe the scene — {str(got)[:300]}'); return
    if not any(s['how'] == 'rest109' for s in got['shots']): problems.append(f'{part}: no rest shot (rest109) logged — {got["shots"]}')
    W = got['W']
    for moment in got['at']:
        inside = [p for p in moment['people'] if p['x1'] > 0 and p['x0'] < W]
        if len(inside) < 2: problems.append(f'{part}: at {moment["t"]} s the rest shot does not show both people ({[p["name"] for p in inside]})'); break
        cut = [f'{p["name"]} ({p["x0"]:.0f}…{p["x1"]:.0f})' for p in inside if p['x0'] < -2 or p['x1'] > W + 2]
        if cut: problems.append(f'{part}: at {moment["t"]} s a head (with its marks) is cut by the frame edge — {", ".join(cut)}; frame {W} px'); break
