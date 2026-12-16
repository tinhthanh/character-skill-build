"""Wave 72 — four more expressions for comic videos, and a person's cough.

Expressions (a turn's "mood", or ["express", name, hold]; with "say" the face and its mark are held through the line):
    smug        half-closed eyes, one brow up, chin up, arms folded; a sparkle by the eye
    scared      wide eyes, mouth open, shoulders up, fists under the chin, trembling; blue lines on the forehead and a sweat drop
    disgusted   a grimace, leaning away, a hand up "eww", head shaking; the lower face goes green, a wavy mouth
    smitten     a big smile, blushing, hands clasped under the chin, swaying; heart eyes, little hearts floating up
A person's cough:
    ["cough", { "times": 3 }]   a fist up by the chest, the head jerks forward with each cough, eyes shut, a puff from the mouth; 1…5 coughs
                                (a pet's "cough" is the pet action of the same name)

Measured by `face72` in tools/acting_check.py (`c72` of set3d careProbe)."""
from .util import fail, js

MOODS = ('smug', 'scared', 'disgusted', 'smitten')
SOLO = ('cough',)
PET_SHARED = ('cough',)          # cũng là động tác thú (cùng tên): thú làm thì đi đường cũ của thú
TIMES = (1, 5, 3)                # cough: (ít nhất, nhiều nhất, mặc định)
USAGE = '["cough", { "times": 3 }]'
SPEAK_STEPS = ('express', 'explain', 'speakCues', 'sing')      # bước mang nét mặt của lượt (không lời: express; có lời: explain / speakCues)
MARK = {'smug': 'sparkle', 'scared': 'gloom', 'disgusted': 'green', 'smitten': 'hearts'}
ASK = {'smug': 'Does {who} look smug — eyes half closed, one eyebrow up, chin raised, arms folded, a little sparkle by the eye?',
       'scared': 'Does {who} look scared — wide eyes, open mouth, fists under the chin, blue lines on the forehead?',
       'disgusted': 'Does {who} look disgusted — a grimace, leaning away with a hand up, the lower face tinted green?',
       'smitten': 'Does {who} look smitten — red hearts for eyes, a big blushing smile, little hearts floating above the head?',
       'cough': 'Is {who} coughing — the head jerking forward, eyes shut, a puff coming out of the mouth?'}
# Nhịp của rig (runtime/person/face72.js), giây từ đầu bước.
COUGH_C0, COUGH = 0.45, 0.55


def note_mood(st, turn, who, lingers=False):
    """Lượt của NGƯỜI có "mood" là một nét của đợt này: ghi một phép đo (moments.json → acting_check `face72`). `lingers` (đợt 102): câu chốt
    — nét mặt đọng lại tới hết video, không đo lúc "đã nhả"."""
    mood = turn.get('mood')
    if mood in MOODS and not who['_pet']:
        st.gear_ops.append({'turn': st.emitted[0], 'kind': 'face72', 'name': mood, 'who': who['name'], 'target': None, 'spoken': 'say' in turn or 'audio' in turn,
                            **({'lingers': True} if lingers else {})})


def solo_code(st, step, where, actor):
    """["cough", { "times": 3 }] → JS; ghi một phép đo cho moments.json (tools/acting_check.py `face72`)."""
    names = st.names
    if actor not in names or names[actor]['_pet']: fail(f'{where}: "cough" with options is done by a person — a pet coughs with ["cough", 3]')
    step = list(step) if isinstance(step, list) else [step]
    if len(step) > 2 or (len(step) == 2 and not isinstance(step[1], dict)): fail(f'{where}: "cough" takes {USAGE} — got {js(step)}')
    options = step[1] if len(step) == 2 else {}
    if set(options) - {'times'}: fail(f'{where}: "cough" takes {USAGE} — got {js(step)}')
    lo, hi, default = TIMES
    if 'times' in options:
        v = options['times']
        if not (isinstance(v, (int, float)) and not isinstance(v, bool) and float(v).is_integer() and lo <= v <= hi): fail(f'{where}: "cough" times must be {lo}…{hi} — got {js(v)}')
        options = {'times': int(v)}
    st.gear_ops.append({'turn': st.emitted[0], 'kind': 'face72', 'name': 'cough', 'who': actor, 'target': None, 'num': int(options.get('times', default))})
    return '["cough"' + (f", {js(options)}" if options else '') + ']'


def plan(op, t0, duration):
    """Các lúc đo (tools/acting_check.py `face72`), tính từ đầu bước `t0` (bước `cough`, hay bước mang nét mặt của lượt) theo nhịp của rig."""
    name, who = op['name'], op['who']
    r = lambda a: round(t0 + a, 2)
    end = r(duration + 0.45)              # sau khi khép (0,4 s) — không còn dấu hiệu nào
    if name == 'cough':
        n = int(op.get('num') or TIMES[2])
        check = {'puff': [r(COUGH_C0 + i * COUGH + 0.15) for i in range(n)], 'bow': [r(COUGH_C0 + i * COUGH + 0.09) for i in range(n)]}
        times = [r(COUGH_C0 + 0.15), r(COUGH_C0 + (n - 1) * COUGH / 2 + 0.15), r(COUGH_C0 + (n - 1) * COUGH + 0.15)]
    else:
        # Nét mặt hiện xong sau 0,32 s; giữ tới hết bước (lời nói: suốt câu).
        a, b = 0.45, max(0.5, duration - 0.55)          # khép (0,4 s) bắt đầu ở cuối bước
        check = {'mark': [r(a), r((a + b) / 2), r(b)]}
        times = [r(a), r((a + b) / 2), r(b)]
    check['after'] = [] if op.get('lingers') else [end]          # đợt 102: câu chốt — nét mặt không nhả
    return {'times': times, 'ask': [ASK[name].format(who=who)], 'check': dict(check, kind='face72', name=name, who=who, target=None, times=times, sign=MARK.get(name), spoken=op.get('spoken', False))}
