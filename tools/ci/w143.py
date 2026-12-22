"""Wave 143: a medium shot that only fails because of furniture in use is judged as such (wave 141's reception demo, vertical: the mother
on the bench pats the boy's head — acting_check: "medium shot of me, be at 27.54 s not kept as the full shot — the medium one was 100 % as
wide (tried: loose 100 %; moment 99 %; core 113 %; single 103 %; shift 100 %)").

runtime/set3d.js `direct`:
- In a vertical frame, after the 'core' try (head and torso, measured over the whole beat: the boy's walk over, so the frame grows to take
  in the poodle standing in the foreground, 1.13 of the full shot) there is now a 'core143' try. It measures the core at the moment of the
  action (`tight`: people and the foreground pet may be cut at the edge).
- Each try records `raw` (its ratio before the nudge) and `props` (its ratio before `frameOn`'s furniture step — `props143Of`). If no
  try works but one only grew past the 85 % mark to keep furniture in use whole (the bench the mother sits on: 0.64 → 0.80 → 0.86), the
  full shot is kept as 'furniture95', which acting_check accepts. Before, only the first medium shot was looked at like this.

One part: the demo — acting_check passes in full; the mother-and-boy beat is 'furniture95' and its 'core143' try shows the furniture step
(`props` under 0.85)."""
from .common import *
from .w141 import DESK141


@case('benchshot143', parts=('benchshot143',), uses=('script', 'pets', 'acting_check'))
def benchshot143(work, problems, part):
    path = os.path.join(work, f'{part}.txt')
    open(path, 'w', encoding='utf-8').write(DESK141)
    done = subprocess.run([sys.executable, os.path.join(HERE, 'script.py'), path], capture_output=True, text=True)
    if done.returncode != 0: problems.append(f'{part}: the script does not build: ' + (done.stderr or done.stdout).strip()[-400:]); return
    folder = os.path.join(work, part)
    # Đợt 150: con đứng trước mặt ghế băng 8 đơn vị (`SEATED_FRONT137`, trước là 50) thì góc trung không còn phải nở vì cái ghế — dựng lại
    # đúng cảnh đợt 143 (con đứng ở −758) để vẫn thử bước đồ đạc của `core143`.
    page = os.path.join(folder, 'index.html')
    html = open(page, encoding='utf-8').read()
    walk = re.search(r'set\.depth\(be, -(7[0-9][0-9]|8[0-4][0-9])\b', html)
    if not walk: problems.append(f'{part}: the page has no walk of the boy into the mother\'s plane'); return
    open(page, 'w', encoding='utf-8').write(html.replace(walk.group(0), 'set.depth(be, -758'))
    acted = subprocess.run([sys.executable, os.path.join(HERE, 'acting_check.py'), folder], capture_output=True, text=True)
    bad = [line for line in acted.stdout.splitlines() if '✗' in line]
    if bad or 'acting_check:' not in acted.stdout: problems.append(f'{part}: ' + ('\n'.join(bad)[-900:] or acted.stderr.strip()[-900:])); return
    got = page_eval(folder, "(() => JSON.stringify(window.__set.shotLog.filter((s) => s.subjects.join() === 'me,be')))()")
    try: shots = json.loads(got) if isinstance(got, str) else got
    except ValueError: shots = None
    if not isinstance(shots, list) or not shots: problems.append(f'{part}: no shot of the mother and the boy in the shot log — {str(got)[:300]}'); return
    shot = shots[-1]
    if shot.get('how') != 'furniture95': problems.append(f'{part}: the mother-and-boy beat is "{shot.get("how")}", want "furniture95" — {json.dumps(shot)[:400]}')
    core = (shot.get('tries') or {}).get('core143') or {}
    if not (isinstance(core.get('props'), (int, float)) and core['props'] < 0.85): problems.append(f'{part}: the core143 try does not show the furniture step — {json.dumps(core)}')
