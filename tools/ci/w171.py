"""Wave 171: a treat in the hand never turns into a penlight (a new street demo at night, vertical: a grandpa, a boy and a calico
cat).

The small tool in a hand is a number code, `gadgetL/R` (1 the exam penlight, 2 a treat, 5 a torch…), and every drawing reads
`Math.round` of it. "ông → mèo: cho bánh" (giveTreat) puts the treat (2) in the grandpa's hand, then takes it away (0). But between
the two values the number passes through the other codes: at 25.44 s it was 1.2, and the hand showed the lit exam penlight for a
frame, its glow over the cat's head. Closing back to rest (`_khep` tweens `gadget` too) does the same with any tool.
- runtime/rig-svg.js `apDung`: a gadget value more than `GADGET_SNAP171` from a whole number is drawn as an empty hand. The value is
  set aside on the raw state, not through the `rig.s` Proxy, which would ask for another redraw. The real value is put back for the
  tweens afterwards.

One part, street171, with two checks:
- the grandpa's hand, sampled every 10 ms through the whole giveTreat, shows only the treat or nothing;
- `gadgetR = 1.2` set straight on the grandpa draws no tool, and `rig.s` still reads 1.2 after the draw."""
from .common import *

STREET171 = """bối cảnh: đường phố · ánh sáng: tối · khung: dọc
ông (grandpa) · bé (boy) · mèo (calico)
bé (vui): Ông ơi, có con mèo con ở gốc cây kìa!
ông (lo lắng): Chắc nó đói rồi, cháu lại xem nó đi.
bé → mèo: vuốt ve
mèo: [kêu meo]
ông → mèo: cho bánh
bé → mèo: bế
ông (cười): Mình đưa nó về nhà nhé!
bé (vui): Dạ!
"""

PROBE171 = """(() => { const ong = window.__rigs171.ong, tl = window.__timelines[Object.keys(window.__timelines)[0]], out = { kinds: {}, found: false };
  const shown = () => { const box = ong.el.gadgetR; if (!box || box.style.display === 'none') return 0;
    const on = [...box.children].find((c) => c.style.display !== 'none'); return on ? +on.getAttribute('data-gadget') : 0; };
  const turn = talk.turns.find((t) => t.rig === ong && t.steps.some((s) => s.name === 'giveTreat'));
  if (turn) { const step = turn.steps.find((s) => s.name === 'giveTreat'); out.found = true;
    for (let t = step.start; t <= step.start + step.duration + 0.3; t += 0.01) { tl.seek(t); ong.apDung(); const k = shown(); out.kinds[k] = (out.kinds[k] || 0) + 1; } }
  tl.seek(0); ong.s.gadgetR = 1.2; ong.apDung(); out.half = shown(); out.kept = ong.s.gadgetR; ong.s.gadgetR = 0; ong.apDung();
  return JSON.stringify(out); })()"""


@case('gadget171', parts=('street171',), uses=('script',))
def gadget171(work, problems, part):
    path = os.path.join(work, f'{part}.txt')
    open(path, 'w', encoding='utf-8').write(STREET171)
    done = subprocess.run([sys.executable, os.path.join(HERE, 'script.py'), path], capture_output=True, text=True)
    if done.returncode != 0: problems.append(f'{part}: the script does not build: ' + (done.stderr or done.stdout).strip()[-400:]); return
    folder = os.path.join(work, part)
    page = os.path.join(folder, 'index.html')
    html, mark = open(page, encoding='utf-8').read(), '    const tl = gsap.timeline('
    if mark not in html: problems.append(f'{part}: no timeline line to hook the probe on'); return
    open(page, 'w', encoding='utf-8').write(html.replace(mark, '    window.__rigs171 = { ong };\n' + mark, 1))
    seen = page_eval(folder, PROBE171)
    if not seen: problems.append(f'{part}: the page did not run'); return
    seen = json.loads(seen)
    if not seen['found']: problems.append(f'{part}: no giveTreat turn of the grandpa'); return
    kinds = {int(k): n for k, n in seen['kinds'].items()}
    if not kinds.get(2): problems.append(f'{part}: the treat never shows in the grandpa\'s hand ({kinds})')
    wrong = {k: n for k, n in kinds.items() if k not in (0, 2)}
    if wrong: problems.append(f"{part}: another tool shows in the hand during giveTreat — {wrong} (samples of 10 ms)")
    if seen['half']: problems.append(f'{part}: halfway: gadgetR = 1.2 draws tool {seen["half"]}, want an empty hand')
    if abs(seen['kept'] - 1.2) > 1e-9: problems.append(f'{part}: halfway: rig.s.gadgetR reads {seen["kept"]} after the draw, want 1.2 (the value for the tweens)')
