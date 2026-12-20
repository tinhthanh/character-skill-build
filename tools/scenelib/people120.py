"""Wave 120 — the people codes the runtime knows, read from where the runtime registers them, so a wrong code stops the build with a clear
message instead of failing later in the browser ("mẹ (mom)": script.py printed "next: …" as if it had worked, the page threw `no character
"mom"` and acting_check fell over with "no moments.json" — the street demo of wave 119).

    people_ids()          ['default', 'vet', 'surgeon', 'nurse', 'doctor', <every file listed in characters/index.js>] — or None if the
                          folders cannot be read (then the runtime reports it, as before)
    suggest(code, more)   up to three codes the writer probably meant: everyday words ("mom", "mẹ", "dad", "bà") first, then close spellings
                          ("gril" → girl) among the people codes and `more` (pet species)."""
import difflib, os, re

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..')
# Chỉ GỢI Ý (không tự đổi): "mom" không gần "mother" theo chữ cái.
HINTS = {'mother': ('mom', 'mum', 'mommy', 'mama', 'me', 'mẹ', 'má', 'woman', 'lady', 'wife'),
         'owner_man': ('dad', 'daddy', 'father', 'ba', 'bố', 'cha', 'man', 'husband', 'chú', 'uncle'),
         'granny': ('grandma', 'grandmother', 'bà', 'nana'), 'grandpa': ('grandfather', 'ông', 'grandad'),
         'girl': ('daughter', 'bé gái', 'kid', 'child', 'con gái'), 'boy': ('son', 'bé trai', 'con trai'),
         'clerk': ('cashier', 'staff', 'nhân viên'), 'vet': ('bác sĩ', 'bác sĩ thú y', 'veterinarian'), 'owner_woman': ('cô', 'aunt', 'owner')}
_cache = []


def people_ids():
    """Hai mã gốc (runtime/rig-svg.js `NHAN_VAT`), ba mã dựng từ "vet" (runtime/characters.js `dungDau` — `return { … }` ngay trước
    `dangKyDau`), và `id` của từng tệp characters/ mà characters/index.js nhập."""
    if _cache: return _cache[0]
    read = lambda *parts: open(os.path.join(ROOT, *parts), encoding='utf-8').read()
    ids = ['default', 'vet']
    try:
        made = re.search(r'return \{ (\w+(?:, \w+)*) \};\s*\}\s*/\*\* Đăng ký', read('runtime', 'characters.js'))
        if made: ids += made.group(1).split(', ')
        for name in re.findall(r"^import \w+ from '\./(\w+)\.js';", read('characters', 'index.js'), re.M):
            found = re.search(r"^\s*id:\s*'(\w+)'", read('characters', f'{name}.js'), re.M)
            if found: ids.append(found.group(1))
    except OSError:
        ids = None
    _cache.append(ids)
    return ids


def suggest(code, more=()):
    ids = people_ids() or []
    low = str(code).lower()
    near = [k for k, words in HINTS.items() if low in words and k in ids] + difflib.get_close_matches(low, list(ids) + list(more), n=3, cutoff=0.5)
    return list(dict.fromkeys(near))[:3]
