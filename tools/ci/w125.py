"""Wave 125: a medium shot that cannot clear the TV becomes the full shot (a living-room demo, vertical: the boy, standing right in front of the
TV, strokes and then picks up the cat beside the sofa his grandmother sits on — the medium shot of boy and cat left 11–20 % of the TV at the
right edge for the whole beat, and acting_check failed three moments).

`nudge` (runtime/set3d.js) tries moving and widening the medium shot: pushing the TV out cuts the boy, taking it in whole cuts the sofa (in
use) and the cat. It kept the try that freed the sofa and left the TV cut. New rule `furniture125`: after the last nudge, a medium shot that
still cuts important furniture (the TV, furniture in use) becomes the full shot (nudged) when that cuts fewer — logged in the rule log, the
shot's `how` is "furniture125", and tools/acting_check.py accepts such a full shot (like `furniture95`).

One part: the living-room demo — acting_check passes; both medium beats of the boy and the cat are `furniture125`, and through them the TV
is never cut by the frame edge."""
from .common import *

HOME125 = """bối cảnh: phòng khách · khung: tiktok
bà (granny, ngồi) · bé (boy) · mèo (calico)
bé (vui): Bà ơi, con về rồi!
bà (vui): Ôi cháu bà về rồi đó hả.
mèo: [vẫy đuôi]
bé → mèo: vuốt ve
bé (ngạc nhiên): Mèo béo lên nhiều quá bà ơi!
bà (cười): Ngày nào bà cũng cho nó ăn ba bữa mà.
bé → mèo: bế
mèo (vui): Meo meo!
bà: Thôi, rửa tay rồi ăn cơm nha con.
"""
PROBE = ("(() => { const set = window.__set, tl = Object.values(window.__timelines)[0], out = [];"
         " const beats = set.shotLog.filter((s) => s.subjects.join() === 'be,meo');"
         " for (const s of beats) for (let t = s.t + 0.2; t < s.end - 0.1; t += 0.4) { tl.seek(t, false); const tv = set.propFraming().filter((p) => p.name === 'tv' && !p.front); if (tv.length) out.push([+t.toFixed(2), tv[0].shown]); }"
         " return { beats: beats.map((s) => [s.t, s.how]), cut: out }; })()")


@case('tv125', parts=('tv125',), uses=('camera', 'script', 'acting_check', 'stroke', 'carry'))
def tv125(work, problems, part):
    path = os.path.join(work, f'{part}.txt')
    open(path, 'w', encoding='utf-8').write(HOME125)
    done = subprocess.run([sys.executable, os.path.join(HERE, 'script.py'), path], capture_output=True, text=True)
    if done.returncode != 0: problems.append(f'{part}: the script does not build: ' + (done.stderr or done.stdout).strip()[-400:]); return
    folder = os.path.join(work, part)
    acted = subprocess.run([sys.executable, os.path.join(HERE, 'acting_check.py'), folder], capture_output=True, text=True)
    if acted.returncode != 0: problems.append(f'{part}: ' + ('\n'.join(line for line in acted.stdout.splitlines() if '✗' in line)[-900:] or acted.stderr.strip()[-900:]))
    got = page_eval(folder, PROBE)
    if not isinstance(got, dict) or not got.get('beats'): problems.append(f'{part}: could not probe the scene — {str(got)[:300]}'); return
    if len(got['beats']) < 2 or any(how != 'furniture125' for t, how in got['beats']): problems.append(f'{part}: the beats of the boy and the cat are not furniture125 full shots — {got["beats"]}')
    if got['cut']: problems.append(f'{part}: the TV is cut by the frame edge in the boy-and-cat beats — at {got["cut"][:4]} (time, part shown)')
