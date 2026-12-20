"""Wave 117: no lamp post grows out of a head (wave 114's park demo, vertical: in the girl's close shots and the closing shot the park's lamp
post stood right behind her, its pole rising from the top of her head — the classic "pole growing out of the head". Wave 115 found no camera
move that clears it).

runtime/set3d.js `cheat117` (the last pass of `direct`): between two cuts, a THIN, TALL prop standing behind a person whose pole rises from
the top of their head on screen is moved sideways for that stretch — a film crew "cheats" set dressing between shots, the cut hides the
move. The smallest move that clears every head through the stretch and cuts no more furniture at the frame edge (the opening shot too —
the post stood behind the girl there as well). The prop's lamp (light position, glow, pool on the ground) moves with it. `set.cheatLog`: [{ t0, t1, name, merged, dx }].

One part: the park demo. Every 0.2 s from the first line, the lamp's drawn shape (measured here, in the page) never touches a head from
behind while rising above it; the post was moved at least once (`cheatLog`); acting_check passes."""
from .common import *
from .w114 import WORDS114


PROBE = ("(() => { const set = window.__set, tl = Object.values(window.__timelines)[0], turns = window.__sceneTimings.turns, view = document.getElementById('view');"
         " const svg = document.querySelector('svg[data-prop=\"lamp\"]'); if (!svg) return 'no lamp';"
         " const host = svg.closest('[data-set3d]'), out = [];"
         " for (let t = turns[0][0] + 0.1; t < tl.duration() - 0.05; t += 0.2) { tl.seek(t, false); const people = set.actingProbe();"
         " const box = view.getBoundingClientRect(), sx = view.clientWidth / box.width, sy = view.clientHeight / box.height;"
         " let lamp = null; if (host && host.style.display !== 'none') { const rs = [...svg.querySelectorAll('path,rect,circle,ellipse,line,polygon')].map((e) => e.getBoundingClientRect()).filter((r) => r.width || r.height);"
         " if (rs.length) lamp = { x0: (Math.min(...rs.map((r) => r.left)) - box.left) * sx, x1: (Math.max(...rs.map((r) => r.right)) - box.left) * sx, y0: (Math.min(...rs.map((r) => r.top)) - box.top) * sy, y1: (Math.max(...rs.map((r) => r.bottom)) - box.top) * sy }; }"
         " out.push({ t: +t.toFixed(2), lamp, heads: people.filter((p) => p.person && p.headBox).map((p) => ({ name: p.name, h: p.headBox })) }); }"
         " return { W: view.clientWidth, at: out, cheat: set.cheatLog || [] }; })()")


@case('pole117', parts=('pole117',), uses=('camera', 'acting_check', 'script'))
def pole117(work, problems, part):
    path = os.path.join(work, f'{part}.txt')
    open(path, 'w', encoding='utf-8').write(WORDS114)
    done = subprocess.run([sys.executable, os.path.join(HERE, 'script.py'), path], capture_output=True, text=True)
    if done.returncode != 0: problems.append(f'{part}: the script does not build: ' + (done.stderr or done.stdout).strip()[-400:]); return
    folder = os.path.join(work, part)
    acted = subprocess.run([sys.executable, os.path.join(HERE, 'acting_check.py'), folder], capture_output=True, text=True)
    if acted.returncode != 0: problems.append(f'{part}: ' + ('\n'.join(line for line in acted.stdout.splitlines() if '✗' in line)[-900:] or acted.stderr.strip()[-900:]))
    got = page_eval(folder, PROBE)
    if not isinstance(got, dict) or len(got.get('at') or []) < 50: problems.append(f'{part}: could not probe the scene — {str(got)[:300]}'); return
    if not any(c.get('dx') for c in got['cheat']): problems.append(f'{part}: the lamp post was never moved (cheatLog {got["cheat"]})')
    W = got['W']
    for m in got['at']:
        p = m['lamp']
        if not p or p['x1'] < 0 or p['x0'] > W: continue
        for hd in m['heads']:
            h = hd['h']; hw, hh = h['x1'] - h['x0'], h['y1'] - h['y0']
            if hw <= 0 or h['x1'] < 0 or h['x0'] > W: continue
            if p['x1'] > h['x0'] - 0.1 * hw and p['x0'] < h['x1'] + 0.1 * hw and p['y0'] < h['y0'] and p['y1'] > h['y0'] + 0.2 * hh:
                problems.append(f'{part}: at {m["t"]} s the lamp post grows out of {hd["name"]}\'s head — lamp x {p["x0"]:.0f}…{p["x1"]:.0f}, head x {h["x0"]:.0f}…{h["x1"]:.0f}'); return
