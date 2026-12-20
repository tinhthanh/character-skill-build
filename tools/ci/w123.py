"""Wave 123: a teddy bear given back is hugged (wave 119's street demo, vertical: the girl gets her lost bear back and says "Dạ, con cảm ơn
chú!" with the bear hanging from one hand by its raised paw at her hip, over her skirt — the way a medicine bag is carried).

runtime/person/pairs.js `takeBag`: when the item received is a teddy bear (`data-teddy119`) the taker HUGS it — channel `hug123` (0…1),
kept through the actions that follow (`KEEP`); `handOverBag` lets go of a hug before giving. runtime/rig-svg.js: while hugging, the holding
arm brings the bear up to the middle of the chest and the other arm goes across under it, drawn over the bear (`RigSVG.HUG123`); the
gestures of speech give way to the hug. The bear is lifted in the hand so the hand holds it round the belly, and its raised paw
(`data-paw123`) is hidden. `actingProbe()` reports `hug`.

Two parts: the street demo, vertical and landscape — through the girl's last line she hugs the bear (`hug` ≥ 0.9) and its middle is at her
chest (in the upper 40 % between the bottom of her head and the bottom of her drawn body); the man, who shows the bear while he asks, does
not hug it."""
from .common import *
from .w119 import WORDS119

PROBE = ("(() => { const set = window.__set, tl = Object.values(window.__timelines)[0], turns = window.__sceneTimings.turns, out = [], man = [];"
         " const [a, b] = turns[turns.length - 1]; for (let t = a + 0.2; t < b - 0.1; t += 0.3) { tl.seek(t, false); const g = set.actingProbe().find((p) => p.name === 'be');"
         " const it = g && (g.items || []).find((i) => i.kind === 'bag'); out.push([+t.toFixed(2), g ? g.hug : null, g && g.headBox ? g.headBox.y1 : null, g && g.core ? g.core.y1 : null, it ? (it.box.y0 + it.box.y1) / 2 : null]); }"
         " for (let t = turns[2][0] + 0.2; t < turns[2][1] - 0.1; t += 0.5) { tl.seek(t, false); const c = set.actingProbe().find((p) => p.name === 'chu'); if (c) man.push([+t.toFixed(2), c.hug]); }"
         " return { out, man }; })()")


@case('hug123', parts=('hug123', 'hug123wide'), uses=('script', 'items', 'takeBag'))
def hug123(work, problems, part):
    path = os.path.join(work, f'{part}.txt')
    open(path, 'w', encoding='utf-8').write(WORDS119.format(frame='tiktok' if part == 'hug123' else 'ngang'))
    done = subprocess.run([sys.executable, os.path.join(HERE, 'script.py'), path], capture_output=True, text=True)
    if done.returncode != 0: problems.append(f'{part}: the script does not build: ' + (done.stderr or done.stdout).strip()[-400:]); return
    got = page_eval(os.path.join(work, part), PROBE)
    if not isinstance(got, dict) or len(got.get('out') or []) < 5: problems.append(f'{part}: could not probe the scene — {str(got)[:300]}'); return
    for t, hug, head, body, bear in got['out']:
        if bear is None: problems.append(f'{part}: at {t} s, in her last line, the girl holds no bear in view'); return
        if not hug or hug < 0.9: problems.append(f'{part}: at {t} s, in her last line, the girl does not hug the bear (hug {hug})'); return
        if head is None or body is None or body <= head: continue
        at = (bear - head) / (body - head)
        if at > 0.4: problems.append(f'{part}: at {t} s the bear hangs at {at:.0%} of the way from the girl\'s chin to her feet — not at her chest'); return
    if any(h for t, h in got['man']): problems.append(f'{part}: the man hugs the bear while he asks — he should show it: {got["man"]}')
