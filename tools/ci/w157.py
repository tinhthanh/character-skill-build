"""Wave 157: bare arms get an outline (street of wave 152 — the man holds out a hand for the dog to lick).

His arm reached out to the side away from the light. The body shading tints that side with the cool shadow colour (52,82,140 at
34 %): skin turned a grey lilac (184,170,170), as light as the floor tiles. Bare skin had no outline (`_Vda`: only clothes had one),
so the arm read as see-through.
- runtime/rig-svg.js `_Vtay`: bare arms are outlined too, the way long sleeves are (`_armBody`: an outline-only copy under the arm,
  erased at the shoulder cap where it lies on the shirt).
- `SHORT_CAP157` (person/shared.js): in a short-sleeved top, the erased shoulder area reaches past the sleeve hem. Without it the
  inner edge of the sleeve, lying on the shirt, kept a black line, as if the sleeve were stuck on.
- `BARE_EDGE157` 0.35: the bare-arm outline is thinner than the clothes' (full width: spa56 dog head 67 → 59 %, least 60 %; bath42f
  cat 72 → 68 %, least 70 %). The copy of a hand drawn over a pet keeps its outline (without: groom50c hand only 59 % shown).

Tried and dropped: shading the dark side with `mix-blend-mode: multiply`. The arm only went from (184,170,170) to (183,165,156):
still the floor's grey.

One part: the street demo. In the page, the man's arm has its outline copy and the solid part of the shoulder area reaches the sleeve
hem. acting_check passes in full."""
from .common import *
from .w152 import STREET152

PROBE157 = """(() => { const anh = window.__rigs157.anh, p = anh.id, out = {};
  for (const ben of ['L', 'R']) {
    const use = anh.svg.querySelector(`use[href="#${p}-arm${ben}"]`), cap = anh.el['cap' + ben];
    out[ben] = { outline: !!use && /vienTay/.test(use.getAttribute('filter') || ''), r: +cap.getAttribute('r') };
  }
  out.sleeve = 24 * anh.nv.daiTayAo * anh.nv.daiCanhTay; out.dayTay = anh.nv.dayTay; out.tayDai = !!anh.nv.tayDai;
  return JSON.stringify(out); })()"""


@case('barearm157', parts=('barearm157',), uses=('script', 'pets', 'acting_check'))
def barearm157(work, problems, part):
    path = os.path.join(work, f'{part}.txt')
    open(path, 'w', encoding='utf-8').write(STREET152)
    done = subprocess.run([sys.executable, os.path.join(HERE, 'script.py'), path], capture_output=True, text=True)
    if done.returncode != 0: problems.append(f'{part}: the script does not build: ' + (done.stderr or done.stdout).strip()[-400:]); return
    folder = os.path.join(work, part)
    page = os.path.join(folder, 'index.html')
    html, mark = open(page, encoding='utf-8').read(), '    const tl = gsap.timeline('
    if mark not in html: problems.append(f'{part}: no timeline line to hook the probe on'); return
    open(page, 'w', encoding='utf-8').write(html.replace(mark, '    window.__rigs157 = { anh };\n' + mark, 1))
    seen = page_eval(folder, PROBE157)
    if not seen: problems.append(f'{part}: the page did not run'); return
    seen = json.loads(seen)
    if seen['tayDai']: problems.append(f'{part}: the man wears long sleeves now — this case needs a bare-armed character')
    for ben in ('L', 'R'):
        if not seen[ben]['outline']: problems.append(f'{part}: the man\'s bare arm {ben} has no outline copy (use … filter=vienTay)')
        # Phần ĐẶC của vùng xoá (0,75 r) phải tới gấu tay áo (+ nửa bề ngang tay áo, ~12 × dayTay).
        if seen[ben]['r'] and 0.75 * seen[ben]['r'] < seen['sleeve'] + 4 * seen['dayTay']:
            problems.append(f'{part}: the shoulder area that erases the outline ({seen[ben]["r"]:.1f}, solid {0.75 * seen[ben]["r"]:.1f}) stops short of the sleeve hem ({seen["sleeve"]:.1f})')
    acted = subprocess.run([sys.executable, os.path.join(HERE, 'acting_check.py'), folder], capture_output=True, text=True)
    if 'acting_check:' not in acted.stdout: problems.append(f'{part}: acting_check did not run — {acted.stderr.strip()[-600:]}'); return
    bad = [line for line in acted.stdout.splitlines() if '✗' in line]
    if bad: problems.append(f'{part}: ' + '\n'.join(bad)[-900:])
