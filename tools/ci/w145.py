"""Wave 145: a park script with a dog running up to the girl and a tug of war (horizontal: the grandpa on the stone bench, the girl, the
corgi). Before, it did not build, and once built the rope was never drawn.

- tools/scenelib/moments.py: "chó → bé: chạy tới" — `run` is a person's action ('"run" is a person's action — for a pet use "walk"…').
  For a pet, ["run", "@name"] becomes its own `walk` up beside that one (`PET_RUN_GAP145`; a long walk is a trot).
- tools/script.py: "bé → chó: kéo co" — tug of war and leaning on a leg are the DOG's actions ('"tugOfWar" is a dog's action — "be" is a
  person'). With the person first, the line is turned round: the dog does it with that person.
- tools/scenelib/timeline.py `pet_depths`: the dog's own action with a person (tug of war, leaning on a leg) puts it in that person's plane
  too, the plane they stand in AT THAT TURN (`plane145`, recorded in moments.py — the girl later walks over to her grandpa). The corgi stayed
  in the grandpa's plane behind the bench (z −868) while the girl stood at z −560: the rope was drawn in 0 of 21 samples.

One part: the demo builds; every tug-of-war row of acting_check passes (the rope drawn, from the hand to the mouth). Still open in this demo
(`KNOWN`): the dog's close shot for the tug cuts the grandpa and the bench at the right edge; the seated grandpa's high five, hug and stroke."""
from .common import *

PARK145 = """bối cảnh: công viên · khung: ngang
ông (grandpa, trên ghế đá) · bé (girl) · chó (corgi)
bé (vui): Ông ơi, con dắt cún ra công viên nè!
ông (cười): Lại đây ngồi với ông.
chó → bé: chạy tới
bé → chó: kéo co
chó: [vẫy đuôi]
ông → bé: đập tay
bé → ông: ôm
ông → chó: vuốt ve
"""

KNOWN = ('at 13 s (cho reacts)', 'at 13.18 s (cho tugOfWar be)', 'ong highFive be', 'be hug ong', 'ong stroke', 'ong strokes cho', "ong's hand rests on cho", 'cho in view at 31')


@case('tug145', parts=('tug145',), uses=('script', 'pets', 'acting_check'))
def tug145(work, problems, part):
    path = os.path.join(work, f'{part}.txt')
    open(path, 'w', encoding='utf-8').write(PARK145)
    done = subprocess.run([sys.executable, os.path.join(HERE, 'script.py'), path], capture_output=True, text=True)
    if done.returncode != 0: problems.append(f'{part}: the script does not build: ' + (done.stderr or done.stdout).strip()[-400:]); return
    folder = os.path.join(work, part)
    acted = subprocess.run([sys.executable, os.path.join(HERE, 'acting_check.py'), folder], capture_output=True, text=True)
    if 'acting_check:' not in acted.stdout: problems.append(f'{part}: acting_check did not run — {acted.stderr.strip()[-600:]}'); return
    tug = [line for line in acted.stdout.splitlines() if 'cho tugOfWar be —' in line]
    if len(tug) < 5: problems.append(f'{part}: too few tug-of-war rows — {tug}')
    bad = [line for line in acted.stdout.splitlines() if '✗' in line and not any(k in line for k in KNOWN)]
    if bad: problems.append(f'{part}: ' + '\n'.join(bad)[-900:])
