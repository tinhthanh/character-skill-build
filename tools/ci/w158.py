"""Wave 158: the nurse's arms keep off the poodle's face at the spa (the text script of wave 56 — dress, harness, bandana, bow, perfume).

The poodle stands on the table facing out at us, so its head sits between the nurse and its scruff. Two poses crossed it:
- tieBow / sprayPerfume: the far hand that steadies the pet went to the SCRUFF — the whole arm lay across its muzzle (tieBow moment: head
  only 65 % shown, 59 % in one run; least 60 %).
- sprayPerfume: the bottle pointed sideways at the back from a hand's width off, so the spraying arm crossed its face on all three puffs.
- runtime/person/spa56.js `_steady158`: the steadying hand rests on the CHEST, `STEADY158` (12) below the middle of the collar (`neck56`).
  Without a pet the old scruff point stays.
- sprayPerfume holds the bottle ABOVE the back, nozzle down (`armDown` + `gadgetTurn`, like tieBow): the arm passes over the head and the
  mist falls onto the coat.

One part: the text script. At every puff the spraying wrist is above the top of the poodle's head; at the bow moment its head shows at least
`HEAD158` %; acting_check passes in full."""
from .common import *
from .w56 import TEXT56

HEAD158 = 75          # % of the poodle's head in view at the tieBow moment (was 65; 85 after the change)

PROBE158 = """(() => { const { y_ta, cho } = window.__rigs158, tl = Object.values(window.__timelines)[0], out = [];
  for (let t = 0; t < tl.duration(); t += 0.05) {
    tl.seek(t, false);
    const side = ['L', 'R'].find((k) => (+y_ta.s['mist56' + k] || 0) > 0.5);
    if (!side) continue;
    const wrist = y_ta.el['coTay' + side].getBoundingClientRect(), eyes = [cho.el.matL, cho.el.matR].map((e) => e.getBoundingClientRect());
    out.push([+t.toFixed(2), Math.round(wrist.top + wrist.height / 2), Math.round(Math.min(...eyes.map((r) => r.top)))]);
  }
  return JSON.stringify(out); })()"""


@case('spaface158', parts=('spaface158',), uses=('script', 'pets', 'acting_check'))
def spaface158(work, problems, part):
    path = os.path.join(work, f'{part}.txt')
    open(path, 'w', encoding='utf-8').write(TEXT56)
    done = subprocess.run([sys.executable, os.path.join(HERE, 'script.py'), path], capture_output=True, text=True)
    if done.returncode != 0: problems.append(f'{part}: the script does not build: ' + (done.stderr or done.stdout).strip()[-400:]); return
    folder = os.path.join(work, part)
    acted = subprocess.run([sys.executable, os.path.join(HERE, 'acting_check.py'), folder], capture_output=True, text=True)
    if 'acting_check:' not in acted.stdout: problems.append(f'{part}: acting_check did not run — {acted.stderr.strip()[-600:]}'); return
    bad = [line for line in acted.stdout.splitlines() if '✗' in line]
    if bad: problems.append(f'{part}: ' + '\n'.join(bad)[-900:])
    moments = json.load(open(os.path.join(folder, 'moments.json'), encoding='utf-8'))
    bow = next((m['t'] for m in moments if m.get('what') == 'y_ta tieBow cho'), None)
    head = re.search(rf'cho in view at {bow} s — \d+ % of cho shows, head (\d+) %', acted.stdout) if bow is not None else None
    if not head: problems.append(f'{part}: no "cho in view" row at the tieBow moment ({bow})')
    elif int(head.group(1)) < HEAD158: problems.append(f'{part}: at the tieBow moment ({bow} s) only {head.group(1)} % of the poodle\'s head shows (least {HEAD158} %) — an arm across its face?')
    page = os.path.join(folder, 'index.html')
    html, mark = open(page, encoding='utf-8').read(), '    const tl = gsap.timeline('
    if mark not in html: problems.append(f'{part}: no timeline line to hook the probe on'); return
    open(page, 'w', encoding='utf-8').write(html.replace(mark, '    window.__rigs158 = { y_ta, cho };\n' + mark, 1))
    seen = page_eval(folder, PROBE158)
    if not seen: problems.append(f'{part}: the page did not run'); return
    puffs = json.loads(seen)
    if not puffs: problems.append(f'{part}: no puff of mist found in the timeline'); return
    low = [p for p in puffs if p[1] >= p[2]]
    if low: problems.append(f'{part}: the spraying wrist is not above the poodle\'s head at {len(low)} of {len(puffs)} puff frames (t, wrist y, head top: {low[:3]}) — the arm crosses its face')
