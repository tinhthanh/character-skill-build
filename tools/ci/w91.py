"""Wave 91: a child alone in a vertical frame gets a real medium shot. A chibi child's head is wide (about 0.57 of the height), so the
medium shot's width — head and shirt at 90 % of the frame width — was as wide as the full shot, and the camera kept the full shot
(the wave 90 demo: a girl and a boy speaking in a three-person living room). The `core` try now lets the head and shirt use 97 % of the
width. One part: that demo's script (a girl, her grandmother, a boy, vertical); acting_check passes with no medium shot kept as the full
shot, and the children's lines get a medium shot."""
from .common import *


WORDS91 = """bối cảnh: phòng khách
khung: tiktok
bé (girl) · bà (granny) · anh (boy)
bé (vui): Con chúc bà năm mới sống lâu trăm tuổi!
bà (vui): Ngoan quá!
anh (vui): Còn con nữa bà ơi!
bà (vui): Có phần cho cháu trai luôn!
"""


@case('kids91', parts=('words91',), uses=('script', 'acting_check', 'camera'))
def kids91(work, problems, part):
    path = os.path.join(work, 'words91.txt')
    open(path, 'w', encoding='utf-8').write(WORDS91)
    done = subprocess.run([sys.executable, os.path.join(HERE, 'script.py'), path], capture_output=True, text=True)
    if done.returncode != 0: problems.append('words91: the script does not build: ' + (done.stderr or done.stdout).strip()[-400:]); return
    folder = os.path.join(work, 'words91')
    done = subprocess.run([sys.executable, os.path.join(HERE, 'acting_check.py'), folder], capture_output=True, text=True)
    if done.returncode != 0: problems.append('words91: ' + ('\n'.join(line for line in done.stdout.splitlines() if '✗' in line)[-900:] or done.stderr.strip()[-900:])); return
    shots = page_eval(folder, "JSON.stringify((window.__set && window.__set.shotLog) || [])")
    shots = json.loads(shots) if isinstance(shots, str) else []
    for kid in ('be', 'anh'):
        mine = [shot for shot in shots if shot['subjects'] == [kid]]
        if not mine or any(shot['how'] == 'full' or shot['ratio'] >= 0.85 for shot in mine):
            problems.append(f'words91: {kid}\'s line has no medium shot narrower than the full shot — {mine}')
