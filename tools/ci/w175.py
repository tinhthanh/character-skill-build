"""Wave 175: the thermometer readout sits above the thermometer, not over the face of the person beside the pet (the clinic demo of
wave 174, vertical: a vet, a nurse, a man and his rabbit on the exam table).

takeTemp: the nurse holds the thermometer up at eye level, 0.6 head widths from her face toward the rabbit, and a card shows the
reading. The card was placed 118 frame units further out past her hand, so as not to cover her own face. That put "38.5°C" right over
the face of the vet on the other side of the rabbit.
- runtime/rig-svg.js `_drawReadout`: a card held in a hand (`side`) sits right above the hand, its tip `READOUT_ABOVE175` frame units
  up, moved `READOUT_IN175` toward the holder's face, and at least `READOUT_HEAD175` above the top of the holder's head. Just moving
  it in put it over the nurse's own hair, and the check page's takeTemp unit ("the reading covers the face") failed.

One part, clinic175: through the reading, the card's box never overlaps the vet's head box, and its middle stays within half a head
width of the nurse's hand."""
from .common import *
from .w174 import CLINIC174

PROBE175 = """(() => { const r = window.__rigs175, tl = window.__timelines[Object.keys(window.__timelines)[0]], out = { seen: 0, overlap: 0, far: 0, worst: 0 };
  const turn = talk.turns.find((t) => t.rig === r.y_ta && t.steps.some((s) => s.name === 'takeTemp'));
  if (!turn) return JSON.stringify({ none: true });
  const step = turn.steps.find((s) => s.name === 'takeTemp');
  for (let t = step.start; t <= step.start + step.duration; t += 0.1) {
    tl.seek(t); r.y_ta.apDung(); r.bac_si.apDung();
    const card = r.y_ta.el.readout; if (!card || card.style.display === 'none') continue;
    const a = card.getBoundingClientRect(), b = r.bac_si.el.dau.getBoundingClientRect();
    if (!a.width || !b.width) continue;
    out.seen++;
    const ix = Math.max(0, Math.min(a.right, b.right) - Math.max(a.left, b.left)), iy = Math.max(0, Math.min(a.bottom, b.bottom) - Math.max(a.top, b.top));
    if (ix * iy > 0) { out.overlap++; out.worst = Math.max(out.worst, ix * iy / (a.width * a.height)); }
    const hands = ['L', 'R'].map((k) => r.y_ta.el['coTay' + k]).filter(Boolean).map((h) => h.getBoundingClientRect());
    const head = r.y_ta.el.dau.getBoundingClientRect(), mid = (a.left + a.right) / 2;
    if (!hands.some((h) => Math.abs((h.left + h.right) / 2 - mid) <= 0.5 * head.width)) out.far++;
  }
  return JSON.stringify(out); })()"""


@case('readout175', parts=('clinic175',), uses=('script',))
def readout175(work, problems, part):
    path = os.path.join(work, f'{part}.txt')
    open(path, 'w', encoding='utf-8').write(CLINIC174)
    done = subprocess.run([sys.executable, os.path.join(HERE, 'script.py'), path], capture_output=True, text=True)
    if done.returncode != 0: problems.append(f'{part}: the script does not build: ' + (done.stderr or done.stdout).strip()[-400:]); return
    folder = os.path.join(work, part)
    page = os.path.join(folder, 'index.html')
    html, mark = open(page, encoding='utf-8').read(), '    const tl = gsap.timeline('
    if mark not in html: problems.append(f'{part}: no timeline line to hook the probe on'); return
    open(page, 'w', encoding='utf-8').write(html.replace(mark, '    window.__rigs175 = { y_ta, bac_si };\n' + mark, 1))
    seen = page_eval(folder, PROBE175)
    if not seen: problems.append(f'{part}: the page did not run'); return
    seen = json.loads(seen)
    if seen.get('none'): problems.append(f'{part}: no takeTemp turn of the nurse'); return
    if not seen['seen']: problems.append(f'{part}: the readout never shows'); return
    if seen['overlap']: problems.append(f'{part}: the readout covers the vet\'s head at {seen["overlap"]} of {seen["seen"]} moments (up to {seen["worst"] * 100:.0f} % of the card)')
    if seen['far']: problems.append(f'{part}: the readout is more than half a head width from the nurse\'s hand at {seen["far"]} of {seen["seen"]} moments')
