"""Wave 151: the cat runs up to the mum on the sofa and she strokes it (wave 150's living-room demo, horizontal — acting_check "medium shot
of me, meo at 20.38 s not kept as the full shot — the medium one was 96 % as wide").

- tools/scenelib/approach.py `clear_run151`: "mèo → mẹ: chạy tới" — the boy stood at his mum's knees, right where the cat stops; it ended
  between his feet, and he only made room after (for the stroke). A standing person where a pet is about to stop by someone SEATED now
  makes room BEFORE the run (`clear146`). tools/scenelib/moments.py `run_goal145`: the stop spot, shared; a pet does not go round a seated
  person (the other side is the seat itself — the cat would stand 288 units of depth in front of her).
- runtime/set3d.js `direct`: a seated person with a pet on the FLOOR (the mum stroking the cat at her knee) — every medium shot runs from
  her head down to the floor, as tall as the full shot (93–97 %) with nothing cut. Kept as the full shot, logged `seatpet151`;
  tools/acting_check.py accepts it (as `furniture95`, `others131`).

One part: the demo — every acting_check row passes; the boy makes room before the cat runs up; the mum-and-cat beat is `seatpet151`."""
from .common import *
from .w150 import HOME150


@case('sofacat151', parts=('sofacat151',), uses=('script', 'pets', 'acting_check'))
def sofacat151(work, problems, part):
    path = os.path.join(work, f'{part}.txt')
    open(path, 'w', encoding='utf-8').write(HOME150)
    done = subprocess.run([sys.executable, os.path.join(HERE, 'script.py'), path], capture_output=True, text=True)
    if done.returncode != 0: problems.append(f'{part}: the script does not build: ' + (done.stderr or done.stdout).strip()[-400:]); return
    folder = os.path.join(work, part)
    html = open(os.path.join(folder, 'index.html'), encoding='utf-8').read()
    room, run = html.find('// be makes room for meo by me'), html.find('[meo, ["walk"')
    if room < 0 or run < 0 or room > run: problems.append(f'{part}: the boy does not make room before the cat runs up to his mum')
    acted = subprocess.run([sys.executable, os.path.join(HERE, 'acting_check.py'), folder], capture_output=True, text=True)
    if 'acting_check:' not in acted.stdout: problems.append(f'{part}: acting_check did not run — {acted.stderr.strip()[-600:]}'); return
    bad = [line for line in acted.stdout.splitlines() if '✗' in line]
    if bad: problems.append(f'{part}: ' + '\n'.join(bad)[-900:])
    got = page_eval(folder, "(() => JSON.stringify(window.__set.shotLog.filter((s) => s.subjects.join() === 'me,meo').map((s) => s.how)))()")
    try: hows = json.loads(got) if isinstance(got, str) else got
    except ValueError: hows = None
    if not isinstance(hows, list) or 'seatpet151' not in hows: problems.append(f'{part}: the mum-and-cat beat is not "seatpet151" — {hows}')
