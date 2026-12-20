"""Wave 118: worry looks worried (wave 114's park demo: the girl's worried line "Con sợ diều rơi xuống cây mất ông ơi." read unimpressed /
sulky — her brows were simply raised and tilted 8°, the same as when she was surprised).

runtime/rig-svg.js: a brow channel `nhau118` (0…1) tilts the INNER ends of both brows up by up to 16° more, pulls them together and lifts
them less — `may` alone raises and tilts 8°, so worried (0.95), sad (0.75) and surprised (1) drew the same round raised brows.
runtime/person/face72.js: worried gets `nhau118` 1 and the sweat drop (`moHoi` 0.8); sad 0.7; crying 0.8. speech.js `_tone` keeps
`nhau118` through a line, like the other marks. `face72Probe().knit`.

One part: the park demo. Through the worried line the girl's left brow is drawn rotated at least 20° (inner end up) and the sweat drop
shows; through her surprised line the brow is rotated as before (8°, no knit)."""
from .common import *
from .w114 import WORDS114


PROBE = ("(() => { const set = window.__set, tl = Object.values(window.__timelines)[0], turns = window.__sceneTimings.turns, L = set.lastFrame;"
         " const rig = [...(L.shots || []), ...(L.others || [])].map((m) => m.rig).find((r) => r && r.host && (r.host.dataset.name || r.host.id) === 'be'); if (!rig) return 'no girl rig';"
         " const line = (i) => { const [a, b] = turns[i], rot = [], sweat = []; for (let t = a + 0.3; t < b - 0.2; t += 0.2) { tl.seek(t, false); set.update();"
         " const m = /rotate\\(([-\\d.e]+)\\)/.exec(rig.el.mayL.getAttribute('transform') || ''); rot.push(m ? -parseFloat(m[1]) : null); sweat.push(+rig.el.moHoi.getAttribute('opacity')); }"
         " const med = (v) => v.filter((x) => x !== null).sort((x, y) => x - y)[v.length >> 1]; return { tilt: med(rot), sweat: med(sweat) }; };"
         " return { worried: line(4), surprised: line(2) }; })()")


@case('knit118', parts=('knit118',), uses=('mood', 'speech', 'script'))
def knit118(work, problems, part):
    path = os.path.join(work, f'{part}.txt')
    open(path, 'w', encoding='utf-8').write(WORDS114)
    done = subprocess.run([sys.executable, os.path.join(HERE, 'script.py'), path], capture_output=True, text=True)
    if done.returncode != 0: problems.append(f'{part}: the script does not build: ' + (done.stderr or done.stdout).strip()[-400:]); return
    got = page_eval(os.path.join(work, part), PROBE)
    if not isinstance(got, dict) or not all(isinstance(got.get(k), dict) and got[k].get('tilt') is not None for k in ('worried', 'surprised')): problems.append(f'{part}: could not probe the brows — {str(got)[:300]}'); return
    w, s = got['worried'], got['surprised']
    if w['tilt'] < 20: problems.append(f'{part}: the worried girl\'s brows are not knitted — inner end up {w["tilt"]:.1f}° at the median (want ≥ 20°)')
    if w['sweat'] < 0.5: problems.append(f'{part}: no sweat drop on the worried girl — opacity {w["sweat"]} at the median')
    if not (6 <= s['tilt'] <= 10): problems.append(f'{part}: the surprised girl\'s brows changed — tilt {s["tilt"]:.1f}° at the median (was 8°)')
