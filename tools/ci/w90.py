"""Wave 90: Tết, after the wave 89 demo. The red envelope is put away until the give (a giver holds one put away in each hand — no envelope
in anyone's hand when the scene opens); the same giver gives a second child on the other side — the envelope comes out of the hand NEAR
that child (wave 89: the same hand reached across the body, the two hands 9.6 % of height apart); a bow gets a medium shot with the
person standing beside (landscape), alone in a vertical frame — or the full shot when every medium cuts the person beside — and the
camera does not cut away in the middle of a bow or of an envelope passing hand to hand. Two parts: a landscape scene (a boy wishes his father a happy new year and
bows beside him, the father gives him an envelope, then walks over to give the girl one) and a vertical scene (a girl bows, her grandmother
gives her an envelope, she bows again)."""
from .common import *


GIVES90 = {'id': 'gives90', 'camera': 'auto', 'set': {'preset': 'living-room'},
           'characters': [{'name': 'trai', 'id': 'boy', 'x': -380, 'z': -500}, {'name': 'bo', 'id': 'owner_man', 'x': -60, 'z': -500},
                          {'name': 'be', 'id': 'girl', 'x': 260, 'z': -500}],
           'script': [{'who': 'trai', 'say': 'Con chúc bố năm mới mạnh khỏe!', 'mood': 'happy'},
                      {'who': 'trai', 'do': [['bowWish', {'times': 2}]]},
                      {'who': 'bo', 'do': [['giveLixi', '@trai']]},
                      {'who': 'bo', 'do': [['giveLixi', '@be']]}]}

VERTICAL90 = {'id': 'vertical90', 'camera': 'auto', 'width': 1080, 'height': 1920, 'captions': 'tiktok', 'set': {'preset': 'living-room'},
              'characters': [{'name': 'ba', 'id': 'granny', 'x': -200, 'z': -500}, {'name': 'be', 'id': 'girl', 'x': 120, 'z': -500}],
              'script': [{'who': 'be', 'say': 'Con chúc bà năm mới sống lâu trăm tuổi!', 'mood': 'happy'},
                         {'who': 'be', 'do': [['bowWish', {'times': 2}]]},
                         {'who': 'ba', 'do': [['giveLixi', '@be']]},
                         {'who': 'be', 'say': 'Con cảm ơn bà!', 'mood': 'happy'},
                         {'who': 'be', 'do': ['bowWish']}]}

GIVE_ROWS = ('both hold the bag', 'the bag passes hand to hand')
# Lúc mở cảnh (0,5 s): bao lì xì hiện trong tay ai; nhật ký góc máy (chỉ nhịp góc trung).
PROBE = ("(() => { const tl = Object.values(window.__timelines)[0]; tl.seek(0.5, false); const p = window.__set.careProbe ? window.__set.careProbe() : {};"
         " return { shown: Object.entries(p).filter(([k, v]) => v && v.c89 && v.c89.lixi).map(([k]) => k), shots: window.__set.shotLog || [] }; })()")


@case('tet90', parts=('gives90', 'vertical90'), uses=('bowWish', 'giveLixi', 'takeLixi', 'handOverBag', 'acting_check'))
def tet90(work, problems, part):
    scene, gives = (GIVES90, 2) if part == 'gives90' else (VERTICAL90, 1)
    path = os.path.join(os.path.dirname(STAGE), f'_check_{scratch(part)}.json')
    try:
        json.dump(scene, open(path, 'w', encoding='utf-8'), ensure_ascii=False)
        done = build(path, os.path.join(work, part))
    finally:
        if os.path.exists(path): os.remove(path)
    if done.returncode != 0: problems.append(f'{part}: the scene does not build: ' + done.stderr.strip()[-400:]); return
    folder = os.path.join(work, part)
    done = subprocess.run([sys.executable, os.path.join(HERE, 'acting_check.py'), folder], capture_output=True, text=True)
    if done.returncode != 0: problems.append(f'{part}: ' + ('\n'.join(line for line in done.stdout.splitlines() if '✗' in line)[-900:] or done.stderr.strip()[-900:])); return
    lines = [line for line in done.stdout.splitlines() if '✓' in line]
    for row in GIVE_ROWS:
        got = sum(1 for line in lines if ' handOverBag ' in line and row in line)
        if got < gives: problems.append(f'{part}: acting_check measured "{row}" {got} times, want {gives}')
    got = page_eval(folder, PROBE)
    if not isinstance(got, dict): problems.append(f'{part}: could not probe the scene'); return
    if got['shown']: problems.append(f'{part}: a red envelope is in {", ".join(got["shown"])}\'s hand when the scene opens — it is put away until the give')
    # Không cắt giữa nhịp vái / trao bao: không góc nào của các nhịp ấy có góc chèn (`then`).
    if any(shot.get('then') for shot in got['shots']): problems.append(f'{part}: the camera cuts away in the middle of a beat — {[s for s in got["shots"] if s.get("then")]}')
    # Góc trung người vái CÙNG người đứng bên (bố).
    if part == 'gives90' and not any(shot['subjects'] == ['trai', 'bo'] and shot['how'] not in ('full', 'bow90') for shot in got['shots']):
        problems.append(f'gives90: the bow has no medium shot of the boy with his father beside him — {got["shots"]}')
