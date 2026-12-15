"""Wave 99: wide eyes do not blink while talking (after the wave 98 demo — a blink fell in the middle of the boy's surprised line, and
the frame of it showed him half-asleep instead of wide-eyed).

`express()` never blinked for the wide-eyed faces; a spoken line with such a mood did (`speak`, `explain`, `speakCues`, a phone call
at the counter or the desk). `_tone` (runtime/person/speech.js) now reports `stare` — the mood's eyes open wider than usual (surprised,
scared) — and those lines do not blink. Other moods blink as before.

One part: a girl in a vertical frame says two long lines surprised, one scared, one happy. Every 0.1 s of each line the eyelids are
measured (`c72.shut` of `set.careProbe()`): wide open throughout for the first three; the happy line still blinks."""
from .common import *


LINE99 = 'Trời ơi, cái gì vậy nè, sao lại có chuyện như vầy được chứ?'
SCENE99 = {'id': 'stare99', 'camera': 'auto', 'width': 1080, 'height': 1920, 'set': {'preset': 'living-room'},
           'characters': [{'name': 'be', 'id': 'girl', 'x': -150, 'z': -500}],
           'script': [{'who': 'be', 'say': LINE99, 'mood': m, 'view': {'on': ['be'], 'size': 'close'}} for m in ('surprised', 'surprised', 'scared', 'happy')]}
# Đợt 99, lượt hai — demo đợt 99: câu SỢ (nét mặt đợt 72 — có khoảnh khắc được chấm) của anh đứng trước TV không phải "câu nói thường":
# góc cận chỉ dời ngang (`talk95`) thì cái TV sau lưng lẹm mép đúng lúc chấm dấu hiệu sợ.
WORDS99 = """bối cảnh: phòng khách
khung: tiktok
bé (girl) · anh (boy)
bé (vui): Anh ơi, tối nay mình coi phim hoạt hình nha!
anh (vui): Ừ, để anh tắt đèn cho giống rạp phim.
bé (ngạc nhiên): Ủa, cái bóng đen gì sau rèm cửa kìa anh?
anh (sợ hãi): Trời ơi, ma... ma hả em?
bé (suy nghĩ): Khoan đã, hình như là cái áo mưa của mẹ treo đó.
anh (ngượng): À... anh biết mà, anh giỡn với em thôi.
bé (cười): Hi hi, anh hai sợ ma kìa!
"""
PROBE = ("(() => { const tl = Object.values(window.__timelines)[0], lines = %s;"
         " return lines.map(([a, b]) => { const out = []; for (let t = a + 0.4; t < b - 0.2; t += 0.1) { tl.seek(t, false); out.push(window.__set.careProbe().be.c72.shut); } return out; }); })()")


@case('stare99', parts=('stare99', 'words99'), uses=('speak', 'explain', 'mood', 'careProbe'))
def stare99(work, problems, part):
    if part == 'words99':
        path = os.path.join(work, 'words99.txt')
        open(path, 'w', encoding='utf-8').write(WORDS99)
        done = subprocess.run([sys.executable, os.path.join(HERE, 'script.py'), path], capture_output=True, text=True)
        if done.returncode != 0: problems.append('words99: the script does not build: ' + (done.stderr or done.stdout).strip()[-400:]); return
        acted = subprocess.run([sys.executable, os.path.join(HERE, 'acting_check.py'), os.path.join(work, 'words99')], capture_output=True, text=True)
        if acted.returncode != 0: problems.append('words99: ' + ('\n'.join(line for line in acted.stdout.splitlines() if '✗' in line)[-900:] or acted.stderr.strip()[-900:]))
        return
    path = os.path.join(os.path.dirname(STAGE), f'_check_{scratch(part)}.json')
    try:
        json.dump(SCENE99, open(path, 'w', encoding='utf-8'), ensure_ascii=False)
        done = build(path, os.path.join(work, part))
    finally:
        if os.path.exists(path): os.remove(path)
    if done.returncode != 0: problems.append(f'{part}: the scene does not build: ' + done.stderr.strip()[-400:]); return
    folder = os.path.join(work, part)
    lines = json.load(open(os.path.join(folder, 'timings.json'), encoding='utf-8'))['lines']
    if len(lines) != 4: problems.append(f'{part}: {len(lines)} lines timed, want 4'); return
    got = page_eval(folder, PROBE % json.dumps([[line['start'], line['end']] for line in lines]))
    if not isinstance(got, list) or len(got) != 4: problems.append(f'{part}: could not probe the eyelids — {str(got)[:300]}'); return
    for (mood, n), shut in zip((('surprised', 1), ('surprised', 2), ('scared', 1), ('happy', 1)), got):
        if not shut: problems.append(f'{part}: no moments measured in {mood} line {n}'); continue
        if mood != 'happy' and max(shut) > -0.05:
            problems.append(f'{part}: the {mood} line {n} blinks or narrows the eyes (eyelids up to {max(shut):.2f}; wide open is below -0.05)')
        if mood == 'happy' and max(shut) < 0.2:      # mắt mở ~0,06; giữa cái chớp (lấy mẫu 0,1 s) ≥ 0,2
            problems.append(f'{part}: the happy line never blinks (eyelids at most {max(shut):.2f}) — only wide-eyed moods stop blinking')
