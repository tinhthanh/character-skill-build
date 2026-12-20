"""Wave 116: a shot does not depend on the shot before it (found while trying a fix in wave 115 — moving the girl's close shot 360 units turned
the NEXT beat, grandpa's medium shot, into a full shot that acting_check failed).

runtime/set3d.js `frameOn` → `measure`: a person whose host is hidden (outside the frame of the camera of the moment — the previous shot) was
shown for measuring, but hidden again BEFORE their head, face, upper body and core were measured: those came out empty. The core medium
shot of grandpa then took his whole width with both arms (0.87 of the full shot instead of 0.44), so the framing of a beat depended on
whether its subject happened to be inside the previous shot. The host is now hidden again only after everything is measured.

One part: wave 114's park demo. In the page, grandpa is framed four ways (medium, core medium, close by the face, full) twice (through
`at` / `seek`, as `direct` does): with his host shown, and with it hidden after the seek (`display: none` — what `update` leaves on a person
outside the frame of the camera of that moment, i.e. of the previous shot). Each pair must be the same."""
from .common import *
from .w114 import WORDS114


PROBE = ("(() => { const set = window.__set, tl = Object.values(window.__timelines)[0], turns = window.__sceneTimings.turns, L = set.lastFrame;"
         " const rigs = [...(L.shots || []), ...(L.others || [])].map((m) => m.rig || (m.raw && m.raw.rig)).filter(Boolean);"
         " const ong = rigs.find((r) => r.host && (r.host.dataset.name || r.host.id) === 'ong'); if (!ong) return 'no grandpa rig';"
         " const [a, b] = turns[5], t = (a + b) / 2;"
         " const ways = { medium: ['medium', {}], core: ['medium', { core: true }], close: ['close', { face98: true }], full: ['full', {}] };"
         " const frame = (shown) => Object.fromEntries(Object.entries(ways).map(([k, [size, o]]) => { const v = set.frameOn([ong], size, { ...o, at: [t],"
         " seek: (time) => { tl.seek(time, false); set.update(); ong.host.style.display = shown ? '' : 'none'; } }); return [k, [v.x, v.distance]]; }));"
         " const seen = frame(true), away = frame(false); tl.seek(t, false); set.update();"
         " return { seen, away }; })()")


@case('alone116', parts=('alone116',), uses=('camera', 'script'))
def alone116(work, problems, part):
    path = os.path.join(work, f'{part}.txt')
    open(path, 'w', encoding='utf-8').write(WORDS114)
    done = subprocess.run([sys.executable, os.path.join(HERE, 'script.py'), path], capture_output=True, text=True)
    if done.returncode != 0: problems.append(f'{part}: the script does not build: ' + (done.stderr or done.stdout).strip()[-400:]); return
    got = page_eval(os.path.join(work, part), PROBE)
    if not isinstance(got, dict): problems.append(f'{part}: could not probe the framing — {str(got)[:300]}'); return
    for way, seen in got['seen'].items():
        away = got['away'][way]
        if abs(seen[0] - away[0]) > 1 or abs(seen[1] - away[1]) > 1:
            problems.append(f'{part}: the {way} shot of grandpa depends on where the camera was — x / distance {seen} when he was in view, {away} when he was not')
