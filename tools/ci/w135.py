"""Wave 135: when no medium shot clears a person beside the subjects, a full shot takes everyone in (a country-yard demo, vertical: the
granny sits on the bamboo bed, her granddaughter picks up the cat and strokes it right in front of her — both medium shots of girl and cat
cut the granny in half at the right edge, and the lifted cat was cut at the bottom: acting_check "ba 54 % (right edge)", "ba 50 %", "least
36 % of meo in the frame").

runtime/set3d.js `direct`, rule `others114`: no move / widening of the medium shot cleared her, and wave 131's medium shot of subjects + the
person cut (`with131`) still cut the girl's head at the edge. Then a FULL shot of subjects + the people cut is tried (`wide135` in the rule
log); when it clears everyone, the beat becomes that full shot (`how` "others135", accepted by tools/acting_check.py like "others131").
Only for medium beats: a close-up of the speaker keeps its close shot.

One part: the demo — acting_check passes but for two known, separate faults (the hug with the seated granny, the stretch while carrying the
cat); through the girl-and-cat shots the granny's head is wholly in the frame or wholly out of it."""
from .common import *

YARD135 = """bối cảnh: sân nhà · ánh sáng: chiều · khung: dọc
bà (granny, trên chõng) · bé (girl) · mèo (cat)
bé (vui): Bà ơi, con về rồi nè!
bà (cười): Cháu bà về đó hả, lại đây với bà.
bé → bà: ôm
mèo: [vẫy đuôi]
bé → mèo: bế
bà (cười): Con mèo nhớ cháu lắm đó.
bé → mèo: vuốt ve
bé: [vươn vai]
bà → bé: xoa đầu
"""

KNOWN = ('be hug ba', 'be yawnStretch')          # open faults of their own — not this wave's

PROBE = ("(() => { try { const set = window.__set, tl = Object.values(window.__timelines)[0], W = innerWidth, out = [];"
         " const shots = set.shotLog.filter((x) => x.subjects.join() === 'be,meo'); if (!shots.length) return { none: set.shotLog.map((x) => x.subjects.join()) };"
         " for (const s of shots) for (let t = s.t + 0.3; t < s.end - 0.2; t += 0.3) { tl.seek(t, false); const p = set.actingProbe().find((a) => a.name === 'ba');"
         "  if (p && p.headBox) out.push([+t.toFixed(2), p.headBox.x0, p.headBox.x1, s.how]); }"
         " return { W, out }; } catch (e) { return String(e.stack); } })()")


@case('yard135', parts=('yard135',), uses=('camera', 'script', 'pets', 'acting_check'))
def yard135(work, problems, part):
    path = os.path.join(work, f'{part}.txt')
    open(path, 'w', encoding='utf-8').write(YARD135)
    done = subprocess.run([sys.executable, os.path.join(HERE, 'script.py'), path], capture_output=True, text=True)
    if done.returncode != 0: problems.append(f'{part}: the script does not build: ' + (done.stderr or done.stdout).strip()[-400:]); return
    folder = os.path.join(work, part)
    acted = subprocess.run([sys.executable, os.path.join(HERE, 'acting_check.py'), folder], capture_output=True, text=True)
    bad = [line for line in acted.stdout.splitlines() if '✗' in line and not any(k in line for k in KNOWN)]
    if bad or 'acting_check:' not in acted.stdout: problems.append(f'{part}: ' + ('\n'.join(bad)[-900:] or acted.stderr.strip()[-900:]))
    got = page_eval(folder, PROBE)
    if not isinstance(got, dict) or not got.get('out'): problems.append(f'{part}: could not probe the girl-and-cat shots — {str(got)[:300]}'); return
    W = got['W']
    for t, x0, x1, how in got['out']:
        whole_in, whole_out = x0 >= -2 and x1 <= W + 2, x1 <= 2 or x0 >= W - 2
        if not (whole_in or whole_out): problems.append(f'{part}: at {t} s the granny\'s head is cut by the frame edge ({x0:.0f}…{x1:.0f} in {W}) — shot "{how}"'); return
