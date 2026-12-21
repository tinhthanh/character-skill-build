"""Wave 131: a person standing right beside the subjects is taken in whole, not cut in half (a clinic demo, vertical: the vet examines the cat
on the table, then the owner comes over to stroke it — the medium shot of owner and cat cut the vet in half at the left edge through the
whole stroke, and acting_check failed: "bac_si 55 % (left edge)").

runtime/set3d.js `direct`, rule `others114`: after the last nudge, a medium shot that leaves another person part-way in the frame is moved and
widened (up to ×1.12) until they are wholly out or wholly in. The vet stands right at the cat (she just examined it): pushing her out cuts the
cat, taking her in whole needs more than ×1.12. Now, when no move clears it, the shot is framed on the subjects AND the people cut
(`with131` in the rule log); when that is as wide as the full shot (≥ `MEDIUM_WIDE`), the beat becomes that full shot (`how` "others131",
accepted by tools/acting_check.py).

One part: the clinic demo — acting_check passes; through the owner's stroke the vet's head is wholly in the frame or wholly out of it."""
from .common import *

CLINIC131 = """bối cảnh: phòng khám · khung: tiktok
bác sĩ (vet) · chị (owner_woman) · mèo (calico, trên bàn)
chị (lo lắng): Bác sĩ ơi, mấy hôm nay bé Mun bỏ ăn.
bác sĩ (cười): Chị đừng lo, để tôi khám cho bé.
bác sĩ → mèo: khám
bác sĩ → mèo: lau tai
mèo: [vẫy đuôi]
bác sĩ: Mắt bé hơi đỏ, tôi nhỏ thuốc nhé.
bác sĩ → mèo: nhỏ mắt
chị (vui): May quá, cảm ơn bác sĩ nhiều!
chị → mèo: vuốt ve
"""

PROBE = ("(() => { try { const set = window.__set, tl = Object.values(window.__timelines)[0], W = innerWidth, out = [];"
         " const s = set.shotLog.find((x) => x.subjects.join() === 'chi,meo'); if (!s) return { none: set.shotLog.map((x) => x.subjects.join()) };"
         " for (let t = s.t + 0.3; t < s.end - 0.4; t += 0.4) { tl.seek(t, false); const p = set.actingProbe().find((a) => a.name === 'bac_si');"
         "  if (p && p.headBox) out.push([+t.toFixed(2), p.headBox.x0, p.headBox.x1]); }"
         " return { W, how: s.how, out }; } catch (e) { return String(e.stack); } })()")


@case('beside131', parts=('beside131',), uses=('camera', 'script', 'pets', 'acting_check'))
def beside131(work, problems, part):
    path = os.path.join(work, f'{part}.txt')
    open(path, 'w', encoding='utf-8').write(CLINIC131)
    done = subprocess.run([sys.executable, os.path.join(HERE, 'script.py'), path], capture_output=True, text=True)
    if done.returncode != 0: problems.append(f'{part}: the script does not build: ' + (done.stderr or done.stdout).strip()[-400:]); return
    folder = os.path.join(work, part)
    acted = subprocess.run([sys.executable, os.path.join(HERE, 'acting_check.py'), folder], capture_output=True, text=True)
    if acted.returncode != 0: problems.append(f'{part}: ' + ('\n'.join(line for line in acted.stdout.splitlines() if '✗' in line)[-900:] or acted.stderr.strip()[-900:]))
    got = page_eval(folder, PROBE)
    if not isinstance(got, dict) or not got.get('out'): problems.append(f'{part}: could not probe the stroke shot — {str(got)[:300]}'); return
    W = got['W']
    for t, x0, x1 in got['out']:
        whole_in, whole_out = x0 >= -2 and x1 <= W + 2, x1 <= 2 or x0 >= W - 2
        if not (whole_in or whole_out): problems.append(f'{part}: at {t} s the vet\'s head is cut by the frame edge ({x0:.0f}…{x1:.0f} in {W}) — shot "{got["how"]}"'); return
