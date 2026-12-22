"""Wave 139: a person behind a box comes out to reach a pet on the floor in front of it (a pharmacy demo, horizontal: the pharmacist stands
behind the counter at z −620, the corgi on the floor in front of it — "dược sĩ → chó: nghe tim" — and she listened from behind the counter.
acting_check: "duoc_si's hand on cho in view — 1 % of the hand shows", "hand rests on cho — 0 %", "hand reaches — 16.7 % of height").

tools/scenelib/approach.py `come_out139`: when the person stands behind a box and the floor pet is in front of it, the walk into reach
goes along behind the box to its end, then comes out in front to the pet, stepping into the pet's plane during that walk (`set.depth`
with `between`, so the depth follows the walk's own x — no sliding while standing). tools/scenelib/script_turns.py `_step_back_after`
then walks back behind the box the same way. tools/scenelib/timeline.py places the pet at the plane where it is REACHED (`_reach_z139`),
not the person's last plane (back behind the counter). runtime/person/care.js `listen`: a held item in the near hand is put down while
listening (the stethoscope goes in the far hand). runtime/set3d.js `settleDepths` samples 120 times a second (was 30).

One part: the demo — acting_check passes but for one medium shot kept as the full shot (an open framing fault, also on the old code);
the pharmacist is in the corgi's plane while she listens and back behind the counter by the end."""
from .common import *

SHOP139 = """bối cảnh: nhà thuốc · khung: ngang
dược sĩ (pharmacist) · ông (grandpa) · chó (corgi)
ông (lo lắng): Cô ơi, con chó nhà tôi bị ho mấy hôm nay.
dược sĩ (cười): Bác đừng lo, để cháu xem cho bé nhé.
dược sĩ → chó: nghe tim
chó: [vẫy đuôi]
dược sĩ: Phổi bé ổn, chỉ cảm nhẹ thôi bác ạ.
dược sĩ → ông: đưa thuốc
ông (vui): Cảm ơn cô nhiều lắm!
ông → chó: vuốt ve
"""

KNOWN = ('not kept as the full shot',)

PROBE = ("(() => { try { const set = window.__set, tl = Object.values(window.__timelines)[0], turns = window.__sceneTimings.turns, out = [];"
         " turns.forEach((tt) => { tl.seek((tt[0] + tt[1]) / 2, false); const ps = set.actingProbe(), d = ps.find((a) => a.name === 'duoc_si'), c = ps.find((a) => a.name === 'cho');"
         "  if (d && c && d.room && c.room) out.push([+tt[0].toFixed(2), d.room.z, c.room.z]); });"
         " return out; } catch (e) { return String(e.stack); } })()")


@case('comeout139', parts=('comeout139',), uses=('script', 'pets', 'acting_check'))
def comeout139(work, problems, part):
    path = os.path.join(work, f'{part}.txt')
    open(path, 'w', encoding='utf-8').write(SHOP139)
    done = subprocess.run([sys.executable, os.path.join(HERE, 'script.py'), path], capture_output=True, text=True)
    if done.returncode != 0: problems.append(f'{part}: the script does not build: ' + (done.stderr or done.stdout).strip()[-400:]); return
    folder = os.path.join(work, part)
    acted = subprocess.run([sys.executable, os.path.join(HERE, 'acting_check.py'), folder], capture_output=True, text=True)
    bad = [line for line in acted.stdout.splitlines() if '✗' in line and not any(k in line for k in KNOWN)]
    if bad or 'acting_check:' not in acted.stdout: problems.append(f'{part}: ' + ('\n'.join(bad)[-900:] or acted.stderr.strip()[-900:]))
    got = page_eval(folder, PROBE)
    if not isinstance(got, list) or len(got) < 5: problems.append(f'{part}: could not probe the depths — {str(got)[:300]}'); return
    if not any(abs(z_d - z_c) <= 40 for _, z_d, z_c in got): problems.append(f'{part}: the pharmacist never steps into the corgi\'s plane — {got}')
    if got[-1][1] > -560: problems.append(f'{part}: by the end the pharmacist is at z {got[-1][1]:.0f}, not back behind the counter (≤ −560)')
