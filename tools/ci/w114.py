"""Wave 114: nobody peeks in at the edge (a park demo, vertical — the last line, grandpa's "Không sao đâu, có ông ở đây mà.", was a medium
shot of him with 18 % of the girl's head at the left edge for the whole line. `frameOn` had pushed her out; the last nudge for furniture
(the lamp post, the bench) pulled her back in, and nothing looked at people again. acting_check did not see it either: it checks people
at the moments of actions, and a plain line has none).

runtime/set3d.js `direct`: after the last nudge, every close / medium beat is measured through the whole beat (every 0.4 s) for other
people at the frame edge — each must be either wholly out or wholly in (body and head; a person pushed "in enough" for acting_check's
20…80 % rule could still have a slice of head cut). If someone is cut, the camera is moved / moved in or out (as `clear90`) until nobody
is, the subjects stay whole and no more furniture is cut (`ruleLog` `others114`).

One part: the park demo. Through the last line, every 0.2 s, the girl is wholly out of the frame or wholly in it; acting_check passes."""
from .common import *


WORDS114 = """bối cảnh: công viên
khung: tiktok
bé (girl) · ông (grandpa)
bé (vui): Ông ơi, ông xem con diều của con bay cao chưa nè!
ông (cười): Ha ha, cao lắm rồi, con giỏi quá!
bé (ngạc nhiên): Ủa, sao dây diều tự nhiên chùng xuống vậy ông?
ông (suy nghĩ): Chắc là gió yếu rồi, con chạy thêm một chút đi.
bé (lo lắng): Con sợ diều rơi xuống cây mất ông ơi.
ông: Không sao đâu, có ông ở đây mà.
"""
PROBE = ("(() => { const tl = Object.values(window.__timelines)[0], turns = window.__sceneTimings.turns, [a, b] = turns[5], out = [];"
         " for (let t = a + 0.2; t < b - 0.1; t += 0.2) { tl.seek(t, false); const g = window.__set.actingProbe().find((p) => p.name === 'be');"
         " out.push({ t: +t.toFixed(2), body: g && g.body ? [g.body.x0, g.body.x1] : null, head: g && g.headBox ? [g.headBox.x0, g.headBox.x1] : null }); }"
         " return { W: innerWidth, at: out }; })()")


@case('others114', parts=('others114',), uses=('camera', 'acting_check', 'script'))
def others114(work, problems, part):
    path = os.path.join(work, f'{part}.txt')
    open(path, 'w', encoding='utf-8').write(WORDS114)
    done = subprocess.run([sys.executable, os.path.join(HERE, 'script.py'), path], capture_output=True, text=True)
    if done.returncode != 0: problems.append(f'{part}: the script does not build: ' + (done.stderr or done.stdout).strip()[-400:]); return
    folder = os.path.join(work, part)
    acted = subprocess.run([sys.executable, os.path.join(HERE, 'acting_check.py'), folder], capture_output=True, text=True)
    if acted.returncode != 0: problems.append(f'{part}: ' + ('\n'.join(line for line in acted.stdout.splitlines() if '✗' in line)[-900:] or acted.stderr.strip()[-900:]))
    got = page_eval(folder, PROBE)
    if not isinstance(got, dict) or len(got.get('at') or []) < 5: problems.append(f'{part}: could not probe the scene — {str(got)[:300]}'); return
    W = got['W']
    def shown(span):
        x0, x1 = span
        return max(0.0, min(x1, W) - max(x0, 0)) / (x1 - x0) if x1 > x0 else 0.0
    for m in got['at']:
        if not m['body'] or not m['head']: continue
        body, head = shown(m['body']), shown(m['head'])
        if (0.02 < body < 0.97) or (0.0 < head < 0.97):
            problems.append(f'{part}: at {m["t"]} s the girl is cut by the frame edge in grandpa\'s last line — body {body:.0%}, head {head:.0%} seen'); break
