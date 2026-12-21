"""Wave 133: a bowl served later is not in the hand from the first frame (a living-room demo, landscape: the mother high-fives her son, later
feeds the dog — she held the red bowl from the very first frame, and the high five failed: "hand reaches — 17.5 % of height", her far hand
reaching across her body because the near one "held" the bowl).

Two causes:
- runtime/index.js `conversation`: every build (the trial build of each turn, then the real one) runs a character's whole chain from the
  start, restoring only its state `s`. `serveBowl` puts the bowl in the hand AT BUILD TIME (`setItem`: the held-item drawing in `nv`, the
  rest pose `NGHI`, `holds`), so every later build saw the bowl from the start. Each build now restores those too (`built133`).
- runtime/rig-svg.js: the "item shown" channel of an empty hand rested at 1, so an item given at build time by a later step showed from
  frame one. An empty hand now rests at 0; `setItem` (item shown) sets 1.

One part: the demo — acting_check passes (the high five meets); before the feeding turn no bowl shows in the mother's hand."""
from .common import *

HOME133 = """bối cảnh: phòng khách · khung: ngang
mẹ (mother) · bé (boy) · chó (golden)
bé (vui): Mẹ ơi, con được điểm mười!
mẹ (ngạc nhiên): Thật hả? Giỏi quá con trai!
mẹ → bé: đập tay
chó: [vẫy đuôi]
bé → chó: vuốt ve
mẹ (cười): Mực cũng mừng cho con kìa.
mẹ → chó: cho ăn
bé (vui): Tối nay mình ăn mừng nha mẹ!
mẹ → bé: xoa đầu
"""

PROBE = ("(() => { try { const tl = Object.values(window.__timelines)[0], turns = window.__sceneTimings.turns, out = [];"
         " const host = document.getElementById('me') || document.querySelector('[data-name=\"me\"]'); if (!host) return 'no host';"
         " const shown = (el) => { for (let n = el; n && n !== host; n = n.parentNode) { if (n.style && n.style.display === 'none') return false; const o = n.getAttribute && n.getAttribute('opacity'); if (o !== null && o !== undefined && parseFloat(o) < 0.02) return false; } return el.getBoundingClientRect().width > 0; };"
         " const serve = turns.find(([a, b]) => b - a > 3 && a > 20); const end = serve ? serve[0] : 0;"
         " for (let t = 0.5; t < end - 0.1; t += 0.5) { tl.seek(t, false); const held = [...host.querySelectorAll('[data-bowl42e]')].filter((el) => !el.closest('[data-bowls50c]') && shown(el)); out.push([+t.toFixed(2), held.length]); }"
         " return { end, out }; } catch (e) { return String(e.stack); } })()")


@case('bowl133', parts=('bowl133',), uses=('script', 'pets', 'acting_check'))
def bowl133(work, problems, part):
    path = os.path.join(work, f'{part}.txt')
    open(path, 'w', encoding='utf-8').write(HOME133)
    done = subprocess.run([sys.executable, os.path.join(HERE, 'script.py'), path], capture_output=True, text=True)
    if done.returncode != 0: problems.append(f'{part}: the script does not build: ' + (done.stderr or done.stdout).strip()[-400:]); return
    folder = os.path.join(work, part)
    acted = subprocess.run([sys.executable, os.path.join(HERE, 'acting_check.py'), folder], capture_output=True, text=True)
    if acted.returncode != 0: problems.append(f'{part}: ' + ('\n'.join(line for line in acted.stdout.splitlines() if '✗' in line)[-900:] or acted.stderr.strip()[-900:]))
    got = page_eval(folder, PROBE)
    if not isinstance(got, dict) or len(got.get('out') or []) < 20: problems.append(f'{part}: could not probe the mother\'s hands — {str(got)[:300]}'); return
    for t, held in got['out']:
        if held: problems.append(f'{part}: at {t} s, before the feeding turn ({got["end"]:.1f} s), a bowl shows in the mother\'s hand'); return
