"""Wave 92: no sliver of a head at the frame edge. In a vertical frame a piece of a person's head peeking in at the left / right edge
counted only from 3 % of the head's width — the grandmother's head showed 6 px (0.8 % of a big chibi head) at the left edge of the
boy's bow, a strange dark curve (the wave 91 demo). acting_check (`HEAD_SLIVER`) and the camera (`headSliver84`, the bow's `bow90`)
now count more than 2 px. One part: the wave 90 / 91 demo script (a girl, her grandmother and a boy wish a happy new year, vertical) —
acting_check passes."""
from .common import *


WORDS92 = """bối cảnh: phòng khách
khung: tiktok
bé (girl) · bà (granny) · anh (boy)
bé (vui): Con chúc bà năm mới sống lâu trăm tuổi!
bé: [chúc Tết]
bà (vui): Ngoan quá, bà lì xì cho con nè!
bà → bé: lì xì
bé (vui): Con cảm ơn bà!
anh (vui): Còn con nữa bà ơi!
anh: [chúc Tết]
bà (vui): Có phần cho cháu trai luôn!
bà → anh: lì xì
anh (vui): Con mừng tuổi bà thêm lần nữa nha!
anh → bà: mừng tuổi
"""


@case('sliver92', parts=('words92',), uses=('script', 'acting_check', 'camera', 'bowWish', 'giveLixi'))
def sliver92(work, problems, part):
    path = os.path.join(work, 'words92.txt')
    open(path, 'w', encoding='utf-8').write(WORDS92)
    done = subprocess.run([sys.executable, os.path.join(HERE, 'script.py'), path], capture_output=True, text=True)
    if done.returncode != 0: problems.append('words92: the script does not build: ' + (done.stderr or done.stdout).strip()[-400:]); return
    done = subprocess.run([sys.executable, os.path.join(HERE, 'acting_check.py'), os.path.join(work, 'words92')], capture_output=True, text=True)
    if done.returncode != 0: problems.append('words92: ' + ('\n'.join(line for line in done.stdout.splitlines() if '✗' in line)[-900:] or done.stderr.strip()[-900:]))
