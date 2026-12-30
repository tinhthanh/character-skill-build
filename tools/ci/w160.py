"""Wave 160: a pet steps clear of a person standing over it before its own close shot (street of wave 152 — the dog barks at the end).

After patting her shoulder the man stood right where the dog was (same depth, his body over 88 % of the dog's width on screen). The
dog's own close shot does not dodge people (`avoid: []`, so `headless44b` does not run either): the bark was framed on his headless
legs and torso, the dog half behind them.
- tools/scenelib/approach.py `solo_clear160` (called for pet turns in script_turns): a pet turn made only of `PET_CLOSE` actions with no
  target, and a standing person who WALKED there (x off their starting spot) within `SOLO_NEAR160` (0.2) × their height in x and
  `SOLO_DEPTH160` (60) in depth → the pet walks first to the nearest spot at least `SOLO_ROOM160` (0.45) × height from every standing
  person in that plane (0.2 alone left the man over 67 % of the dog). People the script places beside a pet stay a choice of the author
  (pets40b: the cat beside the girl — moved, it stood by the TV and its close shot cut the TV). Carried pets and pets on furniture stay.
  A first try at 0.45 for both broke pets35, pets40b, home41, home57 and combo70 (dogs and cats meant to stand by a person).
One part: the street demo. The page has the dog's step aside; at the bark moment no person's body covers more than `COVER160` of the
dog's width; acting_check passes in full."""
from .common import *
from .w152 import STREET152

COVER160 = 0.15

PROBE160 = """(() => { const set = window.__set, tl = Object.values(window.__timelines)[0], t = %s; tl.seek(t, false); set.update();
  const p = set.actingProbe(), dog = p.find((c) => c.name === 'cho');
  return JSON.stringify(p.filter((c) => c.name !== 'cho' && c.body).map((c) => [c.name, Math.max(0, Math.min(c.body.x1, dog.body.x1) - Math.max(c.body.x0, dog.body.x0)) / (dog.body.x1 - dog.body.x0),
    Math.max(0, Math.min(c.body.y1, dog.body.y1) - Math.max(c.body.y0, dog.body.y0)) / (dog.body.y1 - dog.body.y0)])); })()"""


@case('soloclear160', parts=('soloclear160',), uses=('script', 'pets', 'acting_check'))
def soloclear160(work, problems, part):
    path = os.path.join(work, f'{part}.txt')
    open(path, 'w', encoding='utf-8').write(STREET152)
    done = subprocess.run([sys.executable, os.path.join(HERE, 'script.py'), path], capture_output=True, text=True)
    if done.returncode != 0: problems.append(f'{part}: the script does not build: ' + (done.stderr or done.stdout).strip()[-400:]); return
    folder = os.path.join(work, part)
    html = open(os.path.join(folder, 'index.html'), encoding='utf-8').read()
    if 'cho steps clear of anh' not in html: problems.append(f'{part}: the dog does not step clear of the man before it barks')
    moments = json.load(open(os.path.join(folder, 'moments.json'), encoding='utf-8'))
    bark = next((m['t'] for m in moments if m.get('what') == 'cho bark'), None)
    if bark is None: problems.append(f'{part}: no "cho bark" moment'); return
    seen = page_eval(folder, PROBE160 % bark)
    if not seen: problems.append(f'{part}: the page did not run'); return
    for name, across, down in json.loads(seen):
        if across > COVER160 and down > COVER160: problems.append(f'{part}: at the bark ({bark} s) {name} covers {across:.0%} of the dog\'s width (least {COVER160:.0%}) — a person standing over it')
    acted = subprocess.run([sys.executable, os.path.join(HERE, 'acting_check.py'), folder], capture_output=True, text=True)
    if 'acting_check:' not in acted.stdout: problems.append(f'{part}: acting_check did not run — {acted.stderr.strip()[-600:]}'); return
    bad = [line for line in acted.stdout.splitlines() if '✗' in line]
    if bad: problems.append(f'{part}: ' + '\n'.join(bad)[-900:])
