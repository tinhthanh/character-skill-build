"""Wave 109: the rest stays a rest (the wave 104 demo, again — "Ủa, sao em ra nhanh vậy? Không tính, chơi lại!").

Wave 103 makes a strong-mood line a MEDIUM shot when the two beats before it are close shots of one person talking (`rest103`). In a
vertical frame with the speaker standing in front of the TV, the medium shot cuts the TV, and the director's fallback (3c) — "one person:
shoot the close shot, furniture behind a face may be cut" — turned the rest straight back into the third close shot in a row (four in a
row in that demo). Now `rest103` reaches the director (tools/scenelib/timeline.py) and (3c) skips it: the shot falls to the full shot of
the speaker, logged `how: 'rest109'`, which acting_check accepts.

One part: the wave 104 demo script. The surprised line (the third strong line in a row) is not shot close, no three beats in a row are
close shots, and acting_check passes."""
from .common import *


WORDS109 = """bối cảnh: phòng khách
khung: tiktok
bé (girl) · anh (boy)
bé (vui): Anh ơi, mình chơi oẳn tù tì đi, ai thua phải nhường kẹo nha!
anh (tự đắc): Được thôi, anh chưa thua ai bao giờ hết.
bé (cười): Hi hi hi, em ra búa, anh ra kéo, em thắng rồi!
anh (ngạc nhiên): Ủa, sao em ra nhanh vậy? Không tính, chơi lại!
bé (giận): Anh ăn gian! Thua thì phải chịu chứ!
anh (cười): Ha ha ha, anh giỡn thôi mà, kẹo của em nè!
"""
PROBE = '({ close: window.__set.closeLog || [], medium: window.__set.shotLog || [] })'


@case('rest109', parts=('rest109',), uses=('camera', 'acting_check', 'script', 'mood'))
def rest109(work, problems, part):
    path = os.path.join(work, f'{part}.txt')
    open(path, 'w', encoding='utf-8').write(WORDS109)
    done = subprocess.run([sys.executable, os.path.join(HERE, 'script.py'), path], capture_output=True, text=True)
    if done.returncode != 0: problems.append(f'{part}: the script does not build: ' + (done.stderr or done.stdout).strip()[-400:]); return
    folder = os.path.join(work, part)
    acted = subprocess.run([sys.executable, os.path.join(HERE, 'acting_check.py'), folder], capture_output=True, text=True)
    if acted.returncode != 0: problems.append(f'{part}: ' + ('\n'.join(line for line in acted.stdout.splitlines() if '✗' in line)[-900:] or acted.stderr.strip()[-900:]))
    got = page_eval(folder, PROBE)
    if not isinstance(got, dict): problems.append(f'{part}: could not probe the scene — {got}'); return
    lines = json.load(open(os.path.join(folder, 'timings.json'), encoding='utf-8'))['lines']
    if len(lines) != 6: problems.append(f'{part}: {len(lines)} lines timed, want 6'); return
    def close_at(n):
        mid = (lines[n]['start'] + lines[n]['end']) / 2
        near = [(s, kind) for kind in ('close', 'medium') for s in got[kind] if s['t'] <= mid < s['end']]
        shot, kind = max(near, key=lambda p: p[0]['t'], default=(None, None))
        return shot, kind == 'close' or (shot is not None and shot.get('how') == 'close')      # (3c): a medium beat shot close
    shot, close = close_at(3)
    if close: problems.append(f'{part}: the surprised line (third strong line in a row) is shot close again — {shot}')
    elif not shot: problems.append(f'{part}: the surprised line has no rest shot logged — {shot}')
    run = 0
    for n in range(len(lines)):
        run = run + 1 if close_at(n)[1] else 0
        if run >= 3: problems.append(f'{part}: three close shots in a row up to line {n + 1} ({lines[n]["text"]})'); break
