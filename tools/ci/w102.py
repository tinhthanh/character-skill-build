"""Wave 102: the last line's mood stays to the end (after the wave 101 demo — "Chết rồi, nó đang chạy vô nhà mình kìa!" said scared closed
the video; the caption stayed on screen for almost 2 s more while the boy's face went back to a mild smile, as if nothing happened).

A spoken line with a mood let its face go when the words ended. The scene's LAST turn — a person's line with a mood, no action, no exit
— now passes `linger` to the talking step (`explain` / `speak` / `speakCues`, runtime/person/speech.js): the arms come down and the mouth
shuts as usual, the face (brows, eyes, mouth corners, the marks — the blue lines, the sweat drop, heart eyes…) stays and is not let go.
acting_check does not look for the face gone after that line.

One part, the wave 101 demo script: from the end of the last line to the end of the video the boy's face is still scared (sweat drop,
wide eyes); his disgusted line before it still lets its face go; a script ending on a line without a mood has no `linger`."""
from .common import *
from .w101 import SMITTEN101


PROBE = ("(() => { const tl = Object.values(window.__timelines)[0], [a, b] = %s, out = [];"
         " for (let t = a; t < tl.duration() - 0.05; t += 0.2) { tl.seek(t, false); out.push([+t.toFixed(2), window.__set.careProbe().anh.c72]); }"
         " tl.seek(b, false); const before = window.__set.careProbe().anh.c72; return { tail: out, before, end: tl.duration() }; })()")


@case('linger102', parts=('words102', 'plain102'), uses=('speak', 'explain', 'mood', 'script', 'acting_check'))
def linger102(work, problems, part):
    path = os.path.join(work, f'{part}.txt')
    text = SMITTEN101 if part == 'words102' else SMITTEN101.replace('anh (sợ hãi): Chết rồi', 'anh: Chết rồi')
    open(path, 'w', encoding='utf-8').write(text)
    done = subprocess.run([sys.executable, os.path.join(HERE, 'script.py'), path], capture_output=True, text=True)
    if done.returncode != 0: problems.append(f'{part}: the script does not build: ' + (done.stderr or done.stdout).strip()[-400:]); return
    folder = os.path.join(work, part)
    html = open(os.path.join(folder, 'index.html'), encoding='utf-8').read()
    if part == 'plain102':
        if 'linger' in html: problems.append('plain102: the last line has no mood, yet its talking step lingers')
        return
    acted = subprocess.run([sys.executable, os.path.join(HERE, 'acting_check.py'), folder], capture_output=True, text=True)
    if acted.returncode != 0: problems.append('words102: ' + ('\n'.join(line for line in acted.stdout.splitlines() if '✗' in line)[-900:] or acted.stderr.strip()[-900:]))
    if html.count('linger:') != 1: problems.append(f'words102: {html.count("linger:")} talking steps linger, want 1 (the last line)')
    lines = json.load(open(os.path.join(folder, 'timings.json'), encoding='utf-8'))['lines']
    last, disgusted = lines[-1], lines[3]
    got = page_eval(folder, PROBE % json.dumps([last['end'] + 0.3, disgusted['end'] + 0.8]))
    if not isinstance(got, dict): problems.append(f'words102: could not probe the face — {str(got)[:300]}'); return
    if len(got['tail']) < 4: problems.append(f'words102: only {len(got["tail"])} moments between the end of the last line ({last["end"]:g} s) and the end of the video ({got["end"]:.2f} s)')
    for t, c in got['tail']:
        if (c.get('sweat') or 0) < 0.9 or (c.get('shut') or 0) > -0.1:
            problems.append(f'words102: at {t:g} s, after the last line, the scared face is let go (sweat {c.get("sweat")}, eyelids {c.get("shut")})'); break
    if got['before'].get('green'): problems.append(f'words102: the disgusted line before (ending {disgusted["end"]:g} s) still shows the green after it — only the last line lingers')
    if got['tail'] and got['end'] - last['end'] > 2.6: problems.append(f'words102: the video runs {got["end"] - last["end"]:.2f} s past the last line (the lingering face should not lengthen it much)')
