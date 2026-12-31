"""Wave 166: a person kneeling by a pet on the floor keeps the full shot as their medium shot (the reception demo of wave 164, vertical).

The man kneels to stroke the corgi (15.1 s), and the receptionist kneels to give it a treat (21.3 s). A medium shot of a person and a
pet on the floor has to reach down to the floor for the pet. With the person kneeling, that region is as tall as the full shot, and
the medium's share of a vertical frame (0.62) is smaller than the full shot's (0.8), so every medium came out 128 % / 117 % as wide as
the full shot. `direct` kept the full shot, as it should, but logged it as a failed medium ("not kept as the full shot"), and the script
told the writer to "stand them closer".
- runtime/set3d.js `direct` (`kneelPet166`): like `seatpet151` (a seated person with a pet on the floor). When a person in the beat
  kneels in its second half beside a pet on the floor and no try cut anyone, the full shot is their medium shot (`how` "kneelpet166").
- tools/acting_check.py: that shot passes, with its reason. tools/scenelib/notes.py: no "barely changes the frame" note for it, nor for
  `seatpet151`.

One part: the demo — both beats are "kneelpet166", the build prints no note about them, and acting_check passes in full."""
from .common import *
from .w164 import DESK164


@case('kneelpet166', parts=('kneelpet166',), uses=('script', 'pets', 'acting_check'))
def kneelpet166(work, problems, part):
    path = os.path.join(work, f'{part}.txt')
    open(path, 'w', encoding='utf-8').write(DESK164)
    done = subprocess.run([sys.executable, os.path.join(HERE, 'script.py'), path], capture_output=True, text=True)
    if done.returncode != 0: problems.append(f'{part}: the script does not build: ' + (done.stderr or done.stdout).strip()[-400:]); return
    said = done.stdout + done.stderr
    for note in ('could be framed', 'barely changes the frame'):
        if note in said: problems.append(f'{part}: the build still says "{note}": ' + ' | '.join(line.strip() for line in said.splitlines() if note in line)[-400:])
    folder = os.path.join(work, part)
    shots = page_eval(folder, "JSON.stringify((window.__set.shotLog || []).map((e) => ({ t: e.t, who: e.subjects.join(), how: e.how })))")
    if shots is None: problems.append(f'{part}: the page did not run'); return
    shots = json.loads(shots) if isinstance(shots, str) else shots
    for who in ('anh,cun', 'co_le_tan,cun'):
        beat = next((s for s in shots if s['who'] == who and s['t'] > 15), None)
        if not beat: problems.append(f'{part}: no beat of {who} in the shot log ({shots})')
        elif beat['how'] != 'kneelpet166': problems.append(f'{part}: the beat of {who} at {beat["t"]} s is "{beat["how"]}", not "kneelpet166"')
    acted = subprocess.run([sys.executable, os.path.join(HERE, 'acting_check.py'), folder], capture_output=True, text=True)
    if 'acting_check:' not in acted.stdout: problems.append(f'{part}: acting_check did not run — {acted.stderr.strip()[-600:]}'); return
    bad = [line for line in acted.stdout.splitlines() if '✗' in line]
    if bad: problems.append(f'{part}: ' + '\n'.join(bad)[-900:])
