"""Wave 120: a wrong character code stops at once, with the line and the code meant (the street demo of wave 119: "mẹ (mom)" — script.py
printed "next: …" as if it had worked, the page threw `no character "mom"` in the browser and acting_check fell over with "no moments.json").

tools/scenelib/people120.py reads the people codes from where the runtime registers them (rig-svg.js `NHAN_VAT`, characters.js `dungDau`,
every file characters/index.js imports) and suggests what was meant — everyday words first ("mom", "mẹ", "dad", "bà"), then close
spellings ("gril" → girl). tools/script.py (the cast line) and tools/scenelib/cast.py (a scene file's "id") stop with it.

One part: a script with "mẹ (mom)", with "bé (gril)", with "chó (dogg)" — each fails, names its line and suggests mother / girl / dog; a
scene file with "id": "mom" fails with "did you mean \"mother\""; the codes read from the files are exactly the runtime's `list().people`
(checked in a built page), and a right script still builds."""
from .common import *

GOOD120 = """bối cảnh: đường phố
mẹ (mother) · bé (girl) · chó (dog)
mẹ: Mình đi thôi con.
bé (vui): Dạ!
"""


@case('codes120', parts=('codes120',), uses=('script', 'scene'))
def codes120(work, problems, part):
    sys.path.insert(0, HERE)
    from scenelib import people120
    for bad, line, meant in (('mẹ (mom)', 'dòng 2', 'mother'), ('bé (gril)', 'dòng 2', 'girl'), ('chó (dogg)', 'dòng 2', 'dog')):
        words = GOOD120.replace({'mẹ': 'mẹ (mother)', 'bé': 'bé (girl)', 'chó': 'chó (dog)'}[bad.split(' ')[0]], bad)
        path = os.path.join(work, f'{part}_{meant}.txt')
        open(path, 'w', encoding='utf-8').write(words)
        done = subprocess.run([sys.executable, os.path.join(HERE, 'script.py'), path], capture_output=True, text=True)
        said = done.stderr + done.stdout
        if done.returncode == 0: problems.append(f'{part}: "{bad}" built — a wrong code must stop the script'); continue
        if line not in said or f'"{meant}"' not in said or 'Traceback' in said: problems.append(f'{part}: "{bad}" — the message does not name {line} and suggest "{meant}": {said.strip()[-300:]}')
        if os.path.exists(os.path.join(work, f'{part}_{meant}', 'index.html')): problems.append(f'{part}: "{bad}" still wrote a page')
    path = os.path.join(os.path.dirname(STAGE), f'_check_{scratch(part)}.json')
    try:
        json.dump({'id': 'codes120json', 'camera': 'auto', 'characters': [{'name': 'me', 'id': 'mom', 'x': 300}], 'script': [{'who': 'me', 'say': 'Chào con.'}]}, open(path, 'w', encoding='utf-8'), ensure_ascii=False)
        done = build(path, os.path.join(work, 'codes120json'))
    finally:
        if os.path.exists(path): os.remove(path)
    if done.returncode == 0 or 'did you mean "mother"' not in done.stderr or 'Traceback' in done.stderr: problems.append(f'{part}: a scene file with "id": "mom" — want a stop with \'did you mean "mother"\': {done.stderr.strip()[-300:]}')
    path = os.path.join(work, f'{part}.txt')
    open(path, 'w', encoding='utf-8').write(GOOD120)
    done = subprocess.run([sys.executable, os.path.join(HERE, 'script.py'), path], capture_output=True, text=True)
    if done.returncode != 0: problems.append(f'{part}: a right script does not build: ' + (done.stderr or done.stdout).strip()[-300:]); return
    runtime = page_eval(os.path.join(work, part), "Object.keys(VGCharacter.list().people)")
    if not isinstance(runtime, list): problems.append(f'{part}: could not read the runtime\'s list — {str(runtime)[:200]}'); return
    if sorted(runtime) != sorted(people120.people_ids() or []): problems.append(f'{part}: the codes read from the files {sorted(people120.people_ids() or [])} are not the runtime\'s {sorted(runtime)}')
