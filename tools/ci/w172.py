"""Wave 172: a treat goes to the cat's mouth, and its face shows (the street demo of wave 171, at night, vertical: a grandpa, a boy and
a calico cat).

"ông → mèo: cho bánh" (giveTreat): the cat turns to the grandpa before the treat (wave 165 `face165`), and the grandpa steps up 0.16
× height from it. The treat was aimed at the middle of the cat's face (`set.target(…, 'head')`). His coat hid the edge of the seated
cat and his fist sat over the lower half of its face: acting_check "meo in view" failed with 53 % of its head showing (least 60 %).
Wave 165 already stands a person farther from a dog that turns to them; cats were left out, because with the treat aimed at the
middle of the face, standing farther only made the arm reach across more of it (48 %).
- runtime/set3d.js `set.target`: a new part 'mouth' — `MOUTH_SIDE172` of the face's width toward where the pet faces, at
  `MOUTH_DOWN172` of the face's height.
- tools/scenelib/steps.py: giveTreat to a CAT in a 3D set aims at 'mouth'. Dogs and rabbits keep 'head': their faces are side-on,
  and moving the fist to the muzzle hid more of the head (combo37 / vacc41, the corgi on the exam table: 55 / 46 %).
- tools/scenelib/approach.py: the wave 165 extra distance (the pet turns to the person) applies to cats too.

Two parts: street172 — giveTreat aims at 'mouth', acting_check passes in full (the cat's head shows at the treat); mouth172 — on the
page, the 'mouth' point is toward the side the cat faces and lower than 'head'."""
from .common import *
from .w171 import STREET171

PROBE172 = """(() => { const r = window.__rigs172, out = {};
  for (const facing of [-1, 1]) { const head = set.target(r.ong, r.meo, 'head', { facing }), mouth = set.target(r.ong, r.meo, 'mouth', { facing });
    out[facing] = { dx: mouth.x - head.x, dy: mouth.y - head.y }; }
  return JSON.stringify(out); })()"""


@case('treatmouth172', parts=('street172', 'mouth172'), uses=('script', 'acting_check'))
def treatmouth172(work, problems, part):
    path = os.path.join(work, f'{part}.txt')
    open(path, 'w', encoding='utf-8').write(STREET171)
    done = subprocess.run([sys.executable, os.path.join(HERE, 'script.py'), path], capture_output=True, text=True)
    if done.returncode != 0: problems.append(f'{part}: the script does not build: ' + (done.stderr or done.stdout).strip()[-400:]); return
    folder = os.path.join(work, part)
    page = os.path.join(folder, 'index.html')
    html = open(page, encoding='utf-8').read()
    if part == 'mouth172':
        mark = '    const tl = gsap.timeline('
        if mark not in html: problems.append(f'{part}: no timeline line to hook the probe on'); return
        open(page, 'w', encoding='utf-8').write(html.replace(mark, '    window.__rigs172 = { ong, meo };\n' + mark, 1))
        seen = page_eval(folder, PROBE172)
        if not seen: problems.append(f'{part}: the page did not run'); return
        seen = json.loads(seen)
        for facing, got in seen.items():
            # x: khung của người đưa (phải = dương); y: khung của người, đáy khung lớn hơn — mõm thấp hơn giữa mặt thì y lớn hơn
            if not (got['dx'] * int(facing) > 0): problems.append(f'{part}: facing {facing}: the mouth point is {got["dx"]:+.1f} from the face middle — want it toward the side the cat faces')
            if not (got['dy'] > 0): problems.append(f'{part}: facing {facing}: the mouth point is {got["dy"]:+.1f} below the face middle — want it lower')
        return
    if not re.search(r"[\['\"]giveTreat['\"], set\.target\(ong, meo, 'mouth'", html): problems.append(f'{part}: giveTreat does not aim at the cat\'s mouth')
    acted = subprocess.run([sys.executable, os.path.join(HERE, 'acting_check.py'), folder], capture_output=True, text=True)
    if 'acting_check:' not in acted.stdout: problems.append(f'{part}: acting_check did not run — {acted.stderr.strip()[-600:]}'); return
    lines = acted.stdout.splitlines()
    if not any('meo in view' in line and '✓' in line for line in lines): problems.append(f'{part}: no passing "meo in view" row at the treat')
    bad = [line for line in lines if '✗' in line]
    if bad: problems.append(f'{part}: ' + '\n'.join(bad)[-900:])
