"""Wave 142: the pet's reaction insert does not cut the person stroking it (wave 141's reception demo, vertical: "bé → chó: vuốt ve" —
the medium shot of the boy and the poodle is as wide as the full shot, so the camera shows the boy alone, then cuts to the poodle for its
reaction. The boy was kneeling right beside it, stroking it, and the insert showed 34 % of his head at the left edge — acting_check: "a
piece of be's head peeks in at the left edge", at 14.3 s and 17.29 s).

runtime/set3d.js `direct` (the reaction insert of a single shot): when the insert cuts people at the edge (`peopleCut44b`, over the insert's
span), try the medium shot of the person and the pet over that span. Use it if it cuts fewer people and differs clearly (> 15 % of camera
distance) from the single shot before it. In a vertical frame any shot holding the two side by side is as wide as the full shot, so it is not
held to the medium-shot width (`ruleLog` 'pair142').

One part: the demo — acting_check passes but for the medium shot of the mother and the boy kept as the full shot (an open fault: the poodle
in the foreground is cut by the bottom edge); a 'pair142' insert is used."""
from .common import *
from .w141 import DESK141

KNOWN = ('medium shot of me, be',)


@case('pairinsert142', parts=('pairinsert142',), uses=('script', 'pets', 'acting_check'))
def pairinsert142(work, problems, part):
    path = os.path.join(work, f'{part}.txt')
    open(path, 'w', encoding='utf-8').write(DESK141)
    done = subprocess.run([sys.executable, os.path.join(HERE, 'script.py'), path], capture_output=True, text=True)
    if done.returncode != 0: problems.append(f'{part}: the script does not build: ' + (done.stderr or done.stdout).strip()[-400:]); return
    folder = os.path.join(work, part)
    acted = subprocess.run([sys.executable, os.path.join(HERE, 'acting_check.py'), folder], capture_output=True, text=True)
    bad = [line for line in acted.stdout.splitlines() if '✗' in line and not any(k in line for k in KNOWN)]
    if bad or 'acting_check:' not in acted.stdout: problems.append(f'{part}: ' + ('\n'.join(bad)[-900:] or acted.stderr.strip()[-900:]))
    got = page_eval(folder, "(() => JSON.stringify(window.__set.ruleLog.filter((r) => r.rule === 'pair142')))()")
    try: used = json.loads(got) if isinstance(got, str) else got
    except ValueError: used = None
    if not isinstance(used, list) or not used: problems.append(f'{part}: no pair142 insert was tried — {str(got)[:300]}')
