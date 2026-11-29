"""Đợt 52 B — combo cho các động tác đợt 49–51: khám bụng siêu âm, xét nghiệm, chăm sóc vết thương, dắt đi dạo, gửi / trả thú lưu chuồng,
gọi đặt lịch, tư vấn sản phẩm, hết ca; của thú: vừa tắm xong, chờ chủ về. Mỗi cảnh dựng được, qua acting_check, composition có đúng các bước
(không còn tên combo); chữ kịch bản ra đúng bước."""
from .common import *  # noqa: F401,F403

KENNEL52 = {'kind': 'cage', 'name': 'chuong', 'x': -280, 'z': -600}
NEW52 = ('abdominalExam', 'labTest', 'woundCare', 'morningWalk', 'boardingCheckIn', 'boardingCheckOut', 'phoneBooking', 'shopAdvice', 'endOfShift',
         'afterBath', 'waitingForOwner')


@case('combo52b', parts=('exam52', 'wound52', 'walk52', 'board52', 'boardout52', 'phone52', 'shop52', 'pets52', 'words'))
def combo52b(work, problems, part):
    TAG = scratch('combo52b')
    scenes = {
        # Bác sĩ khám bụng rồi siêu âm con chó trên bàn, rồi đeo găng soi kính hiển vi (diễn trước mặt — không có kính trong cảnh), hết ca.
        'exam52': ({'preset': 'exam'}, [dict(name='bac_si', id='vet', x=40, z=-560, faces='cho'), dict(name='cho', species='corgi', on='table', x=200, z=-560, faces='bac_si')],
                   [{'who': 'bac_si', 'do': [['abdominalExam', '@cho']]}, {'who': 'bac_si', 'do': ['labTest']}, {'who': 'bac_si', 'do': ['endOfShift']}],
                   ('["palpate", set.target(bac_si, cho', '["useUltrasound", set.target(bac_si, cho', '"putOnGloves"', '"lookMicroscope"', '"washHands"', '"yawnStretch"')),
        # Bác sĩ băng chân, đeo loa cho con corgi trên bàn, giơ ngón cái (như cảnh `care` đợt 35 — y tá băng chân MÈO trên bàn thì tay không
        # chạm thân nó: lỗi có từ trước, xem CHANGELOG đợt 52 B).
        'wound52': ({'preset': 'exam'}, [dict(name='bac_si', id='vet', x=-120, z=-560), dict(name='cho', species='corgi', on='table', x=200, z=-560)],
                    [{'who': 'bac_si', 'do': [['woundCare', '@cho']]}],
                    ('["bandage", set.target(bac_si, cho', '["putCone", set.target(bac_si, cho', '[bac_si, "thumbsUp"]')),
        # Công viên: mẹ dắt chó đi dạo (con chó bước cùng lúc), tháo dây, cho bánh thưởng.
        'walk52': ({'preset': 'park'}, [dict(name='me', id='mother', x=-300, z=-500), dict(name='cho', species='shiba', x=-150, z=-500)],
                   [{'who': 'me', 'do': [['morningWalk', '@cho']]}],
                   ("['walkOnLeash', me, 4, 260", '["walkOnLeash", cho, 4, 260', '"unleash"]', '["giveTreat", set.target(me, cho')),
        # Gửi mèo vào chuồng; con chó lưu trú bế ra trao cho chủ.
        'board52': ({'preset': 'exam', 'cutouts': [dict(KENNEL52)]},
                    [dict(name='y_ta', id='nurse', x=120, z=-570), dict(name='meo', species='cat', x=230, z=-570)],
                    [{'who': 'y_ta', 'do': [['boardingCheckIn', '@meo', '@chuong']]}],
                    ("putInCage", '"wave"')),
        'phone52': ({'preset': 'reception'}, [dict(name='le_tan', id='receptionist', x=0, z=-560, holds='phone', holdsHidden=True)],
                    [{'who': 'le_tan', 'do': ['phoneBooking']}],
                    ('"showItem"', '"Nhắc lịch tái khám"', '"readPhone"', '"okSign"', '"hideItem"')),
        # Cửa hàng: nhân viên lấy túi hạt (không có kệ — diễn), giới thiệu, trao cho khách (khách có túi cất sẵn để đón). Hai người đứng NGOÀI
        # quầy (sau quầy thì mặt quầy che tay trao).
        'shop52': ({'preset': 'reception'}, [dict(name='nv', id='clerk', x=120, z=-560, faces='khach'),
                                             dict(name='khach', id='owner_man', x=360, z=-560, faces='nv', holds='foodBag', holdsHidden=True)],
                   [{'who': 'nv', 'do': [['shopAdvice', '@khach']]}],
                   ("['takeFromShelf'", '[nv, "present"]', '[nv, ["handOver", khach]]', '[khach, ["take", nv]]')),
        'pets52': ({'preset': 'living-room'}, [dict(name='cho', species='dog', x=-150, z=-560), dict(name='meo', species='cat', x=150, z=-560)],
                   [{'who': 'cho', 'do': ['afterBath']}, {'who': 'meo', 'do': ['waitingForOwner']}],
                   ('[cho, "shakeOff"]', '["chaseTail", 2]', '["sleep", 2.4]', '[meo, "tiltHead"]', '[meo, "greet"]')),
        # Trả chó lưu trú cho chủ: con chó trong chuồng từ đầu.
        'boardout52': ({'preset': 'exam', 'cutouts': [dict(KENNEL52, x=-300)]},
                       [dict(name='bac_si', id='vet', x=-60, z=-570), dict(name='chu', id='granny', x=300, z=-570, faces='bac_si'), {'name': 'cho', 'species': 'dog', 'inCage': 'chuong'}],
                       [{'who': 'bac_si', 'do': [['boardingCheckOut', '@cho', '@chuong', '@chu']]}],
                       ("takeOutOfCage", '["handOverPet", chu', '"wave"')),
    }
    for name, (stage_set, cast, turns, needles) in scenes.items():
        if name != part: continue
        sid = name
        spec = {'id': sid, 'camera': 'auto', 'set': stage_set, 'characters': cast, 'script': turns}
        path = os.path.join(os.path.dirname(STAGE), f'_check_{TAG}_{sid}.json')
        try:
            json.dump(spec, open(path, 'w', encoding='utf-8'), ensure_ascii=False)
            done = build(path, os.path.join(work, sid))
        finally:
            if os.path.exists(path): os.remove(path)
        if done.returncode != 0: problems.append(f'{sid}: the scene does not build: ' + done.stderr.strip()[:300]); continue
        html = open(os.path.join(work, sid, 'index.html'), encoding='utf-8').read()
        for needle in needles:
            if needle not in html: problems.append(f'{sid}: {needle} is not in the composition')
        for combo_name in NEW52:
            if f"'{combo_name}'" in html or f'"{combo_name}"' in html: problems.append(f'{sid}: combo name {combo_name} was left in the composition instead of its steps')
        done = subprocess.run([sys.executable, os.path.join(HERE, 'acting_check.py'), os.path.join(work, sid)], capture_output=True, text=True)
        if done.returncode != 0: problems.append(f'{sid}: ' + (done.stdout.strip() or done.stderr.strip())[-600:])
    if part == 'words':
        text = os.path.join(work, 'combo52b.txt')
        open(text, 'w', encoding='utf-8').write('bối cảnh: phòng khám\nbác sĩ (vet) · chó (corgi, trên bàn) · nhân viên (clerk) · khách (owner_man)\n\n'
                                                'bác sĩ → chó: khám bụng siêu âm\nbác sĩ: [làm xét nghiệm]\nbác sĩ: [gọi đặt lịch khám]\n'
                                                'nhân viên → khách: tư vấn sản phẩm\nchó: [vừa tắm xong]\nbác sĩ: [hết ca]\n')
        done = subprocess.run([sys.executable, os.path.join(HERE, 'script.py'), text, '--no-build'], capture_output=True, text=True)
        if done.returncode != 0: problems.append('script.py combos 52b: ' + (done.stderr or done.stdout).strip()[-300:])
        else:
            made = json.load(open(os.path.join(work, 'combo52b.scene.json'), encoding='utf-8'))
            steps = [[(t['who'], t['do'][0]) for t in (e['together'] if 'together' in e else [e])] for e in made['script'] if isinstance(e, dict) and (e.get('do') or e.get('together'))]
            heads = [[(who, step[0] if isinstance(step, list) else step) for who, step in group] for group in steps]
            want = [[('bac_si', 'palpate')], [('bac_si', 'useUltrasound')], [('bac_si', 'nod')],
                    [('bac_si', 'putOnGloves')], [('bac_si', 'lookMicroscope')], [('bac_si', 'thumbsUp')],
                    [('bac_si', 'showItem')], [('bac_si', 'notify')], [('bac_si', 'readPhone')], [('bac_si', 'call')], [('bac_si', 'okSign')], [('bac_si', 'hideItem')],
                    [('nhan_vien', 'takeFromShelf')], [('nhan_vien', 'present')], [('nhan_vien', 'handOver'), ('khach', 'take')],
                    [('cho', 'shakeOff')], [('cho', 'chaseTail')], [('cho', 'pant')],
                    [('bac_si', 'washHands')], [('bac_si', 'yawnStretch')], [('bac_si', 'wave')]]
            if heads != want: problems.append(f'script.py combos 52b: steps {heads}, want {want}')
            cast = {c['name']: c for c in made['characters']}
            if cast.get('bac_si', {}).get('holds') != 'phone' or not cast.get('bac_si', {}).get('holdsHidden'): problems.append(f'script.py combos 52b: the vet has no phone put away for "gọi đặt lịch khám" ({cast.get("bac_si")})')
            if cast.get('khach', {}).get('holds') != 'foodBag' or not cast.get('khach', {}).get('holdsHidden'): problems.append(f'script.py combos 52b: the customer has no bag put away to take the product with ({cast.get("khach")})')
