"""Wave 94: the lantern on the side away from the neighbour (after the wave 93 demo — the girl held her star lantern up in her right hand,
towards the boy standing beside her, and in a vertical frame the medium shot that kept the whole lantern took him in too: a small shot of
two). `carryLantern` takes `side` ("left" / "right" — the side of the screen the lantern goes up on, the hand on that side holds it); a
scene that does not say holds it up on the side away from the nearest character. Four parts: a vertical scene with the neighbour on the
right (the lantern goes up on the left, the medium shot is of the girl alone — the boy out of the frame); the mirror (neighbour on the
left, the lantern on the right); a side chosen by the scene (on the neighbour's side — kept); and a side that is not left or right
(the scene does not build)."""
from .common import *


def _scene(id_, me_x, other_x, side=None):
    step = ['carryLantern', dict({'secs': 3}, **({'side': side} if side else {}))]
    return {'id': id_, 'camera': 'auto', 'width': 1080, 'height': 1920, 'captions': 'tiktok', 'set': {'preset': 'living-room'},
            'characters': [{'name': 'be', 'id': 'girl', 'x': me_x, 'z': -500}, {'name': 'anh', 'id': 'boy', 'x': other_x, 'z': -500}],
            'script': [{'who': 'be', 'say': 'Trung thu rồi, đi rước đèn thôi!', 'mood': 'happy'}, {'who': 'be', 'do': [step]}]}


PARTS94 = {'right94': (_scene('right94', -200, 160), 'left', True), 'left94': (_scene('left94', 160, -200), 'right', True),
           'chosen94': (_scene('chosen94', -200, 160, 'right'), 'right', False), 'bad94': (_scene('bad94', -200, 160, 'up'), None, False)}
# Lúc giữa nhịp đèn: ngôi sao ở bên nào mặt bé; mặt anh có trong khung không; góc máy lúc ấy.
PROBE = ("(() => { const tl = Object.values(window.__timelines)[0]; tl.seek(%s, false); const p = window.__set.careProbe();"
         " const t = %s; return { be: p.be.c93, anh: p.anh.c93, width: %d, shot: (window.__set.shotLog || []).find(s => s.t <= t && t < s.end) || null }; })()")


@case('lantern94', parts=tuple(PARTS94), uses=('carryLantern', 'camera', 'acting_check'))
def lantern94(work, problems, part):
    scene, want, alone = PARTS94[part]
    path = os.path.join(os.path.dirname(STAGE), f'_check_{scratch(part)}.json')
    try:
        json.dump(scene, open(path, 'w', encoding='utf-8'), ensure_ascii=False)
        done = build(path, os.path.join(work, part))
    finally:
        if os.path.exists(path): os.remove(path)
    if want is None:
        if done.returncode == 0: problems.append('bad94: "side": "up" builds — side is "left" or "right"')
        elif '"left" or "right"' not in done.stderr: problems.append('bad94: the error does not say side is "left" or "right": ' + done.stderr.strip()[-300:])
        return
    if done.returncode != 0: problems.append(f'{part}: the scene does not build: ' + done.stderr.strip()[-400:]); return
    folder = os.path.join(work, part)
    acted = subprocess.run([sys.executable, os.path.join(HERE, 'acting_check.py'), folder], capture_output=True, text=True)
    if acted.returncode != 0: problems.append(f'{part}: ' + ('\n'.join(line for line in acted.stdout.splitlines() if '✗' in line)[-900:] or acted.stderr.strip()[-900:])); return
    ups = [e['check']['up'] for e in json.load(open(os.path.join(folder, 'moments.json'), encoding='utf-8'))
           if (e.get('check') or {}).get('kind') == 'moon93' and e['check']['name'] == 'carryLantern']
    if not ups: problems.append(f'{part}: no lantern measured in moments.json'); return
    t = ups[0][1]
    got = page_eval(folder, PROBE % (t, t, 1080))
    if not isinstance(got, dict) or not (got.get('be') or {}).get('star'): problems.append(f'{part}: no lantern at {t} s — {got}'); return
    side = 'left' if got['be']['star']['x'] < got['be']['face']['x'] else 'right'
    if side != want: problems.append(f'{part}: the lantern goes up on the {side} of the face, want the {want} (the neighbour is on the {"right" if scene["characters"][1]["x"] > scene["characters"][0]["x"] else "left"})')
    if alone:
        shot, face = got['shot'], got['anh']['face']
        if not shot or shot['subjects'] != ['be'] or shot['how'] in ('full', 'held93'): problems.append(f'{part}: the lantern has no medium shot of the girl alone — {shot}')
        if face and face['x'] + face['w'] / 2 > 0 and face['x'] - face['w'] / 2 < got['width']: problems.append(f'{part}: the boy\'s face is in the lantern\'s medium shot — {face}')
