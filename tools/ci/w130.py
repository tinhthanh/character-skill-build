"""Wave 130: a skirt falls over the knees when kneeling (wave 128's park demo, vertical: the girl kneels twice to stroke the corgi, and her
skirt was a short flat band sticking out sideways at the hips — "a triangle plate" — with both legs bare below it).

Kneeling, the thighs point at the viewer (drawn at ~0.29 of their length), so the waist-to-hem quad that follows them collapsed into a band
just past the knees. runtime/rig-svg.js `_drawThighs`: kneeling, the hem goes on down the (shortened) shins to `KNEEL130.drop` of them and
flares `KNEEL130.spread` past the knees: the skirt falls over the knees almost to the floor. `along` also shortens the shin part as the
drawing does (1 − KNEEL_SHIN when kneeling). `actingProbe()` reports `kneels`.

One part: the park demo — acting_check passes; at every probed moment the girl kneels, the skirt's hem is at least 0.6 of the way down
her legs (top of the thighs → bottom of the shins)."""
from .common import *
from .w128 import PARK128

PROBE = ("(() => { try { const set = window.__set, tl = Object.values(window.__timelines)[0], out = [];"
         " const sk = document.querySelector('[id$=\"-skirt\"]'); if (!sk) return 'no skirt'; const pre = sk.id.slice(0, -6), cl = document.getElementById(pre + '-chanL'), cr = document.getElementById(pre + '-chanR');"
         " for (let t = 0.5; t < window.__sceneTimings.duration - 0.5; t += 0.5) { tl.seek(t, false); const p = set.actingProbe().find((a) => a.name === 'be'); if (!p || !p.kneels) continue;"
         "  const a = cl.getBoundingClientRect(), b = cr.getBoundingClientRect(), s = sk.getBoundingClientRect(), top = Math.min(a.top, b.top), bot = Math.max(a.bottom, b.bottom);"
         "  out.push([+t.toFixed(2), +((s.bottom - top) / (bot - top)).toFixed(3)]); }"
         " return out; } catch (e) { return String(e.stack); } })()")


@case('kneelskirt130', parts=('kneelskirt130',), uses=('script', 'pets', 'acting_check'))
def kneelskirt130(work, problems, part):
    path = os.path.join(work, f'{part}.txt')
    open(path, 'w', encoding='utf-8').write(PARK128)
    done = subprocess.run([sys.executable, os.path.join(HERE, 'script.py'), path], capture_output=True, text=True)
    if done.returncode != 0: problems.append(f'{part}: the script does not build: ' + (done.stderr or done.stdout).strip()[-400:]); return
    folder = os.path.join(work, part)
    acted = subprocess.run([sys.executable, os.path.join(HERE, 'acting_check.py'), folder], capture_output=True, text=True)
    if acted.returncode != 0: problems.append(f'{part}: ' + ('\n'.join(line for line in acted.stdout.splitlines() if '✗' in line)[-900:] or acted.stderr.strip()[-900:]))
    got = page_eval(folder, PROBE)
    if not isinstance(got, list) or len(got) < 6: problems.append(f'{part}: could not probe the kneeling girl — {str(got)[:300]}'); return
    for t, down in got:
        if down < 0.6: problems.append(f'{part}: at {t} s, kneeling, her skirt ends {down:.0%} of the way down her legs — want ≥ 60 % (a band at the hips)'); return
