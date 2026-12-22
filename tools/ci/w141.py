"""Wave 141: a seated person's pat on a standing person's head lands on the head (a new reception demo, vertical: the mother sits on the
bench at z −808, the boy stands at z −380 — "mẹ → bé: xoa đầu" — and her hand hung on her lap, 430 units of depth behind him; acting_check
passed it because in 2D her hand overlapped his body).

- tools/scenelib/approach.py `come141`: a seated person touching (stroke, hug, pat on the shoulder…) a standing person at another depth —
  the standing one comes over and stands `SEATED_FRONT137` in front of the box, `STROKE_SEATED141` (0.32 × height) beside the seated one,
  changing depth during that walk (`set.depth` with `between`). For a pat on the head the crown of a standing child is above a seated
  adult's reach: he kneels in front of her, and stands up after (tools/scenelib/script_turns.py `_step_back_after`, 'standUp141').
- runtime/person/presenter.js `_reachLow`: a seated person leaning toward the person (`bend`) may raise the arm `REACH_UP134` + that lean
  (the limit is relative to the leaning body) — the hand stopped 13 % of the head below his crown.
- tools/script.py: "trên ghế dài" / "trên băng ghế" seat a person on the bench.

One part: the demo — during the pat the boy is within 80 units of depth in front of the bench face, and the mother's hand is at the top of
his head (no lower than 8 % of the head's height below its top) and over it. acting_check passes but for three framing faults still open."""
from .common import *

DESK141 = """bối cảnh: lễ tân · khung: tiktok
lễ tân (receptionist) · mẹ (mother, trên ghế dài) · bé (boy) · chó (poodle_brown)
lễ tân (cười): Chào chị, chị cho bé cún khám ạ?
mẹ (lo lắng): Dạ, con chó nhà em không chịu ăn mấy hôm nay.
bé → chó: vuốt ve
chó: [vẫy đuôi]
lễ tân → bé: đưa gấu bông
bé (vui): Con cảm ơn cô!
mẹ → bé: xoa đầu
bé: [nhảy]
"""

KNOWN = ("a piece of be's head peeks in", 'medium shot of me, be')

PROBE = ("(() => { try { const set = window.__set, tl = Object.values(window.__timelines)[0], turns = window.__sceneTimings.turns, out = [];"
         " const me = document.querySelector('[data-name=\"me\"]'); if (!me) return 'no mother'; const [a, b] = turns[turns.length - 3];"
         " for (let t = a + 0.8; t < b - 0.4; t += 0.25) { tl.seek(t, false); const ps = set.actingProbe(), be = ps.find((p) => p.name === 'be'), head = be && be.headBox; if (!head) continue;"
         "  const mid = (head.x0 + head.x1) / 2, hands = [...me.querySelectorAll('[id$=\"-coTayL\"], [id$=\"-coTayR\"]')].map((el) => el.getBoundingClientRect()).filter((r) => r.width > 0);"
         "  if (!hands.length) continue; const h = hands.reduce((p, q) => Math.abs((q.left + q.right) / 2 - mid) < Math.abs((p.left + p.right) / 2 - mid) ? q : p);"
         "  out.push([+t.toFixed(2), h.top, h.left, h.right, head.y0, head.y1, head.x0, head.x1, be.room.z]); }"
         " return out; } catch (e) { return String(e.stack); } })()")


@case('seatpat141', parts=('seatpat141',), uses=('script', 'pets', 'acting_check'))
def seatpat141(work, problems, part):
    path = os.path.join(work, f'{part}.txt')
    open(path, 'w', encoding='utf-8').write(DESK141)
    done = subprocess.run([sys.executable, os.path.join(HERE, 'script.py'), path], capture_output=True, text=True)
    if done.returncode != 0: problems.append(f'{part}: the script does not build: ' + (done.stderr or done.stdout).strip()[-400:]); return
    folder = os.path.join(work, part)
    acted = subprocess.run([sys.executable, os.path.join(HERE, 'acting_check.py'), folder], capture_output=True, text=True)
    bad = [line for line in acted.stdout.splitlines() if '✗' in line and not any(k in line for k in KNOWN)]
    if bad or 'acting_check:' not in acted.stdout: problems.append(f'{part}: ' + ('\n'.join(bad)[-900:] or acted.stderr.strip()[-900:]))
    got = page_eval(folder, PROBE)
    if not isinstance(got, list) or len(got) < 4: problems.append(f'{part}: could not probe the pat — {str(got)[:300]}'); return
    for t, top, left, right, y0, y1, x0, x1, z in got:
        if not (-808 < z <= -808 + 50 + 80): problems.append(f'{part}: at {t} s, patted, the boy stands at z {z:.0f} — want him in front of the bench face (−808 + 50, within 80)'); return
        if top > y0 + 0.08 * (y1 - y0): problems.append(f'{part}: at {t} s the mother\'s hand is {top - y0:.0f} px below the top of the boy\'s head ({(top - y0) / (y1 - y0):.0%} of it) — not on his head'); return
        if right < x0 or left > x1: problems.append(f'{part}: at {t} s the mother\'s hand ({left:.0f}…{right:.0f}) is not over the boy\'s head ({x0:.0f}…{x1:.0f})'); return
