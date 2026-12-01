"""Wave 54: the front desk and the software screen — showScreen (a tablet held up, the index finger on the spot), signForm (a pen on a clipboard,
the signature drawn), printReceipt (a receipt out of the printer on the counter, torn off, kept and handed over), vaccineCard (the booklet opened,
the finger on the next date) and the combo checkoutWithInvoice. A reception scene with all four builds and passes acting_check (the receptionist is
given one put-away "deskKit" with the three items, the customer a put-away clipboard and receipt, a printer is put on the counter, the customer
takes the receipt with the hand that holds it); the combo builds and passes; the Vietnamese words work in a text script (and nobody stands inside the counter); the cashier and greeting text scripts build with nobody cut by the frame edge; wrong steps are refused."""
from .common import *


SCENE54 = {'id': 'desk54', 'camera': 'auto', 'set': {'preset': 'reception'},
           'characters': [{'name': 'le_tan', 'id': 'receptionist', 'x': -380, 'z': -380, 'faces': 'khach'},
                          {'name': 'khach', 'id': 'granny', 'x': 120, 'z': -380, 'faces': 'le_tan'}],
           'script': [{'who': 'le_tan', 'say': 'Lịch hẹn của bé đây chị.', 'dur': 1.6},
                      {'who': 'le_tan', 'do': [['showScreen', '@khach', {'screen': 'calendar'}]]},
                      {'who': 'khach', 'do': [['signForm', '@le_tan']]},
                      {'who': 'le_tan', 'do': [['vaccineCard', '@khach', {'next': '15/12'}]]},
                      {'who': 'le_tan', 'do': [['printReceipt', '@khach', {'total': '350.000đ'}]]},
                      {'who': 'le_tan', 'do': [['handOver', '@khach']]}]}

COMBO54 = {'id': 'checkout54', 'camera': 'auto', 'set': {'preset': 'reception'},
           'characters': [{'name': 'le_tan', 'id': 'receptionist', 'x': -380, 'z': -380, 'faces': 'khach'},
                          {'name': 'khach', 'id': 'owner_woman', 'x': 120, 'z': -380, 'faces': 'le_tan', 'holds': 'phone', 'holdsHidden': True}],
           'script': [{'who': 'le_tan', 'do': [['checkoutWithInvoice', '@khach']]}]}

TEXT54 = ('bối cảnh: lễ tân\nlễ tân (receptionist) · khách (granny)\n\nlễ tân: Lịch hẹn của bé đây chị.\nlễ tân → khách: cho xem lịch hẹn\n'
          'khách → lễ tân: ký tên\nlễ tân → khách: cho xem sổ tiêm\nlễ tân → khách: in hoá đơn\nlễ tân → khách: đưa\n')

# Sảnh lễ tân qua kịch bản chữ, dựng đủ: thu ngân thối tiền cho khách vừa quét mã (khách được cấp sẵn tiền đang cất ở tay kia — trước đây dừng với
# "no free hand to receive the banknotes"); bác sĩ chào rồi đi tới vỗ vai bà (không ai là lễ tân — người kế đứng ở x 120; bước đi tự chèn đổi góc
# sớm — trước đây bà bị mép phải cắt nửa người 2,4 s).
CASHIER54 = 'bối cảnh: lễ tân\nthu ngân (receptionist) · khách (granny) · bé (boy)\n\nkhách: [quét mã]\nthu ngân → khách: thối tiền\nbé: [quẹt thẻ]\nthu ngân: [lau quầy]\n'
GREET54 = 'bối cảnh: lễ tân\nbác sĩ (vet) · bà (granny)\n\nbác sĩ: Chào bà.\nbác sĩ → bà: an ủi\n'

# Bước sai → lời báo phải có (đoạn chữ).
BAD54 = [('a tablet screen that does not exist', ['showScreen', '@khach', {'screen': 'tv'}], 'screen must be'),
         ('a hold too long', ['signForm', '@le_tan', {'hold': 30}], 'hold must be'),
         ('a date that is no date', ['vaccineCard', '@khach', {'next': 'mai'}], 'next must be'),
         ('an unknown option', ['printReceipt', '@khach', {'printer': 'x'}], 'takes ["printReceipt"'),
         ('a pet as the listener', ['showScreen', '@cho'], 'is a pet')]


def _build54(spec, work, tag):
    path = os.path.join(os.path.dirname(STAGE), f'_check_{scratch("desk54_" + tag)}.json')
    try:
        json.dump(spec, open(path, 'w', encoding='utf-8'), ensure_ascii=False)
        return build(path, os.path.join(work, spec['id']))
    finally:
        if os.path.exists(path): os.remove(path)


def _acting(folder, problems, tag):
    done = subprocess.run([sys.executable, os.path.join(HERE, 'acting_check.py'), folder], capture_output=True, text=True)
    if done.returncode != 0: problems.append(f'{tag}: ' + (done.stdout.strip() or done.stderr.strip())[-900:])


@case('desk54', parts=('scene54', 'combo54', 'words54', 'bad54', 'cashier54', 'greet54'), uses=('showScreen', 'signForm', 'printReceipt', 'vaccineCard', 'checkoutWithInvoice', 'acting_check', 'script'))
def desk54(work, problems, part):
    if part == 'scene54':
        done = _build54(SCENE54, work, part)
        if done.returncode != 0: problems.append('scene54: the scene does not build: ' + done.stderr.strip()[-400:]); return
        folder = os.path.join(work, SCENE54['id'])
        html = open(os.path.join(folder, 'index.html'), encoding='utf-8').read()
        for needle in ('"kind": "deskKit"', '["showScreen", khach', '["signForm", le_tan', '["vaccineCard", khach', "['printReceipt', khach, { printer: set.targetPoint(",
                       "createProp(", '"printer"', '["take", le_tan, "L"]'):
            if needle not in html: problems.append(f'scene54: {needle} is not in the composition')
        _acting(folder, problems, 'scene54')
    if part == 'combo54':
        done = _build54(COMBO54, work, part)
        if done.returncode != 0: problems.append('combo54: the scene does not build: ' + done.stderr.strip()[-400:]); return
        folder = os.path.join(work, COMBO54['id'])
        html = open(os.path.join(folder, 'index.html'), encoding='utf-8').read()
        for needle in ('"typing"', "'printReceipt', khach", '"payByQR"', '["handOver", khach]', '"take", le_tan'):
            if needle not in html: problems.append(f'combo54: {needle} is not in the composition')
        if 'checkoutWithInvoice' in html: problems.append('combo54: the combo name was left in the composition instead of its steps')
        _acting(folder, problems, 'combo54')
    if part == 'words54':
        text = os.path.join(work, 'desk54.txt')
        open(text, 'w', encoding='utf-8').write(TEXT54)
        done = subprocess.run([sys.executable, os.path.join(HERE, 'script.py'), text, '--no-build'], capture_output=True, text=True)
        if done.returncode != 0: problems.append('script.py desk54: ' + (done.stderr or done.stdout).strip()[-300:]); return
        made = json.load(open(os.path.join(work, 'desk54.scene.json'), encoding='utf-8'))
        steps = [turn.get('do', [[None]])[0] for turn in made['script'] if turn.get('do')]
        # Chỗ đứng ở sảnh lễ tân: không ai dưới sàn lọt vào hộp quầy (x −520…−80, z −430…−570); lễ tân và khách cùng một độ sâu.
        for c in made['characters']:
            if 'on' not in c and -520 <= c['x'] <= -80 and -570 <= c['z'] <= -430: problems.append(f'script.py desk54: {c["name"]} stands inside the counter at ({c["x"]}, {c["z"]})')
        if len({c['z'] for c in made['characters']}) != 1: problems.append(f'script.py desk54: the receptionist and the customer stand at different depths: {[(c["name"], c["z"]) for c in made["characters"]]}')
        want = [['showScreen', '@khach', {'screen': 'calendar'}], ['signForm', '@le_tan'], ['vaccineCard', '@khach'], ['printReceipt', '@khach'], ['handOver', '@khach']]
        if steps != want: problems.append(f'script.py desk54: the steps are {steps}, want {want}')
    if part in ('cashier54', 'greet54'):
        text = os.path.join(work, f'{part}.txt')
        open(text, 'w', encoding='utf-8').write(CASHIER54 if part == 'cashier54' else GREET54)
        done = subprocess.run([sys.executable, os.path.join(HERE, 'script.py'), text], capture_output=True, text=True, cwd=work)
        if done.returncode != 0: problems.append(f'{part}: the text script does not build: ' + (done.stderr or done.stdout).strip()[-400:]); return
        for line in done.stdout.splitlines():
            if 'edge of the frame cuts through' in line: problems.append(f'{part}: {line.strip()}')
        _acting(os.path.join(work, part), problems, part)
    if part == 'bad54':
        for label, step, needle in BAD54:
            spec = json.loads(json.dumps(SCENE54))
            spec['characters'].append({'name': 'cho', 'species': 'dog', 'x': 400, 'z': -380})
            spec['script'] = [{'who': 'khach' if step[0] == 'signForm' else 'le_tan', 'do': [step]}]
            done = _build54(spec, work, 'bad')
            if done.returncode == 0 or needle not in done.stderr: problems.append(f'bad54 ({label}): should be refused with "{needle}" — got: ' + (done.stderr.strip()[-240:] or 'no error'))
