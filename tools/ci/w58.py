"""Wave 58: reception and software — scanCustomerQR (a hand-held scanner aimed at the QR code on the phone the customer shows; red beam, beep,
"✓ Check-in"), showQR (the customer's part, added by the scene tool at the same time), answerDeskPhone (a desk phone rings on the counter, the handset
lifted to the ear, put back), takeQueueNumber (a ticket kiosk: press the button, tear the ticket, the number in hand), labelMedicine (a label stuck on
the medicine bag — it stays there) and the combo appointmentReminder (the reminder on the customer's phone, the QR check-in, the vaccination booklet).
A reception scene with all of them builds and passes acting_check (the customer is given a put-away phone in the hand towards the receptionist and
steps up to the counter for the scan, the phone in the far hand — held across the chest — and the put-away bag for
"handOverBag" in the near hand; the receptionist a put-away bag, labelled, then handed over); the combo builds and passes (a phone in the far hand moves to the near hand);
the Vietnamese words work in a text script that builds and passes; wrong steps are refused."""
from .common import *


SCENE58 = {'id': 'desk58', 'camera': 'auto', 'set': {'preset': 'reception'},
           'characters': [{'name': 'le_tan', 'id': 'receptionist', 'x': -380, 'z': -380, 'faces': 'khach'},
                          {'name': 'khach', 'id': 'owner_woman', 'x': 120, 'z': -380, 'faces': 'le_tan'}],
           'script': [{'who': 'le_tan', 'say': 'Chào chị, chị lấy số giúp em ạ.', 'dur': 1.6},
                      {'who': 'khach', 'do': [['takeQueueNumber', {'number': 12}]]},
                      {'who': 'le_tan', 'do': [['scanCustomerQR', '@khach']]},
                      {'who': 'le_tan', 'do': [['answerDeskPhone', 'Phòng khám xin nghe ạ.', {'dur': 2}]]},
                      {'who': 'le_tan', 'do': [['labelMedicine']]},
                      {'who': 'le_tan', 'do': [['handOverBag', '@khach']]}]}

COMBO58 = {'id': 'remind58', 'camera': 'auto', 'set': {'preset': 'reception'},
           'characters': [{'name': 'le_tan', 'id': 'receptionist', 'x': -380, 'z': -380, 'faces': 'khach'},
                          {'name': 'khach', 'id': 'owner_woman', 'x': 120, 'z': -380, 'faces': 'le_tan', 'holds': 'phone'}],
           'script': [{'who': 'le_tan', 'do': [['appointmentReminder', '@khach']]}]}

TEXT58 = ('bối cảnh: lễ tân\nlễ tân (receptionist) · khách (owner_woman)\n\nlễ tân: Chào chị.\n'
          'khách: [lấy số 12]\nlễ tân → khách: quét mã QR\nlễ tân: [nghe điện thoại bàn]\nlễ tân: [dán nhãn]\nlễ tân → khách: đưa túi thuốc\n')
WANT58 = [['takeQueueNumber', {'number': 12}], ['scanCustomerQR', '@khach'], 'answerDeskPhone', 'labelMedicine', ['handOverBag', '@khach']]

# Nhắc lịch tiêm (khách cầm điện thoại) → dán nhãn → đưa túi: túi khách nhận nằm cất ở tay phía lễ tân, điện thoại tay kia; sổ tiêm của lễ tân ở tay XA
# (tay gần giữ túi) — dời ra phía tay cầm cho ngón trỏ tay kia chỉ trúng dòng hẹn (trước đây: lệch 4 % chiều cao, khách không nhận được túi).
CHAIN58 = 'bối cảnh: lễ tân\nlễ tân (receptionist) · khách (owner_woman)\n\nlễ tân → khách: nhắc lịch tiêm\nlễ tân: [dán nhãn]\nlễ tân → khách: đưa túi thuốc\n'

# Bước sai → lời báo phải có (đoạn chữ).
BAD58 = [('a scan held too long', ['le_tan', ['scanCustomerQR', '@khach', {'hold': 9}]], 'hold must be'),
         ('a pet scanned', ['le_tan', ['scanCustomerQR', '@cho']], 'is a pet'),
         ('too many rings', ['le_tan', ['answerDeskPhone', None, {'rings': 7}]], 'rings must be'),
         ('a ticket number that is no number', ['khach', ['takeQueueNumber', {'number': 'mười'}]], 'number must be'),
         ('an option for labelMedicine', ['le_tan', ['labelMedicine', {'color': 'red'}]], 'takes ["labelMedicine"]'),
         ('a pet taking a ticket', ['cho', ['takeQueueNumber']], 'is done by a person'),
         ('keep that is no yes / no', ['le_tan', ['vaccineCard', '@khach', {'keep': 'no'}]], 'keep must be')]


def _build58(spec, work, tag):
    path = os.path.join(os.path.dirname(STAGE), f'_check_{scratch("desk58_" + tag)}.json')
    try:
        json.dump(spec, open(path, 'w', encoding='utf-8'), ensure_ascii=False)
        return build(path, os.path.join(work, spec['id']))
    finally:
        if os.path.exists(path): os.remove(path)


def _acting(folder, problems, tag):
    done = subprocess.run([sys.executable, os.path.join(HERE, 'acting_check.py'), folder], capture_output=True, text=True)
    if done.returncode != 0: problems.append(f'{tag}: ' + '\n'.join(line for line in done.stdout.splitlines() if '✗' in line)[-900:] or done.stderr.strip()[-900:])


@case('desk58', parts=('scene58', 'combo58', 'words58', 'chain58', 'bad58'),
      uses=('scanCustomerQR', 'showQR', 'answerDeskPhone', 'takeQueueNumber', 'labelMedicine', 'appointmentReminder', 'acting_check', 'script'))
def desk58(work, problems, part):
    if part == 'scene58':
        done = _build58(SCENE58, work, part)
        if done.returncode != 0: problems.append('scene58: the scene does not build: ' + done.stderr.strip()[-400:]); return
        folder = os.path.join(work, SCENE58['id'])
        html = open(os.path.join(folder, 'index.html'), encoding='utf-8').read()
        for needle in ("['scanCustomerQR', khach", "[khach, ['showQR', le_tan, { hold: 1.4 }]]", "steps up to le_tan", "['answerDeskPhone', \"Phòng khám xin nghe ạ.\", { dur: 2, top: set.targetPoint(",
                       "['takeQueueNumber', {\"number\": 12}]", "['labelMedicine']", 'items: {"L": "bag", "R": "phone"}', '["handOverBag", khach]'):
            if needle not in html: problems.append(f'scene58: {needle} is not in the composition')
        _acting(folder, problems, part)
    if part == 'combo58':
        done = _build58(COMBO58, work, part)
        if done.returncode != 0: problems.append('combo58: the scene does not build: ' + done.stderr.strip()[-400:]); return
        folder = os.path.join(work, COMBO58['id'])
        html = open(os.path.join(folder, 'index.html'), encoding='utf-8').read()
        for needle in ('"notify"', "'scanCustomerQR', khach", '"showQR"', '"vaccineCard"', 'items: {"L": "phone"}'):
            if needle not in html: problems.append(f'combo58: {needle} is not in the composition')
        if 'appointmentReminder' in html: problems.append('combo58: the combo name was left in the composition instead of its steps')
        _acting(folder, problems, part)
    if part == 'words58':
        text = os.path.join(work, 'desk58t.txt')
        open(text, 'w', encoding='utf-8').write(TEXT58)
        done = subprocess.run([sys.executable, os.path.join(HERE, 'script.py'), text], capture_output=True, text=True, cwd=work)
        if done.returncode != 0: problems.append('script.py desk58: ' + (done.stderr or done.stdout).strip()[-400:]); return
        made = json.load(open(os.path.join(work, 'desk58t.scene.json'), encoding='utf-8'))
        steps = [turn.get('do', [[None]])[0] for turn in made['script'] if turn.get('do')]
        if steps != WANT58: problems.append(f'script.py desk58: the steps are {steps}, want {WANT58}')
        _acting(os.path.join(work, 'desk58t'), problems, 'words58')
    if part == 'chain58':
        text = os.path.join(work, 'chain58.txt')
        open(text, 'w', encoding='utf-8').write(CHAIN58)
        done = subprocess.run([sys.executable, os.path.join(HERE, 'script.py'), text], capture_output=True, text=True, cwd=work)
        if done.returncode != 0: problems.append('chain58: the text script does not build: ' + (done.stderr or done.stdout).strip()[-400:]); return
        _acting(os.path.join(work, 'chain58'), problems, 'chain58')
    if part == 'bad58':
        for n, (label, (who, step), needle) in enumerate(BAD58):
            spec = json.loads(json.dumps(SCENE58))
            spec['characters'].append({'name': 'cho', 'species': 'dog', 'x': 400, 'z': -380})
            spec['script'] = [{'who': who, 'do': [step]}]
            done = _build58(spec, os.path.join(work, f'bad{n}'), 'bad')
            if done.returncode == 0 or needle not in done.stderr: problems.append(f'bad58 ({label}): should be refused with "{needle}" — got: ' + (done.stderr.strip()[-240:] or 'no error'))
