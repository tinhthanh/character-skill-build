"""Wave 119 — a teddy bear changes hands (the object a story is about is SEEN: "Có phải con gấu nâu này không bé?" with no bear anywhere).

    ["giveTeddy", "@be"]          hand a teddy bear over with both hands — the giver HOLDS it in view (added for you when they hold nothing: they
                                  have found it) and HOLDS IT UP to show it while they ask ("shows": true, wave 124 — "shows": false keeps it down), the other person takes it with both hands in the same turn (added
                                  for you, like "handOverBag" / "takeBag", which these two steps become) and keeps holding it.
                                  ["takeTeddy", "@chu"] is the receiver's part, for a "together" turn.

The bear is the hand item `teddy` (runtime/parts.js `teddy119`: `data-bag`, so it passes hand to hand without a jump — the pair check of
handOverBag ("both hold the bag", "the bag passes hand to hand") covers it). A character line can just hold one: "bé (girl, cầm gấu bông)"."""
from .util import fail, js

TEDDY = {'giveTeddy': 'handOverBag', 'takeTeddy': 'takeBag'}


def rewrite(scene):
    """["giveTeddy", "@x"] → ["handOverBag", "@x"], ["takeTeddy", "@x"] → ["takeBag", "@x"]; người đưa CẦM gấu (hiện), người nhận có một con
    đang cất (nhận vào đó) — nếu họ chưa cầm gì. Chạy sau khi mở combo (tools/scenelib/load.py), như tet89."""
    script, cast = scene.get('script'), scene.get('characters')
    if not isinstance(script, list) or not isinstance(cast, list): return
    people = {c.get('name'): c for c in cast if isinstance(c, dict) and not c.get('species')}
    givers, takers = set(), set()
    for index, entry in enumerate(script):
        group = entry['together'] if isinstance(entry, dict) and isinstance(entry.get('together'), list) else [entry]
        for turn in group:
            steps = turn.get('do') if isinstance(turn, dict) and isinstance(turn.get('do'), list) else []
            for n, step in enumerate(steps):
                name = step if isinstance(step, str) else step[0] if isinstance(step, list) and step else None
                if name not in TEDDY: continue
                if not (isinstance(step, list) and len(step) == 2 and isinstance(step[1], str) and step[1].startswith('@') and step[1][1:] in people and step[1][1:] != turn.get('who')):
                    fail(f'script[{index}]: "{name}" needs the other person: ["{name}", "@<person name>"] — got {js(step)}')
                if turn.get('who') not in people: fail(f'script[{index}]: "{name}" is done by a person — "{turn.get("who")}" is not one')
                steps[n] = [TEDDY[name], step[1]]
                giver, taker = (turn['who'], step[1][1:]) if name == 'giveTeddy' else (step[1][1:], turn['who'])
                givers.add(giver); takers.add(taker)
    for name in givers:
        who = people[name]
        if 'holds' not in who: who['holds'] = 'teddy'
        elif who.get('holds') != 'teddy' or who.get('holdsHidden'): fail(f'character "{name}": "giveTeddy" hands over a teddy bear held in view — "{name}" already holds {js(who["holds"])}' + (' (put away)' if who.get('holdsHidden') else ''))
        who.setdefault('shows', True)          # đợt 124: người tìm được con gấu GIƠ nó lên khoe trong lúc hỏi — không để thõng ngang hông
    for name in takers:
        who = people[name]
        if name in givers: fail(f'character "{name}": gives a teddy bear and receives one in the same scene — one bear goes one way')
        if 'holds' not in who: who['holds'], who['holdsHidden'] = 'teddy', True
        elif who.get('holds') != 'teddy' or not who.get('holdsHidden'): fail(f'character "{name}": "takeTeddy" receives a teddy bear with both hands — "{name}" already holds {js(who["holds"])}')
