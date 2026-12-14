"""Wave 85 — singing: a sung line, for a person or a pet.

    { "who": "be", "say": "Một con vịt xòe ra hai cái cánh", "sing": true }        the line is SUNG: the step `sing` (runtime/person/sing85.js,
                                                                                   runtime/pet/sing85.js) instead of `explain` — the mouth held open
                                                                                   on each syllable, the last word of a phrase a long note, the head
                                                                                   swaying, music notes; the captions show it with ♪.
    "dur" seconds (0.8…20; default 0.8 + 0.55 per word). A person holding a microphone ("holds": "mic") sings into it. No "audio" / voice:
    voice-tts speaks, it cannot sing — a character's "voice" is left out of its sung lines.

Its check is `sing85` in tools/acting_check.py (`c85` of set3d careProbe)."""
from .util import fail, js

ASK = 'Is {who} singing (mouth open on long notes, head swaying, music notes around the head){mic}?'


def seconds(turn, where):
    """Thời lượng câu hát: "dur", hay 0,8 + 0,55 s mỗi tiếng."""
    words = str(turn['say']).split()
    dur = turn.get('dur') if turn.get('dur') is not None else round(0.8 + 0.55 * len(words), 1)
    if not isinstance(dur, (int, float)) or isinstance(dur, bool) or not 0.8 <= dur <= 20:
        fail(f'{where}: a sung line ("sing": true) lasts 0.8…20 s — got "dur" {js(dur)} (set "dur", or split the song into lines)')
    return float(dur)


def check_turn(turn, where):
    if turn.get('sing') is not True: fail(f'{where}: "sing" is true (the "say" line is sung) — got {js(turn.get("sing"))}')
    if 'say' not in turn: fail(f'{where}: "sing": true needs the words in "say"')
    if turn.get('audio'): fail(f'{where}: a sung line has no "audio" yet — the mouth follows the words (leave out "audio")')
    if turn.get('phone'): fail(f'{where}: a sung line cannot be on the phone')


def note(st, who, mood, mic, dur=3.0):
    """Ghi một phép đo cho moments.json (tools/acting_check.py `sing85`)."""
    st.gear_ops.append({'turn': st.emitted[0], 'kind': 'sing85', 'name': 'sing', 'who': who['name'], 'target': None, 'pet': bool(who['_pet']), 'mood': mood, 'mic': mic, 'dur': float(dur)})


def plan(op, t0, duration):
    """Các lúc đo, tính từ đầu bước `t0`: dày suốt câu (0,05 s — nốt ngân rung ~6 lần / giây), và một lúc sau câu."""
    sung = max(0.6, min(duration - 0.5, float(op.get('dur') or duration)))      # câu hát (bước còn quãng về chỗ, quay mặt…)
    n = max(12, min(120, int(sung / 0.05)))
    sing = [round(t0 + 0.2 + (sung - 0.3) * i / (n - 1), 2) for i in range(n)]
    times = [sing[n // 5], sing[n // 2], sing[-3]]
    mic = ' into a microphone held at the mouth' if op.get('mic') else ''
    return {'times': times, 'ask': [ASK.format(who=op['who'], mic=mic)],
            'check': {'kind': 'sing85', 'name': 'sing', 'who': op['who'], 'target': None, 'times': times, 'sing': sing, 'after': [round(t0 + min(duration - 0.03, float(op.get('dur') or sung) + 0.14), 2)],
                      'pet': op.get('pet'), 'mic': op.get('mic'), 'mood': op.get('mood')}}
