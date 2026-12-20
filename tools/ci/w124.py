"""Wave 124: the bear is held up to be seen (wave 119's street demo, vertical: the man asks "Có phải con gấu nâu này không bé?" with the bear
hanging at his hip, half out of the shot — the thing he asks about is the last thing in the frame).

runtime/index.js `createCharacter(…, { shows: true })` and channel `show124` (kept through actions, like `hug123`): the holding arm raises
the forearm and the bear hangs at shoulder height on the outer side (`RigSVG.SHOW124`) — the side of the person who will receive it, as
tools/scenelib/cast.py puts the item in that hand. `handOverBag` lowers it to give. tools/scenelib: character key "shows" (true / false;
needs an item held in view), and teddy119.py sets it for whoever gives a teddy bear ("shows": false keeps it down).

One part: the street demo — through the man's question the bear is wholly in the frame and its middle is in the upper 45 % between the bottom
of his head and the bottom of his drawn body; the scene still passes acting_check (the hand-over checks); a scene file with "shows": true
and nothing held stops with a clear message."""
from .common import *
from .w119 import WORDS119

PROBE = ("(() => { const set = window.__set, tl = Object.values(window.__timelines)[0], turns = window.__sceneTimings.turns, W = innerWidth, out = [];"
         " const [a, b] = turns[2]; for (let t = a + 0.2; t < b - 0.4; t += 0.3) { tl.seek(t, false); const c = set.actingProbe().find((p) => p.name === 'chu');"
         " const it = c && (c.items || []).find((i) => i.kind === 'bag'); out.push([+t.toFixed(2), c && c.headBox ? c.headBox.y1 : null, c && c.core ? c.core.y1 : null, it ? [it.box.x0, it.box.x1, (it.box.y0 + it.box.y1) / 2] : null]); }"
         " return { W, out }; })()")


@case('show124', parts=('show124',), uses=('script', 'items', 'takeBag', 'acting_check'))
def show124(work, problems, part):
    path = os.path.join(work, f'{part}.txt')
    open(path, 'w', encoding='utf-8').write(WORDS119.format(frame='tiktok'))
    done = subprocess.run([sys.executable, os.path.join(HERE, 'script.py'), path], capture_output=True, text=True)
    if done.returncode != 0: problems.append(f'{part}: the script does not build: ' + (done.stderr or done.stdout).strip()[-400:]); return
    folder = os.path.join(work, part)
    acted = subprocess.run([sys.executable, os.path.join(HERE, 'acting_check.py'), folder], capture_output=True, text=True)
    if acted.returncode != 0: problems.append(f'{part}: ' + ('\n'.join(line for line in acted.stdout.splitlines() if '✗' in line)[-900:] or acted.stderr.strip()[-900:]))
    got = page_eval(folder, PROBE)
    if not isinstance(got, dict) or len(got.get('out') or []) < 5: problems.append(f'{part}: could not probe the scene — {str(got)[:300]}'); return
    W = got['W']
    for t, head, body, bear in got['out']:
        if bear is None: problems.append(f'{part}: at {t} s, in his question, the man holds no bear in view'); return
        if bear[0] < 0 or bear[1] > W: problems.append(f'{part}: at {t} s, in his question, the bear is cut by the frame edge ({bear[0]:.0f}…{bear[1]:.0f} of {W})'); return
        if head is None or body is None or body <= head: continue
        at = (bear[2] - head) / (body - head)
        if at > 0.45: problems.append(f'{part}: at {t} s the bear hangs at {at:.0%} of the way from the man\'s chin to his waist — not held up to be seen'); return
    path = os.path.join(os.path.dirname(STAGE), f'_check_{scratch(part)}.json')
    try:
        json.dump({'id': 'show124bad', 'camera': 'auto', 'characters': [{'name': 'chu', 'id': 'owner_man', 'x': 300, 'shows': True}], 'script': [{'who': 'chu', 'say': 'Chào bé.'}]}, open(path, 'w', encoding='utf-8'), ensure_ascii=False)
        done = build(path, os.path.join(work, 'show124bad'))
    finally:
        if os.path.exists(path): os.remove(path)
    if done.returncode == 0 or '"shows"' not in done.stderr or 'Traceback' in done.stderr: problems.append(f'{part}: "shows": true with nothing held — want a clear stop: {done.stderr.strip()[-300:]}')
