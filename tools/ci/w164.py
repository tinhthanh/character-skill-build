"""Wave 164: the receptionist waves to the corgi, and the camera stays on her wave (a new reception demo, vertical: a receptionist, a man
and his corgi).

tools/script.py:
- "cô lễ tân → cún: vẫy tay" stopped the script: 'không biết "vẫy tay"'. A move that needs no target, written toward someone ("vẫy tay",
  "chào", "gật đầu", "kêu meo"…), is now two steps: turn to face them (`face`), then do it.
runtime/set3d.js `direct`, the single shot of the doer (`single`): the receptionist behind her desk and the corgi stand 900 units apart, so
the beat shows her alone and cuts to the corgi halfway through for its reaction. The cut fell in the middle of her wave (12.6–14.85 s),
and most of the wave played over the corgi standing still. The cut now waits for the doer's hand gesture to end (`GESTURE_TAIL164` after
its last sample). With less than 1.2 s left it does not cut at all.
tools/peek.html: a `face` toward someone outside the frame of the current shot (their host hidden, `centerX()` 0) no longer warns that
they are "on the other side".

Two parts: the demo — the step is [face, wave], the wave beat holds on her (no cut to the corgi), acting_check passes but for two rows
still open (`KNOWN`): the man stroking the corgi (15.1 s) keeps the full shot, and the receptionist's hand giving the treat is cut at the
frame edge. Words — person and pet moves toward someone; an unknown move still stops the script."""
from .common import *

DESK164 = """bối cảnh: quầy lễ tân · khung: dọc
cô lễ tân (receptionist) · anh (owner_man) · cún (corgi)
anh (vui): Chào em, anh đặt lịch tắm cho bé Bơ lúc ba giờ.
cô lễ tân (cười): Dạ, em thấy rồi ạ. Anh chờ chút nha.
cún: [gâu gâu]
cô lễ tân → cún: vẫy tay
anh → cún: vuốt ve
cô lễ tân → cún: cho bánh thưởng
cún: [vẫy đuôi]
anh (cười): Cảm ơn em nha!
"""

KNOWN = ('medium shot of anh, cun at', "co_le_tan's hand on cun in view", 'medium shot of co_le_tan, cun at')          # đợt 165: tay đưa bánh đã thấy; nhịp cô đi tới con chó giữ góc toàn (xem w165)


@case('wavepet164', parts=('wave164', 'words164'), uses=('script', 'pets', 'acting_check'))
def wavepet164(work, problems, part):
    if part == 'words164':
        for name, text, want in (('greet', 'bối cảnh: phòng khách\nbé (girl) · bà (granny)\n\nbé → bà: chào\nbà → bé: gật đầu\n', [[['face', '@ba'], 'wave'], [['face', '@be'], 'nod']]),
                                 ('meow', 'bối cảnh: phòng khách\nbé (girl) · mèo (cat)\n\nmèo → bé: kêu meo\n', [[['face', '@be'], 'meow']])):
            path = os.path.join(work, f'{name}.txt')
            open(path, 'w', encoding='utf-8').write(text)
            done = subprocess.run([sys.executable, os.path.join(HERE, 'script.py'), path, '--no-build'], capture_output=True, text=True)
            if done.returncode != 0: problems.append(f'{part}: {name} does not build: ' + (done.stderr or done.stdout).strip()[-300:]); continue
            made = json.load(open(os.path.join(work, f'{name}.scene.json'), encoding='utf-8'))
            got = [t['do'] for t in made['script'] if isinstance(t, dict) and t.get('do')]
            if got != want: problems.append(f'{part}: {name} gave {got}, want {want}')
        path = os.path.join(work, 'unknown.txt')
        open(path, 'w', encoding='utf-8').write('bối cảnh: phòng khách\nbé (girl) · bà (granny)\n\nbé → bà: bay lượn\n')
        done = subprocess.run([sys.executable, os.path.join(HERE, 'script.py'), path, '--no-build'], capture_output=True, text=True)
        if done.returncode == 0 or 'không biết "bay lượn"' not in done.stderr + done.stdout: problems.append(f'{part}: an unknown move toward someone does not stop the script')
        return
    path = os.path.join(work, f'{part}.txt')
    open(path, 'w', encoding='utf-8').write(DESK164)
    done = subprocess.run([sys.executable, os.path.join(HERE, 'script.py'), path], capture_output=True, text=True)
    if done.returncode != 0: problems.append(f'{part}: the script does not build: ' + (done.stderr or done.stdout).strip()[-400:]); return
    made = json.load(open(os.path.join(work, f'{part}.scene.json'), encoding='utf-8'))
    if not any(t.get('do') == [['face', '@cun'], 'wave'] for t in made['script'] if isinstance(t, dict)): problems.append(f'{part}: "cô lễ tân → cún: vẫy tay" is not [face, wave]')
    folder = os.path.join(work, part)
    shots = page_eval(folder, "JSON.stringify((window.__set.shotLog || []).filter((e) => e.subjects.join() === 'co_le_tan,cun').map((e) => ({ t: e.t, end: e.end, how: e.how, then: e.then || null })))")
    if shots is None: problems.append(f'{part}: the page did not run'); return
    shots = json.loads(shots) if isinstance(shots, str) else shots
    wave = next((s for s in shots if s['end'] < 20), None)
    if not wave: problems.append(f'{part}: no beat of the receptionist waving to the corgi in the shot log ({shots})')
    elif wave['then']: problems.append(f'{part}: the wave beat ({wave["t"]}–{wave["end"]} s, "{wave["how"]}") cuts to {wave["then"]["subjects"]} at {wave["then"]["t"]} s, in the middle of her wave')
    acted = subprocess.run([sys.executable, os.path.join(HERE, 'acting_check.py'), folder], capture_output=True, text=True)
    if 'acting_check:' not in acted.stdout: problems.append(f'{part}: acting_check did not run — {acted.stderr.strip()[-600:]}'); return
    bad = [line for line in acted.stdout.splitlines() if '✗' in line and not any(k in line for k in KNOWN)]
    if bad: problems.append(f'{part}: ' + '\n'.join(bad)[-900:])
