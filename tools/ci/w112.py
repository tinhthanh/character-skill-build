"""Wave 112: a room has no sky (after the wave 111 demo — in the vertical frame the top third of every wide shot of the living room was an
empty band of pale blue: the camera looked over the top of a 700-unit wall).

tools/scenelib/layers.py: in a vertical frame the walls of an indoor set are 2.5 times as tall (`WALL112`). Outdoor sets — whose wall is a
painted backdrop with a horizon (`skyline`, or colour stops in %: park, street, yard) — keep their height: the sky above them is right.
The camera, the light and the wide shot are still placed from the room's own height.

Three parts, each the wave 104 demo's first two lines: the living room vertical (the top corners of the frame show the wall, never the sky,
through the whole video), the park vertical (the sky is still there), and the living room landscape (the walls are not raised)."""
from .common import *


def words112(where, frame):
    return f"""bối cảnh: {where}
khung: {frame}
bé (girl) · anh (boy)
bé (vui): Anh ơi, mình chơi oẳn tù tì đi, ai thua phải nhường kẹo nha!
anh (tự đắc): Được thôi, anh chưa thua ai bao giờ hết.
"""


PARTS112 = {'room112': ('phòng khách', 'tiktok'), 'park112': ('công viên', 'tiktok'), 'wide112': ('phòng khách', 'ngang')}
# Ở mỗi lúc (mỗi 0,5 s): phần tử ở hai góc trên của khung — `view` chính nó (nền trời) hay một bức tường / đồ vật của bối cảnh.
PROBE = ("(() => { const tl = Object.values(window.__timelines)[0], view = document.getElementById('view'), r = view.getBoundingClientRect(), out = [];"
         " const caps = [...document.querySelectorAll('[id^=cap], .caption, [data-caption]')]; caps.forEach((c) => { c.dataset.vis112 = c.style.visibility; c.style.visibility = 'hidden'; });"
         " for (let t = 0.2; t < tl.duration(); t += 0.5) { tl.seek(t, false); window.__set.update && window.__set.update();"
         " out.push([r.left + r.width * 0.08, r.left + r.width * 0.92].map((x) => { const e = document.elementFromPoint(x, r.top + r.height * 0.02); return e === view ? 'sky' : e && view.contains(e) ? 'set' : 'other'; })); }"
         " caps.forEach((c) => { c.style.visibility = c.dataset.vis112 || ''; });"
         " return { tall: r.height > r.width, corners: out }; })()")


@case('wall112', parts=tuple(PARTS112), uses=('script', 'camera'))
def wall112(work, problems, part):
    where, frame = PARTS112[part]
    path = os.path.join(work, f'{part}.txt')
    open(path, 'w', encoding='utf-8').write(words112(where, frame))
    done = subprocess.run([sys.executable, os.path.join(HERE, 'script.py'), path], capture_output=True, text=True)
    if done.returncode != 0: problems.append(f'{part}: the script does not build: ' + (done.stderr or done.stdout).strip()[-400:]); return
    folder = os.path.join(work, part)
    html = open(os.path.join(folder, 'index.html'), encoding='utf-8').read()
    heights = sorted({float(h) for h in re.findall(r'set\.wall\(\{[^}]*?height: ([\d.]+)', html)})
    if part == 'wide112':
        if heights != [700.0]: problems.append(f'{part}: a landscape frame raised the walls — heights {heights}, want [700]')
        return
    got = page_eval(folder, PROBE)
    if not isinstance(got, dict) or not got.get('corners'): problems.append(f'{part}: could not probe the frame — {str(got)[:300]}'); return
    sky = sum(c.count('sky') for c in got['corners']); total = 2 * len(got['corners'])
    if part == 'room112' and sky: problems.append(f'{part}: the top of the vertical frame shows sky over the room at {sky} of {total} corner samples (walls {heights})')
    if part == 'park112' and sky < total // 2: problems.append(f'{part}: the park lost its sky — {sky} of {total} corner samples (walls {heights})')
