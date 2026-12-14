"""Wave 82 — a pet that talks.

    { "who": "Muop", "say": "Con đói lắm rồi đó." }                         a pet's turn with a line: the mouth opens and closes with the
    { "who": "Muop", "say": "…", "voice": "hamy" }                           words (guessed from the text, or from the voice file's mouth
    { "name": "Muop", "species": "cat", "voice": "hamy" }                     cues), the head nods at each phrase, the tail sways — a cat
                                                                             standing on two legs (wave 67) talks with its front paws

The step is the same as a person's (`explain`, or `speakCues` with a voice file), so captions, the karaoke word times (wave 81) and the
automatic camera (a close shot of the talking pet in a vertical frame) treat it as a line. Its check is `talk82` in tools/acting_check.py
(`c82` of set3d careProbe)."""

STEPS = ('explain', 'speakCues')
ASK = 'Is {who} talking — its mouth opening and closing with the words?'
SETTLE = 0.55          # runtime/index.js SPEECH_SETTLE: the end of a speech step after the words (mouth closed, back to rest)


def note(st, who, step, mood=None):
    """Ghi một phép đo cho moments.json (tools/acting_check.py `talk82`) — lượt có lời của một con vật. `mood`: nét mặt giữ suốt lượt (chó vui
    há miệng cười — sau câu mõm không khép hẳn)."""
    st.gear_ops.append({'turn': st.emitted[0], 'kind': 'talk82', 'name': step, 'who': who['name'], 'target': None, 'mood': mood})


def plan(op, t0, duration):
    """Các lúc đo, tính từ đầu bước `t0`: dày suốt câu (đủ để thấy mõm mở, khép nhiều lần), và một lúc sau câu."""
    speech = max(0.4, duration - SETTLE)
    n = max(10, min(40, int(speech / 0.05)))          # nhịp khép mõm giữa hai âm có khi chỉ 0,1 s: đo dày hơn thế
    talk = [round(t0 + 0.1 + (speech - 0.2) * i / (n - 1), 2) for i in range(n)]
    times = [talk[1], talk[n // 2], talk[-2]]
    return {'times': times, 'ask': [ASK.format(who=op['who'])],
            'check': {'kind': 'talk82', 'name': op['name'], 'who': op['who'], 'target': None, 'times': times, 'talk': talk, 'after': [round(t0 + duration - 0.03, 2)], 'mood': op.get('mood')}}
