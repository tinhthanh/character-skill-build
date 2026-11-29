"""Đợt 52 B — 11 giống mèo và dáng tròn (`build: "round"`): cảnh 3D có giống mới + thú dáng tròn dựng được và qua acting_check; MỌI động tác
của MỌI giống (chó, mèo, thỏ) ở dáng tròn chạy được như ở dáng thường (cùng lỗi nếu có) và bàn chân không lún dưới sàn, đứng / ngồi xong thì
chân chạm đất như dáng thường; kịch bản chữ ("mèo (xiêm, dáng tròn)"); "build" sai bị từ chối."""
from .common import *  # noqa: F401,F403


BREEDS52B = ('tuxedo', 'american_shorthair', 'russian_blue', 'norwegian_forest', 'siamese', 'persian', 'maine_coon', 'ragdoll', 'bengal', 'scottish_fold', 'american_curl')

SCENE52B = {'id': 'breeds52b', 'camera': 'auto', 'set': {'preset': 'living-room'},
            'characters': [{'name': 'be', 'id': 'girl', 'x': -360, 'z': -560, 'faces': 'xiem'},
                           {'name': 'xiem', 'species': 'siamese', 'build': 'round', 'x': -160, 'z': -560, 'faces': 'be'},
                           {'name': 'bong', 'species': 'persian', 'x': 40, 'z': -560},
                           {'name': 'cun', 'species': 'corgi', 'build': 'round', 'x': 230, 'z': -560},
                           {'name': 'tho', 'species': 'rabbit', 'build': 'round', 'x': 400, 'z': -560}],
            'script': [{'who': 'be', 'say': 'Các bé nhà mình đây!', 'dur': 1.6},
                       {'who': 'be', 'do': [['stroke', '@xiem']]},
                       {'who': 'bong', 'do': [['stretch']]}, {'who': 'cun', 'do': [['wagTail']]}, {'who': 'tho', 'do': [['hop']]}]}

# Mọi động tác của mọi giống thuộc `kinds`, dáng thường rồi dáng tròn: lỗi (nếu có) phải như nhau; tâm bàn chân thấp nhất (khung 400 × 330
# của con vật) không xuống thấp hơn ở dáng thường quá SINK; khung cuối đáy bàn chân chạm sàn (trong GROUND) mỗi khi dáng thường chạm sàn.
ROUND_JS = r"""(() => { const L = window.VGCharacter, R = L.RigThu, DAT = 292, kinds = %s, out = { runs: 0, bad: [] };
  const host = document.createElement('div'); host.style.cssText = 'position:absolute;left:0;top:0;width:400px;height:330px;opacity:0'; document.body.appendChild(host);
  // Lún: tâm bàn chân thấp nhất so với sàn (dáng tròn chân dày hơn — đáy bàn chân không so được); chạm đất: đáy bàn chân thấp nhất so với sàn.
  const paws = (rig, bottom) => Math.max(...['tnBan', 'txBan', 'snBan', 'sxBan'].map((k) => rig._framePoint(rig.el[k], 0, bottom ? +rig.el[k].getAttribute('ry') : 0).y - DAT));
  const run = (species, act, build) => {
    host.innerHTML = ''; L.seed(5);
    const rig = L.createPet(host, { species, build, wear: act === 'pawAtCone' ? ['cone'] : [] }).rig;
    let t; try { t = rig[act](); } catch (e) { return { err: e.message }; }
    let sink = -99; for (let i = 0; i <= 8; i++) { t.progress(i / 8); rig.apDung(); if (act !== 'rollOver') sink = Math.max(sink, paws(rig, false)); }
    t.progress(1); rig.apDung();
    return { sink, end: paws(rig, true), lying: rig.s.nam > 0.5 || rig.s.flop > 0.5 || (rig.s.side50a || 0) > 0.5 };
  };
  for (const [species, def] of Object.entries(R.LOAI)) { if (!kinds.includes(def.loai)) continue;
    for (const act of [...new Set([...R.DONG_TAC[def.loai], ...R.STANCE])]) {
      const a = run(species, act, 'normal'), b = run(species, act, 'round'); out.runs++;
      const where = species + '.' + act;
      if ((a.err || null) !== (b.err || null)) out.bad.push(where + ': round build ' + (b.err ? 'throws "' + b.err + '"' : 'runs') + ', normal ' + (a.err ? 'throws "' + a.err + '"' : 'runs'));
      if (b.err) continue;
      if (b.sink > Math.max(a.sink, 0) + %s) out.bad.push(where + ': a paw sinks ' + b.sink.toFixed(1) + ' below its floor height (round build; normal ' + a.sink.toFixed(1) + ')');
      if (Math.abs(a.end) <= %s && !(Math.abs(b.end) <= %s)) out.bad.push(where + ': the paws end ' + (-b.end).toFixed(1) + ' off the floor (round build; normal ' + (-a.end).toFixed(1) + ')');
    } }
  host.remove(); return out; })()"""
SINK52B = 1.5        # bàn chân lún dưới sàn tối đa (đơn vị khung)
GROUND52B = 3.0      # khung cuối "chạm đất": đáy bàn chân thấp nhất cách sàn trong chừng ấy


@case('breeds52b', parts=('scene52b', 'round_dog', 'round_cat', 'round_rabbit', 'words', 'bad52b'), uses=('build', 'round') + BREEDS52B)
def breeds52b(work, problems, part):
    stage = STAGE
    TAG = scratch('breeds52b')

    def built():
        path = os.path.join(os.path.dirname(stage), f'_check_{TAG}_{part}.json')
        try:
            json.dump(SCENE52B, open(path, 'w', encoding='utf-8'), ensure_ascii=False)
            return build(path, os.path.join(work, 'breeds52b'))
        finally:
            if os.path.exists(path): os.remove(path)

    if part == 'scene52b':
        done = built()
        if done.returncode != 0: problems.append('scene52b: the scene does not build: ' + done.stderr.strip()[:300]); return
        html = open(os.path.join(work, 'breeds52b', 'index.html'), encoding='utf-8').read()
        for needle in ('species: "siamese", build: "round"', 'species: "persian" })', 'species: "corgi", build: "round"', 'species: "rabbit", build: "round"'):
            if needle not in html: problems.append(f'scene52b: {needle} is not in the composition')
        done = subprocess.run([sys.executable, os.path.join(HERE, 'acting_check.py'), os.path.join(work, 'breeds52b')], capture_output=True, text=True)
        if done.returncode != 0: problems.append('scene52b: ' + (done.stdout.strip() or done.stderr.strip())[-900:])
    if part in ('round_dog', 'round_cat', 'round_rabbit'):
        done = built()
        if done.returncode != 0: problems.append(f'{part}: the scene does not build: ' + done.stderr.strip()[:300]); return
        kind = part.split('_')[1]
        got = page_eval(os.path.join(work, 'breeds52b'), ROUND_JS % (json.dumps([kind]), SINK52B, GROUND52B, GROUND52B))
        if not isinstance(got, dict): problems.append(f'{part}: the round-build run did not report ({got!r})'); return
        if got.get('runs', 0) < 30: problems.append(f'{part}: only {got.get("runs")} actions ran')
        for line in got.get('bad', [])[:20]: problems.append(f'{part}: {line}')
    if part == 'words':
        # Kịch bản chữ: tên giống tiếng Việt làm mã, tuỳ chọn "dáng tròn".
        text = os.path.join(work, 'breeds52b.txt')
        open(text, 'w', encoding='utf-8').write('bối cảnh: phòng khách\nbé (girl) · mèo Xiêm (xiêm, dáng tròn) · mèo Bông (ba tư) · mèo Mun (tuxedo, dáng tròn)\n\n'
                                                'bé: Các bé mèo nhà mình đây!\nmèo Xiêm: [kêu]\nmèo Bông: [vươn vai]\nmèo Mun: [ngủ]\n')
        done = subprocess.run([sys.executable, os.path.join(HERE, 'script.py'), text, '--no-build'], capture_output=True, text=True)
        if done.returncode != 0: problems.append('script.py breeds52b: ' + (done.stderr or done.stdout).strip()[-300:])
        else:
            made = {c['name']: c for c in json.load(open(os.path.join(work, 'breeds52b.scene.json'), encoding='utf-8'))['characters']}
            want = {'meo_xiem': ('siamese', 'round'), 'meo_bong': ('persian', None), 'meo_mun': ('tuxedo', 'round')}
            for name, (species, shape) in want.items():
                c = made.get(name, {})
                if c.get('species') != species or c.get('build') != shape: problems.append(f'script.py breeds52b: {name} is {c}, want species {species}, build {shape}')
    if part == 'bad52b':
        for label, change, needle in (('unknown build', {'build': 'chubby'}, '"build" must be one of normal, round'),
                                      ('build on a person', None, '"build" is for a pet')):
            bad = json.loads(json.dumps(SCENE52B))
            if change: bad['characters'][1].update(change)
            else: bad['characters'][0]['build'] = 'round'
            path = os.path.join(os.path.dirname(stage), f'_check_{TAG}_bad52b.json')
            try:
                json.dump(bad, open(path, 'w', encoding='utf-8'), ensure_ascii=False)
                done = build(path, os.path.join(work, 'bad52b'))
            finally:
                if os.path.exists(path): os.remove(path)
            if done.returncode == 0 or needle not in done.stderr: problems.append(f'bad52b ({label}): want an error with "{needle}" — got: ' + (done.stderr.strip() or 'it built')[-300:])
