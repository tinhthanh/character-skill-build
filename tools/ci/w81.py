"""Wave 81: karaoke captions follow the real voice. tools/cues.py times every word of a voiced line from the audio (Vietnamese words are
syllables: the voiced stretches between pauses, the words shared out between them — a stretch boundary falls on a word boundary, punctuation
preferred — then each word boundary pulled to the nearest dip in loudness) and stores them as `metadata.words`; `speakCues` hands them to
`captions()`, which lights the word being said by those times (and starts each part of a split line when its first word is said). The voiced
presenter example (its voice files are committed — no voice-tts needed) built with TikTok captions: every cue file has one time per word,
in order, inside the clip; in the page, the lit word at each word's start is that word; cues.py on a silent file gives no word times."""
import re, wave
from .common import *


def _cue(path):
    text = open(path, encoding='utf-8').read()
    return json.loads(text[text.index('= ', text.index('VOICE_CUES[')) + 2:].strip().rstrip(';'))


@case('karaoke81', parts=('cues81', 'page81', 'silent81'), uses=('speakCues', 'captions', 'cues', 'karaoke'))
def karaoke81(work, problems, part):
    if part == 'silent81':
        path = os.path.join(work, 'silent.wav')
        with wave.open(path, 'wb') as w:
            w.setnchannels(1); w.setsampwidth(2); w.setframerate(16000); w.writeframes(b'\0\0' * 16000)
        done = subprocess.run([sys.executable, os.path.join(HERE, 'cues.py'), path, '--text', 'không có tiếng', '-o', os.path.join(work, 'silent.json')], capture_output=True, text=True)
        if done.returncode != 0: problems.append('cues.py fails on a silent file: ' + done.stderr.strip()[-300:]); return
        if 'words' in json.load(open(os.path.join(work, 'silent.json')))['metadata']: problems.append('cues.py made up word times for a silent file')
        return
    example = os.path.join(ROOT, 'examples', 'scene-presenter', 'scene.json')
    spec = json.load(open(example, encoding='utf-8'))
    spec['id'] = 'karaoke81'
    spec['captions'] = 'tiktok'
    path = os.path.join(os.path.dirname(example), f'_check_{scratch("karaoke81_" + part)}.json')
    try:
        json.dump(spec, open(path, 'w', encoding='utf-8'), ensure_ascii=False)
        done = build(path, os.path.join(work, 'karaoke81'))
    finally:
        if os.path.exists(path): os.remove(path)
    if done.returncode != 0: problems.append(f'{part}: the voiced example does not build: ' + done.stderr.strip()[-400:]); return
    folder = os.path.join(work, 'karaoke81')
    cues = sorted(f for f in os.listdir(folder) if f.endswith('.cues.js'))
    if len(cues) != 3: problems.append(f'{part}: want 3 cue files, got {cues}'); return
    timed = {}
    for name in cues:
        meta = _cue(os.path.join(folder, name))['metadata']
        words, times = meta.get('text', '').split(), meta.get('words') or []
        if len(times) != len(words): problems.append(f'{name}: {len(times)} word times for {len(words)} words'); continue
        if any(a >= b for a, b in times) or any(b0 > a1 + 1e-6 for (_, b0), (a1, _) in zip(times, times[1:])) or times[-1][1] > meta['duration'] + 0.05:
            problems.append(f'{name}: the word times are out of order or outside the clip: {times[:6]}…')
        timed[meta['text']] = times
    if part != 'page81' or problems: return
    import acting_check as ac
    lines = json.load(open(os.path.join(folder, 'timings.json')))['lines']
    cid = re.search(r'data-composition-id="([^"]+)"', open(os.path.join(folder, 'index.html'), encoding='utf-8').read()).group(1)
    page = ac.scene_page(folder)
    try:
        wrong, checked = [], 0
        for line in lines:
            times = timed.get(line['text'])
            if not times: continue
            words = line['text'].split()
            for k in range(0, len(words), 3):
                t = line['start'] + times[k][0] + 0.04
                if k + 1 < len(words) and times[k + 1][0] - times[k][0] < 0.1: continue
                lit = page.evaluate(f"(() => {{ window.__timelines['{cid}'].seek({t}, false); const on = [...document.querySelectorAll('[data-caption-word]')].find((n) => n.style.color); return on ? on.textContent : null; }})()")
                checked += 1
                if lit != words[k].replace('-', '‑'): wrong.append(f'{t:.2f} s: lit {lit!r}, want {words[k]!r}')
        if checked < 10: problems.append(f'page81: only {checked} words checked')
        if wrong: problems.append('page81: the karaoke word does not follow the voice — ' + '; '.join(wrong[:5]))
    finally:
        ac.close_page()
