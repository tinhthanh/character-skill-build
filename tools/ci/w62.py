"""Wave 62: TikTok-style vertical videos — "captions": "tiktok" (big white words with a thick black outline, a few words a chunk, the word being
said in yellow, each chunk popping in), and in a text script "khung: tiktok" (1080×1920 + those captions) or "phụ đề: tiktok | bật | tắt". A vertical
text script builds with the karaoke captions and passes acting_check; a landscape scene with "captions": "tiktok" builds; wrong values are refused."""
from .common import *


TEXT62 = ('bối cảnh: phòng khám · khung: tiktok\nbác sĩ (vet) · chó (corgi, trên bàn) · chủ (owner_woman)\n\n'
          'bác sĩ: Ở phòng khám này, thấy bàn là bé tự leo lên nằm luôn.\nbác sĩ → chó: bắt mạch\n'
          'chủ: Bé nhà em ngoan lắm bác sĩ ơi.\n')

# Đợt 63: mở bằng động tác riêng của con vật — góc cận ngay từ khung đầu (không giữ góc toàn 1,6 s như phim thường).
HOOK62 = 'bối cảnh: phòng khách · khung: tiktok\nmèo (calico) · chủ (owner_woman)\n\nmèo: [chớp mắt chậm]\nchủ: Ủa, mèo nhà mình kìa.\n'

FLAT62 = {'id': 'flat62', 'camera': 'auto', 'captions': 'tiktok', 'set': {'preset': 'exam'},
          'characters': [{'name': 'bac_si', 'id': 'vet', 'x': -150, 'z': -480, 'faces': 'cho'},
                         {'name': 'cho', 'species': 'corgi', 'x': 100, 'z': -480, 'on': 'table', 'faces': 'bac_si'}],
          'script': [{'who': 'bac_si', 'say': 'Bé ở lại theo dõi vài ngày nha, cô chăm cho bé cẩn thận lắm.', 'dur': 3.4}]}


def _build62(spec, work, tag):
    path = os.path.join(os.path.dirname(STAGE), f'_check_{scratch("tiktok62_" + tag)}.json')
    try:
        json.dump(spec, open(path, 'w', encoding='utf-8'), ensure_ascii=False)
        return build(path, os.path.join(work, spec['id']))
    finally:
        if os.path.exists(path): os.remove(path)


@case('tiktok62', parts=('words62', 'hook62', 'flat62', 'bad62'), uses=('captions', 'acting_check', 'script'))
def tiktok62(work, problems, part):
    if part == 'words62':
        text = os.path.join(work, 'tiktok62t.txt')
        open(text, 'w', encoding='utf-8').write(TEXT62)
        done = subprocess.run([sys.executable, os.path.join(HERE, 'script.py'), text], capture_output=True, text=True, cwd=work)
        if done.returncode != 0: problems.append('script.py tiktok62: ' + (done.stderr or done.stdout).strip()[-400:]); return
        made = json.load(open(os.path.join(work, 'tiktok62t.scene.json'), encoding='utf-8'))
        if (made.get('width'), made.get('height'), made.get('captions')) != (1080, 1920, 'tiktok'): problems.append(f'script.py tiktok62: "khung: tiktok" gave {made.get("width")}×{made.get("height")}, captions {made.get("captions")!r} — want 1080×1920, "tiktok"')
        html = open(os.path.join(work, 'tiktok62t', 'index.html'), encoding='utf-8').read()
        for needle in ("karaoke: '#ffe14d'", 'pop: true', 'data-captions62="tiktok"', 'paint-order: stroke fill'):
            if needle not in html: problems.append(f'tiktok62: {needle} is not in the composition')
        done = subprocess.run([sys.executable, os.path.join(HERE, 'acting_check.py'), os.path.join(work, 'tiktok62t')], capture_output=True, text=True)
        if done.returncode != 0: problems.append('words62: ' + '\n'.join(line for line in done.stdout.splitlines() if '✗' in line)[-900:])
    if part == 'hook62':
        text = os.path.join(work, 'hook62t.txt')
        open(text, 'w', encoding='utf-8').write(HOOK62)
        done = subprocess.run([sys.executable, os.path.join(HERE, 'script.py'), text], capture_output=True, text=True, cwd=work)
        if done.returncode != 0: problems.append('script.py hook62: ' + (done.stderr or done.stdout).strip()[-400:]); return
        html = open(os.path.join(work, 'hook62t', 'index.html'), encoding='utf-8').read()
        if '), 0);      // the hook' not in html: problems.append('hook62: a TikTok video opening on a pet close-up still holds the wide opening shot')
        opening = next((m for m in json.load(open(os.path.join(work, 'hook62t', 'moments.json'), encoding='utf-8')) if m.get('what') == 'opening'), {})
        if not opening.get('close') or any('furniture' in q for q in opening.get('ask', [])): problems.append(f'hook62: the opening moment is not marked as a close shot: {opening}')
        done = subprocess.run([sys.executable, os.path.join(HERE, 'acting_check.py'), os.path.join(work, 'hook62t')], capture_output=True, text=True)
        if done.returncode != 0: problems.append('hook62: ' + '\n'.join(line for line in done.stdout.splitlines() if '✗' in line)[-900:])
    if part == 'flat62':
        done = _build62(FLAT62, work, 'flat')
        if done.returncode != 0: problems.append('flat62: the scene does not build: ' + done.stderr.strip()[-400:]); return
        html = open(os.path.join(work, 'flat62', 'index.html'), encoding='utf-8').read()
        if "karaoke: '#ffe14d'" not in html or 'translateX(-50%)' not in html: problems.append('flat62: a landscape scene with "captions": "tiktok" has no karaoke captions at the bottom centre')
    if part == 'bad62':
        spec = json.loads(json.dumps(FLAT62)); spec['captions'] = 'karaoke'
        done = _build62(spec, os.path.join(work, 'bad'), 'bad')
        if done.returncode == 0 or '"captions" must be true, false or "tiktok"' not in done.stderr: problems.append('bad62: "captions": "karaoke" should be refused — got: ' + (done.stderr.strip()[-240:] or 'no error'))
        text = os.path.join(work, 'tiktok62bad.txt')
        open(text, 'w', encoding='utf-8').write(TEXT62.replace('khung: tiktok', 'khung: dọc · phụ đề: to'))
        done = subprocess.run([sys.executable, os.path.join(HERE, 'script.py'), text], capture_output=True, text=True, cwd=work)
        if done.returncode == 0 or 'phụ đề phải là' not in (done.stderr + done.stdout): problems.append('bad62: "phụ đề: to" should be refused — got: ' + ((done.stderr or done.stdout).strip()[-240:] or 'no error'))
