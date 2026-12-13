"""Wave 75 — a pet jumps onto a piece of furniture and back down (`runtime/pet/perch75.js`).

    ["jumpOnto", "sofa"]        a pet on the floor in front of the box "sofa" (a box of set.boxes) trots up to it if needed, crouches and leaps
                                onto its top — it lands just behind the front edge of the top, above where it stood (kept inside the box's width)
    "jumpDown"                  a pet on a box leaps down to the floor just in front of it
    ["jumpDown", "left"]        … landing a little to the left / right of the screen

The rig only runs, crouches and leaps in its own frame; the 3D set lifts it to the top of the box (`set.lift`) and moves it in depth (`set.depth`)
while it is in the air — timed from the END of the step (`PERCH75.TAIL` in the rig), so a pet that first stands up or turns round still matches.
After `jumpOnto` the pet counts as standing on that box ("on") for the steps that follow (a person strokes it there without kneeling)."""
from .util import fail, js
from .schema import CAT_SPECIES

PETS = ('jumpOnto', 'jumpDown')
PET_ASK = {'jumpOnto': 'Does the animal leap up onto the furniture and land standing on its top?',
           'jumpDown': 'Does the animal leap down from the furniture and land standing on the floor in front of it?'}
# Nhịp của rig (runtime/pet/perch75.js PERCH75): bay LEAP giây, rồi đáp LAND, khép CLOSE — TAIL = từ lúc rời đất tới hết bước.
LEAP, LAND, CLOSE = 0.5, 0.3, 0.4
TAIL = LEAP + LAND + CLOSE
# Nhảy cao được tới bấy nhiêu lần chiều cao host của con vật (mèo nhảy giỏi; chó, thỏ thấp hơn).
JUMP_MAX = {'cat': 1.6, 'dog': 1.0, 'rabbit': 0.8}
LEAP_MAX = 1.0           # cú bật đi ngang tối đa bấy nhiêu lần bề ngang host — xa hơn thì chạy lấy đà phần còn lại
EDGE = 0.3               # đáp cách mép hộp ít nhất bấy nhiêu lần bề ngang host (cả thân nằm trên mặt hộp)
FRONT_GAP = 0.45         # nhảy xuống: đáp trước mặt trước của hộp bấy nhiêu lần bề ngang host (đơn vị phòng)
ON_EDGE = 15             # đáp ngay sau mép trước của mặt hộp (đơn vị phòng): người ngồi trên cái hộp ấy (ở mặt phẳng trước nó ~40) còn với tới để vuốt
SIDE = 0.45              # nhảy xuống sang trái / phải: đi ngang bấy nhiêu lần bề ngang host


def kind_of(pet):
    species = str(pet.get('species', ''))
    return 'cat' if species in CAT_SPECIES else 'rabbit' if 'rabbit' in species else 'dog'


def _box(st, name, where, step):
    boxes = (st.stage_set or {}).get('boxes', []) if st.stage_set is not None else []
    box = next((b for b in boxes if b.get('name') == name), None)
    if box is None:
        known = ', '.join(js(b.get('name')) for b in boxes if b.get('name')) or 'none'
        fail(f'{where}: "{step}" needs a named box of set.boxes to jump onto — got {js(name)} (named boxes: {known})')
    return box, boxes.index(box)


def pet_code(st, step, where, actor):
    """["jumpOnto", "<box>"] / "jumpDown" / ["jumpDown", "left" | "right"] → JS; nâng / dời chiều sâu con vật lúc bay (dòng `perch_lines`)."""
    names = st.names
    name = step if isinstance(step, str) else step[0]
    who = names[actor]
    if not who['_pet']: fail(f'{where}: "{name}" is a pet\'s action — a pet jumps onto the furniture, not a person')
    if st.stage_set is None: fail(f'{where}: "{name}" needs a 3D set with boxes ("set": {{ "preset": "living-room" }} …)')
    args = [] if isinstance(step, str) else list(step[1:])
    if actor in (st.arms or {}).values(): fail(f'{where}: "{actor}" is in someone\'s arms — "putDown" first')
    if who.get('_cage') or (who.get('inCage') and '_cage' not in who): fail(f'{where}: "{actor}" is in a cage — take it out first')
    host_w, unit, drop = float(who['_host_width']), float(who['_unit']), float(who.get('_drop', 0))
    x_now, z_now = float(who['x']) + drop, float(who.get('z', -300))
    who.setdefault('_z0', z_now); who.setdefault('_on0', who.get('on'))
    lines = st.__dict__.setdefault('perch_lines', [])
    counts = st.__dict__.setdefault('perch_count', {})
    nth = counts.get((actor, name), 0); counts[(actor, name)] = nth + 1
    find = f"talk.turns.filter((turn) => turn.rig === {actor}).flatMap((turn) => turn.steps).filter((step) => step.name === {js(name)})[{nth}]"
    if name == 'jumpOnto':
        if len(args) != 1 or not isinstance(args[0], str): fail(f'{where}: "jumpOnto" takes ["jumpOnto", "<box name>"] — got {js(step)}')
        if who.get('on'): fail(f'{where}: "{actor}" is already on "{who["on"]}" — "jumpDown" first')
        box, index = _box(st, args[0], where, name)
        x0, x1, front, depth = float(box['x']), float(box['x']) + float(box['width']), float(box['z']), float(box['depth'])
        top = float(box.get('y', 0)) + float(box['height'])
        kind = kind_of(who)
        if top > JUMP_MAX[kind] * float(who['_host_height']):
            fail(f'{where}: "{box["name"]}" is {top:g} high — too high for a {kind} this size to jump (at most {JUMP_MAX[kind]:g} × its height, {JUMP_MAX[kind] * float(who["_host_height"]):.0f}); use a lower box or a bigger "height" for "{actor}"')
        if z_now < front - depth + 1: fail(f'{where}: "{actor}" stands behind "{box["name"]}" (z {z_now:g}, the box goes from z {front:g} back to {front - depth:g}) — it jumps on from the front: give it a z in front of the box')
        if front - depth < z_now < front and x0 < x_now < x1: fail(f'{where}: "{actor}" stands inside the box "{box["name"]}" — give it a z in front of the box (more than {front:g})')
        margin = min(EDGE * host_w, (x1 - x0) / 2)
        land_x = min(max(x_now, x0 + margin), x1 - margin)
        dx = land_x - x_now
        reach = LEAP_MAX * host_w
        run = 0.0 if abs(dx) <= reach else dx - (reach if dx > 0 else -reach)
        leap = dx - run
        land_z = front - min(depth / 2, ON_EDGE)
        lift_to, lift_ease, out = f"box{index + 1}.top", "'sine.out'", 'onto'
        lift_from = '0'
        who['on'] = box['name']
    else:
        if len(args) > 1 or (args and args[0] not in ('left', 'right')): fail(f'{where}: "jumpDown" takes "jumpDown" or ["jumpDown", "left" | "right"] — got {js(step)}')
        if not who.get('on'): fail(f'{where}: "{actor}" is on the floor — nothing to jump down from ("jumpOnto" a box first, or start it with "on")')
        box, index = _box(st, who['on'], where, name)
        x0, x1, front = float(box['x']), float(box['x']) + float(box['width']), float(box['z'])
        side = {'left': -1, 'right': 1}.get(args[0] if args else None, 0)
        dx = side * SIDE * host_w
        run, leap = 0.0, dx
        land_x, land_z = x_now + dx, front + FRONT_GAP * host_w
        top = float(box.get('y', 0)) + float(box['height'])
        lift_to, lift_ease, out = '0', "'sine.in'", 'down from'
        lift_from = f"box{index + 1}.top"
        who['on'] = None
    # Chỗ mới cho các lượt sau (như `walk`: x tính cả phần `_drop`), chiều sâu, mặt phẳng.
    who['x'] = land_x - drop
    who['z'] = land_z; who['_plane'] = land_z
    who.setdefault('_perch75', []).append({'name': name, 'box': box['name'], 'top': top, 'to': top if name == 'jumpOnto' else 0.0})
    # Lúc bay = TAIL giây trước khi bước xong; chiều sâu dời CÙNG lúc bay, cùng nhịp với độ cao (lúc nhún / quay đầu / chạy đà nó đứng ở mặt phẳng cũ —
    # dời z khi chân chưa rời đất là trượt trên hình).
    depth_from, depth_for, depth_ease = f'step.start + step.duration - {TAIL:g}', f'{LEAP:g}', lift_ease
    # Lúc dựng, mỗi bước nhảy đặt NGAY độ cao mới (`perch` → `set.elevate`) cho các bước sau; dựng xong thì trả về độ cao lúc đầu, các tween
    # (`from` rõ ràng) lo phần chiếu.
    if not who.get('_perch_reset'):
        who['_perch_reset'] = True
        lines.append(f"    set.elevate({actor}, {lift_from});          // {actor}: back to where it starts — the jumps below lift it while they play")
    lines.append(f"    {{ const step = {find};          // {actor} jumps {out} {box['name']}\n"
                 f"      if (step) {{ tl.add(set.lift({actor}, {lift_to}, {LEAP:g}, {lift_ease}, {{ from: {lift_from} }}), T0 + step.start + step.duration - {TAIL:g}); "
                 f"tl.add(set.depth({actor}, {land_z:g}, Math.max(0.05, {depth_for}), {depth_ease}), T0 + {depth_from}); }} }}")
    to_frame = lambda v: round(v / unit, 1)
    opts = ''.join(f'{k}: {to_frame(v):g}, ' for k, v in (('run', run), ('leap', leap)) if abs(v) > 1e-6)
    return f"[{js(name)}, {{ {opts}perch: () => set.elevate({actor}, {lift_to}) }}]"


def pet_plan(name, facts, t0, t1):
    """Các lúc đo (acting_check `check_perch75`): giữa cú bay (rời đất), sau khi đáp (đứng trên mặt hộp / sàn)."""
    r = lambda a: round(a, 2)
    leap0 = t1 - TAIL
    return {'name': name, 'box': facts.get('box'), 'top': facts.get('top'), 'to': facts.get('to'),
            'air': [r(leap0 + LEAP * 0.5)], 'landed': [r(leap0 + LEAP + LAND + 0.1), r(t1 - 0.05)], 'before': [r(max(t0, leap0 - 0.35))]}
