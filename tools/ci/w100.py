"""Wave 100: a scared face gets its close shot again (after the wave 99 demo — the boy in front of the TV said "Trời ơi, ma... ma hả em?"
scared; wave 99 took wave 72's four moods out of the plain spoken lines (`talk95`) so the TV behind stayed whole at the moment the face
is looked at, and the camera backed off to his full shot: distance 554 against 382 for his other close shots).

acting_check's furniture rule (`check_props`) let no important piece of furniture be cut at a moment that is looked at. A moment that
only looks at a FACE (`face72`: smug, scared, disgusted, smitten) inside a close shot of that same person (`how: close`, narrower than
85 % of the full shot) now lets the furniture behind be cut at the edge, as in every close shot (`face100`). The four moods are plain
spoken lines again.

Two parts: the wave 99 demo script — the scared line is a close shot as tight as the boy's other one, and acting_check passes it with the
TV "behind a face in its close shot"; and the rule itself on made-up probes — the same cut TV is still wrong in a medium shot, in a close
shot of somebody else, or for a moment that looks at an action."""
from .common import *
from .w99 import WORDS99


@case('face100', parts=('words100', 'rule100'), uses=('camera', 'acting_check', 'script', 'mood'))
def face100(work, problems, part):
    if part == 'rule100':
        sys.path.insert(0, HERE)
        import acting_check
        tv = [{'name': 'tv', 'edge': 'right', 'shown': 0.74}]
        face = {'t': 15.2, 'what': 'anh scared', 'check': {'kind': 'face72', 'name': 'scared', 'who': 'anh'}}
        close = {'t': 13.5, 'end': 16.9, 'size': 'medium', 'subjects': ['anh'], 'how': 'close', 'ratio': 0.69, 'final': 0.69}
        cases = [('a scared face in his own close shot', face, [close], True),
                 ('a scared face in a medium shot', face, [{**close, 'how': 'medium'}], False),
                 ('a scared face in the girl\'s close shot', face, [{**close, 'subjects': ['be']}], False),
                 ('a scared face in a close shot backed off to the full shot', face, [{**close, 'final': 0.95}], False),
                 ('an action in his close shot', {**face, 'check': {'kind': 'moon93', 'name': 'eatMooncake', 'who': 'anh'}}, [close], False),
                 ('a scared face after his close shot', {**face, 't': 17.5}, [close], False)]
        for what, moment, log, want in cases:
            got = acting_check.check_props('x', [moment], {float(moment['t']): tv}, log)
            if not got or got[0]['ok'] != want: problems.append(f'rule100: {what} — the cut TV is ' + ('wrong' if got and not got[0]['ok'] else 'accepted') + f', want {"accepted" if want else "wrong"} — {got}')
        return
    path = os.path.join(work, 'words100.txt')
    open(path, 'w', encoding='utf-8').write(WORDS99)
    done = subprocess.run([sys.executable, os.path.join(HERE, 'script.py'), path], capture_output=True, text=True)
    if done.returncode != 0: problems.append('words100: the script does not build: ' + (done.stderr or done.stdout).strip()[-400:]); return
    folder = os.path.join(work, 'words100')
    acted = subprocess.run([sys.executable, os.path.join(HERE, 'acting_check.py'), folder], capture_output=True, text=True)
    if acted.returncode != 0: problems.append('words100: ' + ('\n'.join(line for line in acted.stdout.splitlines() if '✗' in line)[-900:] or acted.stderr.strip()[-900:]))
    shots = page_eval(folder, '(window.__set.shotLog || []).concat(window.__set.closeLog || [])')
    if not isinstance(shots, list): problems.append(f'words100: could not probe the scene — {shots}'); return
    lines = json.load(open(os.path.join(folder, 'timings.json'), encoding='utf-8'))['lines']
    scared = lines[3]      # "Trời ơi, ma... ma hả em?"
    mine = [s for s in shots if s['subjects'] == ['anh']]
    during = [s for s in mine if s['t'] - 0.6 <= scared['start'] < s['end']]
    others = [s for s in mine if s not in during and s['how'] == 'close']
    if not during: problems.append(f'words100: no shot of the boy for his scared line at {scared["start"]:g} s — {mine}'); return
    shot = during[0]
    if shot['how'] != 'close' or shot.get('final', 1) >= 0.85:
        problems.append(f'words100: the boy\'s scared line is a {shot["how"]} shot, {shot.get("final", 1) * 100:.0f} % of the full shot — want a close shot')
    if others and shot.get('distance', 1e9) > 1.15 * max(s['distance'] for s in others):
        problems.append(f'words100: the scared close shot stands at {shot.get("distance")}, his other close shots at {[s["distance"] for s in others]}')
    if not any('behind a face in its close shot' in line and 'anh scared' in line for line in acted.stdout.splitlines()):
        problems.append('words100: acting_check does not note the TV behind the scared face as allowed — ' + ('\n'.join(line for line in acted.stdout.splitlines() if 'scared' in line))[-500:])
