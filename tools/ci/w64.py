"""Wave 64: two framing fixes for vertical (TikTok) videos. (1) A cat's `sitInBox` close shot: the camera measures the box too (it is drawn outside
the pet's body group — the furniture nudge pushed box and cat out at the right edge), and pushes in while the cat sits in the box, then pulls back
before it jumps out — the cat ≥ 35 % of the frame height. (2) A child's medium shot in front of the TV that could only be as wide as the full shot:
in a vertical frame, one person, the camera tries a far sideways nudge, then a close shot, before keeping the full shot (seen with real voices
in a five-turn TikTok scene; it does not show without them, so this case checks the box). The script builds and passes acting_check."""
from .common import *


TEXT64 = ('bối cảnh: phòng khách · khung: tiktok\nmèo (calico) · bé (boy)\n\n'
          'mèo: [chui hộp]\nbé: Ủa, hộp giày mới mua của con mà!\n')


@case('frame64', parts=('box64',), uses=('sitInBox', 'acting_check', 'script', 'camera'))
def frame64(work, problems, part):
    text = os.path.join(work, 'frame64t.txt')
    open(text, 'w', encoding='utf-8').write(TEXT64)
    done = subprocess.run([sys.executable, os.path.join(HERE, 'script.py'), text], capture_output=True, text=True, cwd=work)
    if done.returncode != 0: problems.append('script.py frame64: ' + (done.stderr or done.stdout).strip()[-400:]); return
    html = open(os.path.join(work, 'frame64t', 'index.html'), encoding='utf-8').read()
    if "step.name === 'sitInBox'" not in html: problems.append('frame64: no push-in on the cat in the box in the composition')
    done = subprocess.run([sys.executable, os.path.join(HERE, 'acting_check.py'), os.path.join(work, 'frame64t')], capture_output=True, text=True)
    if done.returncode != 0: problems.append('box64: ' + '\n'.join(line for line in done.stdout.splitlines() if '✗' in line)[-900:])
    elif 'medium shot of be' in done.stdout and 'kept the full shot' in done.stdout: problems.append('box64: the boy\'s medium shot is still kept as the full shot')
