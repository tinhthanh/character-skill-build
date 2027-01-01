"""Phase 4 of a build: walk the script — each entry becomes turns of the conversation (with approach, back-off and camera views).
`write_turns` is the loop over the entries; each step of an entry is a function, in the order it runs — here, or in approach.py
(walking up / into reach), entry_cues.py (show, popup, lamps, power, sky, toast), moments.py (what moments.json measures) and
emit.py (the code of the turn). A step gets what it reads as arguments (the shared lists and tables it appends to, the entry, the
person of the turn); none returns anything — they add to `turns`, `views`, `gear_ops`… and move people (`x`) in place."""
import re
from .actions import CARRY_STEPS52, CONE_BACK, RUN_TO, WHOLE_BODY
from .cage import walk_to_prop          # đợt 49 A
from . import shop50b          # đợt 50 B
from . import desk58          # đợt 58
from . import feed50c          # đợt 50 C
from . import home57, home68, yard79          # đợt 80: các việc tự vẽ đồ vật
from .views import HANDHELD88          # đợt 88: đồ cầm trước ngực
from .approach import clear_run151, lick_run154, solo_clear160, pets_walk_up, kneel_to_low_pet, walk_to_pay_stand, walk_to_pick_up, join_selfie, walk_into_reach, turn_tail_for_temp
from .emit import emit_together, emit_turn
from .entry_cues import collect_shows, collect_popup, collect_lamps, collect_power_and_sky, collect_toasts
from .floor import floor_turn, restore_seated
from .moments import record_moments
from .views import beat_of

DRAWN_STEPS80 = set(home57.SOLO) | set(home68.SOLO) | set(yard79.SOLO)
from . import leash49c          # đợt 49 C — dắt chó đi dạo
from . import exam50a          # đợt 50 A — phòng khám: kính hiển vi, xe đẩy siêu âm
from . import phone51          # đợt 51 — góc nhìn cầm điện thoại


def write_turns(st):
    """Every script entry → the turns of the conversation: approach / back off, camera views, beats of the auto director, side effects."""
    arms, base, beats, director, emitted, flat = st.take('arms', 'base', 'beats', 'director', 'emitted', 'flat')
    gear_ops, holding, lamp_ops, layout, names, popups = st.take('gear_ops', 'holding', 'lamp_ops', 'layout', 'names', 'popups')
    power_ops, reach_notes, script, shows, sky_ops, speakers = st.take('power_ops', 'reach_notes', 'script', 'shows', 'sky_ops', 'speakers')
    stage_set, toasts, turns, views = st.take('stage_set', 'toasts', 'turns', 'views')
    # ĐỢT 102: lượt CUỐI của kịch bản (một lượt riêng) — câu nói có nét mặt thì nét mặt đọng lại tới hết video (`linger`, steps.py).
    st.last102 = script[-1] if script and isinstance(script[-1], dict) and 'together' not in script[-1] else None
    for index, entry in enumerate(script):
        where = f'script[{index}]'
        _return_to_view(emitted, entry, views, where)
        phone51.prepare(st, entry, where)          # đợt 51: "view": { "phone": … } — người cầm máy đọc máy suốt lượt
        collect_shows(base, entry, flat, layout, shows, where)
        flat += len(entry['together']) + len(entry.get('_narrator_turns', [])) if isinstance(entry, dict) and isinstance(entry.get('together'), list) else 1
        backs = []                                          # (người, quãng) — lùi lại sau lượt này
        turned_back = []                                    # (con vật, người) — con vật quay lại nhìn người ấy sau lượt này (takeTemp)
        first_turn = emitted[0]                             # nhịp của đạo diễn tự động: gồm cả các bước lại gần / lùi lại
        pets_walk_up(emitted, entry, names, turns, where)
        undo_seated = []
        for turn in (entry.get('together', []) if isinstance(entry, dict) and isinstance(entry.get('together'), list) else [entry]):
            restore_seated(undo_seated)
            if not isinstance(turn, dict) or turn.get('who') not in names: continue
            who = names[turn['who']]
            if who['_pet']:
                clear_run151(emitted, names, st, turn, turns, who)          # đợt 151: nhường chỗ cho con vật chạy tới người ngồi
                lick_run154(arms, emitted, names, turn, turns, who)          # đợt 154: con vật đi tới người đứng xa trước khi liếm tay họ
                solo_clear160(arms, emitted, names, st, turn, turns, who)          # đợt 160: tránh người đứng chồng lên nó trước góc cận riêng
                continue
            floor_turn(who, turn, undo_seated)          # ĐỢT 42 E: đang ngồi bệt / nằm — như người ngồi (con vật đi tới, không tự quỳ)
            kneel_to_low_pet(names, stage_set, turn, who)
            walk_to_pay_stand(emitted, st, turn, turns, who)
            walk_to_prop(emitted, st, turn, turns, who)          # đợt 49 A: bước tới cạnh đồ vật bước ấy gọi tên (chuồng)
            exam50a.walk_up(emitted, st, turn, turns, who)          # đợt 50 A: bước tới cạnh kính hiển vi
            shop50b.walk_to_shelf(emitted, st, turn, turns, who)          # đợt 50 B: bước tới cạnh kệ hàng
            desk58.walk_up(emitted, st, turn, turns, who)          # đợt 58: khách bước tới quầy cho lễ tân quét mã QR
            feed50c.walk_up(emitted, st, turn, turns, who)          # đợt 50 C: tới trước mõm con vật (bát), tới đầu có cửa của lồng
            walk_to_pick_up(emitted, names, turn, turns, who)
            join_selfie(emitted, names, turn, turns, who)
            walk_into_reach(backs, emitted, entry, names, reach_notes, st, stage_set, turn, turns, where, who)
            turn_tail_for_temp(emitted, names, turn, turned_back, turns, who)
            exam50a.turn_tail(emitted, names, turn, turned_back, turns, who)          # đợt 50 A: sờ nắn / siêu âm từ phía đuôi
            leash49c.walk_up(emitted, names, reach_notes, stage_set, turn, turns, where, who)          # đợt 49 C
        restore_seated(undo_seated)
        if layout == 'split':
            talker = next((turn for turn in (entry.get('together', []) if isinstance(entry, dict) and isinstance(entry.get('together'), list) else [entry]) if isinstance(turn, dict) and turn.get('say') and turn.get('who') in names), None)
            speakers.append((emitted[0], names[talker['who']]['side'] if talker else None))      # lượt không lời: cả hai nửa sáng
        collect_popup(emitted, entry, popups, stage_set, where)
        collect_lamps(emitted, entry, lamp_ops, names, stage_set, where)
        collect_power_and_sky(emitted, entry, power_ops, sky_ops, stage_set, where)
        record_moments(arms, emitted, entry, gear_ops, holding, names, reach_notes, st, stage_set, where)
        collect_toasts(emitted, entry, toasts, where)
        leash49c.moments_op(emitted, entry, gear_ops, names, where)          # đợt 49 C
        exam50a.moments_op(emitted, entry, gear_ops, names)          # đợt 50 A
        if isinstance(entry, dict) and 'together' in entry:
            leash49c.together_part(entry, names)          # đợt 49 C: con vật được dắt bước cùng lúc
            emit_together(emitted, entry, st, turns, where)
        else:
            emit_turn(arms, emitted, entry, gear_ops, names, reach_notes, st, stage_set, turns, where)
        leash49c.after(entry, names)          # đợt 49 C: chỗ đứng mới của người dắt và con vật
        _step_back_after(backs, emitted, entry, names, turned_back, turns, script[index + 1] if index + 1 < len(script) else None, script[index + 1:])
        _director_beat(beats, director, emitted, entry, first_turn, names, st)
        phone51.after(st, where)          # đợt 51: góc nhìn điện thoại kéo dài tới lượt kế


def _return_to_view(emitted, entry, views, where):
    """Trở lại góc máy trước (view có "back"): cắt về đúng nó ở lượt đầu tiên của mục này — trừ khi mục này tự có "view"."""
    if views and views[-1].get('back') and not views[-1].get('back_done'):
        views[-1]['back_done'] = True
        if not (isinstance(entry, dict) and 'view' in entry):
            before = views[-2] if len(views) > 1 else None
            views.append(dict(before, turn=emitted[0], cut=True, back=False, back_done=True, returned=True) if before else {'turn': emitted[0], 'start': True, 'values': {}, 'wide': False, 'cut': True, 'dur': 1.5, 'ease': 'sine.inOut', 'where': where, 'back': False})


def _next_works_on132(entry, names, who, pet):
    """Đợt 132: mục `entry` có lượt của người `who` làm một bước với con vật `pet` (`@pet` trong bước) không."""
    group = entry.get('together', []) if isinstance(entry, dict) and isinstance(entry.get('together'), list) else [entry]
    for turn in group:
        if not isinstance(turn, dict) or names.get(turn.get('who')) is not who: continue
        for step in turn.get('do', []) if isinstance(turn.get('do'), list) else []:
            if isinstance(step, list) and any(isinstance(arg, str) and arg[:1] in '@$' and arg[1:] == pet for arg in step[1:]): return True
    return False


def _next_worker174(ahead, names, pet):
    """Đợt 174: người (không phải thú) làm một bước với con vật `pet` (`@pet` trong bước) ở mục ĐẦU TIÊN phía sau có nhắc tới nó (bỏ qua các
    câu thoại, lượt của người khác) — hay None. Mục ấy là lượt của chính con vật (nó tự làm gì đó) thì None: để nó như cũ."""
    if pet is None: return None
    for entry in ahead:
        if not isinstance(entry, dict): continue
        group = entry.get('together', []) if isinstance(entry.get('together'), list) else [entry]
        for turn in group:
            if not isinstance(turn, dict): continue
            if turn.get('who') == pet: return None
            if turn.get('who') not in names or names[turn['who']]['_pet']: continue
            for step in turn.get('do', []) if isinstance(turn.get('do'), list) else []:
                if isinstance(step, list) and any(isinstance(arg, str) and arg[:1] in '@$' and arg[1:] == pet for arg in step[1:]): return names[turn['who']]
    return None


def _step_back_after(backs, emitted, entry, names, turned_back, turns, after=None, ahead=()):
    """Sau mục: con vật quay lại nhìn người đo nhiệt, người lùi ra sau khi đeo loa và sau khi với lại gần."""
    for pet, who in turned_back:
        # ĐỢT 174: mục KẾ TIẾP có người KHÁC làm với con vật (y tá đo nhiệt xong, bác sĩ cho uống thuốc) — quay về phía người ấy, không về
        # người đo: quay về y tá thì nó quay lưng lại bác sĩ, viên thuốc đưa tới sau gáy (demo phòng khám đợt 174: cách môi 8,4 % chiều cao).
        nxt = _next_worker174(ahead, names, next((n for n, v in names.items() if v is pet), None))
        if nxt is not None and nxt is not who:
            turns.append((f'  // {pet["name"]} turns to {nxt["name"]}, who works on it next', f"[{pet['name']}, ['face', {nxt['name']}]]"))
        else:
            turns.append((f'  // {pet["name"]} turns back to {who["name"]}', f"[{pet['name']}, ['face', {who['name']}]]"))
        emitted[0] += 1
    # ĐEO LOA XONG (đợt 36 — Gemini: "đầu / tay bác sĩ che nửa con mèo và cái vòng" sau khi đeo): lùi ra một bước nhỏ khỏi con vật,
    # tay ở dáng nghỉ không còn vắt qua nó và cái loa thấy trọn.
    for turn in (entry.get('together', []) if isinstance(entry, dict) and isinstance(entry.get('together'), list) else [entry]):
        if not isinstance(turn, dict) or turn.get('who') not in names or names[turn['who']]['_pet'] or names[turn['who']].get('seated'): continue
        for step in turn.get('do', []) if isinstance(turn.get('do'), list) else []:
            if isinstance(step, list) and len(step) > 1 and step[0] == 'putCone' and isinstance(step[1], str) and step[1][1:] in names and names[step[1][1:]]['_pet']:
                who, pet = names[turn['who']], names[step[1][1:]]
                backs.append((who, (1 if float(who['x']) >= float(pet['x']) else -1) * CONE_BACK * who['_host_height']))
    for who, move, *pet in backs:
        # ĐỢT 132: khám xong rồi lau tai CHÍNH con mèo ấy (mục sau): lùi 86 rồi lại bước tới 80 — một quãng đi tới đi lui thừa, và bước lùi
        # đưa bác sĩ ra khỏi mép góc trung (demo phòng khám đợt 131, 15,5 s). Mục sau cùng người làm tiếp với con vật ấy thì đứng yên.
        if pet and after is not None and _next_works_on132(after, names, who, pet[0]): continue
        if move == 'standUp141':          # đợt 141: quỳ trước người ngồi cho họ xoa đầu — đứng dậy
            turns.append((f'  // {who["name"]} stands up', f"[{who['name']}, 'standUp']"))
            emitted[0] += 1
            continue
        if move is None and len(pet) > 1:
            # ĐỢT 139: về lại SAU HỘP (quầy) — ngược đường ra: bước lùi về mép hộp, dời chiều sâu về chỗ cũ trong bước ấy; rồi đi dọc sau hộp.
            back = pet[1]
            back['lines'].append(f"    {{ const turn = talk.turns[{emitted[0]}], step = turn && turn.rig === {who['name']} && turn.steps.find((s) => s.name === 'walk');          // {who['name']} goes back behind {back['box']}\n"
                                 f"      if (step) tl.add(set.depth({who['name']}, {back['z']:g}, step.duration, 'sine.inOut', {{ between: [T0 + step.start, T0 + step.start + step.duration] }}), T0 + step.start); }}")
            turns.append((f'  // {who["name"]} goes back behind {back["box"]}', f"[{who['name']}, ['walk', 4, {round(-back['front'] / who['_unit'])}]]"))
            emitted[0] += 1
            who['x'] = float(who['x']) - back['front']; who['z'] = back['z']; who['_plane'] = back['z']
            if back['side']:
                turns.append((f'  // {who["name"]} walks back along behind {back["box"]}', f"[{who['name']}, ['walk', 4, {round(-back['side'] / who['_unit'])}]]"))
                emitted[0] += 1
                who['x'] = float(who['x']) - back['side']
            continue
        turns.append((f'  // {who["name"]} steps back after reaching close', f"[{who['name']}, ['walk', 4, {round(move / who['_unit'])}]]"))
        emitted[0] += 1
        who['x'] = float(who['x']) + move


def _director_beat(beats, director, emitted, entry, first_turn, names, st):
    """Nhịp của đạo diễn tự động cho mục này: đổi góc sớm khi có người đi, góc toàn khi chạy / nhảy / múa / nhặt đồ."""
    if director:
        beat = beat_of(st, entry, first_turn, emitted[0] - 1)
        # Nhịp có người ĐI (walk): đổi góc sớm như nhịp có lời — giữ góc cũ đủ 2,5 s thì người đi ra khỏi khung, còn nửa cái
        # đầu ở mép (cảnh thử đợt 24).
        group = entry.get('together', []) if isinstance(entry, dict) and isinstance(entry.get('together'), list) else [entry]
        if any(isinstance(step, list) and step and step[0] == 'walk' for turn in group if isinstance(turn, dict) for step in (turn.get('do') or [])): beat['move'] = True
        # Bước LẠI GẦN MỘT NGƯỜI mà công cụ tự chèn (`walk_into_reach`: "steps closer to" — vỗ vai, an ủi, đưa đồ…) cũng vậy: giữ góc cận của câu
        # nói trước 2,5 s thì người nói đi tới cạnh người kia trong khi người kia bị mép khung cắt nửa ("bác sĩ: Chào bà." rồi "bác sĩ → bà: an ủi"
        # ở sảnh lễ tân). Chỉ đích là NGƯỜI: bước tới con vật, quầy, kệ, chuồng giữ như cũ (các cảnh mẫu đợt 44 B / 50 B đã chỉnh máy theo cách cũ).
        # Góc trước đã có người ấy (máy khai sẵn — `fixed` —, hay chủ thể gồm họ: quầy thu ngân đợt 50 B) thì giữ như cũ.
        people = {n for n in names if not names[n]['_pet']}
        before = beats[-1] if beats else None
        walked = before is not None and not before.get('fixed') and any(
            (m := re.match(r'\s*// (\S+) steps closer to (\S+) for ', t[0])) and m.group(2) in people and names[m.group(2)]['name'] not in (before.get('subjects') or [])
            for t in st.turns[first_turn:emitted[0]] if isinstance(t, tuple) and len(t) == 2 and isinstance(t[0], str))
        if walked and beat.get('subjects') and not beat.get('fixed') and first_turn > 0: beat['move'] = True
        # ĐỢT 42 D: chạy / nhảy / múa — góc TOÀN (cả người, bàn chân), đo cả ở đỉnh cú nhảy; chạy là nhịp có người đi, chạy tới ai thì lấy cả người ấy.
        moving = [(turn, step) for turn in group if isinstance(turn, dict) and turn.get('who') in names and not names[turn['who']]['_pet']
                  for step in (turn.get('do') or []) if (step if isinstance(step, str) else step[0] if isinstance(step, list) and step else None) in WHOLE_BODY]
        if moving and beat.get('subjects') and not beat.get('fixed'):
            beat['size'] = 'full'; beat['body42d'] = True
            beat.pop('mid', None)
            beat['move'] = True             # như nhịp có người đi: đổi góc sau 1 s (không giữ góc cũ 2,5 s — cú nhảy đầu tiên lọt ra ngoài góc cận trước)
            for turn, step in moving:
                for name in [names[turn['who']]['name']] + ([names[RUN_TO[id(step)]]['name']] if isinstance(step, list) and id(step) in RUN_TO else []):
                    if name not in beat['subjects']: beat['subjects'].append(name)
        # ĐỢT 170: CHỤP ẢNH TỰ SƯỚNG CÙNG NGƯỜI KHÁC (`["takeSelfie", s, { "with": "@người" }]`): góc TOÀN cả hai — cả hai người trọn khung
        # (tay giơ máy, tay kia làm dấu V). Góc trung tự chọn của hai người đứng sát nhau (0,5 × góc toàn) cắt ngang hông người cùng chụp
        # (demo công viên đợt 170: anh còn 69 % trong khung).
        selfies = [(turn, step) for turn in group if isinstance(turn, dict) and turn.get('who') in names and not names[turn['who']]['_pet']
                   for step in (turn.get('do') or []) if isinstance(step, list) and len(step) > 2 and step[0] == 'takeSelfie' and isinstance(step[2], dict)
                   and isinstance(step[2].get('with'), str) and step[2]['with'][1:] in names and not names[step[2]['with'][1:]]['_pet']]
        if selfies and beat.get('subjects') and not beat.get('fixed'):
            beat['size'] = 'full'; beat['selfie170'] = True
            beat.pop('mid', None)
            for turn, step in selfies:
                for name in (names[turn['who']]['name'], names[step[2]['with'][1:]]['name']):
                    if name not in beat['subjects']: beat['subjects'].append(name)
        # ĐỢT 44 B: NHẶT ĐỒ dưới sàn (`pickUp` không nhắm con vật — món đồ chơi): góc TOÀN người ấy, đổi góc sau 1 s và CẮT thẳng (không lia)
        # — góc trung của câu nói trước còn giữ lúc cúi nhặt thì món đồ ở ngoài đáy khung (`tidyToys` phải tự cho "view" góc toàn).
        people = [turn for turn in group if isinstance(turn, dict) and turn.get('who') in names and not names[turn['who']]['_pet']
                     and any(step == 'pickUp' or (isinstance(step, list) and step and step[0] == 'pickUp' and not (len(step) > 1 and isinstance(step[1], str) and step[1].startswith('@'))) for step in (turn.get('do') or []))]
        if people and beat.get('subjects') and not beat.get('fixed'):
            beat['size'] = 'full'; beat['floor44b'] = True
            beat.pop('mid', None)
        # ĐỢT 80: VIỆC TỰ VẼ ĐỒ VẬT (khay cát, bếp, chậu cây, dây phơi, lu nước, thóc và gà con, thùng gánh): góc TOÀN người ấy, đổi góc sau 1 s,
        # đo lại (góc cũ của câu nói trước không có đồ vật — chúng chỉ hiện khi làm) và CẮT thẳng như nhịp nhặt đồ (demo đợt 79: thóc ra ngoài mép).
        drawn = [turn for turn in group if isinstance(turn, dict) and turn.get('who') in names and not names[turn['who']]['_pet']
                 and any((step if isinstance(step, str) else step[0] if isinstance(step, list) and step else None) in DRAWN_STEPS80 for step in (turn.get('do') or []))]
        if drawn and beat.get('subjects') and not beat.get('fixed'):
            beat['size'] = 'full'; beat['floor44b'] = True; beat['drawn80'] = True
            beat.pop('mid', None)
        # ĐỢT 88: ĐỒ CẦM TRƯỚC NGỰC (đàn guitar, bánh sinh nhật, pháo giấy — views.HANDHELD88): góc TRUNG người ấy (views.beat_of), ĐO LẠI như
        # nhịp tự vẽ đồ vật — góc trung của câu nói trước được đo khi chưa cầm gì (pháo giơ cao, TV lẹm mép: demo đợt 87).
        held = [turn for turn in group if isinstance(turn, dict) and turn.get('who') in names and not names[turn['who']]['_pet']
                and any((step if isinstance(step, str) else step[0] if isinstance(step, list) and step else None) in HANDHELD88 for step in (turn.get('do') or []))]
        if held and beat.get('subjects') and not beat.get('fixed') and beat.get('size') == 'medium':
            beat['drawn80'] = True
            # ĐỢT 93: CẮT thẳng sang góc ấy, không lia từ góc của câu nói trước — giữa lúc lia, khung chưa tới chỗ mới thì mép khung cắt món
            # đồ (đèn ông sao chìa ngang đầu lẹm mép phải nửa giây đầu).
            beat['held93'] = True
        # SAU ĐỢT 53 — BẾ CON VẬT LÊN (`carry`, `weigh`, cho vào lồng / túi): đổi góc sau 1 s như nhịp có người đi. Giữ góc trung của câu nói
        # trước đủ 2,5 s thì lúc cúi xuống bế, con vật dưới sàn ở ngoài khung (acting_check: "the pet stays in the frame" 0 %). Không phải
        # `pickUp` ("@con vật" ở đó là món đồ cạnh nó — `tidyUp`), không phải lượt đầu cảnh (góc toàn mở đầu đã có con vật, cắt sau 1 s thì
        # đồ đạc lẹm mép lúc mở đầu).
        lifts = any(isinstance(step, list) and len(step) > 1 and step[0] in CARRY_STEPS52 and isinstance(step[1], str)
                    and step[1].startswith('@') and step[1][1:] in names and names[step[1][1:]]['_pet']
                    for turn in group if isinstance(turn, dict) and turn.get('who') in names and not names[turn['who']]['_pet'] for step in (turn.get('do') or []))
        if lifts and beat.get('subjects') and not beat.get('fixed') and first_turn > 0: beat['move'] = True
        leash49c.beat(beat, entry, names)          # đợt 49 C: góc toàn người dắt + con vật, đổi góc sớm
        feed50c.beat(beat, entry, names)          # đợt 50 C: góc toàn người + con vật + bát / lồng
        # ĐỢT 119 — BƯỚC TỚI rồi TRAO: lượt mở đầu bằng bước lại gần một người (`walk_into_reach` tự chèn) rồi làm việc với họ (đưa gấu bông, đưa
        # túi). Một nhịp cho cả hai thì góc trung phải chứa cả chỗ người kia đứng lúc đầu — rộng bằng góc toàn, và `direct` lùi về khung MỘT
        # người: người nhận (đang đỡ con gấu) bị mép trái cắt nửa (demo đợt 119: "chú → bé: đưa gấu bông").
        #   • khung NGANG: tách — lúc bước tới là góc TOÀN hai người, lúc trao là nhịp như cũ (góc trung hai người), đo từ lúc tới;
        #   • khung DỌC: hai người đứng cạnh nhau ở góc trung rộng ngang góc toàn — cả lượt là góc TOÀN hai người (thấy trọn tay trao, món đồ).
        walk119 = first_turn if beat.get('subjects') and len(beat['subjects']) > 1 and not beat.get('fixed') and beat.get('size') in ('medium', 'close') and emitted[0] - 1 > first_turn \
            and first_turn < len(st.turns) and isinstance(st.turns[first_turn], tuple) and (m119 := re.match(r'\s*// (\S+) steps closer to (\S+) for ', st.turns[first_turn][0] or '')) \
            and m119.group(2) in names and not names[m119.group(2)]['_pet'] else None          # chỉ bước tới NGƯỜI (như `walked`): tới con vật giữ như cũ (clinic40)
        if walk119 is not None and st.height > st.width * 1.2:
            beat = dict(beat, size='full', pair119=True)
            beat.pop('mid', None)
        elif walk119 is not None:
            beats.append({'first': walk119, 'last': walk119, 'subjects': list(beat['subjects']), 'size': 'full', 'move': True})
            beat = dict(beat, first=walk119 + 1)
        beats.append(beat)
