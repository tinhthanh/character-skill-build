"""Wave 176: acting_check measures a chew beat only from an opening it saw (the clinic demo of wave 174, vertical: a vet, a nurse, a
man and his rabbit on the exam table).

"bác sĩ → thỏ: cho uống thuốc" (givePill): the rabbit chews at `CHEW_BEAT` 0.45 s, and the jaw opens at 29.05, 29.50 and 29.95 s.
acting_check samples the chew every 0.1 s from 29.24 s, in the middle of the first opening. It stamped that first beat as opening at
29.24, so the gap to the next (29.54) read 0.30 s, and "chews visibly" failed (least 0.35).
- tools/acting_check.py `check_gape`: when the series starts with the jaw already open (above `CHEW_SHUT`), it waits for the jaw to
  shut before counting beats.

Two parts: clinic176 — the demo's "chews visibly" row passes; series176 — on made-up series, a 0.45 s chew that starts mid-opening
passes, a real 0.3 s chew still fails, and a series that starts shut counts its first beat."""
from .common import *
from .w174 import CLINIC174


def _verdict(series):
    sys.path.insert(0, HERE)
    import acting_check
    times = [round(t, 2) for t, _ in series]
    scales = {('care', float(t)): {'tho': {'jawRatio': r}} for t, r in series}
    for t in (0.0, 0.1, 0.2): scales[('care', t)] = {'tho': {'jawRatio': 0.3}}
    rows = acting_check.check_gape('x', {'who': 'vet', 'target': 'tho', 'times': [0.0, 0.1, 0.2], 'chew': times}, scales)
    return next((row for row in rows if 'chews visibly' in row['what']), None)


def _wave(period, start, first_open, length=2.4, step=0.1):
    """Hàm há 0,26 trong 55 % đầu mỗi nhịp `period` (như hàm thỏ đo được: 29,05–29,30 của nhịp 0,45; nhịp đầu há lúc `first_open`), còn lại
    khép 0,02; lấy mẫu từ `start` mỗi `step`."""
    out, t = [], start
    while t <= start + length + 1e-9:
        phase = (t - first_open) % period
        out.append((round(t, 2), 0.26 if 0 <= phase < 0.55 * period and t >= first_open else 0.02))
        t += step
    return out


@case('chewbeat176', parts=('clinic176', 'series176'), uses=('script', 'acting_check'))
def chewbeat176(work, problems, part):
    if part == 'series176':
        for label, series, want in (('0.45 s chew, starts mid-opening', _wave(0.45, 1.24, 1.05), True),
                                    ('0.3 s chew, starts mid-opening', _wave(0.3, 1.24, 1.15), False),
                                    ('0.45 s chew, starts shut', _wave(0.45, 1.0, 1.05), True)):
            row = _verdict(series)
            if row is None: problems.append(f'{part}: {label}: no "chews visibly" row'); continue
            if bool(row['ok']) != want: problems.append(f'{part}: {label}: ok={row["ok"]}, want {want} — {row["note"]}')
        return
    path = os.path.join(work, f'{part}.txt')
    open(path, 'w', encoding='utf-8').write(CLINIC174)
    done = subprocess.run([sys.executable, os.path.join(HERE, 'script.py'), path], capture_output=True, text=True)
    if done.returncode != 0: problems.append(f'{part}: the script does not build: ' + (done.stderr or done.stdout).strip()[-400:]); return
    acted = subprocess.run([sys.executable, os.path.join(HERE, 'acting_check.py'), os.path.join(work, part)], capture_output=True, text=True)
    if 'acting_check:' not in acted.stdout: problems.append(f'{part}: acting_check did not run — {acted.stderr.strip()[-600:]}'); return
    row = next((line for line in acted.stdout.splitlines() if 'chews visibly' in line), None)
    if not row or '✓' not in row: problems.append(f'{part}: the "chews visibly" row does not pass: {row}')
