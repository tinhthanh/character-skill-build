"""Wave 103: no three close shots in a row (after the wave 101 demo — six lines, every one in a strong mood, six close shots: the faces
read, but the video never breathed).

The auto director (tools/scenelib/views.py `beat_of`) frames a strong-mood line close. When the two beats before it are both close shots
of one person talking, a strong-mood line is a MEDIUM shot instead — except wave 72's four moods (smug, scared, disgusted, smitten), whose
small marks on the face only read close, and pets.

Two parts, a quarrel in a vertical frame — angry, crying, surprised, worried: the surprised line (third close in a row) is a medium shot,
the worried one after it is close again; the same script with the third line scared keeps it close, and the worried line after it — now the third close in a row — is the medium
shot. acting_check passes both."""
from .common import *


def words103(third):
    return f"""bối cảnh: phòng khách
khung: tiktok
bé (girl) · anh (boy)
anh (giận): Ai lấy cái điều khiển TV của anh rồi hả?
bé (khóc): Hu hu, em đâu có lấy, anh la em hoài!
anh ({third}): Ủa, nó nằm ngay dưới gối của anh nè!
bé (lo lắng): Vậy anh có xin lỗi em không đó?
"""


PROBE = '({ close: window.__set.closeLog || [], medium: window.__set.shotLog || [] })'


@case('rest103', parts=('surprised103', 'scared103'), uses=('camera', 'acting_check', 'script', 'mood'))
def rest103(work, problems, part):
    path = os.path.join(work, f'{part}.txt')
    open(path, 'w', encoding='utf-8').write(words103('ngạc nhiên' if part == 'surprised103' else 'sợ hãi'))
    done = subprocess.run([sys.executable, os.path.join(HERE, 'script.py'), path], capture_output=True, text=True)
    if done.returncode != 0: problems.append(f'{part}: the script does not build: ' + (done.stderr or done.stdout).strip()[-400:]); return
    folder = os.path.join(work, part)
    acted = subprocess.run([sys.executable, os.path.join(HERE, 'acting_check.py'), folder], capture_output=True, text=True)
    if acted.returncode != 0: problems.append(f'{part}: ' + ('\n'.join(line for line in acted.stdout.splitlines() if '✗' in line)[-900:] or acted.stderr.strip()[-900:]))
    got = page_eval(folder, PROBE)
    if not isinstance(got, dict): problems.append(f'{part}: could not probe the scene — {got}'); return
    lines = json.load(open(os.path.join(folder, 'timings.json'), encoding='utf-8'))['lines']
    if len(lines) != 4: problems.append(f'{part}: {len(lines)} lines timed, want 4'); return
    def shot_of(n):
        mid = (lines[n]['start'] + lines[n]['end']) / 2      # góc đang có giữa câu (câu đầu: sau góc toàn mở cảnh)
        near = [(s, kind) for kind in ('close', 'medium') for s in got[kind] if s['t'] <= mid < s['end']]
        return max(near, key=lambda p: p[0]['t'], default=(None, None))
    # Câu sợ (đợt 72) vẫn cận — rồi câu lo lắng sau nó là góc cận thứ ba liền nhau: góc trung.
    want = ['close', 'close', 'medium', 'close'] if part == 'surprised103' else ['close', 'close', 'close', 'medium']
    for n, size in enumerate(want):
        shot, kind = shot_of(n)
        if kind != size: problems.append(f'{part}: line {n + 1} ({lines[n]["text"]}) is framed {kind or "with no logged shot"}, want {size}')
