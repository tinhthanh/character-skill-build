"""Wave 128: the thrown ball lands where the dog picks it up (a park demo, vertical: the girl plays fetch with the corgi — "bé → chó: chơi
ném bóng" — and the ball landed near the right edge of the frame and vanished, while the dog stopped halfway, bent down at nothing and came
back with a ball in its mouth; when the girl's arm settled, the ball also flew BACKWARDS into her hand).

`throwBall` drew the ball in the thrower's units (`distance` 420), `fetch` ran the dog its own units (260) — two unrelated spots.
runtime/pet/play.js: `fetch` works out the spot on the floor in front of the dog's mouth when it bends to pick the ball up and shows a ball
lying there (`ballF128`, drawn in the pet's root, so it stays put while the dog runs) from the moment the ball lands until the dog takes it;
`fetchSpot128()` gives that spot on screen. runtime/rig-svg.js `_drawBall`: thrown at a pet, the ball flies to that spot (converted into the
thrower's SVG) and shrinks to the pet's ball size. runtime/person/pairs.js: the flying ball is cleared as it lands instead of being tweened
back to 0 by `_khep`.

One part: the park demo — acting_check passes; the flying ball only moves away from the girl; it lands within 40 px of where the dog's mouth
takes it; from landing to pickup a ball is on screen at every moment probed (in flight, on the floor or in the mouth)."""
from .common import *

PARK128 = """bối cảnh: công viên · khung: tiktok
ông (grandpa) · bé (girl) · chó (corgi)
bé (vui): Ông ơi, cho con dắt Mực đi dạo nha!
ông (cười): Được, nhưng nhớ cầm chắc dây nha con.
chó: [vẫy đuôi]
bé → chó: vuốt ve
bé (ngạc nhiên): Ông xem kìa, Mực muốn chơi bóng!
ông: Vậy con ném bóng cho nó đi.
bé → chó: chơi ném bóng
chó (vui): Gâu gâu!
ông (vui): Giỏi lắm, về nhà thôi hai đứa.
"""

PROBE = ("(() => { try { const tl = Object.values(window.__timelines)[0], dur = window.__sceneTimings.duration;"
         " const q = (suf) => [...document.querySelectorAll('[id$=\"' + suf + '\"]')], A = q('-ball'), G = q('-ballF128'), M = q('-ballM');"
         " const vis = (el) => { for (let n = el; n && n.nodeType === 1; n = n.parentNode) if (n.style && n.style.display === 'none') return false; return true; };"
         " const at = (els) => { for (const el of els) if (vis(el)) { const r = el.getBoundingClientRect(); if (r.width > 0) return [Math.round(r.x + r.width / 2), Math.round(r.y + r.height / 2)]; } return null; };"
         " const out = []; for (let t = 0; t < dur; t += 0.1) { tl.seek(t, false); const a = at(A), g = at(G), m = at(M); if (a || g || m) out.push([+t.toFixed(1), a, g, m]); }"
         " return out; } catch (e) { return String(e.stack); } })()")


@case('fetch128', parts=('fetch128',), uses=('script', 'pets', 'acting_check'))
def fetch128(work, problems, part):
    path = os.path.join(work, f'{part}.txt')
    open(path, 'w', encoding='utf-8').write(PARK128)
    done = subprocess.run([sys.executable, os.path.join(HERE, 'script.py'), path], capture_output=True, text=True)
    if done.returncode != 0: problems.append(f'{part}: the script does not build: ' + (done.stderr or done.stdout).strip()[-400:]); return
    folder = os.path.join(work, part)
    acted = subprocess.run([sys.executable, os.path.join(HERE, 'acting_check.py'), folder], capture_output=True, text=True)
    if acted.returncode != 0: problems.append(f'{part}: ' + ('\n'.join(line for line in acted.stdout.splitlines() if '✗' in line)[-900:] or acted.stderr.strip()[-900:]))
    got = page_eval(folder, PROBE)
    if not isinstance(got, list) or not got: problems.append(f'{part}: could not probe the ball — {str(got)[:300]}'); return
    flying = [(t, a) for t, a, g, m in got if a]
    mouth = next(((t, m) for t, a, g, m in got if m), None)
    if len(flying) < 5 or not mouth: problems.append(f'{part}: no throw and pickup found — {str(got)[:300]}'); return
    xs = [a[0] for t, a in flying]
    step = [b - a for a, b in zip(xs, xs[1:])]
    if any(s < -2 for s in step) and any(s > 2 for s in step): problems.append(f'{part}: the flying ball turns back toward the thrower — x {xs}')
    land, pick = flying[-1], mouth
    if abs(land[1][0] - pick[1][0]) > 40: problems.append(f'{part}: the ball lands at x {land[1][0]} but the dog takes it at x {pick[1][0]} (at {pick[0]} s)')
    for t, a, g, m in got:
        if land[0] <= t <= pick[0] and not (a or g or m): problems.append(f'{part}: at {t} s, between landing and pickup, there is no ball on screen'); return
