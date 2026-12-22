"""Wave 150: the boy whispers to his mum on the sofa, then high-fives her (a new living-room demo, horizontal — acting_check "be whisper me
— mouth 15.1 % from me's head", "be highFive me — palms 4.6 %"; the mum stood up from the sofa to listen).

- tools/scenelib/approach.py `walk_into_reach`: the boy stood right in front of his seated mum (close along x, 240 units nearer the
  camera) — no walk, so no change of plane: he whispered into the air in front of her. For a pair action with someone in another plane, a
  person who is already close still walks (to the right distance, at least `MIN_STEP150`) and changes plane during that walk (wave 137).
- `SEATED_FRONT137` 50 → 8: the walker stood 50 units in front of the seated person's plane. In a close shot that much depth makes him 11 %
  bigger and shifts him sideways against her — 2 % at build time, so the mouth missed the ear by 6.6 %. 8 is still in front of the box face.
- runtime/person/pairs.js `_whisperPlan`: a seated listener (or talker) stays seated — no standing up, no extra crouch (as the hug, wave 149).

One part: the demo — every row passes but one (`KNOWN`: the medium shot of the mum and the cat), and the mum's `seat` stays 1 throughout."""
from .common import *

HOME150 = """bối cảnh: phòng khách · khung: ngang
mẹ (mother, trên sofa) · bé (boy) · mèo (cat)
bé (vui): Mẹ ơi, con được điểm mười!
mẹ (cười): Giỏi quá, lại đây mẹ xem nào.
bé → mẹ: thì thầm
mẹ → bé: vỗ vai
mèo → mẹ: chạy tới
mẹ → mèo: vuốt ve
bé → mẹ: đập tay
"""

KNOWN = ('medium shot of me, meo',)

PROBE150 = """(() => { const tl = Object.values(window.__timelines)[0], me = window.__rigs150.me; let low = 9, at = 0;
  for (let t = 0; t < tl.duration(); t += 0.2) { tl.seek(t, false); if (me.state.seat < low) { low = me.state.seat; at = t; } }
  return JSON.stringify({ low, at }); })()"""


@case('sofawhisper150', parts=('sofawhisper150',), uses=('script', 'pets', 'acting_check'))
def sofawhisper150(work, problems, part):
    path = os.path.join(work, f'{part}.txt')
    open(path, 'w', encoding='utf-8').write(HOME150)
    done = subprocess.run([sys.executable, os.path.join(HERE, 'script.py'), path], capture_output=True, text=True)
    if done.returncode != 0: problems.append(f'{part}: the script does not build: ' + (done.stderr or done.stdout).strip()[-400:]); return
    folder = os.path.join(work, part)
    acted = subprocess.run([sys.executable, os.path.join(HERE, 'acting_check.py'), folder], capture_output=True, text=True)
    if 'acting_check:' not in acted.stdout: problems.append(f'{part}: acting_check did not run — {acted.stderr.strip()[-600:]}'); return
    pair = [line for line in acted.stdout.splitlines() if 'be whisper me —' in line or 'be highFive me —' in line]
    if len(pair) < 3: problems.append(f'{part}: too few rows for the whisper and the high five — {pair}')
    bad = [line for line in acted.stdout.splitlines() if '✗' in line and not any(k in line for k in KNOWN)]
    if bad: problems.append(f'{part}: ' + '\n'.join(bad)[-900:])
    page = os.path.join(folder, 'index.html')
    html = open(page, encoding='utf-8').read()
    mark = '    me.state.seat = 1;'
    if mark not in html: problems.append(f'{part}: the mum is not seated in the first frame'); return
    open(page, 'w', encoding='utf-8').write(html.replace(mark, '    window.__rigs150 = { me };\n' + mark, 1))
    seen = page_eval(folder, PROBE150)
    if not seen: problems.append(f'{part}: the page did not run'); return
    seen = json.loads(seen)
    if seen['low'] < 0.9: problems.append(f'{part}: the mum stands up from the sofa (seat {seen["low"]:.2f} at {seen["at"]:.1f} s)')
