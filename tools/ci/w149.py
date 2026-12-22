"""Wave 149: the grandpa on the stone bench hugs the girl sitting down (wave 145's park demo, horizontal — "bé → ông: ôm"). He used to stand
up in the middle of the bench for the hug — legs through the seat — and sit back down after.

runtime/person/pairs.js `hug`: like everyone else's action, the hug worked out both bodies STANDING (`seat: 0`) and put the seated one on
his feet. A seated person (on a chair / a bench — not kneeling) now hugs in his seated pose and does not step; the standing one takes the
whole step over.

One part: the demo — every acting_check row passes (the hug's four hands on the other's body), and the grandpa's `seat` stays 1 through
the whole scene."""
from .common import *
from .w145 import PARK145

PROBE149 = """(() => { const tl = Object.values(window.__timelines)[0], ong = window.__rigs149.ong; let low = 9, at = 0;
  for (let t = 0; t < tl.duration(); t += 0.2) { tl.seek(t, false); if (ong.state.seat < low) { low = ong.state.seat; at = t; } }
  return JSON.stringify({ low, at }); })()"""


@case('benchhug149', parts=('benchhug149',), uses=('script', 'pets', 'acting_check'))
def benchhug149(work, problems, part):
    path = os.path.join(work, f'{part}.txt')
    open(path, 'w', encoding='utf-8').write(PARK145)
    done = subprocess.run([sys.executable, os.path.join(HERE, 'script.py'), path], capture_output=True, text=True)
    if done.returncode != 0: problems.append(f'{part}: the script does not build: ' + (done.stderr or done.stdout).strip()[-400:]); return
    folder = os.path.join(work, part)
    acted = subprocess.run([sys.executable, os.path.join(HERE, 'acting_check.py'), folder], capture_output=True, text=True)
    if 'acting_check:' not in acted.stdout: problems.append(f'{part}: acting_check did not run — {acted.stderr.strip()[-600:]}'); return
    if not any('be hug ong —' in line for line in acted.stdout.splitlines()): problems.append(f'{part}: no row for the hug')
    bad = [line for line in acted.stdout.splitlines() if '✗' in line]
    if bad: problems.append(f'{part}: ' + '\n'.join(bad)[-900:])
    page = os.path.join(folder, 'index.html')
    html = open(page, encoding='utf-8').read()
    mark = '    ong.state.seat = 1;'
    if mark not in html: problems.append(f'{part}: the grandpa is not seated in the first frame'); return
    open(page, 'w', encoding='utf-8').write(html.replace(mark, '    window.__rigs149 = { ong };\n' + mark, 1))
    seen = page_eval(folder, PROBE149)
    if not seen: problems.append(f'{part}: the page did not run'); return
    seen = json.loads(seen)
    if seen['low'] < 0.9: problems.append(f'{part}: the grandpa stands up from the bench (seat {seen["low"]:.2f} at {seen["at"]:.1f} s)')
