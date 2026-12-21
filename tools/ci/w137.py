"""Wave 137: a person walking over to someone at another depth for a pair action steps into their plane (wave 135's country-yard demo,
vertical: the girl at z −560 walks over to hug her granny, who sits on the bamboo bed at z −808 — they hugged across 250 units of depth,
the girl's arm reaching into the air in front of the granny's hip; acting_check: "be's L hand 1.5 % outside ba's body").

tools/scenelib/approach.py `walk_into_reach`: the walk closer only moved along x. For a pair action (hug, high five, pat on the shoulder,
whisper, handing over) with a person whose plane is more than 60 units away, the walker now changes depth DURING that walk (`set.depth`,
over the walk's own duration). Someone seated on a box (the granny on the bed) is met `SEATED_FRONT137` (50) in front of the box face —
in their exact plane the box is drawn over the walker.

One part: the demo — acting_check passes but for the stretch while carrying the cat (an open fault of its own); during the hug the girl
stands within 80 units of depth of the granny's plane and in front of her (nearer the camera)."""
from .common import *
from .w135 import YARD135

KNOWN = ('be yawnStretch',)

PROBE = ("(() => { try { const set = window.__set, tl = Object.values(window.__timelines)[0], turns = window.__sceneTimings.turns, out = [];"
         " const hug = turns[4]; for (let t = hug[0] + 0.8; t < hug[1] - 0.6; t += 0.4) { tl.seek(t, false); const ps = set.actingProbe(), be = ps.find((a) => a.name === 'be'), ba = ps.find((a) => a.name === 'ba');"
         "  if (be && ba && be.room && ba.room) out.push([+t.toFixed(2), be.room.z, ba.room.z]); }"
         " return out; } catch (e) { return String(e.stack); } })()")


@case('plane137', parts=('plane137',), uses=('script', 'pets', 'acting_check'))
def plane137(work, problems, part):
    path = os.path.join(work, f'{part}.txt')
    open(path, 'w', encoding='utf-8').write(YARD135)
    done = subprocess.run([sys.executable, os.path.join(HERE, 'script.py'), path], capture_output=True, text=True)
    if done.returncode != 0: problems.append(f'{part}: the script does not build: ' + (done.stderr or done.stdout).strip()[-400:]); return
    folder = os.path.join(work, part)
    acted = subprocess.run([sys.executable, os.path.join(HERE, 'acting_check.py'), folder], capture_output=True, text=True)
    bad = [line for line in acted.stdout.splitlines() if '✗' in line and not any(k in line for k in KNOWN)]
    if bad or 'acting_check:' not in acted.stdout: problems.append(f'{part}: ' + ('\n'.join(bad)[-900:] or acted.stderr.strip()[-900:]))
    got = page_eval(folder, PROBE)
    if not isinstance(got, list) or len(got) < 3: problems.append(f'{part}: could not probe the hug — {str(got)[:300]}'); return
    for t, z_be, z_ba in got:
        if not (0 <= z_be - z_ba <= 80): problems.append(f'{part}: at {t} s, hugging, the girl stands at z {z_be:.0f} and her granny at z {z_ba:.0f} — want the girl 0…80 in front of her'); return
