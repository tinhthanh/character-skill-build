"""Wave 132: no step back between two jobs on the same pet (wave 131's clinic demo, vertical: the vet examines the cat, steps back 86, then
walks 80 straight back to it to clean its ears — a wasted walk to and fro, and the step back took her out at the left edge of the medium
shot at 15.5 s).

tools/scenelib/script_turns.py `_step_back_after`: after `examine` / `giveTreat` the person steps back to where they stood (so they do not
hide the pet for the rest of the scene). When the NEXT script entry has the same person working on the same pet, they now stay where they
are (tools/scenelib/approach.py records the pet with the step back).

One part: the clinic demo — acting_check passes; the built page has no step back between the vet's examine and cleanEars; from the examine
to the end of the ear cleaning the vet's head is never cut by the frame edge."""
from .common import *
from .w131 import CLINIC131

PROBE = ("(() => { try { const set = window.__set, tl = Object.values(window.__timelines)[0], turns = window.__sceneTimings.turns, W = innerWidth, out = [];"
         " for (let t = turns[3][0] + 0.2; t < turns[4][1] - 0.2; t += 0.25) { tl.seek(t, false); const p = set.actingProbe().find((a) => a.name === 'bac_si');"
         "  if (p && p.headBox) out.push([+t.toFixed(2), p.headBox.x0, p.headBox.x1]); }"
         " return { W, out }; } catch (e) { return String(e.stack); } })()")


@case('noback132', parts=('noback132',), uses=('script', 'pets', 'acting_check'))
def noback132(work, problems, part):
    path = os.path.join(work, f'{part}.txt')
    open(path, 'w', encoding='utf-8').write(CLINIC131)
    done = subprocess.run([sys.executable, os.path.join(HERE, 'script.py'), path], capture_output=True, text=True)
    if done.returncode != 0: problems.append(f'{part}: the script does not build: ' + (done.stderr or done.stdout).strip()[-400:]); return
    folder = os.path.join(work, part)
    acted = subprocess.run([sys.executable, os.path.join(HERE, 'acting_check.py'), folder], capture_output=True, text=True)
    if acted.returncode != 0: problems.append(f'{part}: ' + ('\n'.join(line for line in acted.stdout.splitlines() if '✗' in line)[-900:] or acted.stderr.strip()[-900:]))
    html = open(os.path.join(folder, 'index.html'), encoding='utf-8').read()
    between = re.search(r'"examine", set\.target\(bac_si, meo\)\]\],(.*?)"cleanEars"', html, re.S)
    if not between: problems.append(f'{part}: the built page has no examine followed by cleanEars'); return
    if 'steps back' in between.group(1): problems.append(f'{part}: the vet steps back between examine and cleanEars on the same cat: {between.group(1).strip()[:200]}')
    got = page_eval(folder, PROBE)
    if not isinstance(got, dict) or not got.get('out'): problems.append(f'{part}: could not probe the vet — {str(got)[:300]}'); return
    W = got['W']
    for t, x0, x1 in got['out']:
        if x0 < -2 or x1 > W + 2: problems.append(f'{part}: at {t} s the vet\'s head is cut by the frame edge ({x0:.0f}…{x1:.0f} in {W})'); return
