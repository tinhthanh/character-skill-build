"""Wave 52 A: the compact "cuddle" hold — a carried pet is folded into a round bundle against the holder's chest, sized from the HOLDER
(its head about half the holder's head, the bundle as wide as the upper body across the arms), its head under the chin, the
stethoscope layer behind it; big dogs are refused.

acting_check measures, at every moment of a carry once the pet is fully up: the bundle width over the width across the upper arms, the
pet's head over the holder's head, how far the bundle reaches past the upper arms, the top of the pet's head against the chin, and
whether the shoulder accessory layer is behind the pet."""
from .common import *


def _build52a(spec, work):
    path = os.path.join(os.path.dirname(STAGE), f'_check_{scratch("cuddle52a")}_{spec["id"]}.json')
    try:
        json.dump(spec, open(path, 'w', encoding='utf-8'), ensure_ascii=False)
        return build(path, os.path.join(work, spec['id']))
    finally:
        if os.path.exists(path): os.remove(path)


CUDDLE_ROWS52A = ('a compact bundle, as wide as the upper body', "its head about half the holder's head", 'nothing sticks out beyond the arms',
                  "its head below the holder's chin", 'the stethoscope / strap layer behind the pet')


@case('cuddle52a', parts=('hand52a', 'boy52a', 'big52a'))
def cuddle52a(work, problems, part):
    # Bác sĩ bế con mèo (ống nghe trên vai), trao cho bà; bà ôm rồi đặt xuống.
    hand52a = {'id': 'hand52a', 'camera': 'auto', 'set': {'preset': 'exam'},
               'characters': [{'name': 'bac_si', 'id': 'vet', 'x': -90, 'z': -560}, {'name': 'meo', 'species': 'black_cat', 'x': 20, 'z': -560},
                              {'name': 'ba', 'id': 'granny', 'x': 280, 'z': -560, 'faces': 'bac_si'}],
               'script': [{'who': 'bac_si', 'do': [['carry', '@meo']]}, {'who': 'bac_si', 'say': 'Bé khoẻ rồi bà ạ.', 'dur': 1.8},
                          {'who': 'bac_si', 'do': [['handOverPet', '@ba']]}, {'who': 'ba', 'say': 'Ôi, ngoan quá!', 'dur': 1.6}, {'who': 'ba', 'do': ['putDown']}]}
    # Bé trai (tay ngắn, đầu to) bế con chó ở nhà.
    boy52a = {'id': 'boy52a', 'camera': 'auto', 'set': {'preset': 'living-room'},
              'characters': [{'name': 'be', 'id': 'boy', 'x': -40, 'z': -520}, {'name': 'cho', 'species': 'corgi', 'x': 80, 'z': -520}],
              'script': [{'who': 'be', 'do': [['carry', '@cho']]}, {'who': 'be', 'say': 'Cún của con đấy!', 'dur': 1.8}, {'who': 'be', 'do': ['putDown']}]}
    needles = {'hand52a': [f'bac_si carry meo — {row}' for row in CUDDLE_ROWS52A], 'boy52a': [f'be carry cho — {row}' for row in CUDDLE_ROWS52A[:4]]}
    for spec in (hand52a, boy52a):
        if spec['id'] != part: continue
        done = _build52a(spec, work)
        if done.returncode != 0: problems.append(f'{part}: the scene does not build: ' + done.stderr.strip()[-400:]); return
        done = subprocess.run([sys.executable, os.path.join(HERE, 'acting_check.py'), os.path.join(work, part)], capture_output=True, text=True)
        if done.returncode != 0: problems.append(f'{part}: ' + (done.stdout.strip() or done.stderr.strip())[-800:])
        for needle in needles[part]:
            if needle not in done.stdout: problems.append(f'{part}: acting_check did not measure "{needle}":\n' + done.stdout[-400:])
    if part == 'big52a':
        # Chó to: tools/scene.py từ chối mọi bước bế, gợi ý quỳ xuống vuốt ve.
        for label, steps in (('carry', [['carry', '@cho']]), ('weigh', [['weigh', '@cho', 'can']])):
            spec = {'id': 'big52a', 'camera': 'auto', 'set': {'preset': 'exam', 'cutouts': [{'kind': 'scale', 'name': 'can', 'x': 200, 'z': -560}]},
                    'characters': [{'name': 'bac_si', 'id': 'vet', 'x': -60, 'z': -560}, {'name': 'cho', 'species': 'husky', 'x': 60, 'z': -560}],
                    'script': [{'who': 'bac_si', 'do': steps}]}
            done = _build52a(spec, work)
            if done.returncode == 0 or 'too big to hold in the arms' not in done.stderr or '"kneel"' not in done.stderr:
                problems.append(f'big52a ({label}): a husky should be refused with "too big to hold in the arms" + kneel — got: ' + (done.stderr.strip()[-240:] or 'no error'))
