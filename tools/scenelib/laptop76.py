"""Wave 76 — a pet sits down on the keyboard of the laptop on the furniture it stands on (`runtime/pet/laptop76.js`).

    "sitOnLaptop"             a pet standing on a box of the 3D set (after `["jumpOnto", "counter"]`, or starting with "on") walks over to the laptop
    ["sitOnLaptop", 3]        cutout on that box and sits down right on it, on the side the viewer sees — against the lid of a laptop turned to the
                              person at the desk ("facing": "away", the default), on the keyboard in front of the screen ("facing": "viewer") — so it
                              covers the machine; paws the keys twice, slow-blinks at the viewer and stays sitting there (3 = seconds it sits before
                              the next step; 1.5…8, default 2.5)

The rig only steps sideways and sits in its own frame; the 3D set moves it in depth (`set.depth`) WHILE it walks — timed from the END of the step
(`LAPTOP76.tail(hold)` in the rig), so a pet that first stands up or turns round still matches."""
from .util import fail, js

PETS = ('sitOnLaptop',)
PET_ASK = {'sitOnLaptop': 'Does the animal sit down right on the laptop on the furniture, covering it, so that nobody could use it?'}
# Nhịp của rig (runtime/pet/laptop76.js LAPTOP76).
SIT, CLOSE, HOLD_MIN, HOLD_MAX, HOLD = 0.45, 0.35, 1.5, 8.0, 2.5
FRAME_W, FRAME_H, LAPTOP_W = 400, 470, 96          # laptop vẽ trong khung người 400 × 470 (runtime/props.js), rộng 96
# Ngồi cách mặt nắp máy bấy nhiêu đơn vị phòng, về PHÍA MÁY QUAY: laptop vẽ to hơn tỉ lệ người (1 × thay vì 0,74 ×) nên nắp cao hơn con mèo ngồi —
# ngồi sau nắp (bàn phím của laptop quay đi) thì chỉ còn ló hai cái tai (thử đợt 76). Ngồi trước: nó che cái máy, nắp ló sau lưng.
KEYS = 25
SHUFFLE = 15             # đứng ngay trước laptop rồi: vẫn nhích ít nhất bấy nhiêu đơn vị phòng (dời chiều sâu lúc đứng yên là trượt trên hình)
ON_TOP = 8               # laptop nằm trên hộp: chân nó (y) cách mặt hộp không quá bấy nhiêu


def walk_time(frame_dx):
    """Như `_buocThoiGian` (runtime/pet/play.js): 0,5 s mỗi 40 đơn vị khung, ít nhất hai bước; dưới 3 đơn vị thì khỏi đi."""
    return 0.0 if abs(frame_dx) < 3 else max(2, round(abs(frame_dx) / 40)) * 0.5


def tail(hold):
    return SIT + min(max(hold, HOLD_MIN), HOLD_MAX) + CLOSE


def laptops_on(st, box):
    """Các laptop (cutout "laptop") đứng trên mặt hộp `box`: chân trong bề ngang, bề sâu của hộp, độ cao = mặt hộp."""
    x0, x1, front, depth = float(box['x']), float(box['x']) + float(box['width']), float(box['z']), float(box['depth'])
    top = float(box.get('y', 0)) + float(box['height'])
    person_default = st.take('person_default')[0]
    found = []
    for n, item in enumerate((st.stage_set or {}).get('cutouts', [])):
        if item.get('kind') != 'laptop' or item.get('drive'): continue
        x, z, y = float(item.get('x', 0)), float(item.get('z', -300)), float(item.get('y', 0))
        if x0 <= x <= x1 and front - depth <= z <= front and abs(y - top) <= ON_TOP:
            tall = float(item.get('height', person_default))
            found.append({'n': n, 'x': x, 'z': z, 'y': y, 'width': LAPTOP_W * tall / FRAME_H, 'facing': item.get('facing', 'away')})
    return found


def pet_code(st, step, where, actor):
    """"sitOnLaptop" / ["sitOnLaptop", seconds] → JS; dời chiều sâu con vật lúc nó bước tới bàn phím (dòng `perch_lines`)."""
    names = st.names
    name = step if isinstance(step, str) else step[0]
    who = names[actor]
    if not who['_pet']: fail(f'{where}: "sitOnLaptop" is a pet\'s action — the cat sits on the keyboard, not a person')
    if st.stage_set is None: fail(f'{where}: "sitOnLaptop" needs a 3D set with a box and a "laptop" cutout on it ("set": {{ "preset": "reception" }} …)')
    args = [] if isinstance(step, str) else list(step[1:])
    if len(args) > 1 or (args and (isinstance(args[0], bool) or not isinstance(args[0], (int, float)) or not HOLD_MIN <= args[0] <= HOLD_MAX)):
        fail(f'{where}: "sitOnLaptop" takes "sitOnLaptop" or ["sitOnLaptop", seconds] ({HOLD_MIN:g}…{HOLD_MAX:g}: how long it sits before the next step) — got {js(step)}')
    hold = float(args[0]) if args else HOLD
    if actor in (st.arms or {}).values(): fail(f'{where}: "{actor}" is in someone\'s arms — "putDown" first')
    if not who.get('on'): fail(f'{where}: "{actor}" is on the floor — the laptop is on a piece of furniture: ["jumpOnto", "<box>"] first (or start it with "on")')
    boxes = (st.stage_set or {}).get('boxes', [])
    box = next((b for b in boxes if b.get('name') == who['on']), None)
    if box is None: fail(f'{where}: "{actor}" stands on "{who["on"]}", which is not a named box of set.boxes — "sitOnLaptop" needs the box the laptop stands on')
    host_w, unit, drop = float(who['_host_width']), float(who['_unit']), float(who.get('_drop', 0))
    x_now, z_now = float(who['x']) + drop, float(who.get('z', -300))
    laptops = laptops_on(st, box)
    if not laptops: fail(f'{where}: there is no laptop on "{box["name"]}" — add a cutout {{ "kind": "laptop", "x": …, "z": …, "y": {float(box.get("y", 0)) + float(box["height"]):g} }} standing on its top')
    lap = min(laptops, key=lambda item: abs(item['x'] - x_now))
    who.setdefault('_z0', z_now)
    # Bước ngang tới giữa laptop; đứng ngay trước nó rồi thì vẫn nhích một chút (trong bề ngang laptop) — chiều sâu dời cùng lúc bước.
    target = lap['x']
    if abs(target - x_now) < SHUFFLE:
        side = 1 if target >= x_now else -1
        target = x_now + side * SHUFFLE
        if abs(target - lap['x']) > lap['width'] / 2: target = x_now - side * SHUFFLE
    front, depth = float(box['z']), float(box['depth'])
    keys_z = lap['z'] + KEYS
    keys_z = min(max(keys_z, front - depth + 10), front - 5)
    frame_dx = round((target - x_now) / unit, 1)
    walk = walk_time(frame_dx)
    who['x'] = target - drop
    who['z'] = keys_z; who['_plane'] = keys_z
    top = float(box.get('y', 0)) + float(box['height'])
    who.setdefault('_laptop76', []).append({'name': name, 'box': box['name'], 'top': top, 'x': lap['x'], 'z': lap['z'], 'width': round(lap['width'], 1),
                                             'keys': keys_z, 'facing': lap['facing'], 'hold': hold})
    lines = st.__dict__.setdefault('perch_lines', [])
    counts = st.__dict__.setdefault('perch_count', {})
    nth = counts.get((actor, name), 0); counts[(actor, name)] = nth + 1
    find = f"talk.turns.filter((turn) => turn.rig === {actor}).flatMap((turn) => turn.steps).filter((step) => step.name === {js(name)})[{nth}]"
    lines.append(f"    {{ const step = {find};          // {actor} walks over to the laptop on {box['name']}\n"
                 f"      if (step) tl.add(set.depth({actor}, {keys_z:g}, {walk:g}, 'none'), T0 + step.start + step.duration - {tail(hold) + walk:g}); }}")
    return f"[{js(name)}, {{ step: {frame_dx:g}, hold: {hold:g} }}]"


def pet_plan(name, facts, t0, t1):
    """Các lúc đo (acting_check `check_laptop76`): đang ngồi trên bàn phím (giữa lúc ngồi, cuối bước)."""
    r = lambda a: round(a, 2)
    hold = float(facts.get('hold', HOLD))
    sat0 = t1 - CLOSE - min(max(hold, HOLD_MIN), HOLD_MAX)
    return {**{k: facts.get(k) for k in ('box', 'top', 'x', 'z', 'width', 'keys', 'facing')}, 'sat': [r(sat0 + 0.3), r((sat0 + t1) / 2), r(t1 - 0.05)]}
