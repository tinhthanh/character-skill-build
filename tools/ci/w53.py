"""Wave 53: four dog breeds common in Vietnam — brown poodle (curly coat, puff ears), Pomeranian / "phốc sóc" (ruff, small ears),
Chihuahua (big ears and eyes, short muzzle), Golden (long coat, feathered ears; too big to hold in the arms). A scene with all four (two in
the round build) builds and passes acting_check, a small dog is carried; each breed draws its features and the dogs of earlier waves draw
none of them; the Vietnamese breed names work in a text script; the Golden is refused for a carry; a wrong dog ear / coat is refused.
Every action of every dog in the round build is already covered by w52b `round_dog` (it walks the whole species table)."""
from .common import *


BREEDS53 = ('poodle_brown', 'pomeranian', 'chihuahua', 'golden')

SCENE53 = {'id': 'dogs53', 'camera': 'auto', 'set': {'preset': 'living-room'},
           'characters': [{'name': 'chi', 'id': 'girl', 'x': -380, 'z': -560, 'faces': 'phoc'},
                          {'name': 'phoc', 'species': 'pomeranian', 'x': -220, 'z': -560, 'faces': 'chi'},
                          {'name': 'nau', 'species': 'poodle_brown', 'build': 'round', 'x': -40, 'z': -560},
                          {'name': 'chihua', 'species': 'chihuahua', 'build': 'round', 'x': 140, 'z': -560},
                          {'name': 'vang', 'species': 'golden', 'x': 340, 'z': -560}],
           # Bế TRƯỚC rồi mới nói: máy quay tự động giữ một cảnh ít nhất 2,5 s, nên bế ngay sau một câu nói thì cảnh trung của người nói
           # còn giữ, con vật dưới sàn ra ngoài khung (lỗi có sẵn của `set.direct`, không thuộc đợt 53).
           'script': [{'who': 'chi', 'do': [['carry', '@phoc']]}, {'who': 'chi', 'say': 'Cả nhà cún đây!', 'dur': 1.6}, {'who': 'chi', 'do': ['putDown']},
                      {'who': 'nau', 'do': [['wagTail']]}, {'who': 'chihua', 'do': [['bark']]}, {'who': 'vang', 'do': [['sitDown']]}]}

# Mỗi giống mới có phần tử đặc điểm của nó; chó cũ không có phần nào của đợt 52 B / 53.
FEATURES_JS = r"""(() => { const L = window.VGCharacter, out = {};
  const host = document.createElement('div'); host.style.cssText = 'position:absolute;left:0;top:0;width:400px;height:330px;opacity:0'; document.body.appendChild(host);
  for (const sp of %s) { host.innerHTML = ''; const rig = L.createPet(host, { species: sp }).rig, q = (n) => !!rig.svg.querySelector('#' + rig.id + '-' + n);
    out[sp] = { fringe: q('fringe52b'), tailFluff: q('tailFluff52b'), circles: rig.el.taiL ? rig.el.taiL.querySelectorAll('circle').length : 0,
                earPath: rig.el.taiL ? rig.el.taiL.innerHTML.length : 0 }; }
  const bad = [];
  // Một giống tạm trong bảng loài với đặc điểm sai (tai mèo cho chó, kiểu lông lạ): dựng rig phải báo lỗi.
  for (const [label, wrong] of [['ears', { ears: 'fold' }], ['coat', { coat: 'wire' }]]) {
    L.RigThu.LOAI.__bad53 = { ...L.RigThu.LOAI.dog, ...wrong };
    try { host.innerHTML = ''; L.createPet(host, { species: '__bad53' }); bad.push(label + ': accepted'); } catch (e) { if (!/bad breed feature/.test(e.message)) bad.push(label + ': ' + e.message); }
    finally { delete L.RigThu.LOAI.__bad53; } }
  host.remove(); out.bad = bad; return out; })()"""


def _build53(spec, work, tag):
    path = os.path.join(os.path.dirname(STAGE), f'_check_{scratch("dogs53_" + tag)}.json')
    try:
        json.dump(spec, open(path, 'w', encoding='utf-8'), ensure_ascii=False)
        return build(path, os.path.join(work, spec['id']))
    finally:
        if os.path.exists(path): os.remove(path)


@case('dogs53', parts=('scene53', 'features53', 'words53', 'big53'), uses=BREEDS53)
def dogs53(work, problems, part):
    if part in ('scene53', 'features53'):
        done = _build53(SCENE53, work, part)
        if done.returncode != 0: problems.append(f'{part}: the scene does not build: ' + done.stderr.strip()[-400:]); return
        folder = os.path.join(work, 'dogs53')
    if part == 'scene53':
        html = open(os.path.join(folder, 'index.html'), encoding='utf-8').read()
        for needle in ('species: "pomeranian" })', 'species: "poodle_brown", build: "round"', 'species: "chihuahua", build: "round"', 'species: "golden" })'):
            if needle not in html: problems.append(f'scene53: {needle} is not in the composition')
        done = subprocess.run([sys.executable, os.path.join(HERE, 'acting_check.py'), folder], capture_output=True, text=True)
        if done.returncode != 0: problems.append('scene53: ' + (done.stdout.strip() or done.stderr.strip())[-900:])
    if part == 'features53':
        got = page_eval(folder, FEATURES_JS % json.dumps(list(BREEDS53) + ['dog', 'poodle', 'shiba', 'husky']))
        if not isinstance(got, dict): problems.append(f'features53: the page did not report ({got!r})'); return
        want = {'poodle_brown': {'fringe': True, 'tailFluff': True}, 'pomeranian': {'fringe': True, 'tailFluff': True},
                'golden': {'fringe': True, 'tailFluff': True}, 'chihuahua': {'fringe': False, 'tailFluff': False}}
        for sp in ('dog', 'poodle', 'shiba', 'husky'): want[sp] = {'fringe': False, 'tailFluff': False}
        for sp, keys in want.items():
            for key, value in keys.items():
                if got.get(sp, {}).get(key) != value: problems.append(f'features53: {sp}.{key} is {got.get(sp, {}).get(key)!r}, want {value!r}')
        if got.get('poodle_brown', {}).get('circles', 0) < 5: problems.append('features53: the brown poodle ear is not a puff of curls')
        if not got.get('chihuahua', {}).get('earPath', 0) > got.get('dog', {}).get('earPath', 0): problems.append('features53: the Chihuahua ear is drawn like the plain dog ear')
        for line in got.get('bad', []): problems.append(f'features53: a wrong breed feature should be refused — {line}')
    if part == 'words53':
        text = os.path.join(work, 'dogs53.txt')
        open(text, 'w', encoding='utf-8').write('bối cảnh: phòng khách\nchị (girl) · chó Bông (phốc sóc) · chó Nâu (poodle nâu, dáng tròn) · chó Chi (chihuahua) · chó Vàng (golden)\n\n'
                                                'chị: Cả nhà cún đây!\nchó Bông: [vẫy đuôi]\nchó Nâu: [sủa]\nchó Chi: [ngồi]\nchó Vàng: [vẫy đuôi]\n')
        done = subprocess.run([sys.executable, os.path.join(HERE, 'script.py'), text, '--no-build'], capture_output=True, text=True)
        if done.returncode != 0: problems.append('script.py dogs53: ' + (done.stderr or done.stdout).strip()[-300:]); return
        made = {c['name']: c for c in json.load(open(os.path.join(work, 'dogs53.scene.json'), encoding='utf-8'))['characters']}
        want = {'cho_bong': ('pomeranian', None), 'cho_nau': ('poodle_brown', 'round'), 'cho_chi': ('chihuahua', None), 'cho_vang': ('golden', None)}
        for name, (species, shape) in want.items():
            c = made.get(name, {})
            if c.get('species') != species or c.get('build') != shape: problems.append(f'script.py dogs53: {name} is {c}, want species {species}, build {shape}')
    if part == 'big53':
        spec = {'id': 'big53', 'camera': 'auto', 'set': {'preset': 'living-room'},
                'characters': [{'name': 'chi', 'id': 'girl', 'x': -60, 'z': -560}, {'name': 'vang', 'species': 'golden', 'x': 60, 'z': -560}],
                'script': [{'who': 'chi', 'do': [['carry', '@vang']]}]}
        done = _build53(spec, work, part)
        if done.returncode == 0 or 'too big to hold in the arms' not in done.stderr or '"kneel"' not in done.stderr:
            problems.append('big53: a Golden should be refused with "too big to hold in the arms" + kneel — got: ' + (done.stderr.strip()[-240:] or 'no error'))
