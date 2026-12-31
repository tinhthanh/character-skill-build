"""Wave 168: the granny in front of the pharmacy counter stays in the frame while she takes the bag (a new pharmacy demo, vertical: a
pharmacist, a granny and her cat).

The pharmacist stands behind the counter (z −620), the granny in front of it (z −380). The medium shot of the bag passing ("core",
0.8 × the full shot) was framed from where they stand in the room. The granny, 240 units nearer the camera, shows bigger and farther
from the middle of the frame than that, so she was cut at the right edge (acting_check: 77 % shows).
- runtime/set3d.js `frameOn`: when the subjects stand more than `DEPTH_SPLIT168` apart in depth, the width of each one's region is
  brought into the subjects' plane (as `inPlane` does for other people) and the shot solved again — medium and close shots of
  standing people only.
- tools/scenelib/approach.py `across_counter168`: no "a hand only reaches in its own plane: give them the same z" note for a hand
  reaching across a counter (one behind it, one in front, ≤ `COUNTER_REACH168` apart). acting_check already allows that ("across the
  counter"), and the pharmacy preset itself stands them so.

Two parts: the demo — no depth note, the granny whole at the bag, acting_check passes in full; counter — `across_counter168` is true
across a counter, false with no counter, false on the same side or too far apart."""
from .common import *

SHOP168 = """bối cảnh: nhà thuốc · khung: dọc
dược sĩ (pharmacist) · bà (granny) · mèo (cat)
bà (lo lắng): Con mèo nhà bà bị ve, cháu có thuốc gì không?
dược sĩ (cười): Dạ có ạ, bà dùng thuốc nhỏ gáy này nha.
dược sĩ → bà: đưa túi thuốc
bà → mèo: vuốt ve
mèo: [kêu meo]
bà (vui): Cảm ơn cháu nhé!
dược sĩ → bà: vẫy tay
"""


@case('counterbag168', parts=('shop168', 'counter168'), uses=('script', 'acting_check'))
def counterbag168(work, problems, part):
    if part == 'counter168':
        sys.path.insert(0, HERE)
        from scenelib.approach import across_counter168
        box = {'name': 'counter', 'x': -200, 'width': 400, 'z': -460, 'depth': 120}
        for name, boxes, a, b, want in (('across', [box], {'x': 0, 'z': -620}, {'x': 150, 'z': -380}, True),
                                        ('no counter', [], {'x': 0, 'z': -620}, {'x': 150, 'z': -380}, False),
                                        ('same side', [box], {'x': 0, 'z': -380}, {'x': 150, 'z': -300}, False),
                                        ('too deep', [box], {'x': 0, 'z': -900}, {'x': 150, 'z': -380}, False),
                                        ('beside it', [box], {'x': 0, 'z': -620}, {'x': 600, 'z': -380}, False)):
            got = across_counter168({'boxes': boxes}, a, b)
            if got != want: problems.append(f'{part}: {name}: across_counter168 gave {got}, want {want}')
        return
    path = os.path.join(work, f'{part}.txt')
    open(path, 'w', encoding='utf-8').write(SHOP168)
    done = subprocess.run([sys.executable, os.path.join(HERE, 'script.py'), path], capture_output=True, text=True)
    if done.returncode != 0: problems.append(f'{part}: the script does not build: ' + (done.stderr or done.stdout).strip()[-400:]); return
    said = done.stdout + done.stderr
    if 'reaches only in its own plane' in said or 'A hand only reaches in its own plane' in said: problems.append(f'{part}: the build still asks for the same z across the counter')
    folder = os.path.join(work, part)
    acted = subprocess.run([sys.executable, os.path.join(HERE, 'acting_check.py'), folder], capture_output=True, text=True)
    if 'acting_check:' not in acted.stdout: problems.append(f'{part}: acting_check did not run — {acted.stderr.strip()[-600:]}'); return
    lines = acted.stdout.splitlines()
    if not any('people inside the frame' in line and 'handOverBag' in line and '✓' in line for line in lines): problems.append(f'{part}: no passing "people inside the frame" row at the bag')
    bad = [line for line in lines if '✗' in line]
    if bad: problems.append(f'{part}: ' + '\n'.join(bad)[-900:])
