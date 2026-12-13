"""Wave 78: a Vietnamese country yard — `"set": { "preset": "yard" }`: red brick tiles, a lime-washed house wall with a wooden door and blue-shuttered
windows, sky and a green hedge at the sides, a bamboo bed ("chong") to sit on, a water jar, a banana tree and a haystack (three new drawn props:
`banana`, `jar`, `haystack`). A scene with a granny seated on the bed and a dog jumping onto it builds and passes acting_check; the same as a text
script ("bối cảnh: sân nhà", "(trên chõng)", "[nhảy lên chõng]") in a landscape and a TikTok frame; the new props are refused nowhere and drawn."""
from .common import *


YARD78 = {'id': 'yard78', 'camera': 'auto', 'set': {'preset': 'yard'},
          'characters': [{'name': 'ba', 'id': 'granny', 'on': 'chong', 'seated': True, 'x': 280, 'z': -780},
                         {'name': 'be', 'id': 'boy', 'x': -300, 'z': -560}, {'name': 'cho', 'species': 'dog', 'x': 0, 'z': -560}],
          'script': [{'who': 'ba', 'say': 'Trưa rồi, vô ăn cơm con ơi!', 'dur': 1.8}, {'who': 'be', 'say': 'Dạ, con tắm cho Vàng xong rồi vô.', 'dur': 2},
                     {'who': 'cho', 'do': [['jumpOnto', 'chong']]}, {'who': 'ba', 'say': 'Lên đây nằm với bà nè.', 'dur': 1.6}]}
EXTRA78 = json.loads(json.dumps(YARD78))
EXTRA78['id'] = 'yard78props'
EXTRA78['set'] = {'preset': 'park', 'cutouts': [{'kind': 'banana', 'x': -400, 'z': -900}, {'kind': 'jar', 'x': -150, 'z': -900, 'color': '#5a6b7a'},
                                                {'kind': 'haystack', 'x': 500, 'z': -1100}]}
EXTRA78['characters'] = [{'name': 'be', 'id': 'boy', 'x': -300, 'z': -560}]
EXTRA78['script'] = [{'who': 'be', 'say': 'Ngoài đồng mát ghê.', 'dur': 1.6}]

TEXT78 = ('bối cảnh: sân nhà{frame}\nbà (granny, trên chõng) · bé (boy) · chó (dog)\n\nbà: Trưa rồi, vô ăn cơm con ơi!\nbé: Dạ, con tắm cho Vàng xong rồi vô.\n'
          'chó: [nhảy lên chõng]\nbà: Lên đây nằm với bà nè.\n')


def _build78(spec, work, tag):
    path = os.path.join(os.path.dirname(STAGE), f'_check_{scratch("yard78_" + tag)}.json')
    try:
        json.dump(spec, open(path, 'w', encoding='utf-8'), ensure_ascii=False)
        return build(path, os.path.join(work, spec['id']))
    finally:
        if os.path.exists(path): os.remove(path)


def _acting(folder, problems, tag):
    done = subprocess.run([sys.executable, os.path.join(HERE, 'acting_check.py'), folder], capture_output=True, text=True)
    if done.returncode != 0: problems.append(f'{tag}: ' + '\n'.join(line for line in done.stdout.splitlines() if '✗' in line)[-900:] or done.stderr.strip()[-900:])


@case('yard78', parts=('yard78', 'props78', 'words78', 'tiktok78'), uses=('yard', 'banana', 'jar', 'haystack', 'jumpOnto', 'acting_check', 'script'))
def yard78(work, problems, part):
    if part in ('yard78', 'props78'):
        spec = YARD78 if part == 'yard78' else EXTRA78
        done = _build78(spec, work, part)
        if done.returncode != 0: problems.append(f'{part}: the scene does not build: ' + done.stderr.strip()[-400:]); return
        folder = os.path.join(work, spec['id'])
        html = open(os.path.join(folder, 'index.html'), encoding='utf-8').read()
        for kind in ('banana', 'jar', 'haystack'):
            if f'"{kind}"' not in html: problems.append(f'{part}: no "{kind}" cutout in the composition')
        if part == 'yard78' and 'name: "chong"' not in html: problems.append('yard78: the bamboo bed box "chong" is not in the composition')
        _acting(folder, problems, part)
    if part in ('words78', 'tiktok78'):
        name = 'yard78t' if part == 'words78' else 'yard78v'
        text = os.path.join(work, name + '.txt')
        open(text, 'w', encoding='utf-8').write(TEXT78.format(frame='' if part == 'words78' else ' · khung: tiktok'))
        done = subprocess.run([sys.executable, os.path.join(HERE, 'script.py'), text], capture_output=True, text=True, cwd=work)
        if done.returncode != 0: problems.append(f'script.py {part}: ' + (done.stderr or done.stdout).strip()[-400:]); return
        made = json.load(open(os.path.join(work, name + '.scene.json'), encoding='utf-8'))
        granny = next((c for c in made['characters'] if c.get('id') == 'granny'), {})
        if made.get('set', {}).get('preset') != 'yard': problems.append(f'script.py {part}: "bối cảnh: sân nhà" did not give the yard preset — got {made.get("set")}')
        if granny.get('on') != 'chong' or not granny.get('seated'): problems.append(f'script.py {part}: "(trên chõng)" should seat the granny on "chong" — got {granny}')
        steps = [turn['do'][0] for turn in made['script'] if turn.get('do')]
        if steps != [['jumpOnto', 'chong']]: problems.append(f'script.py {part}: "[nhảy lên chõng]" gave {steps}')
        _acting(os.path.join(work, name), problems, part)
