"""Wave 119: the thing the story is about is seen (a street demo, vertical: a girl lost her teddy bear, a man asks "Có phải con gấu nâu này không
bé?" — and there was no bear anywhere: no item for it, no way to hand one over).

runtime/parts.js `teddy119`: a teddy bear hand item `teddy` (held by one raised paw, hanging under the hand; `data-bag`, so `handOverBag` /
`takeBag` pass it with both hands without a jump, like the red envelope of wave 89). tools/scenelib/teddy119.py: ["giveTeddy", "@x"] →
handOverBag — the giver holds the bear IN VIEW from the start (they found it, they show it while they ask), the receiver has one put away,
takes it with both hands and keeps holding it. tools/script.py: "chú → bé: đưa gấu bông" (đưa / trả / tặng / cho … gấu bông / con gấu / thú
bông) and the character option "cầm gấu bông".

tools/scenelib/script_turns.py: an entry that opens with the inserted walk to a person ("steps closer to") and then works with them was one beat
— its medium shot had to hold where the other person stood at the start, as wide as the full shot, and `direct` fell back to framing ONE person:
the girl holding out her hands for the bear was half cut at the left edge. Vertical frame: the whole entry is a full two-shot. Landscape: the
walk is a full shot, the hand-over keeps its own beat, measured from the arrival.

Two parts: the street demo (vertical) — acting_check passes; the man shows the bear through his question; after the hand-over only the girl
has it, through her last line; through the walk and the hand-over both are wholly inside the frame. The same script in landscape — acting_check
passes and the hand-over is a medium two-shot."""
from .common import *


WORDS119 = """bối cảnh: đường phố
khung: {frame}
mẹ (mother) · bé (girl) · chú (owner_man)
bé (buồn): Mẹ ơi, con làm rơi mất con gấu bông rồi.
mẹ (lo lắng): Con làm rơi ở đâu? Mình đi tìm nha.
chú (vui): Có phải con gấu nâu này không bé?
bé (ngạc nhiên): Đúng rồi! Gấu của con đó chú!
chú → bé: đưa gấu bông
mẹ (cười): Cảm ơn anh nhiều lắm.
chú: Không có gì, lần sau giữ kỹ nha bé.
bé (vui): Dạ, con cảm ơn chú!
"""
PROBE = ("(() => { const set = window.__set, tl = Object.values(window.__timelines)[0], turns = window.__sceneTimings.turns, W = innerWidth;"
         " const at = (t) => { tl.seek(t, false); const out = {}; for (const p of set.actingProbe()) out[p.name] = { bear: (p.items || []).filter((i) => i.kind === 'bag').length }; for (const c of set.framing()) if (out[c.name]) out[c.name].cut = [c.edge, c.shown]; return out; };"
         " const span = (a, b, step) => { const o = []; for (let t = a + 0.1; t < b - 0.1; t += step) o.push([+t.toFixed(2), at(t)]); return o; };"
         " return { W, ask: span(...turns[2], 0.3), give: span(turns[4][0], turns[5][1], 0.2), last: span(...turns[turns.length - 1], 0.3),"
         " shots: set.shotLog.map((s) => ({ t: s.t, size: s.size, subjects: s.subjects, how: s.how })) }; })()")


def _build(work, part, frame, problems):
    path = os.path.join(work, f'{part}.txt')
    open(path, 'w', encoding='utf-8').write(WORDS119.format(frame=frame))
    done = subprocess.run([sys.executable, os.path.join(HERE, 'script.py'), path], capture_output=True, text=True)
    if done.returncode != 0: problems.append(f'{part}: the script does not build: ' + (done.stderr or done.stdout).strip()[-400:]); return None
    folder = os.path.join(work, part)
    acted = subprocess.run([sys.executable, os.path.join(HERE, 'acting_check.py'), folder], capture_output=True, text=True)
    if acted.returncode != 0: problems.append(f'{part}: ' + ('\n'.join(line for line in acted.stdout.splitlines() if '✗' in line)[-900:] or acted.stderr.strip()[-900:]))
    elif 'handOverBag' not in acted.stdout: problems.append(f'{part}: acting_check did not check the hand-over of the bear')
    got = page_eval(folder, PROBE)
    if not isinstance(got, dict) or not got.get('give'): problems.append(f'{part}: could not probe the scene — {str(got)[:300]}'); return None
    return got


@case('teddy119', parts=('teddy119', 'teddy119wide'), uses=('script', 'items', 'camera', 'acting_check'))
def teddy119(work, problems, part):
    got = _build(work, part, 'tiktok' if part == 'teddy119' else 'ngang', problems)
    if not got: return
    if part == 'teddy119wide':
        if not any(s['size'] == 'medium' and sorted(s['subjects']) == ['be', 'chu'] for s in got['shots']):
            problems.append(f'{part}: the hand-over in landscape is not a medium two-shot — shots {got["shots"]}')
        return
    shown = [m for t, m in got['ask'] if 'chu' in m]
    if not shown or sum(1 for m in shown if m['chu']['bear']) < 0.8 * len(shown): problems.append(f'{part}: the man does not show the bear while he asks — in view {sum(1 for m in shown if m["chu"]["bear"])} / {len(shown)} moments')
    last = [m for t, m in got['last'] if 'be' in m]
    if not last or any(not m['be']['bear'] for m in last): problems.append(f'{part}: the girl does not hold the bear through her last line')
    if any(m.get('chu', {}).get('bear') for t, m in got['last']): problems.append(f'{part}: the man still has a bear after giving it')
    for t, m in got['give']:
        for name in ('chu', 'be'):
            if name not in m: problems.append(f'{part}: at {t} s (the walk / hand-over) {name} is not in the shot'); return
            if m[name].get('cut'): problems.append(f'{part}: at {t} s (the walk / hand-over) {name} is cut by the {m[name]["cut"][0]} edge — {m[name]["cut"][1]:.0%} seen'); return
