# Changelog

## Unreleased

**One light page to review every character and every action: `tools/actions.html`.** Open it under
`python3 tools/serve.py` (`/tools/actions.html[?nv=<id>]`). The old page drew every row at once: six live characters per row,
each with its own timeline, for 330 rows. On a laptop that froze the whole machine.
- **The player (default).** The left side is a text list of the character's actions, with no drawing. The right side is ONE
  stage that plays the selected action in a loop, with pause, a time slider and 0.5× / 0.25× speed. ↑ / ↓ moves to the next action
  and space pauses. Only one character moves at a time. The URL hash keeps the selected action (`#wave`).
  - The first list item, "rest · close-ups", shows rest, torso and face close-ups and two turns for a person, or rest and face for
    a pet, with `configs/<id>.json` applied (`&config=0` to skip it).
- The top bar has:
  - a character picker, grouped people / pets, with each one's action count;
  - the 3/4 stance;
  - group chips: face & marks, with a pet, with a person, combos, moving;
  - a search box. It matches the label, the action names and the Vietnamese script words ("vuốt ve", "nghe tim", with or
    without accents). The words come from `tools/action-words.json`, which `tools/action_words.py` generates from the tables of
    `tools/script.py`. A combo's "about" shows as a tooltip.
- **The grid sheet** (`&grid=1`, "grid sheet (heavy)" in the bar) is the old one-row-per-action view. It is still drawn lazily,
  with ▶ on each row to play it large. `tools/actions.sh` captures it (`eager=1`). Two old bugs are fixed:
  - after a search, the visible rows lost `display:flex`, so their cells stacked up;
  - rows shown again by a search were never drawn.
- `?view=cast&eager=1` shows every character at rest, the source of `docs/characters.png` (`tools/gallery.sh`).
- The studio has a "Xem động tác" link to the page of the character being edited.

The old pages are removed:
- `tools/sheet.html` + `tools/shot.sh`, a pose sheet of about 30 hand-picked actions. Use `sh tools/actions.sh <id> --only rest`
  (`--no-config` for the bare definition), or drop `--only` for every action.
- `tools/gallery.html`. `tools/gallery.sh` now captures the overview (`actions.html?view=cast&eager=1`).

`tools/check.html` (unit `cong-cu-soat-bang`) now checks the new page:
- the rest row of a person and of a dog shows the expected panels;
- two named rows draw without error;
- the player opens the action named in the URL hash and draws only its one stage;
- the overview shows every character;
- the Vietnamese words of `listen` and `stroke` are present.

CI: `tools/ci/hub.py` (`actionwords`) checks that `tools/action-words.json` is up to date. README, SKILL.md and
references/slots.md now point at `actions.sh` / `actions.html`.
**acting_check measures a chew beat only from an opening it saw** (wave 176). In the clinic demo of wave 174 (vertical: a vet, a
nurse, a man and his rabbit on the exam table), the rabbit chews the pill at `CHEW_BEAT` 0.45 s: its jaw opens at 29.05, 29.50 and
29.95 s. acting_check samples the chew every 0.1 s starting at 29.24 s, in the middle of the first opening. It stamped that beat as
opening at 29.24, so the gap to the next one read 0.30 s and "chews visibly" failed (at least 0.35 wanted). `tools/acting_check.py`
`check_gape` now waits for the jaw to shut before counting beats when the series starts with the jaw already open. It still wants
2 whole beats, each at least 0.35 s. CI: `tools/ci/w176.py` (`chewbeat176`):
- `clinic176`: the demo's row passes.
- `series176`: on made-up series, a 0.45 s chew that starts mid-opening passes, a real 0.3 s chew still fails, and a series that
  starts shut counts its first beat.

**The thermometer readout sits above the thermometer, not over the face of the person beside the pet** (wave 175). In the clinic
demo of wave 174 (vertical: a vet, a nurse, a man and his rabbit on the exam table), the nurse holds the thermometer up at eye level,
0.6 head widths from her face toward the rabbit. The card with the reading was placed 118 frame units further out past her hand, so
as not to cover her own face, which put "38.5°C" right over the face of the vet on the other side of the rabbit.
`runtime/rig-svg.js` `_drawReadout` now places a card held in a hand right above the hand (`READOUT_ABOVE175`), moved
`READOUT_IN175` back toward the holder's face, and its tip at least `READOUT_HEAD175` above the top of the holder's head. So it
hangs over the head: it neither covers the holder's own face (the `takeTemp` unit of `tools/check.html`) nor the face of someone
standing at the same height. CI: `tools/ci/w175.py` (`readout175`): through the reading, the card never overlaps
the vet's head, and it stays within half a head width of the nurse's hand.

**After its temperature is taken, the pet turns to whoever works on it next** (wave 174). In a new clinic demo (vertical: a vet, a
nurse, a man and his rabbit on the exam table), "y tá → thỏ: đo nhiệt độ" turned the rabbit's tail to the nurse, so it faced the vet.
After the turn it turned back to the nurse. Two lines later, "bác sĩ → thỏ: cho uống thuốc" had the vet give the pill to the back of
its head, and acting_check "pill at the mouth" failed at 8.4 % of height from the lips. `tools/scenelib/script_turns.py`
`_step_back_after` now turns the pet to the person in the first later entry that works on it (`_next_worker174`, skipping lines of
talk). It turns back to the one who took the temperature only when nobody else works on the pet, or when the pet's own turn comes
first. CI: `tools/ci/w174.py` (`tempturn174`):
- `clinic174`: the rabbit turns to the vet, and "pill at the mouth" passes.
- `lookahead174`: `_next_worker174` skips talk, stops at the pet's own turn, and finds a worker inside a "together" group.

**A girl standing right next to the cat steps back before she strokes it** (wave 173). In a new country-yard demo (landscape,
afternoon: a granny, a girl, a dog and a cat), "bé → chó: cho ăn" walked the girl round to the front of the dog. That stopped her
47 units (0.08 × height) from the cat, though stroking wants 0.24 × height. When "bé → mèo: vuốt ve" came next, the walk up to a
pet only ever walked closer; the "too close, step back" rule covered two people and givePill only. Kneeling that close, the cat sat
in her hip and her arm folded back up over its head, so acting_check "hand on it throughout" had 4 of 13 moments with no contact.
Now `tools/scenelib/approach.py` `walk_into_reach` steps a person back to reach first when they stroke a pet on the floor from closer
than the reach less `STROKE_CLOSE173` × height. CI: `tools/ci/w173.py` (`strokeback173`):
- `yard173`: the girl steps back, and acting_check passes in full.
- `street173`: in the wave 171 street demo, the boy still walks up to the cat, with no step back.

**A treat goes to the cat's mouth, and its face shows** (wave 172). This fixes the row wave 171 left open in its street demo (night,
vertical: a grandpa, a boy and a calico cat). For "ông → mèo: cho bánh", the cat turns to the grandpa and he steps up 0.16 × height
from it. The treat was aimed at the middle of its face, so his coat hid the edge of the seated cat and his fist sat over the lower
half of its face. acting_check "meo in view" failed with 53 % of the head showing (at least 60 % wanted). Wave 165 stands a person
farther from a dog that turns to them, but left cats out: with the treat aimed at the middle of the face, standing farther only made
the arm reach across more of it (48 %).
- `runtime/set3d.js` `set.target` has a new part, 'mouth': `MOUTH_SIDE172` of the face's width toward where the pet faces, at
  `MOUTH_DOWN172` of its height.
- `tools/scenelib/steps.py`: giveTreat to a cat in a 3D set now aims at 'mouth'. A dog or rabbit still gets 'head'. Its face is
  side-on, so moving the fist toward the muzzle hid more of the head: 55 % and 46 % for the corgi on the exam table in `combo37` and
  `vacc41`. The `care4` check (`tools/ci/w04.py`) now expects `'mouth'` for its cat.
- `tools/scenelib/approach.py`: the wave 165 extra distance now applies to cats too. The cat's head now shows 70 %.

CI: `tools/ci/w172.py` (`treatmouth172`):
- `street172`: giveTreat aims at 'mouth', and acting_check passes in full.
- `mouth172`: the 'mouth' point is toward the side the cat faces, and lower than 'head'.

**A treat in the hand never turns into a penlight** (wave 171). The small tool in a person's hand is a number code (`gadgetL/R`: 1
the exam penlight, 2 a treat, 5 a torch…), and every drawing rounds it. Going from one tool to none, the number passes through the
codes in between. In a new street demo at night (vertical: a grandpa, a boy and a calico cat), "ông → mèo: cho bánh" took the treat
(2) away through 1.2 at 25.44 s, and for a frame the grandpa held a lit exam penlight, its glow over the cat's head. Closing back to
rest (`_khep`) tweens the code too, so the same could happen with any tool. `runtime/rig-svg.js` `apDung` now draws a code more than
`GADGET_SNAP171` from a whole number as an empty hand. The value is set aside on the raw state, not through the Proxy, which would
ask for another redraw. The real value is put back for the tweens afterwards. CI: `tools/ci/w171.py` (`gadget171`):
- through the whole giveTreat, the hand shows only the treat or nothing;
- `gadgetR = 1.2` draws no tool and still reads 1.2.

**A selfie with someone shows both people whole, side by side** (wave 170). In a new park demo (landscape, afternoon: a man, a woman
and a corgi), "chị → anh: selfie" walked the man up to 0.3 × their height from the woman, and the camera chose its own medium shot
(0.5 × the full shot). That shot cut the man at the hips: only 69 % of him was in the frame, so acting_check failed "in the shot
beside them". At 0.3 the two big chibi heads also overlapped, and the woman's head, in front, hid half his face.
- `tools/scenelib/script_turns.py` now makes a beat with a selfie taken with another person a full shot of the two (`selfie170`), the
  same way run, jump and dance are handled.
- In `tools/scenelib/approach.py` `join_selfie`, the person who joins now stands `SELFIE_GAP170` (0.45) × height away. A pet still
  stands 0.3 × height away.

CI: `tools/ci/w170.py` (`selfie170`):
- `park170`: the selfie beat is a full shot of the two, and acting_check passes in full.
- `gap170`: `join_selfie` puts a person 0.45 × height away and a pet 0.3.

**The mother makes room when the girl goes round to feed the rabbit** (wave 169). In a new living-room demo (vertical: a mother,
a girl and a rabbit), "bé → thỏ: cho ăn" (serveBowl) walked the girl round to the front of the rabbit's mouth and stopped her right
where the mother stood, so the mother's face was half hidden for the whole bowl. The generic walk up to a pet already asked a person
on the new spot to step aside, but the walk to a bowl or a carrier door (`tools/scenelib/feed50c.py` `walk_up`) did not. Now another
standing person at the same depth within `ROOM169` × height of the spot steps aside, away from the bowl or carrier. When the walker
comes from that same side, stepping aside first would leave the two standing shoulder to shoulder, so they swap places in one
"together" turn instead. CI: `tools/ci/w169.py` (`makeroom169`: the swap is in the timeline and acting_check passes in full; with
the girl standing nearest the rabbit, nobody makes room).

**The granny in front of the pharmacy counter stays in the frame while she takes the bag** (wave 168). In a new pharmacy demo
(vertical: a pharmacist, a granny and her cat), the pharmacist stands behind the counter at z −620 and the granny in front of it at
z −380. The medium shot of the bag passing was framed from where they stand in the room. Because the granny is 240 units nearer the
camera, she shows bigger and farther from the middle of the frame than that, so she was cut at the right edge (77 % showed).
- `frameOn` in runtime/set3d.js: when the subjects stand more than `DEPTH_SPLIT168` apart in depth, each one's width is brought into
  the subjects' plane before the shot is solved again. This applies only to medium and close shots of standing people.
- `tools/scenelib/approach.py` (`across_counter168`): there is no longer a "give them the same z" note for a hand reaching across a
  counter. acting_check already allows that ("across the counter"), and the pharmacy preset itself places them that way.

CI `w168` (`counterbag168`).

**A person holding a pet puts it down before a hug** (wave 167). In a new yard demo (landscape: grandpa, a boy, a dog and a cat), the
script has "ông → mèo: bế" and then "bé → ông: ôm". The boy hugged his grandpa while grandpa was still holding the cat, so the cat was
squeezed between them. Grandpa's arms, busy with the cat, could not go round the boy, and the hug failed at all 4 checked moments.
`tools/script.py` (`put_down_to_hug167`) now makes whichever of the two holds a pet put it down before a hug between two people. The
holder is tracked through "bế", passing over with "trao", putting down, and putting in a cage. CI `w167` (`hugdown167`).

**A person kneeling by a pet on the floor keeps the full shot as their medium shot** (wave 166). In the reception demo, the man kneels
to stroke the corgi and the receptionist kneels to give it a treat. A medium shot that takes a pet on the floor has to reach down to the
floor. With the person kneeling, that is as tall as the full shot, and in a vertical frame the medium shot gives the people a smaller
share of the height (0.62) than the full shot does (0.8). So every medium was 128 % / 117 % as wide as the full shot. The camera
rightly kept the full shot, but acting_check counted it as a failed medium and the script told the writer to "stand them closer".
- `direct` in runtime/set3d.js (`kneelpet166`) now works like `seatpet151` for seated people. If someone in the beat kneels beside a
  pet on the floor in its second half, and no attempt cut anyone, the full shot counts as their medium shot.
- acting_check now passes that shot and gives the reason. `tools/scenelib/notes.py` no longer prints the note for it or for
  `seatpet151`.

`w164` and `w165` have no known rows left. CI `w166` (`kneelpet166`).

**The receptionist gives the corgi its treat face to face, and her hand shows** (wave 165). In the reception demo, the corgi faced
right. The receptionist walked over from her desk on the left, knelt at its tail and reached over its back. Her hand with the treat was
hidden behind its head (25 % of the hand showed).
- `tools/scenelib/approach.py` (`face165`): a person who reaches for the face of a pet on the floor from its tail end now makes the pet
  turn to them first. They also stand farther off by the reach to its head (`PILL_HEAD`, as for a pill).
- `steps.py` and `set.target(…, { facing })`: at build time the pet still has its old facing, so the hand went to its tail. The emitter
  now passes the facing the pet turns to.
- Layer order in `runtime/set3d.js`: "a person is drawn in front of a pet beside them" was only compared between neighbours of the
  sort. A third person at the same depth between them (the man, far from the dog) meant the pair was never compared, and the corgi
  was drawn over her hand. A pass after the sort now moves the pet just behind the first person beside it. This does not apply to a pet marked `over`, which is
  drawn over a seated person on purpose.

Still open in this demo: the beat of her walk over keeps the full shot (her single shot is 0.93 × the full shot). CI `w165`
(`treatface165`); `w164` lists that row as known.

**The receptionist waves to the corgi, and the camera stays on her wave** (wave 164). This is a new reception demo (vertical: a
receptionist, a man and his corgi).
- `tools/script.py`: "cô lễ tân → cún: vẫy tay" used to stop the script with 'không biết "vẫy tay"'. A move that needs no target,
  written toward someone ("vẫy tay", "chào", "gật đầu", "kêu meo"…), now becomes two steps: turn to face them, then do the move.
- `runtime/set3d.js` `direct`, the single shot of the doer: she and the corgi stand 900 units apart, so the beat shows her alone and
  cuts to the corgi halfway through for its reaction. That cut fell in the middle of her wave, and most of the wave played over the
  corgi standing still. The cut now waits for the doer's hand gesture to end (`GESTURE_TAIL164`). If less than 1.2 s is left, it does
  not cut at all.
- `tools/peek.html`: a `face` toward someone outside the current shot (host hidden) no longer warns that they are "on the other
  side".

CI `w164` (`wavepet164`).

**The vet's close shot keeps her chin in the frame** (wave 163). In the clinic demo, the vet says "Chị đừng lo, để tôi khám cho bé." in
a close shot. The cat on the exam table beside her peeked up at the bottom of the frame, and the rule that lifts a close shot for
whoever peeks up there raised the camera by 78 units. That rule checked only the close region, whose bottom is at 0.62 × the person's
height. This sits above the chin of a chibi head, so her whole line ran with her face pressed against the bottom edge and her chin and
mouth out of the frame. `frameOn` (runtime/set3d.js) now lifts or tightens a close shot only while the real bottom of the frame stays
`CHIN163` × the head's height below the subject's chin. Otherwise the shot widens or shifts as usual; here the cat is taken whole on
the table beside her. CI `w163` (`vetchin163`).

**At the clinic, the cat being examined sits on the exam table** (wave 162). In a new clinic demo (landscape: a vet, an owner and a
cat), "mèo (cat)" was written with no place, so it sat on the floor beside the exam table. The vet knelt behind the table to examine
it and the table top hid half her body. At the clinic (`exam`), a pet that gets examined or treated and has no place written now goes
onto the exam table (`TABLE_CARE162` in tools/script.py: "khám", "tiêm", "nghe tim", "cho thuốc"…). Big dogs stay on the floor, and a
place the writer gives is kept. The script also now knows some natural wordings: "[kêu meo]" / "[meo meo]", "[gâu gâu]", and "cho ăn
bánh thưởng" / "cho bánh thưởng" / "thưởng bánh". CI `w162` (`cliniccat162`).

**The man walking over to stroke the dog keeps his medium shot** (wave 161). The auto director's beat "anh + cho, medium, mid" in the
street demo covers three things: the woman making room, his 358-unit walk from her side to the dog, and the stroke. Its medium is
framed at the middle of the beat, where the action is. The check for other people cut at the edge (`others114`) ran over the whole
beat, though. While he still stood beside her she counted as cut, and no camera shift could clear her. The shot that takes everyone
whole (`with131` / `wide135`) then had to cover his whole walk. It ended at 1.74 × the full shot: three people at 15 % of the vertical
frame for almost seven seconds, with half the frame sky.

`direct` (runtime/set3d.js) now checks the edges of a `mid` beat from the middle of the beat on, like its own medium. The camera holds
the medium where the stroke happens. She walks out of the frame in about 1.2 s and he walks in. CI `w161` (midbeat161) checks that the
beat keeps its medium, under `MEDIUM_WIDE` of the full shot, and that acting_check passes in full.

**A pet steps clear of a person standing over it before its own close shot** (wave 160). In the street demo of wave 152, after
patting the woman's shoulder the man stood right where the dog was: same depth, his body over 88 % of the dog's width on screen. The
dog's own close shot does not dodge people (`avoid: []`, so the headless-person rule `headless44b` does not run either), and the
bark was framed on his headless legs and torso, the dog half behind them.

- `solo_clear160` (`tools/scenelib/approach.py`, called for pet turns): when a pet turn is made only of close-shot actions
  (`PET_CLOSE`: bark, wag, …) with no target, and a standing person who walked there (away from their starting spot) is within
  `SOLO_NEAR160` (0.2) × their height in x and `SOLO_DEPTH160` (60) in depth, the pet first walks to the nearest spot at least
  `SOLO_ROOM160` (0.45) × height from every standing person in that plane. People the script itself places beside a pet are left
  alone, and so are carried pets and pets on furniture. A first try that moved pets away from anyone within 0.45 broke five older
  scenes where a dog or cat is meant to stand by a person (pets35, pets40b, home41, home57, combo70).

CI `soloclear160` (`tools/ci/w160.py`): in the street demo the dog steps aside, no person covers more than 15 % of it at the bark, and
`acting_check` passes in full.

**The soothing stroke after a care step keeps off the pet's face** (wave 159). `_finish55` ends 18 care actions (spa, clinic,
surgery, ward, physio, X-ray) with two strokes of the far hand along the pet's back or scruff. A pet that faces the person has its
head between them and its back, so the arm lay across its face: in the spa script of wave 56, only 71 % of the poodle's head showed
as its coat sparkles after the perfume.

- `_strokeClear159` (`runtime/person/clinic55.js`): when the forearm and hand of either stroke come within the face disc (centre
  between crown and chin, radius `FACE159` 0.9 × half that distance), the hand strokes the chest instead, `CHEST159` (12) below the
  middle of the collar. A pet facing away, or a stroke that clears the face, keeps the back stroke. The head now shows 83 %.

CI `strokeface159` (`tools/ci/w159.py`): the spa script passes `acting_check` in full, the head shows at least 78 % at the perfume
moment and at least 70 % at every pet moment.

**The nurse's arms keep off the dog's face at the spa** (wave 158). In the spa script of wave 56 the poodle stands on the table facing
out at us, so its head sits between the nurse and its scruff. Two poses laid an arm across its face:

- tieBow and sprayPerfume steadied the pet with the far hand on the SCRUFF, so the whole arm lay across its muzzle. At the bow moment only
  65 % of its head showed (59 % in one run of wave 157; at least 60 % needed). `_steady158` (`runtime/person/spa56.js`) rests that hand on
  the chest instead, `STEADY158` (12) below the middle of the collar (`neck56`); without a pet the old scruff point stays. The head now
  shows 85 %.
- sprayPerfume pointed the bottle sideways at the back from a hand's width off, so the spraying arm crossed the dog's face on all three
  puffs. The bottle is now held above the back, nozzle down (`armDown` and `gadgetTurn`, like tieBow): the arm passes over the head and
  the mist falls onto the coat.

CI `spaface158` (`tools/ci/w158.py`) builds the text script: at every puff the spraying wrist is above the dog's eyes (before: below them
on all 18 puff frames), the head shows at least 75 % at the bow moment, and `acting_check` passes in full.

**Bare arms have an outline** (wave 157). In the street demo of wave 152, the man holds out a hand for the dog to lick, and his arm
looked see-through. The arm reaches out on the side away from the light, where the body shading tints the figure with the cool shadow
colour (52,82,140 at 34 %). His skin turned a grey lilac (184,170,170), as light as the floor tiles, and bare skin had no outline (only
clothes had one).

- `runtime/rig-svg.js` `_Vtay`: bare arms are outlined too, the way long sleeves already are (`_armBody` draws an outline-only copy
  under the arm and erases it at the shoulder cap, where the arm lies on the shirt). The two faults the old note warned about came from
  putting the filter straight on the arm group, which this does not do.
- `SHORT_CAP157` (`runtime/person/shared.js`): in a short-sleeved top, the erased shoulder area is 1.6 × the sleeve length
  (24 × `daiTayAo` × `daiCanhTay`), so its solid part reaches past the hem. Before, the inner edge of the sleeve, lying on the shirt,
  kept a black line, as if the sleeve were stuck on.
- The bare-arm outline is thinner than the clothes' outline (`BARE_EDGE157` 0.35). At full width it covered more of the pets under
  the hands: the dog's head under both arms as the nurse sprays it (spa56) went from 67 to 59 % (at least 60 % needed), and the cat in
  the tub (bath42f) from 72 to 68 % (at least 70 % needed). At 0.35 they are 63 % and 71 %. The copy of the hand drawn over a pet keeps
  its outline: without one, its edge differs from the real hand's and `acting_check` counted only 59 % of the hand as shown (groom50c).

Tried and dropped: shading the dark side with `mix-blend-mode: multiply`. The arm only went from (184,170,170) to (183,165,156), still
the grey of the floor.

CI `w157` (barearm157): the street demo. In the page, both of the man's bare arms have their outline copy and the solid part of the
shoulder area reaches the sleeve hem. `acting_check` passes in full.

**A pet licking a person's hand gets a two-shot of them both** (wave 156). The lick had the pet's own close shot. The person kneeling
right beside it to hold out a hand was cut in half at the edge: the boy 32 % at the right edge in the park of wave 154, the man 41 % at
the left edge in the street of wave 152. A medium or close shot of the two cut the pet and left a piece of the boy's head at the edge.

- `tools/scenelib/emit.py`: in a vertical frame, a lick of a person's hand (not the cheek of the person carrying the pet) gets
  `{ "on": [pet, person], "size": "full", "pair": true }`. A landscape frame keeps the pet's close shot: it is wide enough not
  to cut the person, and a full two-shot there leaves the dog 17 % of the width (pets35, living40).
- New view key `"pair": true`: the shot is measured across the turn, and `frameOn` gets `pair156`, which skips the lamp and furniture
  steps. On the street those steps moved the camera and backed it up ×1.6 to take the lamp post whole: the man and the dog filled 64 %
  of the frame width, off to the left, and the dog was 36 % wide. Now it is 43 %, centred.
- `acting_check` `two_shot156` / `LICK_TWO156`: when the licked person is whole in the frame, the pet must be at least 38 % of the
  frame width (not 45 %) and the tongue at least 5.5 % of its height (not 7.5 %). The lick reads in the two-shot because the held-out
  hand and the person are in it too.

CI `w156` (pairlick156): the park and street demos pass `acting_check` in full, and the lick turn has the two-shot. Still open: on the
street, the base of the lamp post peeks in at the right edge of the two-shot (`acting_check` passes it), and the man's held-out arm
looks see-through over his shirt.

**The action review page opens in a browser again.** `tools/actions.html` drew every row (≈ 330 rows × 6 cells for a person, each a
`sequence()` timeline) in one blocking pass and kept every timeline alive: a person's sheet hung the tab for minutes and then crashed it
(a corgi's sheet alone held 319 MB of JS heap; now 10 MB). Opened by hand, it now draws only the rows near the screen, the one in the
middle first, a cell at a time, and frees each timeline once its cell is drawn. A bar on top picks the character, the 3/4 stance, and
filters actions by name. `tools/actions.sh` asks for `eager=1` (every row, then DONE / ERROR, as before); its wait went from 120 s to
1200 s, because a whole person sheet takes about 8 minutes to draw (`--only` stays quick).

**The dog licks the boy's hand from the open side** (wave 155). In the wave 154 park demo the corgi walked up to lick the boy's hand
and stopped between the two children: the boy kneeling, the girl standing right behind it. `run_goal145` only goes round when the far
side is quite empty, and here the girl was within range of both sides. `lick_run154` (tools/scenelib/approach.py) now stops the pet on
the side with more room, when it has at least `LICK_ROOM155` × the person's height more.

Licking from the far side showed two build-time bugs. Both read where the boy stood at the start of the scene, before he stepped right
to high-five the girl:

- **The dog faced away.** `conversation` (runtime/index.js) now gives `lick` an anchor for the person, as `face`, `stroke` and the pair
  actions already had. Without it the corgi turned away from the boy and licked the air.
- **The hand went out behind the tail.** `set.target(…, 'tongue')` (runtime/set3d.js) now takes the side of the person holding out a
  hand from where they stand now (`facts`), not from their placement.

CI `w155` (lickside155) runs the demo: the corgi must stand on the boy's far side, away from the girl, and the lick rows must pass.
Still open: the close shot of the lick cuts the boy at the edge. A two-shot of the corgi and the boy reads well, but then the corgi is
41 % of the frame width (at least 45 %) and the tongue 6 % of the height (at least 7.5 %).

**A girl hugs the dog, and the dog licks a boy's hand across the park** (wave 154). New park demo, vertical: a boy, a girl and a
corgi. It played fetch, a high five, "chó → bé trai: liếm tay" and "bé gái → chó: ôm". Three fixes:

- **Hugging a pet.** tools/script.py rejected "ôm" a pet: '"hug" needs the other person'. Hugging a pet now picks it up into the arms
  (`carry`). A big dog that cannot be carried gets a kneel and a stroke instead (`stroke`).
- **Drawing restored with the state.** In `conversation` (runtime/index.js), `restore` put a character's state back to the start of the
  scene, but not its drawing. The trial build of the girl's chain ended with her carrying the corgi, so its SVG stayed in her arms.
  When the lick on the turn before was built, the corgi thought it was carried (`isCarried()`). It stretched its neck up to lick a
  "cheek" in the middle of the lawn. `restore` now redraws the rig (`apDung`).
- **Walking over to lick.** Once the drawing was fixed, the boy's hand turned out to be 23 % of his height from the muzzle: nobody
  moved for the lick. `lick_run154` (tools/scenelib/approach.py) handles a pet licking the hand of someone more than `LICK_NEAR154`
  (0.45) × their height away. The pet first walks over beside them, to the same spot as "chạy tới" (`run_goal145`).

CI `w154` (pethug154) has two parts:

- The demo: the lick rows pass, and the composition carries the corgi and walks it to the boy. Still open: the close shot of the lick
  cuts the boy at the left edge.
- Words: "ôm" a cat gives `carry`, and "ôm" a golden gives `stroke`.

**Adults' knees touch the floor when they kneel** (wave 153). In the wave 152 street demo, the man kneels to hold out his hand to the
dog. acting_check failed "anh kneels to hold out a hand — knees on the floor": his knee was 7 % of his height above the pavement.
`KNEEL_SHIN` (runtime/person/shared.js) goes from 0.55 to 0.8. A kneeling shin points at the viewer, so it is drawn this much shorter,
and the hips come down by the same amount. The deeper kneel showed two more problems, now fixed:

- **High five from a seated person.** `highFive` (runtime/person/pairs.js) gives a seated person (a mum on the sofa) a sitting pose.
  Before, she was reckoned as standing, so `lowFor` made her kneel down off the sofa.
- **Looking back at someone who kneels to pat you.** When an adult kneels to pat a little girl's shoulder (exam38), her look back went
  to where his head would be if he were standing, so she craned up 48°. Three changes fix this:
  - `patShoulder`'s pose is now worked out by `_patPlan`.
  - `rig.patLow(other, at)` tells how far he goes down. It uses the drop from his own build of the step when there is one.
  - The partner's look uses `set.target(…, { patLow: true })` (tools/scenelib/emit.py) and aims at his lowered head.
- **High five from a kneeling adult.** A kneeling adult's shoulder now drops to about the height where the hands meet, so with a child
  standing a little away, her straight arm still fell short (the mother and her son: palms 4.2 % apart). `highFive` now leans her body
  toward the child, up to `FIVE_LEAN153` = 18°, until the hand reaches.
- **Giving a treat while kneeling.** `giveTreat` no longer nods the head down when the person kneels (runtime/person/care.js). Her long
  hair fell over the ear of the cat sitting beside her (meal68: only 57 % of the cat's head showed).

CI `w153` (kneel153) runs the street demo and exam38. In the street demo the kneel row must pass; the close shot of the dog licking his
hand still cuts him at the left edge. In exam38 the girl's look back must pass.

**The woman looks back at the man who pats her on the shoulder** (wave 152). A new street demo (vertical: a man, a woman and her golden)
failed acting_check: "chi looks back (patShoulder) — ray from the face misses the target by at most 86 % of the face height". Her head
turned left, while he stood on her right.
- `tools/scenelib/emit.py`: the partner of a pat on the shoulder looks at the one patting (`['lookAt', set.target(chi, anh, 'head'), …]`).
  `conversation` builds each person's steps on their own, so when her look was built his rig was still where it stood at the start
  (`s.x` 0). He had since walked 405 units over to the dog and back beside her. `set.target` now gets `{ at }`, where he stands at this
  turn, like the other targets in `tools/scenelib/steps.py`.
- CI `w38` (`pairs38c`) compares its composition strings with the new `{ at }` taken out.
- CI `tools/ci/w152.py` (`lookback152`): the look-back row of the street demo passes, and her look carries the `at`. Still open: the close
  shot of the dog licking the kneeling man's hand cuts him at the left edge, and an adult's knees are 5–7 % off the floor when kneeling.

**The cat runs up to the mum on the sofa and she strokes it** (wave 151). In wave 150's living-room demo, acting_check failed "medium shot
of me, meo at 20.38 s not kept as the full shot — the medium one was 96 % as wide".
- `tools/scenelib/approach.py` `clear_run151`: for "mèo → mẹ: chạy tới", the boy stood at his mum's knees, right where the cat stops. The
  cat ended up between his feet, and he only made room afterwards, for the stroke. A standing person where a pet is about to stop by
  someone seated now makes room before the run (`clear146`).
- `tools/scenelib/moments.py` `run_goal145`: the stop spot, now shared. A pet no longer goes round a seated person, because the other side
  is the seat itself.
- `runtime/set3d.js` `direct`: with a seated person and a pet on the floor, every medium shot runs from the head down to the floor. That is
  as tall as the full shot (93–97 %), with nothing cut. The full shot is kept and logged as `seatpet151`, and `tools/acting_check.py`
  accepts it (like `furniture95` and `others131`).
- CI `tools/ci/w151.py` (`sofacat151`): every acting_check row of the living-room demo passes, the boy makes room before the cat runs
  up, and the mum-and-cat beat is `seatpet151`.

**The boy whispers to his mum on the sofa, then high-fives her** (wave 150). A new living-room demo (mum on the sofa, the boy, the cat)
failed acting_check: "be whisper me — mouth 15.1 % from me's head" and "be highFive me — palms 4.6 %". The mum also stood up from the
sofa to listen.
- `tools/scenelib/approach.py` `walk_into_reach`: the boy stood right in front of his seated mum, close along x but 240 units nearer the
  camera. He never walked, so he never changed plane, and he whispered into the air in front of her. For a pair action with someone in
  another plane, a person who is already close now still walks (to the right distance, at least `MIN_STEP150`) and changes plane during
  that walk.
- `SEATED_FRONT137` 50 → 8: the walker stood 50 units in front of the seated person's plane. In a close shot that depth made him 11 %
  bigger and shifted him sideways (only 2 % at build time), so the mouth missed the ear by 6.6 %. At 8 he is still in front of the box face.
- `runtime/person/pairs.js` `_whisperPlan`: a seated listener (or talker) stays seated, with no standing up and no extra crouch, like
  the hug in wave 149.
- CI `w143` and `w144` look for the boy's new depth (−800, was −758) instead of a fixed string. `w143` puts him back at −758, so that
  its furniture step of `core143` is still tested: standing 8 units in front of the bench, the medium shot no longer needs to grow for it.
- CI `tools/ci/w150.py` (`sofawhisper150`): the demo passes every row but one (the medium shot of the mum and the cat), and the mum's
  `seat` stays at 1 throughout.

**The grandpa on the stone bench hugs the girl sitting down** (wave 149). In wave 145's park demo, "bé → ông: ôm" made the grandpa stand
up in the middle of the bench (legs through the seat) and sit back down after.
- `runtime/person/pairs.js` `hug`: the hug worked out both bodies standing (`seat: 0`) and put the seated person on his feet. A seated
  person (on a chair or bench, not kneeling) now hugs in his seated pose and does not step; the standing one takes the whole step.
- `tools/scenelib/approach.py` `walk_into_reach` (wave 137): the walk into another person's plane for a pair action now also sets the new
  depth while the steps are built (`perch148`, as wave 148 did for `come141`). In wave 135's yard demo, the girl hugging her granny on the
  bamboo bed was otherwise built at her old depth, and her hand fell 1.1 % outside the granny's body.
- CI `tools/ci/w149.py` (`benchhug149`): every acting_check row of the park demo passes, and the grandpa's `seat` stays at 1 through the
  whole scene.

**The girl high-fives and hugs her grandpa on the stone bench** (wave 148). In wave 145's park demo, acting_check failed these rows:
"ong highFive be — palms 10.2 %, hands below the shoulders" and "be hug ong — be's L hand 6.7 % outside ong's body".
- Cause: the two-person actions measure both bodies on screen while the steps are built. The girl walks over into the plane in front of
  the bench (wave 141), but that depth change is a tween that plays later. At build time she still stood nearer the camera (16 % bigger),
  so the two hands aimed at two different points.
- `runtime/set3d.js` `set.atDepth(rig, z)`: sets the depth at once, like `set.elevate`. `set.atDepth(rig)` puts back the starting depth.
- `runtime/person/stance.js` `walk(steps, distance, { perch })`: `perch` is called each time the walk is built.
- `tools/scenelib/approach.py` `come141`: for a two-person action (not a stroke), the walk over sets the new depth for the steps built
  after it. The depth is put back once the scene is built, and the tween plays the change.
- CI `tools/ci/w148.py` (`benchpair148`): every acting_check row of the park demo passes.

**The corgi's tug of war is shot close without cutting the grandpa** (wave 147). In wave 145's park demo, the tug of war's close shot
failed acting_check: "bench cut by the right edge (53 % shown)", "people inside the frame — ong 48 % (right edge)".
- `tools/scenelib/moments.py`: "chó → bé: chạy tới" stopped the corgi on the side it came from, between the girl and her grandpa on the
  bench just behind her. Avoiding him in the close shot only pushed the frame so that he lost his head. Now a pet running up to someone
  goes round to the other side when the near side has another person close by (`SIDE_CROWD147`, 1.0 × that one's height) and the other
  side is free.
- CI `tools/ci/w147.py` (`tugside147`): the park demo — the corgi walks to the girl's far side, and nobody and no furniture is cut in the
  tug of war's shot.

**The grandpa on the stone bench strokes the corgi that came over to him** (wave 146). In wave 145's park demo, "ông → chó: vuốt ve"
failed acting_check: "cho in view — 55 % of cho shows, head 12 %", "the hand rests on ong's own thigh / knee", "hand reaches — 8.2 %".
- `tools/scenelib/approach.py` `clear146`: the corgi came over to the seated grandpa where the girl was standing (she had just hugged him)
  and stopped behind her legs. A person standing where a pet is about to stop beside someone seated now steps aside first, away from the
  seated person (`CLEAR146`, 0.45 × height).
- A floor pet now stops 0.18 × the seated person's height from them (was 0.22). The corgi's head was just under the grandpa's knee, and
  his hand stopped on his own knee.
- CI `tools/ci/w146.py` `seatstroke146`: every row of the grandpa's stroke passes. Earlier CI cases with seated people stroking pets
  (waves 29–32, 42, 43, 46, 74, 76, 78, 135) still pass.

**A dog runs up to the girl and plays tug of war with her** (wave 145). This park script (horizontal: grandpa on the stone bench, the girl,
the corgi) did not build. Once it did, the tug-of-war rope was never drawn.
- `tools/scenelib/moments.py`: "chó → bé: chạy tới" used to fail with '"run" is a person's action'. For a pet, ["run", "@name"] now
  becomes its own `walk` up beside that one (`PET_RUN_GAP145`; a long walk is a trot).
- `tools/script.py`: "bé → chó: kéo co" used to fail with '"tugOfWar" is a dog's action'. When a person comes first in a line whose
  action only the dog does (tug of war, leaning on a leg), the roles are swapped and the dog does it with that person.
- `tools/scenelib/timeline.py` `pet_depths`: the dog's own action with a person now puts the dog in that person's plane, the plane they
  stand in at that turn (`plane145`). The corgi had stayed behind the bench at z −868 while the girl stood at z −560, so the rope was drawn
  in 0 of 21 samples; now 21 of 21.
- CI `tools/ci/w145.py` `tug145`: the demo builds and every tug-of-war row passes. Still open: the dog's close shot for the tug cuts the
  grandpa and the bench at the right edge, and the seated grandpa's high five, hug and stroke miss.

**acting_check judges a reach in depth too** (wave 144). Wave 141's fault passed "hand reaches", because in the flat picture the mother's
hand lay over the boy's body. In fact she sat on the bench at z −808, he stood at z −380, and her hand was on her own lap.
- `tools/acting_check.py`: a new row "— within reach in depth" next to "— hand reaches". At the moment asked about, the person reaching
  and the one reached (not a pet being carried) must stand at most `DEPTH_REACH144` (150) units of depth apart, because a hand only
  reaches in its own plane.
- When one of them stands behind a counter and the other does not (`counter44b`), the limit is `COUNTER_REACH144` (320). This covers
  handing a bag of medicine across the counter, 240 units apart.
- CI `tools/ci/w144.py` `depthreach144`: the reception demo passes, and the same page with the boy's walk into the mother's plane taken
  out fails "me stroke be — within reach in depth".

**A medium shot that fails only because of furniture in use is judged as such** (wave 143). In wave 141's reception demo (vertical), the
mother on the bench pats the boy's head. acting_check said "medium shot of me, be at 27.54 s not kept as the full shot — the medium one
was 100 % as wide".
- `runtime/set3d.js` `direct`: in a vertical frame there is now a 'core143' try after 'core'. It measures head and torso at the moment of
  the action (`tight`), not over the whole beat. The whole beat includes the boy's walk over, and the poodle in the foreground grew that
  frame to 1.13 of the full shot.
- Each try records `raw` (before the nudge) and `props` (before `frameOn`'s furniture step, `props143Of`). If a try grew past the 85 %
  mark only to keep furniture in use whole, the full shot is now kept as 'furniture95'. Here that is the bench the mother sits on:
  0.64 → 0.80 → 0.86. Before, only the first medium shot was checked this way.
- CI `tools/ci/w143.py` `benchshot143`: acting_check 44/44 (old code 43/44).

**The pet's reaction insert does not cut the person stroking it** (wave 142). In wave 141's reception demo (vertical), on "bé → chó: vuốt
ve" the medium shot of the boy and the poodle was as wide as the full shot. The camera therefore showed the boy alone, then cut to the
poodle for its reaction. The boy was kneeling right beside the poodle, stroking it, so the insert showed only 34 % of his head at the left
edge (acting_check failed at 14.3 s and 17.29 s).
- `runtime/set3d.js` `direct`: when the reaction insert cuts people at the edge, it now tries the medium shot of the person and the pet
  over the insert's span. That shot is used if it cuts fewer people and is clearly different (> 15 %) from the single shot before it.
  In a vertical frame two subjects side by side are always as wide as the full shot, so it is not held to the medium-shot width
  (`ruleLog` 'pair142').
- CI `tools/ci/w142.py` `pairinsert142`: acting_check 43/44 (old code 41/44). The remaining open fault is the medium shot of the mother
  and the boy kept as the full shot, because the foreground poodle is cut by the bottom edge.

**A seated person's pat on a standing person's head lands on the head** (wave 141). In a new reception demo (vertical), the mother sits
on the bench at z −808 and the boy stands at z −380. On "mẹ → bé: xoa đầu" her hand hung on her lap, 430 units of depth behind him.
acting_check still passed it, because in 2D her hand overlapped his body.
- `tools/scenelib/approach.py` `come141`: when a seated person touches a standing person at another depth (stroke, hug, pat on the
  shoulder…), the standing person comes over. They stop `SEATED_FRONT137` in front of the box and `STROKE_SEATED141` (0.32 × height) to
  the side, changing depth during that walk (`set.depth` with `between`).
- For a pat on the head, he kneels in front of her and stands up afterwards (`tools/scenelib/script_turns.py`, 'standUp141').
- `runtime/person/presenter.js` `_reachLow`: when a seated person leans toward a person (`bend`), the arm may rise to `REACH_UP134` plus
  that lean. Before, the hand stopped 13 % of the head's height below his crown.
- `tools/script.py`: "trên ghế dài" / "trên băng ghế" now seat a person on the bench.
- CI `tools/ci/w141.py` `seatpat141`: during the pat, the boy is in front of the bench face and the mother's hand is on top of his head.
  Three framing faults in this demo are still open.

**The medium shot of the pharmacist listening to the corgi is a real medium shot** (wave 140). In wave 139's pharmacy demo, acting_check
said "medium shot of duoc_si, cho at 9.5 s not kept as the full shot — the medium one was 94 % as wide". There were two causes, and both
fixes are needed:
- `runtime/set3d.js` `importantProp`: the counter counted as furniture in use because the grandpa, and then the kneeling pharmacist, stood
  on the floor 40 units in front of it. With `front140`, a person standing or kneeling on the floor in front of a box's face no longer
  counts as using it. The medium shot can now cut the counter at the edge.
- `tools/scenelib/approach.py` (make room): the grandpa stepped aside only 0.4 × his height. That left him inside the medium shot with his
  head cut by the top edge, so the shot widened to take his head in (0.76 → 0.92 of the full shot). He now steps 0.6 × height aside.
- CI `tools/ci/w140.py` `listenshot140`: acting_check passes in full (old code: 36/37).

**A person behind a box comes out to reach a pet on the floor in front of it** (wave 139). In a pharmacy demo (horizontal), the pharmacist
stands behind the counter (z −620) and the corgi is on the floor in front of it. On "dược sĩ → chó: nghe tim" she listened from behind the
counter. acting_check: "hand on cho in view — 1 % of the hand shows", "hand rests on cho — 0 %", "hand reaches — 16.7 % of height".
- `tools/scenelib/approach.py` `come_out139`: she walks along behind the box to its end, then comes out in front to the pet. She steps
  into the pet's plane during that walk (`set.depth` with `between`, so the depth follows the walk's own x and she does not slide while
  standing).
- `tools/scenelib/script_turns.py` `_step_back_after`: afterwards she walks back behind the box the same way.
- `tools/scenelib/timeline.py`: the pet is placed in the plane where it is reached (`_reach_z139`), not in the person's last plane.
- `runtime/person/care.js` `listen`: an item held in the near hand is put down while listening.
- `runtime/set3d.js` `settleDepths`: samples 120 times a second (was 30).
- CI `tools/ci/w139.py` `comeout139`: acting_check passes except for one medium shot kept as the full shot (an open framing fault that is
  also on the old code; old code: 5 fails). She is in the corgi's plane while listening and back behind the counter by the end.

**A yawn while carrying a pet keeps the pet in the arms** (wave 138). In wave 135's country-yard demo (vertical), the girl holds the cat and
yawns ("bé: [vươn vai]"). acting_check failed: "both arms up over the head — 0 of 2 hands above the line", because her arms hold the cat.

When the person is carrying a pet (`s.om`), `yawnStretch` in `runtime/person/presenter.js` no longer raises the arms. Before, the stretch
tweens fought the carry pose, and stowing held items made no sense for a pet. Now it only yawns: the person rises, lifts the shoulders,
tips the head back, opens the mouth wide and shuts the eyes, with the pet still in both arms.

To check this, `actingProbe()` in `runtime/set3d.js` reports `cuddles` (carrying a pet) and `yawn` (how open the mouth is).
`tools/acting_check.py` then asks "yawns with the pet still in the arms" instead of "both arms up". The vision question
(`tools/scenelib/lighting.py`) accepts either.

CI `cuddleyawn138` checks that the demo now passes acting_check in full.

**A person walking over to someone at another depth for a pair action steps into their plane** (wave 137). In wave 135's country-yard
demo (vertical), the girl at z −560 walks over to hug her granny, who sits on the bamboo bed at z −808. They hugged across 250 units of
depth: the girl's arm reached into the air in front of the granny's hip ("be's L hand 1.5 % outside ba's body").

In `tools/scenelib/approach.py` (`walk_into_reach`), the walk closer only moved along x. Now, for a pair action (hug, high five, pat on the
shoulder, whisper, handing over) with a person whose plane is more than 60 units away, the walker changes depth during that same walk
(`set.depth`, over the walk's own duration). When the other person is seated on a box, like the granny on the bed, the walker stops
`SEATED_FRONT137` (50 units) in front of the box face. In the person's exact plane, the box would be drawn over the walker.

CI `plane137` checks that the demo's hug passes acting_check, and that during the hug the girl stands 0–80 units in front of her granny's
plane. The stretch while carrying the cat is still an open fault.

**A full shot backs up at most ×1.6 for minor furniture, not ×1.6 per piece** (wave 136). In wave 135's country-yard demo (vertical), the
full shot of the girl walking over to hug her granny backed up from 1157 to 1830, then 2314, then 2537. The people ended up a quarter of
the frame high, with the lower half of the frame empty floor.

In `runtime/set3d.js` (`frameOn`), a full shot may back up to take a cut piece of furniture whole: up to ×1.6 in a vertical frame, ×1.35
otherwise. But each step measured that limit from the distance the previous step had reached: first each piece, then each pass over all
of them, then the search for the place with the fewest cuts. So the limits multiplied (×2.2 here). For minor furniture (the banana tree,
the haystack), every step now measures the limit from the distance before the furniture block (`furniture136`). Important furniture
(`importantProp`: the TV, furniture in use) keeps the old steps; the living-room full shots need them to take the TV whole. The search now
counts only that important furniture as "vital" (`vip`). Before, with no limit set, it counted every piece.

The tighter full shots exposed a second fault. The search may shift a full shot sideways freely, and it checked that the subjects stay in
the frame with a flat fit. A subject nearer the camera spreads wider on screen than that fit allows: the boy in wave 78's yard demo was
cut at 80 %, and the girl in front of her granny lost part of her head. Now the search only takes a camera place where every subject,
projected at its own depth, fits in the frame (`inDepth136`). Rule `wide135` also backs its full shot up in steps, to at most ×1.32,
until everyone is whole.

CI `backup136` checks two things in the demo: through the hug the girl's head is at least 10 % of the frame height (it was 7.7–9.7 %), and
the granny is still taken in whole in the girl-and-cat shots.

**When no medium shot clears a person beside the subjects, a full shot takes everyone in** (wave 135). In a new country-yard demo
(vertical), the granny sits on the bamboo bed while her granddaughter picks up the cat and strokes it right in front of her. Both medium
shots of girl and cat cut the granny in half at the right edge ("ba 54 % (right edge)", "ba 50 %"), and the lifted cat was cut at the
bottom ("least 36 % of meo in the frame").

In `runtime/set3d.js` (`direct`, rule `others114`), no move or widening of the medium shot cleared the granny. Wave 131's medium shot of the
subjects plus the person cut (`with131`) still cut the girl's head at the edge. Now a full shot of the subjects plus the people cut is
tried next (`wide135` in the rule log). When it clears everyone, the beat becomes that full shot (`how` "others135"), and
`tools/acting_check.py` accepts it like "others131". This applies to medium beats only, so the speaker keeps their close-up.

CI `yard135` checks that the granny's head is never cut by the frame edge during the girl-and-cat shots. Two faults found in the same demo
remain open and are not covered here: the hug with the seated granny, and the stretch while carrying the cat.

**A pat on a person's head lands on the head** (wave 134). In wave 133's living-room demo the scene ends with "mẹ → bé: xoa đầu" (the
mother pats her son's head). Her hand stopped at the boy's ear, 129 px below the top of his head, and hid behind it: all one saw was an arm
round his neck. There were two causes:
- `tools/scenelib/steps.py` aimed a stroke at the middle of the face (`'head'`), as it does for a pet. The stroker stands a layer behind,
  so the hand went behind the face. A stroke on a person now aims at the top of the head (`'crown'`).
- In `runtime/person/presenter.js`, `_reachLow` stopped the upper arm at the shoulder line (95°). Chibi heads are big: the boy's crown is
  at his mother's eye level, above her shoulder. When the target is a person, the arm can now rise up to `REACH_UP134` (165°).

Now the hand rests on top of his head, with the fingers showing over his hair. CI `pat134` checks that the hand stays at the top of the
boy's head and over it through the middle of the pat.

**A bowl served later is not in the hand from the first frame** (wave 133). In a living-room demo (landscape) the mother high-fives her son
and later feeds the dog. She held the red bowl from the very first frame. The high five also failed ("hand reaches — 17.5 % of height"),
because her near hand "held" the bowl and her far hand had to reach across her body.

- runtime/index.js `conversation`: every build (the trial build of each turn, then the real one) runs a character's whole chain from the
  start, but restored only its state `s`.
- `serveBowl` puts the bowl in the hand at build time (`setItem` changes the held-item drawing in `nv`, the rest pose `NGHI`, and `holds`).
  So every later build saw the bowl from the start. Each build now restores those too (`built133`).
- runtime/rig-svg.js: the "item shown" channel of an empty hand rested at 1, so an item given at build time by a later step showed from
  frame one. An empty hand now rests at 0, and `setItem` with the item shown sets it to 1.
- Items that steps give "stowed" (`setItem(…, { shown: false })` in `rapidTest`, `walkOnLeash`, `pickUp`, the desk and shop steps) are
  now really stowed until the step shows them. Before, the empty hand's 1 leaked through.
- The rapidTest check in tools/check.html now reads the T line while the second tray is held up, not after it is put away.
- CI `bowl133` (tools/ci/w133.py).

**No step back between two jobs on the same pet** (wave 132). In wave 131's clinic demo (vertical) the vet examines the cat, steps back 86,
then walks 80 straight back to it to clean its ears. That is a wasted walk to and fro, and the step back took her out at the left edge of
the medium shot at 15.5 s.

- tools/scenelib/script_turns.py `_step_back_after`: after `examine` or `giveTreat` the person steps back to where they stood, so they do
  not hide the pet for the rest of the scene.
- When the next script entry has the same person working on the same pet, they now stay where they are. tools/scenelib/approach.py records
  the pet with the step back.
- CI `noback132` (tools/ci/w132.py).

**A person standing right beside the subjects is taken in whole, not cut in half** (wave 131). In a clinic demo (vertical) the vet examines
the cat on the table, then the owner comes over to stroke it. The medium shot of owner and cat cut the vet in half at the left edge through
the whole stroke, and acting_check failed ("bac_si 55 % (left edge)").

- runtime/set3d.js `direct`, rule `others114`: after the last nudge, a medium shot that leaves another person part-way in the frame is moved
  and widened (up to ×1.12) until they are wholly out or wholly in.
- The vet stands right at the cat she just examined. Pushing her out cuts the cat, and taking her in whole needs more than ×1.12.
- Now, when no move clears it, the shot is framed on the subjects and the people cut (`with131` in the rule log). When that is as wide as the
  full shot (≥ `MEDIUM_WIDE`), the beat becomes that full shot. Its `how` is "others131", which tools/acting_check.py accepts.
- CI `beside131` (tools/ci/w131.py).

**A skirt falls over the knees when kneeling** (wave 130). In wave 128's park demo (vertical) the girl kneels twice to stroke the corgi. Her
skirt was a short flat band sticking out sideways at the hips, like a triangle plate, with both legs bare below it.

- Kneeling, the thighs point at the viewer and are drawn at ~0.29 of their length. The waist-to-hem quad that follows them collapsed into a
  band ending just past the knees.
- runtime/rig-svg.js `_drawThighs`: kneeling, the hem goes on down the shortened shins to `KNEEL130.drop` of them and flares
  `KNEEL130.spread` past the knees. The skirt now falls over the knees almost to the floor.
- `along` now shortens the shin part as the drawing does (1 − `KNEEL_SHIN` when kneeling).
- `actingProbe()` reports `kneels`.
- CI `kneelskirt130` (tools/ci/w130.py).

**A kneeling stroke after a fetch gets its own shot** (wave 129). In wave 128's park demo (vertical), the girl throws the ball and the corgi
runs out and back. The medium shot of girl and dog widened ×2 to hold the run. Then she kneels to stroke the dog, and the camera stayed on
that wide shot: two small figures in the middle of the park through the whole stroke.

- runtime/set3d.js `direct`: a beat with the same subjects and size as the shot on screen kept that shot. A still beat (`mid`) now gets its
  own shot when its own framing is tighter than `TIGHT129` (0.7) times the held one (rule log `loose129`).
- That framing is measured by the core (head, shirt). The box of the kneeling girl's leaning torso grows through the nested rotations
  (592 px for 342 px of drawing), so her plain medium framing is as wide as her full shot.
- CI `kneel129` (tools/ci/w129.py).

**The thrown ball lands where the dog picks it up** (wave 128). In a park demo (vertical) the girl plays fetch with the corgi ("bé → chó:
chơi ném bóng"). The ball landed near the right edge of the frame and vanished. The dog stopped halfway, bent down at nothing and came back
with a ball in its mouth. When the girl's arm settled, the ball also flew backwards into her hand.

- `throwBall` drew the ball in the thrower's units (`distance` 420) and `fetch` ran the dog in its own units (260), so the two spots were
  unrelated.
- runtime/pet/play.js `fetch`: works out the spot on the floor in front of the dog's mouth where it bends to pick the ball up. A ball lies
  there (`ballF128`, drawn in the pet's root so it stays put while the dog runs) from the moment the ball lands until the dog takes it.
  `fetchSpot128()` gives that spot on screen.
- runtime/rig-svg.js `_drawBall`: thrown at a pet, the ball flies to that spot (converted into the thrower's SVG) and ends at the pet's ball
  size.
- runtime/person/pairs.js `throwBall`: the flying ball is cleared as it lands, instead of `_khep` tweening it from 1 back to 0 (which flew it
  back to the hand).
- CI `fetch128` (tools/ci/w128.py).

**A close shot of a seated person takes the head and chest** (wave 127). In wave 125's living-room demo (vertical), the close shot of the
grandmother on the sofa ("Ngày nào bà cũng cho nó ăn ba bữa mà.") was pressed against the top of her face. Her head filled the frame, her
hair went out at the left edge, and the upper half of the frame was wall.

- runtime/set3d.js `frameOn`: the bottom of a close shot was 0.62 of the person's height above their feet. A seated person is shorter while
  the head stays the same size, so 0.62 fell in the middle of the face: the region's bottom was at 259, above the chin at 211.
- For a seated person the bottom is now taken from the head: 0.45 of the head height below the chin (`CLOSE127`). Standing people are framed
  as before.
- The demo: the close shot goes from 0.28 to 0.44 of the full shot, and her whole head is in the frame; acting_check 41/41.
- CI `seatclose127`: through the grandmother's close shot her whole head is in the frame, and the shot is wider than 0.35 of the full shot.

**A skirt covers the lap when sitting turned** (wave 126). In wave 125's living-room demo (vertical), the grandmother sits on the sofa
turned three quarters, and her long skirt was a blade from the waist down to the knee ("thighs like a plank").

- Sitting turned (`sideSit`), both thighs fold level the same way. The skirt's two hem corners, one at the outer edge of each thigh, ended up
  far apart in height, so the waist-to-hem quad slanted across under the thighs.
- runtime/rig-svg.js: sitting turned, the skirt now goes from the waist along the top of the thighs to the knee and rounds over it. It falls
  to the hem (down the shins when it is longer than the thigh) and comes back under the thighs to the seat. Aprons and other poses are drawn
  as before.
- `actingProbe()` reports `skirt`: the share of points along both thighs (hip → knee) inside the skirt. In the demo it goes from 0.4 to 1;
  acting_check 41/41.
- CI `skirt126`: through the living-room demo the grandmother's skirt covers her thighs.

**A medium shot that cannot clear the TV becomes the full shot** (wave 125). In a living-room demo (vertical), the boy stands right in
front of the TV, then strokes and picks up the cat beside the sofa where his grandmother sits. The medium shot of boy and cat left 11–20 % of
the TV at the right edge for the whole beat, and acting_check failed three moments.

- `nudge` (runtime/set3d.js) tried moving and widening the medium shot. Pushing the TV out cut the boy; taking it in whole cut the sofa (in
  use) and the cat. It kept the try that freed the sofa and left the TV cut.
- New rule `furniture125`: after the last nudge, a medium shot that still cuts important furniture (the TV, furniture in use) becomes the
  full shot (nudged) when that cuts fewer. It is logged in `ruleLog`, and the shot's `how` is `"furniture125"`. Close shots (3c, close97)
  are left alone: furniture behind a close shot may be cut, as in waves 95 / 100.
- tools/acting_check.py accepts such a full shot, like `furniture95`.
- The demo: acting_check 41/41, up from 38/41; the TV is whole through both beats.
- CI `tv125`: the living-room demo passes acting_check, both boy-and-cat beats are `furniture125`, and the TV is never cut through them.

**The bear is held up to be seen** (wave 124). In wave 119's street demo (vertical), the man asks "Có phải con gấu nâu này không bé?"
with the bear hanging at his hip, half out of the shot: the thing he asks about was the last thing in the frame.

- runtime/index.js `createCharacter(…, { shows: true })` turns on channel `show124`, kept through actions like `hug123`. The holding arm
  raises the forearm and the bear hangs at shoulder height on the outer side (`RigSVG.SHOW124`). That is the side of the person who will
  receive it, because tools/scenelib/cast.py puts the item in that hand. `handOverBag` lowers it to give.
- tools/scenelib: new character key `"shows"` (true / false). It needs an item held in view, and stops with a clear message otherwise.
  teddy119.py sets it for whoever gives a teddy bear; `"shows": false` keeps the bear down.
- The demo: through the question the middle of the bear moves from 68 % of the way from chin to waist to 32 %, wholly in the frame. His
  medium shot is wider (×0.67 of the full shot) to take the bear in. acting_check 17/17.
- CI `show124`: in the street demo the bear is held up and in the frame through the man's question, acting_check passes, and `"shows": true`
  with nothing held stops.

**A teddy bear given back is hugged** (wave 123). In wave 119's street demo (vertical), the girl gets her lost bear back and says
"Dạ, con cảm ơn chú!" with the bear hanging from one hand by its raised paw at her hip, over her skirt: the way a medicine bag is carried.

- runtime/person/pairs.js `takeBag`: a received teddy bear (`data-teddy119`) is hugged. Channel `hug123` (0…1) is kept through the actions
  that follow (`KEEP`); `handOverBag` lets go of a hug before giving.
- runtime/rig-svg.js: while hugging, the holding arm brings the bear to the middle of the chest and the other arm goes across under it,
  drawn over the bear (`RigSVG.HUG123`); speech gestures give way to the hug. The bear is lifted in the hand so the hand holds it round the
  belly, and its raised paw (runtime/parts.js `data-paw123`) is hidden.
- `actingProbe()` reports `hug`. In the demo the middle of the bear moves from 60 % of the way from chin to feet to 20 %; acting_check 17/17.
- CI `hug123` (vertical and landscape): through the girl's last line she hugs the bear and it is at her chest; the man, who shows the bear
  while he asks, does not hug it.

**Hidden parts are not measured** (wave 122). In wave 119's street demo (vertical), in the girl's last line "Dạ, con cảm ơn chú!", wave 114's
rule `others114` reported the man "cut" at the frame edge ten times while nothing of him showed, and refused every camera move. In his own
line a fix had only been accepted by luck.

- A person's drawing keeps parts hidden by opacity: the hand item put away or given away (`itemL` / `itemR`, the teddy bear after the
  hand-over), seven spare hand shapes (`data-tay`), tears, sweat. getBoundingClientRect counts them all: the man's body measured 150 px
  wider than drawn, and in a medium shot 1300 px wide on a 1080 px frame, so `framing()` reported him cut by both sides.
- runtime/set3d.js: `drawnRect(el, true)` leaves hidden parts out. `framing()` uses it, and `actingProbe()` gains `core`, the drawn head +
  torso box.
- `others114` does not count a person whose loose shot box (`body`) is at the edge while nothing of their drawing is in the frame. Its
  subject counts as "whole" while their head is in the frame: a speaker's hand swung past the edge is what a medium shot is. Before, the man
  was "whole" only because the bottom edge happened to overflow most.
- The demo: all three `others114` beats are fixed (moves of 24, 48 ×0.94 and −24); acting_check 17/17.
- CI `hidden122`: in the street demo every `others114` entry is fixed, through the girl's last line nothing of the man is cut by the edge,
  and his drawn body is no wider than his shot box.

**A medium shot can be fixed for a person at its edge** (wave 121). In wave 119's street demo (vertical), after handing the teddy bear over,
the man stands right beside the girl. In his line "Không có gì, lần sau giữ kỹ nha bé." 18–21 % of her head sat at the left edge for the
whole line.

- Wave 114's rule (`others114`) saw it and searched for a camera move that clears her, but refused every one. It wanted the subject "whole",
  measured with `framing()`, and `framing()` reports the man cut by the BOTTOM edge. That is simply what a medium shot is (waist up).
- So in a medium shot no fix could ever be accepted: all three `others114` attempts in the demo said `fixed: false`.
- runtime/set3d.js: only the left, right and top edges count against the subject now. The demo's line is fixed by moving 48 and in to ×0.88;
  a 3 % sliver of the girl in his first line is fixed by moving 72.
- CI `edge121`: in the street demo, through the man's line, the girl's head is wholly out or wholly in every 0.2 s, and the rule log says
  the beat was fixed.

**A wrong character code stops at once, with the line and the code meant** (wave 120). In wave 119's street demo `mẹ (mom)` went through:
script.py printed "next: …" as if it had worked, the page threw `no character "mom"` in the browser, and acting_check fell over with
"no moments.json". `chó (dogg)` even built with exit code 0.

- tools/scenelib/people120.py reads the people codes from where the runtime registers them: rig-svg.js `NHAN_VAT`, characters.js `dungDau`,
  and every file characters/index.js imports. Adding a character file needs no second list.
- It suggests what was meant: everyday words first ("mom", "mẹ", "dad", "bà" → mother / owner_man / granny), then close spellings among
  people and pet codes ("gril" → girl, "dogg" → dog).
- tools/script.py (the cast line) stops with `dòng 2: không có nhân vật mã "mom" (mẹ) — có phải "mother"?` and the list of codes;
  tools/scenelib/cast.py stops a scene file's unknown `"id"` with `did you mean "mother"?`.
- CI `codes120`: the three typos each stop, name their line and suggest the right code; a scene file with `"id": "mom"` stops; the codes read
  from the files are exactly the runtime's `list().people` in a built page; a right script still builds.

**The thing the story is about is seen** (wave 119). In a street demo a girl lost her teddy bear and a man asks "Có phải con gấu nâu này
không bé?", but there was no bear anywhere: no item for it and no way to hand one over.

- runtime/parts.js `teddy119`: a teddy bear hand item `teddy` (`items: { R: 'teddy' }`), held by one raised paw and hanging under the hand.
  It carries `data-bag`, so `handOverBag` / `takeBag` pass it with both hands without a jump, like wave 89's red envelope.
- tools/scenelib/teddy119.py: `["giveTeddy", "@x"]` becomes `handOverBag`. The giver holds the bear IN VIEW from the start (they found it and
  show it while they ask); the receiver has one put away, takes it with both hands and keeps holding it. `["takeTeddy", "@x"]` is the
  receiver's half.
- tools/script.py: `chú → bé: đưa gấu bông` (đưa / trả / tặng / cho … gấu bông / con gấu / thú bông), and the character option `cầm gấu bông`.
- tools/scenelib/script_turns.py: an entry that opens with the inserted walk to a person ("steps closer to") and then works with them was one
  beat. Its medium shot had to hold where the other person stood at the start, as wide as the full shot, and `direct` fell back to framing ONE
  person: the girl holding out her hands for the bear was half cut at the left edge. In a vertical frame the whole entry is now a full
  two-shot; in landscape the walk is a full shot and the hand-over keeps its own beat, measured from the arrival. Only a walk to a PERSON
  (like the older `walked` rule): stepping up to a pet is framed as before.
- tools/scenelib/views.py: when someone stands BETWEEN the speaker and the listener (the man walked over to the girl, then answers the mother
  on her other side), a line is a single medium shot of the speaker. The two-shot would have to take in the person between and was as wide as
  the full shot. Only people count as standing between: a pet in a carried carrier keeps its old `x` after the carrier walks off.
- CI `teddy119`, two parts: the street demo (vertical) — acting_check passes, the man shows the bear through his question, after the
  hand-over only the girl has it, and both are wholly in frame through the walk and the hand-over. The same script in landscape — acting_check
  passes and the hand-over is a medium two-shot.

**Worry looks worried** (wave 118). In wave 114's park demo the girl's worried line ("Con sợ diều rơi xuống cây mất ông ơi.") read unimpressed /
sulky: her brows were simply raised and tilted 8°, the same as when she was surprised.

- runtime/rig-svg.js: a new brow channel `nhau118` (0…1) tilts the INNER ends of both brows up by up to 16° more, pulls them together and
  lifts them less. `may` alone raises and tilts 8°, so worried (0.95), sad (0.75) and surprised (1) all drew the same round raised brows.
- runtime/person/face72.js: worried gets `nhau118` 1 and the sweat drop at the temple (`moHoi` 0.8); sad gets 0.7, crying 0.8. Surprised,
  angry and the rest are unchanged.
- runtime/person/speech.js `_tone` keeps `nhau118` through a line, like the other marks; `face72Probe()` reports it as `knit`.
- CI `knit118`: in the park demo, the worried girl's brow is drawn rotated ≥ 20° (23.6° at the median, was 7.6°) with the sweat drop; her
  surprised brow stays at 8°.

**No lamp post grows out of a head** (wave 117). In wave 114's park demo (vertical) the park's lamp post stood right behind the girl: in her
close shots, the closing two-shot and even the opening, its pole rose from the top of her head. Wave 115 found no camera move that clears it.

- runtime/set3d.js `cheat117`, the last pass of `direct`: between two cuts, a THIN, TALL prop standing behind a person whose pole rises from
  the top of their head on screen is moved sideways for that stretch. A film crew "cheats" set dressing between shots; the cut hides the move.
- It takes the smallest move (40…700 units, either side) that clears every head through the stretch and cuts no more furniture at the frame
  edge. The opening shot is cheated too, so the place the viewer remembers is a clean one.
- The prop's lamp moves with it: the light position, the glow and bloom sprites, and the pool of light on the ground.
- `set.cheatLog`: `[{ t0, t1, name, merged, dx }]`. In the park demo the post moves 220 left in the opening and 280 in four later stretches;
  acting_check 8/8.
- CI `pole117`: in the park demo, every 0.2 s from the first line, the lamp's drawn shape (measured in the page) never rises out of a head.

**A shot doesn't depend on the shot before it** (wave 116). While trying a fix in wave 115, moving the girl's close shot by 360 units turned the
NEXT beat, grandpa's medium shot in the park demo, into a full shot that acting_check failed.

- runtime/set3d.js `frameOn` → `measure`: a person outside the frame of the camera of the moment (the previous shot) has their host hidden.
  `measure` showed it to measure, but hid it again BEFORE the head, face, upper body and core were measured, so those came out empty.
- The result: grandpa's core medium took his whole width with both arms (0.87 of the full shot instead of 0.44), and the close shot by the
  face backed out to distance 1642 instead of 304 — only because he was not in the previous shot.
- The host is now hidden again only after everything is measured. A subject already in view is framed exactly as before.
- CI `alone116`: in wave 114's park demo, grandpa is framed four ways (medium, core medium, close by the face, full) with his host shown and
  hidden after the seek; each pair is the same.

**An O is round** (wave 115). After waves 106–108 the round mouth of surprise stayed open, kept talking and was arched into an O. But it was
still a wide oval lying down: height / width 0.44 at the median, the mouth of someone saying "e".

- runtime/rig-svg.js `_drawMouth`: pursed lips (`chum`) now narrow the mouth more, width × (1 − 0.8·chum) instead of (1 − 0.55·chum).
- They also open it deeper, opening × (1 + 0.9·chum) instead of (1 + 0.55·chum).
- The median goes from 0.44 to 0.66. The "u/ô" mouth shape of plain speech gets the same small round mouth.
- A mouth without `chum` is drawn exactly as before.
- CI `o115` uses wave 108's scene. It checks that the surprised line's open mouth is ≥ 0.6 tall for its width at the median, and that
  the happy line's smile is unchanged (≤ 0.35). On the old drawing it fails (0.44).

**Nobody peeks in at the edge** (wave 114) — found in a park demo, vertical. Grandpa's last line, "Không sao đâu, có ông ở đây mà.", was a
medium shot with 18 % of the girl's head at the left edge for the whole line. `frameOn` had pushed her out, then the last nudge for
furniture (lamp post, bench) pulled her back in. acting_check missed it: it checks people only at the moments of actions, and a plain line
has none.

- runtime/set3d.js `direct`: after the last nudge, every close and medium beat is now measured through the whole beat (every 0.4 s) for
  other people at the frame edge.
- Each other person must be either wholly out of the frame or wholly in it, body and head. Acting_check's 20…80 % rule is not enough: a
  person pushed "in enough" can still have a slice of head cut.
- If someone is cut, the camera is moved sideways, in or out (as `clear90`) until nobody is. The subjects must stay whole and no more
  furniture may be cut. The search is logged in `ruleLog` as `others114`.
- In the demo the last line becomes a clean two-shot.
- CI `others114` runs the park demo. Through the last line, every 0.2 s, it checks that the girl is wholly out or wholly in, and that
  acting_check passes. On the old code it fails (body 20 %, head 18 % seen).

**A close shot keeps the face's mark** (wave 113) — found in a night demo made to check wave 112: "Ủa, thiệt hả? Để anh ra xem thử!" was
said surprised and framed close. The shock strokes around the top of the head (wave 106) were cut by both edges of the frame, up to 86 px
past the left edge. (The night itself was fine: the raised walls darken towards the top.)

- runtime/set3d.js `frameOn`: the measure of a person now includes the marks layer on the face (`data-face72`: shock strokes, anger vein,
  fear lines…). The floating hearts stay out, as in wave 101.
- A close or medium region of one person is widened to hold those marks: a 4 % pad each side, and 3 % of the body above.
- A face without marks is framed as before. The surprised close is about 20 % looser than before.
- CI `marks113` runs that night scene. Every 0.4 s through the surprised close it checks that the shock strokes are inside the frame. It
  also checks that the scared close of the girl keeps its size and that acting_check passes. On the old code it fails.

**A room has no sky** (wave 112) — found in the wave 111 demo: in the vertical frame the top third of every wide shot of the living room
was an empty band of pale blue. The camera looked over the top of the 700-unit wall.

- tools/scenelib/layers.py: in a vertical frame the walls of an indoor set are now 2.5 times as tall (`WALL112`). At 2 times a thin band
  still showed in the opening shot.
- Outdoor sets keep their height: their wall is a painted backdrop with a horizon (`skyline`, or colour stops in %: park, street, yard),
  so the sky above them is right.
- The camera, the light and the wide shot are still placed from the room's own height.
- CI `wall112`:
  - living room, vertical: the top corners of the frame show the wall, never the sky, through the whole video (30 of 50 samples were
    sky before);
  - park, vertical: the sky is still there;
  - living room, landscape: the walls are not raised.

**The rest moves in** (wave 111) — found in the wave 110 demo: the rest shot of "Ủa, sao em ra nhanh vậy?" became the whole room with
both people. It was well framed, but the speaker's face was small, his round surprised mouth hard to read, and the shot stood still for
four seconds.

- runtime/set3d.js: through a rest beat (`how: 'rest109'`) the camera now moves in slowly towards the speaker. It goes as close as it can
  while everybody stays whole in the frame (head with its marks, body; 3 % margin) and no more furniture is cut.
- The shot log gets `push111` (end distance / start distance). In the demo it is 0.82, and the speaker's face grows by about 20 %.
- CI `push111` runs the wave 104 demo script. Through the surprised line it checks that the speaker's face grows by ≥ 12 %, that both
  people stay inside the frame, and that acting_check passes. On the old code it fails.

**The rest is the room** (wave 110) — found in the wave 109 demo: "Ủa, sao em ra nhanh vậy?" got its rest shot, but the speaker's own
full shot was nudged for the TV until his body was 4 px from the left edge. As his head moved while talking, the shock strokes of surprise
(wave 106) stuck out past the edge.

- In a vertical frame the rest beat (`rest103`, wave 109) is now the full shot of everybody in the room, like the opening shot
  (runtime/set3d.js, still `how: 'rest109'`). The speaker sits away from the edges, and the listener's reaction is seen. Without a
  second person it is the speaker's full shot, as in wave 109.
- The shock strokes (runtime/person/face72.js) are gathered towards the top of the head: ±26…58° instead of ±34…78°, so the outer ones no
  longer lie level with the sides of the head.
- CI `room110` runs the wave 104 demo script. Every 0.2 s through the surprised line it checks that both people are in the frame and that
  no head (with its marks) is cut by the left or right edge. On the old code it fails.

**The rest stays a rest** (wave 109) — found in the wave 104 demo, "Ủa, sao em ra nhanh vậy?". Wave 103 makes a strong-mood line a
medium shot when the two beats before it are close shots of one person talking (`rest103`). In a vertical frame with the speaker in front
of the TV, that medium shot cuts the TV. The director's fallback (3c), "one person: shoot the close shot", then turned the rest straight
back into the third close shot in a row (four in a row in that demo).

- `rest103` now reaches the director (tools/scenelib/timeline.py), and (3c) skips it in runtime/set3d.js.
- The shot falls to the full shot of the speaker instead, logged `how: 'rest109'`. tools/acting_check.py accepts it ("full shot for the
  rest after two close shots").
- CI `rest109` runs the wave 104 demo script. It checks three things: the surprised line is not shot close, no three beats in a row are
  close, and acting_check passes. On the old director it fails.

**A round mouth is an O** (wave 108) — found in the wave 107 frames: the surprised mouth stayed open and kept talking, but it was drawn as
a half moon. The upper lip was flat, the bottom curved, and a band of teeth ran across the top. That reads "talking", not "O".

- runtime/rig-svg.js: pursed lips (`chum`) now lift the upper lip into an arch, `nhac` = mo·(0.26 + 0.34·chum). The corners of the round
  mouth of surprise (and of the "ô/u" mouth shape) now sit near the middle of the opening.
- Pursed lips cover most of the teeth: the teeth band is now × (1 − 0.75·chum).
- A mouth without `chum` is drawn exactly as before.
- `careProbe().c72` gets `oval` (height / width of the opening) and `corners` (where the mouth corners sit on its height: 0 is a "D"
  lying down, 0.5 is an "O").
- CI `oval108`: in a surprised line the open mouth's corners are always ≥ 0.38 down the opening (the old drawing gave 0.23); in a happy
  line they are unchanged.

**The round mouth of surprise keeps talking** (wave 107) — found in wave 106's own frames of "Ủa, sao em ra nhanh vậy? Không tính, chơi
lại!" said surprised:

- Every fifth syllable is a short breath (×0.35), and that factor was applied after the round mouth's floor. So the surprised mouth fell
  to 0.21 open mid-line — a slit, every five syllables. The breath syllable now stays at least as open as the mouth between syllables
  (runtime/person/speech.js `_khauHinh`).
- The floor was a `max`, so every mouth shape opening less than 0.6 became 0.6, and the mouth stood still for about 1.5 s mid-line. The
  round mouth now maps each shape onto [0.6, 1] (0 → 0.6, 1 → 1), so it keeps moving with the syllables (`_tone().mouth`).
- CI `round107`: a long surprised line sampled every 0.05 s never drops below 0.58 open and never stands still for 0.8 s; a plain line
  after it still closes its mouth.

**A surprised face shows it** (wave 106) — found in the wave 104 demo: "Ủa, sao em ra nhanh vậy? Không tính, chơi lại!" said surprised had
the brows up and the eyes a little wide, but between syllables the mouth fell to 0.28 open — a thin line, the face of any plain line.

- `surprised` gets a comic mark (channel `soc106`, runtime/person/face72.js): six short dark "shock" strokes fanning out around the top
  of the head, three on each side. Held through a surprised spoken line (`_tone`) and shown by `express('surprised')`.
  `careProbe().c72` has `surprise` and `shock`.
- The round mouth of surprise (runtime/person/speech.js, wave 96) no longer closes below 0.6 between syllables (`ROUND106`; 0.28 and
  even 0.45 draw a thin slit), and it is rounded to the face's full `chum` (at 85 % the mouth spread out like a grin).
- CI `surprised106`: a surprised line / a happy line / a surprised face without words / a plain line — the shock strokes and the round
  open mouth only in the two surprised turns.

**An angry face shows it** (wave 105) — found in the wave 104 demo: "Anh ăn gian! Thua thì phải chịu chứ!" said angry showed the brows a
little down and the mouth flat; the anger did not read while talking. The angry face had no mark at all, unlike wave 72's four moods.

- `angry` gets a comic mark (channel `gian105`, runtime/person/face72.js):
  - a red anger vein — four separate arcs bowing to the centre, the "💢" sign — at the corner of the forehead;
  - a red forehead just above the brows.
- Like the wave 72 marks, it is held through a spoken line (`_tone`) and shows with `express('angry')`. `set.careProbe()`'s `c72` has
  `anger`, `vein` and `brows`.
- CI `angry105`: a girl says a line angry, one happy, makes an angry face without words, then says a plain line. The vein and the
  drawn-down brows show through both angry turns, never in the others.

**A line that starts laughing laughs** (wave 104) — found in the wave 101 demo: "Ha ha, vậy là nó ghét anh rồi!" said laughing came out
as a mild smile. A talking face keeps only a part of its mood (the eyes squeezed 35 %), so the laughter never showed.

- `explain` (runtime/person/speech.js) handles a line in the laughing or happy mood that starts with two or more laughter syllables
  ("Ha ha", "Hi hi", "Hì hì hì", "Hahaha", "Khà khà", "Hô hô" — `_laughHead`). Those syllables are played as laughter
  (`_laughBurst`, like `laugh()`):
  - the eyes squeezed shut;
  - the mouth wide open and closing on each "ha";
  - the head back, the shoulders bouncing, the cheeks red.
  
  The rest of the line is spoken with the laughing face as before; no hand beats fall in the laughter. A single such syllable is
  not laughter ("Hà Nội đẹp quá!").
- CI `laugh104`: a girl says "Ha ha, …" laughing, "Hì hì hì, …" happy, the same words without the laughter, and "Hà Nội đẹp quá!".
  The face is measured every 0.1 s: eyes shut, mouth opening and closing and red cheeks through the laughter only, ordinary
  talking after it, no squeezed eyes in the other two lines.
- CI `face98` no longer counts a medium beat framed as a close shot because of the TV behind (`how: close` in the shot log) as a
  medium shot. It is a close shot; the boy's worried line, made a medium shot by wave 103, is one. The comparison of close and
  medium shots was within 0.05 by it alone.

**No three close shots in a row** (wave 103) — found in the wave 101 demo: six lines, each in a strong mood, made six close shots in a
row. The faces read, but the video never breathed.

- The auto director (tools/scenelib/views.py `beat_of`) frames a strong-mood line close. Now, when the two beats before it are both
  close shots of one person talking, a strong-mood line is a medium shot instead (`rest103`). Two exceptions keep the close shot:
  wave 72's four moods (smug, scared, disgusted, smitten), whose small marks on the face only read close, and pets.
- The wave 101 demo now runs close, close, medium (the girl's surprised line: the whole girl, wide eyes, open mouth, open arms),
  close, close, close. The last three stay close because the last line is scared.
- CI `close97` and `face98` expect four close beats instead of five: in their quarrel scripts the third close in a row (crying,
  worried) is now the medium shot.
- CI `rest103`: a quarrel in a vertical frame (angry, crying, surprised, worried). The surprised line is a medium shot and the
  worried one is close again. With the third line scared it stays close, and the worried line after it becomes the medium shot.

**The last line's mood stays to the end** (wave 102) — found in the wave 101 demo: "Chết rồi, nó đang chạy vô nhà mình kìa!" said
scared closed the video; its caption stayed on screen almost 2 s more while the boy's face went back to a mild smile, as if nothing
had happened.

- A spoken line with a mood lets its face go when the words end. The talking steps (`explain`, `speak`, `speakCues`) take
  `linger` (seconds): the arms come down and the mouth shuts as usual, but the face — brows, eyes, mouth corners and the marks (blue
  lines, sweat drop, heart eyes, tears…) — stays and is not let go; the step runs that much longer.
- The scene's last turn, when it is a person's line with a mood (no action, no exit), lingers 0.6 s (`LINGER102`, tools/scenelib/
  steps.py): the face holds through the end of the video, which is 0.4 s longer. acting_check (`face72`) does not look for that
  face gone afterwards.
- CI `linger102`: the wave 101 demo script — the scared face holds from the end of the last line to the end of the video, the
  disgusted line before it still lets go; the same script ending on a line without a mood does not linger.

**Wave 72's moods get a close shot** (wave 101) — found in the wave 100 demo: the boy's smug line ("Hộp sữa chua đó anh ăn từ hồi
trưa rồi.") was a medium shot (distance 544); the sparkle by the eye was a dot and the face read as an ordinary smile.

- The auto director frames the speaker alone, close, for the strong moods (`STRONG` in tools/scenelib/views.py). Wave 72's four
  moods — smug, scared, disgusted, smitten, whose marks are small things on the face — are strong moods now. The smug line of the
  demo is a close shot at 366, in the landscape frame at 554 (the boy alone, not the two children).
- A strong mood WITHOUT words ("bé: [ghê tởm]") is a close shot of that person too (it was the full shot), and the camera cuts to it
  as soon as to a spoken line (`speech`: the shot before is held 1 s, not 2.5 s). Wave 72's text scene: the mother's scared line
  became a close shot of her held 2.5 s, and the cut to the boy's disgusted face came 0.1 s after its first measured moment.
- The camera does not GLIDE to the next shot when a person would be half cut midway while neither end cuts them — it cuts straight
  (`glideCut44b`, which did this for furniture; people are measured like acting_check — `peopleSeen101`). Wave 72's scene: the glide
  from the two-shot to the boy's disgusted close left the mother 79 % in the frame at the moment his face is measured.
- The little hearts floating above a smitten person's head are hidden while the camera measures them (like the ! ? zzz marks): they
  counted as the top of the head, and the smitten close shot of the wave 101 demo pushed the girl's face down, her chin out of the frame.
- CI `moods101`: the wave 100 demo script in a vertical and in a landscape frame — the smug, scared and disgusted lines are each a
  close shot of the boy alone, and acting_check passes; the wave 101 demo script (the smitten close shot). CI `face72` (both
  scenes) covers the other two.

**A scared face gets its close shot again** (wave 100) — found in the wave 99 demo: the boy in front of the TV said "Trời ơi, ma...
ma hả em?" scared, and the camera backed off to his full shot (distance 554, against 382 for his other close shot). Wave 99 had taken
wave 72's four moods (smug, scared, disgusted, smitten) out of the plain spoken lines (`talk95`), so that the TV behind stayed whole
at the moment the face is looked at. The only way to keep the TV whole was to back off.

- acting_check's furniture rule (`check_props`) let no important piece of furniture be cut at a moment that is looked at. A moment
  that only looks at a face (`face72`), inside a close shot of that same person (`how: close`, narrower than 85 % of the full
  shot), now lets the furniture behind be cut at the edge, as in every close shot (`face100`; the row reads "behind a face in its
  close shot"). A face moment in a medium shot, in somebody else's close shot or after the close shot, and a moment that looks at
  an action, still want the TV whole.
- The four moods are plain spoken lines again (views.py), and the scared line is a close shot as tight as the boy's other one
  (distance 383).
- Placing the people elsewhere does not fix this (tried in this wave). With the group moved left (x −300 / 0), the boy still has a
  piece of the TV at the edge of his close shot while he holds the mooncake, and the cake comes out small in the shot kept instead.
  Moved further left, the girl stands in the corner and the opening loses the TV. Standing deeper (z −640) keeps the same camera
  distances: only the ratios to the full shot change.
- CI `face100`: the wave 99 demo script (the scared line is a close shot, acting_check notes the TV as allowed), and the rule on
  made-up probes (six cases).

**Wide eyes do not blink while talking** (wave 99) — found in the wave 98 demo: a blink fell in the middle of the boy's surprised line
("Ủa, cái hộp giấy dưới gầm bàn đang động đậy kìa!"), and the frame of it showed him half-asleep instead of wide-eyed.

- `express()` never blinked for the wide-eyed faces; a spoken line in such a mood did (`speak`, `explain`, `speakCues`, a phone call
  at the counter or at the desk). `_tone` (runtime/person/speech.js) now reports `stare` — the mood opens the eyes wider than usual
  (surprised, scared) — and those lines do not blink. Other moods blink as before.
- CI `stare99`: two surprised lines, a scared one and a happy one, the eyelids measured every 0.1 s — wide open throughout the first
  three (the old code: up to 0.87 mid-blink), the happy line still blinks.
- A line in one of wave 72's moods (smug, scared, disgusted, smitten) is not a "plain spoken line" (`talk95`): its face marks are
  looked at, so the TV behind must stay whole — the wave 99 demo's scared boy in front of the TV had his close shot only moved
  sideways and the TV cut at the edge (acting_check: "tv cut by the right edge (74 % shown)"). CI `stare99` also builds that script.

**A close shot of one person in a vertical frame is a face** (wave 98) — found in the wave 97 demo: a chibi head with its pigtails is
about 0.6 of the body's height wide, so a close shot that kept the whole head inside the frame's width was 78–84 % of the full shot —
the size of the medium shot (77–80 %). Cutting from a plain line to a strong-mood line, the camera did not seem to move in.

- `set.frameOn(…, 'close')` of one person in a vertical frame takes the width of the FACE — the skin of the head (`el.khuon`), padded
  6 % each side; pigtails, ears and spiky hair may leave the frame at the sides — and lets the region (shoulders to just above the
  head) fill 55 % of the frame's height (`FACE98` in runtime/set3d.js). The wave 97 demo's close shots: 56–65 % of the full shot.
- Only for a close beat of a plain spoken line (`talk95` — the director passes `face98`; `set.frameOn` keeps it off by default): a
  bow or an action looked at in a close beat keeps the old close shot (the bow's close cut the TV behind). Also kept as before:
  landscape close shots, a person with a pet, pets alone, a person holding or using a drawn prop (the mooncake, the
  guitar…), a beat with hand gestures, a person lying down, and the wave 95 close shot that stands in for a medium one (`core`).
- CI `face98` (the wave 97 demo script: five close shots, each ≤ 72 % of the full shot and clearly tighter than the medium shots).

**A person's close shot stays close** (wave 97) — found in the wave 96 demo: the boy, standing in front of the TV, said two lines in
strong moods (embarrassed, worried) meant for close shots; the director's last nudge for furniture at the frame edges backed the camera
off ×1.45 to keep the TV whole, and he came out small, almost the full shot (distance 666 against ~440 for his other close shots). No
log kept close shots, so nothing checked them.

- Every close beat of people goes in `set.closeLog` (like `set.shotLog` for medium shots — wave 95) with its ratio to the full shot of
  the same people, before and after the last nudge (`ratio`, `final`, `distance`); acting_check judges it like a medium shot: narrower
  than 85 % of the full shot where the camera really stands.
- A close beat of a plain spoken line (`talk95` — no action, no song, no gesture: no moment is looked at in it) is only moved sideways
  by the last nudge: the TV behind may be cut at the edge, as in any close shot. A close shot the nudge still widens to ≥ 85 % of the
  full shot cuts to the full shot (`furniture97`, accepted by acting_check like `furniture95`).
- CI `close97` (the wave 96 demo script: five close beats, all judged; the boy's two lines in front of the TV now 84 % of the full shot).

**A mood still reads while the person talks** (wave 96) — found in the wave 95 demo: "Anh lại xem TV nữa hả?" said surprised showed a
plain face (the brows a little up; the eyes and the mouth those of any line).

- A spoken line's mood (`_tone` in runtime/person/speech.js — `speak`, `explain`, `speakCues`, the counter call) kept only the brows,
  the mouth corners and a third of the eyelids. Now also:
  - wide-open eyes are kept whole (surprised, scared); drooping lids at three quarters for moods that do not smile (tired, sleepy,
    crying, sad) — a third is kept only for smiling moods, where half-shut eyes while talking read as a smirk;
  - the head tilt and the gaze of the mood (thinking: tilted, eyes up and aside; confused: tilted the other way; sad / tired: eyes
    down; embarrassed: a glance away) — the talking head and the eye darts now move around them instead of wiping them;
  - tears (crying), the blush and the sweat drop (embarrassed) stay through the line;
  - a surprised face keeps its round open mouth between syllables; lip shapes only open it further.
- `face72Probe()` (`c72` of `set.careProbe()`) also reports `tilt`, `lookX`, `lookY`, `round`, `open`, `tears`, `blush`, `sweat`.
- CI `moods96`: the same line said in each of the 16 moods, the face measured at four moments of each line.

**The shot log tells where the camera really is; a child in front of the TV gets a close-up** (wave 95) — found after the wave 94 demo.

- After a medium shot is chosen the camera is nudged once more for furniture at the frame edges, and that nudge can move it back ×1.45.
  The shot log (`set.shotLog`) and acting_check kept the ratio from before it: the boy's spoken medium shot was logged at 81 % of the
  full shot and filmed at 98 %; a mooncake close-up was logged at 84 % and filmed at 121 % — wider than the full shot. Now the first
  medium shot is judged as nudged (`tries.nudged`); the log carries `final` (the ratio after the last nudge) and `distance`, and
  acting_check reads `final`; a shot already nudged while it was judged is not nudged again (at another moment of the timeline the
  nudge could come out different — the vet's two-shot: moved 32 sideways, then backed ×1.08). A medium beat whose shot is ≥ 85 % of
  the full shot once nudged cuts to the full shot: `held93` / `bow90` for those beats, else `furniture95` — the medium shot was fine
  but cuts the TV or furniture in use, and framed whole it is as wide as the full shot (acting_check: "full shot kept for the
  furniture"; rule `nudgedWide95`). Three CI scenes had passed on the old numbers: a mother by the sofa her son lies on, a girl
  singing in front of the TV — both now `furniture95` — and the vet comforting the grandmother (now a real medium shot, 80 %).
- A child alone in a vertical frame in front of the TV (wave 94: no medium shot — every medium cut the TV, the full shot was kept):
  the close-up that stands in for the medium takes the head and shirt, the head filling the frame's width, down to the chest
  (`CLOSE95` in runtime/set3d.js), ~83 % of the full shot; the TV behind may be cut at the edge — the last nudge only moves it sideways.
  Only for a line that is just spoken (`talk95` — no action, no song, no gesture: no moment is looked at in it); other beats keep the
  old close-up, the furniture whole.
- CI `honest95` (the child in front of the TV; the wave 94 demo script — the camera at each medium shot is where the log says).

**The lantern on the side away from the neighbour** (wave 94) — found in the wave 93 demo: the girl held her star lantern up in her right
hand, towards the boy standing beside her; in the vertical frame the medium shot that kept the whole lantern took him in too — a small
shot of two.

- **`carryLantern({ secs, side })`:** `side` ("left" / "right") is the side of the screen the lantern goes up on — the hand on that side
  holds it (the right hand when not said).
- **tools/scene.py:** `["carryLantern", { "secs": 3, "side": "left" }]`; a scene that does not say holds the lantern up on the side away
  from the nearest character (the wave 93 demo: the girl's lantern beat is now a medium shot of her alone, the boy out of the frame).
- CI `lantern94` (neighbour on the right / on the left, a side chosen by the scene, a side that is neither).

**The Mid-Autumn festival — a star lantern and a mooncake** (wave 93).

- **`carryLantern({ secs })`** on the person rig (runtime/person/moon93.js): a red five-pointed star lantern (đèn ông sao, held tool 104) on a
  bamboo stick, taken out once the arm is up and held beside the head, the stick leaning out; a candle glowing and flickering inside; the
  lantern sways side to side for 1.5…6 s; the eyes look up at it. **`eatMooncake({ bites })`**: a round golden mooncake (held tool 105)
  held in front of the chest, brought to the open mouth — a bite, a round notch in the cake — then chewing, the eyes narrowed; 1…3 bites.
  Channels `lantern93`, `glow93`, `mooncake93`, `bitten93`; `set.careProbe()` reports `c93`.
- **tools/scene.py:** `["carryLantern", { "secs": 3 }]`, `["eatMooncake", { "bites": 2 }]` (tools/scenelib/moon93.py); both are held props
  (wave 88's medium shot). **tools/script.py:** "bé: [rước đèn]" / "[cầm đèn ông sao]", "anh: [ăn bánh trung thu]".
- **Combo `midAutumn`** ("[trung thu]"): the lantern, the mooncake, a cheer.
- **Camera:** a held-prop beat (`held93` — guitar, cake, popper, lantern, mooncake) cuts straight in instead of gliding from the line
  before (mid-glide the lantern was cut by the frame edge), and like the bow (wave 90) moves away from a person beside it whose head
  peeks in at the edge — or keeps the full shot (acting_check: "full shot kept for the thing held").
- **acting_check `check_moon93`:** the lantern up at the height of the head, big and whole in the frame, glowing, swaying (the star moves
  ≥ 3 % of height between the ends of a swing), the eyes looking up, put down after; the mooncake below the face, big and whole, at the
  open mouth for each bite, a notch per bite, chewing, put away after. CI `moon93` (vertical, landscape, the script words and the combo).

**No sliver of a head at the frame edge** (wave 92) — found in the wave 91 demo: at the boy's last bow a thin dark curve showed at the
left edge — 6 px of the grandmother's head (0.8 % of a big chibi head).

- A piece of a person's head peeking in at the left / right edge of a vertical frame counted only from 3 % of the head's width. It now
  counts in pixels, outline included: the geometric box leaves out the ~4 px outline drawn around it (the ear's box ended 2 px inside
  the frame, its outline still showed), so a head whose edge is less than 3 px outside the frame counts — acting_check (`HEAD_SLIVER`),
  the camera (`headSliver84` — pet close shots, `bigPet44b`) and the bow's `bow90` (which then moves the camera — here 48 to the side,
  1.16× back).
- CI `sliver92` (the wave 90 / 91 demo script).

**A child alone in a vertical frame gets a medium shot** (wave 91) — found in the wave 90 demo: the girl's and the boy's lines in a
three-person living room were kept in the full shot ("medium shot … not kept as the full shot").

- A chibi child's head is wide — about 0.57 of their height — so the medium shot's width (head and shirt at 90 % of the frame width)
  was as wide as the full shot, and every try (loose, moment, core, close) stayed above the 85 % limit. **`set.frameOn`:** the `core` try
  in a vertical frame lets the head and shirt use 97 % of the width (the hair stays inside, the arms may leave the frame) — 0.80 of the
  full shot for the girl, 0.83 for the boy. Adults are unchanged (their medium is height-limited).
- CI `kids91` (the demo's script: no medium shot kept as the full shot, each child's line in a medium shot).

**Tết, after the wave 89 demo** (wave 90).

- **The red envelope is put away until the give:** a giver gets one envelope put away in EACH hand (`"holds": { "R": "lixi", "L": "lixi" }`,
  `"holdsHidden": true`) — nobody holds a red envelope when the scene opens; `handOverBag` takes one out as the give starts.
- **The same giver can give a second child on the other side:** the envelope comes out of the hand NEAR the child (`RigSVG._lixiSide90`;
  `takeBag` takes it from that same hand). Wave 89 used the same hand both times — it reached across the body and stopped 9.6 % of
  height short of the child's hands. The wave 89 limit is gone.
- **A bow gets a medium shot** (tools/scenelib/views.py): with the nearest person standing beside (within 360 across, 200 deep —
  `tet89.beside`), alone in a vertical frame. `set` (`bow90`): when that shot cuts the person beside (measured like acting_check, also
  after the furniture nudge) the camera moves away from them (up to 240) or a little nearer / farther; if no shot is clean it keeps the
  full shot (acting_check: "full shot kept for the bow"). The bow beat cuts in rather than gliding from the speaker's shot (the glide's
  middle frames cut the grandmother).
- **No cut-away in the middle of a bow or an envelope give** (`nocut90`): the single shot of the one acting no longer cuts to the other
  person half-way through the beat — in a landscape family scene that cut fell exactly as the envelope changed hands.
- CI `tet90` (a father gives two children on both sides; a vertical girl and her grandmother).

**Tết — wishing a happy new year and lucky money** (wave 89).

- **`bowWish({ times })`** on the person rig (runtime/person/tet89.js): things held are put away, both palms pressed together in front of the
  chest, then 1…3 bows — the head dips, the face looks down, the knees give a little, a smile with narrowed eyes —, then the hands let go.
  Channels `bow89`, `bows89`, `clasp89`; `set.careProbe()` reports `c89`.
- **Red envelope (lì xì):** item `lixi` (`items: { R: 'lixi' }`, scene `"holds": "lixi"`): red with a gold border and a gold coin, carried like the
  medicine bag, so `handOverBag` / `takeBag` give it with both hands. A giver whose envelope is already given takes a new one out; the child
  pockets it after taking it.
- **tools/scene.py:** `["bowWish", { "times": 2 }]`; `["giveLixi", "@be"]` / `["takeLixi", "@ba"]` become handOverBag / takeBag with the
  envelope, the giver given one to hold and the child a put-away one (tools/scenelib/tet89.py). **tools/script.py:** "bé: [chúc Tết]" /
  "[vái]", "bà → bé: lì xì".
- **Combo `tetGreeting`** ("bé → bà: mừng tuổi"): bow, take the envelope from the elder, bow once to thank them.
- **acting_check `check_tet89`:** palms pressed together, the hands in front of the chest, the head lower at each bow (against the hips, so a
  cut between moments does not matter), as many bows as asked, the hands let go afterwards; the envelope goes through the pair rows of
  handOverBag. CI `tet89` (a vertical girl and her grandmother, a landscape family, the script words and the combo).

**The camera frames a held prop** (wave 88) — found while making the wave 87 demo: the birthday cake was blown out in a full shot (the
flames a few pixels), and the popper, raised after a line's medium shot, pushed that shot to cut the TV.

- **tools/scenelib/views.py:** a person's solo turn of `playGuitar`, `blowCandles` or `popConfetti` (`HANDHELD88`) gets a medium shot of
  them, not the full shot — except the guitar in a vertical frame, whose neck makes the medium shot as wide as the full one.
- **tools/scenelib/script_turns.py:** that beat is measured again with the prop in hand (the `drawn80` flag of wave 80), not kept from the
  line before, framed with empty hands.
- **`set.frameOn`:** a held tool numbered 101 or more (the guitar, the cake, the popper) counts as a thing the medium shot takes whole,
  with room around it; the shot is lowered (or pulled back within its limit) so the bottom of the prop is inside — the guitar's body touched
  the bottom edge. The director nudges a re-measured medium shot that cuts the furniture, or keeps the old shot if that one cuts none.
- **acting_check:** new rows "the cake / popper / guitar is big and whole in the frame" (inside by 1 % of the frame, at least 5 % of its
  height). CI `held88` (a vertical girl with a popper, a cake and a guitar, lines between; a landscape man with a guitar and woman with a
  cake): each held-prop moment in a medium shot of that person, the new rows and the furniture rows pass.

**A birthday party** (wave 87) — blow out the candles, pop a party popper, party hats.

- **`blowCandles({ candles, wish })`** on the person rig (runtime/person/party87.js): a birthday cake (held tool 102) held up in both hands,
  1…5 candles burning with flickering flames, the cake placed so the flames sit just under the mouth; the eyes shut for a wish (0.5…4 s),
  a lean in and a round-lipped blow — puffs of air, the flames go out one after another, smoke curls up — then a grin. Channels `cake87`,
  `candles87`, `blown87`, `smoke87`, `puff87`; `set.careProbe()` reports `c87`.
- **`popConfetti()`**: a party popper (held tool 103) held up beside the face, the other hand yanks the string — a flash at the tube and a
  burst of coloured paper flying up and out (away from the face) and fluttering down. Channels `confetti87`, `pop87`, `popAim87`. The
  puffs and the paper are drawn at the SVG root, so the camera does not frame them.
- **Party hat** — `wear('partyHat')` for people (in the hat group, it follows the hair) and pets (cats, dogs, rabbits: on top of the
  head between the ears); scene `"wears": "partyHat"`.
- **tools/scene.py:** `["blowCandles", { "candles": 3, "wish": 1.2 }]`, `"popConfetti"`. **tools/script.py:** "bé: [thổi nến]",
  "[bắn pháo giấy]", cast option "bé (girl, mũ sinh nhật)" / "Muop (cat, mũ sinh nhật)".
- **Combo `birthdayParty`** ("[tiệc sinh nhật]", "mừng sinh nhật" …): popConfetti, blowCandles, cheer.
- **acting_check `check_party87`:** the cake in both hands just under the face, all candles burning before, the eyes shut for the wish,
  round lips and puffs while blowing, every flame out with smoke after, the cake put away; the popper up beside the face, a flash, the
  paper bursting up then falling, all put away. CI `party87` (vertical girl + cat in hats, landscape with five candles, a man's popper, a
  dog and a rabbit in hats, the script words; checks the hats are drawn).

**Playing music** (wave 86) — a person plays the guitar, a pet plays a toy piano (the TikTok keyboard cat), on the beat.

- **`playGuitar({ bars, bpm })`** on the person rig (runtime/person/music86.js): an acoustic guitar (held tool 101) across the belly, one hand
  on the neck — sliding to a new chord every bar —, the other hand strumming over the sound hole: down on every beat, up between, the strings
  flashing; the head nods on the beat, a smile, music notes around the head. The strumming arm is drawn over the guitar. Played standing;
  things held are put away and taken out again. Channels `guitar86`, `strum86`; `set.careProbe()` reports `c86`.
- **`playPiano({ bars, bpm })`** on the pet rig (runtime/pet/music86.js) — cats, dogs, rabbits: the pet sits behind a toy keyboard on the
  floor (drawn by the pet, at its front paws) and taps a key on every beat with its front paws in turn, the key lighting up; head bobbing,
  ears twitching, tail swaying, music notes; a cat standing on two legs gets down first. Channels `piano86`, `key86`, `tap86`.
- Both on the beat times of a dance (beat n at 0.25 + n × 60 / bpm), so a guitar, a piano and a dancing pet in one "together" turn keep in
  time. `bars` 1…8, `bpm` 60…180.
- **tools/scene.py:** `["playGuitar", { "bars": 2, "bpm": 120 }]`, `["playPiano", { "bars": 2 }]`. **tools/script.py:** "bé: [đàn guitar]",
  "Muop: [đàn piano]"; "[đàn]" / "[chơi đàn]" / "[đánh đàn]" is the guitar for a person, the piano for a pet.
- **Combo `jamSession`** ("đàn cùng mèo", "chơi nhạc cùng chó", "lập ban nhạc" …): the person's guitar and the pet's piano together, then a
  cheer.
- **acting_check `check_music86`:** the guitar across the body, the strumming palm over the sound hole, the neck rising to the other hand,
  strums on the beat (the hand lower on the beat than between), a strum on every beat; the piano at the front paws, sitting, a key lit on
  every beat, a paw raised before each beat; music notes; everything put away after. CI `music86` (vertical girl + cat, landscape with a
  dog, a rabbit, an upright calico and a guitar + piano duet, the script words).

**Singing** (wave 85) — a person or a pet sings a line (the TikTok singing cat, a kid's karaoke). Until now every line was spoken.

- **`sing(text, dur, { mood })`** on the person rig (runtime/person/sing85.js) and **`sing(text, dur)`** on the pet rig (runtime/pet/sing85.js):
  one note per word, the mouth held open on each (speech shuts it between syllables), the last word of a phrase a long trembling note with
  the eyes shut and the chin up (a dog howls), the head swaying with the tune, music notes floating up around the head; a person puts a hand
  on the heart and opens it out on the long notes, a cat on two legs too. A speech step: the captions show the line with ♪. Channels
  `sing85`, `notes85`; `set.careProbe()` reports `c85`.
- **Microphone** — a new held item `mic` (`items: { R: 'mic' }`, scene `"holds": "mic"`): `sing` holds it up at the mouth.
- **tools/scene.py:** `"sing": true` on a turn sings its "say" line (person or pet; "dur" 0.8…20 s); two singers in a "together" turn sing
  at once. **tools/script.py:** "bé (hát): …", "bé (hát, micro): …" (gives the microphone), "Muop (vui, hát): …".
- **Combo `singAlong`** ("hát cùng mèo", "song ca với chó" …): the person sings, the pet sings along, then a cheer.
- **acting_check `check_sing85`:** singing through the line, the mouth open ≥ 70 % of it, a long note held ≥ 0.4 s, the head swaying, music
  notes, the face in frame, the microphone at the mouth, stopped after. `timings.json` `reaches` steps now carry `who` (two singers in one
  turn). CI `sing85` (vertical with a microphone and a cat, landscape with a dog, a rabbit, an upright cat and a duet, the script words).
- **Camera:** the person's music notes are drawn at the SVG root, outside the body and head groups, so the camera does not frame them as
  part of the person.

**Dancing pets** (wave 84) — a cat, a dog or a rabbit dances to the beat (the TikTok dancing cat). Until now `dance` was a person's only.

- **`dance(style, bars, { bpm })`** on the pet rig (runtime/pet/dance84.js) — the same call and the same beat times as a person's dance (beat n
  at 0.25 + n × 60 / bpm), so a person and a pet in one "together" turn bounce on the same beats. A cat stands up in the first beats and
  dances on two legs (a bounce on every beat, a paw up one side then the other, both paws out with the hips swaying, a final pose with a wink),
  then drops back on all fours (a cat already upright stays up); dogs and rabbits on all fours (a front hop / a rabbit hop, a front paw
  lifted, tail wagging, a play bow). Three coloured music notes float up around the head. Channels `dance84`, `notes84`, `notesT84`;
  `set.careProbe()` reports `c84`. `dance` is in the action list of all three species.
- **tools/scene.py:** `["dance", …]` on a pet's turn (a pet's "run" is still refused); in a vertical frame the camera takes the whole
  dancing pet (a loose close shot alone on it, notes included). **tools/script.py:** "[nhảy múa]" / "[quẩy]" on a pet.
- **Combo `danceWithPet`** ("nhảy cùng mèo", "nhảy cùng chó", "quẩy cùng thú cưng" …): the person and the pet dance together, then a cheer.
- **acting_check `check_dance84`:** music notes around it, a sway side to side reversing on the beat, a bounce on the beat, the paws (a cat's
  front paw up by its face; a dog's or rabbit's front paw lifted), still and back as it was after. CI `dance84` (a vertical scene, a
  landscape scene with a rabbit, an upright calico at 100 bpm and a dog at 150 bpm, the script words).
- **A piece of a person's head at the frame edge** (found in the wave 84 demo): the close shot of a corgi dancing beside the boy showed a
  sliver of his hair and ear at the left edge — acting_check only counted a person 20…80 % in the frame. In a vertical frame a pet close
  shot now also avoids a head 3…97 % in the frame (set3d `headSliver84`, in the real-projection nudge and `bigPet44b`), and acting_check's
  "people inside the frame" flags it (`HEAD_SLIVER`) — which also found and fixed the same sliver in the dog's jump close-up of CI motion42d-v.

**A pet's close shot keeps the TV whole** (wave 83) — a fix found while making the wave 82 demo: in a vertical living room, the close view of
a cat standing on two legs (`standUpright`, combo `catLecture`, a talking cat) cut the wide TV behind it at the frame edge (acting_check
"furniture inside the frame" ✗, 56–80 % of the TV shown).

- **`set.frameOn`:** a close shot of only a pet in a vertical frame with a person nearby may now pull back up to 30 % (the flat estimate and
  the real-projection nudge of wave 44 B), measured on the pet's body — but only where the pet stays nearly whole (≥ 90 %) and near the middle
  (its centre within half of the half-frame): a first try took the TV whole by pushing the cat to the left edge, tail cut off.
- **tools/script.py:** in a vertical living room the pet stands on the side away from the TV and the person on the side nearer it — a close
  shot of a pet right in front of the TV cannot take it whole, while a person's medium shot can pull back to it.
- CI `tvclose83`: the JSON scene with the cat in front of the TV and the script scene with "[mèo dạy đời]" pass acting_check.

**Talking pets** (wave 82) — a cat, a dog or a rabbit says its own lines. Until now a pet's "say" was refused ("use bark") and `pawTalk`
only mimed talking; a talking cat is the TikTok staple.

- **`explain(text, dur)`** and **`speakCues(cue)`** on the pet rig (runtime/pet/talk82.js) — the same step names as a person's, so captions,
  the karaoke word times (wave 81) and the automatic camera treat the line as a line. The mouth (`mieng`, the one `meow` opens) opens per
  syllable — guessed from the words (the last word of a phrase held longer), or following the mouth cues of the voice file (a long loud
  stretch is broken into syllable beats); the head nods at each phrase, ears up, the tail sways; a cat standing on two legs (wave 67) talks
  with its front paws. Channel `talk82`; `set.careProbe()` reports `c82`. `explain` is in the action list of all three species.
- **tools/scene.py:** `"say"` on a pet's turn and `"voice"` on a pet are allowed; a pet's `mood` is held through its line; in a vertical
  frame the automatic camera goes close on a talking pet (its medium shot is a small figure on the floor). **tools/script.py:** a pet's
  line ("Muop (buồn): Con đói rồi!") and "giọng …" on a pet.
- **Combo `catAsksForFood`** ("[mèo đòi ăn]", "[mèo biết nói]"): stand up, "Meo! Con đói rồi, cho con ăn đi mà!", point, back on four legs.
- **acting_check `check_talk82`:** talking through the whole line, the mouth opens wide and opens and closes at least three times, the face
  in the frame, the mouth shut afterwards (or the held face, e.g. a happy dog's open smile).
- **examples/scene-talking-cat** — a voiced TikTok scene (owner kimoanh, cat hamy; voice files committed). CI `talk82` builds it, a silent
  dog and rabbit in a landscape frame, and the script words.

**Karaoke follows the voice** (wave 81) — the TikTok caption lit words by their length; on a real voice the lit word ran ahead through
pauses and lagged after them.

- **tools/cues.py** times every word of a line from the audio and stores `metadata.words` (`[start, end]` seconds per word; no speech
  recogniser — a Vietnamese word is one syllable): the voiced stretches between pauses, the words shared out between them (a stretch boundary
  on a word boundary, after punctuation preferred), then each word boundary pulled to the nearest dip in loudness; a syllable before a
  comma / at the end of a breath counts longer (the voice draws it out). Measured against faster-whisper word times on six voice-tts lines
  (six voices): mean error of a word's start 0.08 s against 0.15 s by word length; within 0.1 s for 60 of 84 words against 32.
- **`speakCues`** passes them on, and **`captions()`** lights the word whose time has come (a `{ start, end, text, words }` line works
  too; times that do not match the words are ignored); a long line split by `maxChars` starts each part when its first word is said.
- Scenes with `"voice"` get it for free (cues are made at build time). CI `karaoke81` builds the voiced presenter example with TikTok
  captions and checks the lit word in the page.

**The camera frames what people draw** (wave 80) — a fix from the wave 79 TikTok demo, where a medium shot cut off the water jar, the grain
and the buckets.

- The layers a person draws around itself while it works (wave 54 printer, wave 57 litter tray, wave 58 desk phone / ticket kiosk, wave 68
  stove / plant / washing line, wave 79 jar / grain and chicks / buckets) carry `data-in-frame`; **`set.frameOn`** widens a person's `medium`
  shot to take them in, across and down to the floor (the full shot already measured the whole drawing of pets' props, wave 66).
- **tools/scene.py:** a turn's own `"view"` with such a step is measured through the whole turn (the things only appear while it works); the
  automatic camera gives that turn a full shot of the person, cut in after 1 s and measured again (`drawn80`, like the wave 44 B floor pick-up),
  unless the shot already on screen is nearly the same.
- The chicks of `scatterGrain` are not measured until they come (they ran in from far off and would have widened the shot).
- **acting_check:** "the things drawn are inside the frame" for cook, sweepFloor, waterPlants, hangLaundry and the three yard chores.

**Yard chores** (wave 79) — work in the country yard, people alone.

- **`scoopWater({ sips })`**, **`scatterGrain({ throws })`**, **`carryYoke({ hold })`** (person rig, runtime/person/yard79.js): a clay water jar and a
  coconut-shell ladle (squat, scoop, stand, drink; 1–4), a flat basket of grain flung out in handfuls that stay on the floor while two chicks run in
  and peck (2–6), a shoulder pole lying level with a bucket of water hanging at each end, bouncing in step (1–6 s). Gadgets 98–100; the jar, grain,
  chicks and buckets are drawn by the person while it works (the buckets follow the real ends of the pole). `set.careProbe()` reports `c79`.
- **Combo `yardChores`** ("việc nhà quê"): grain, pole, a drink. **Script words:** "[múc nước]", "[rải thóc]" / "[cho gà ăn]", "[gánh nước]".
- **acting_check `check_yard79`:** the ladle in the jar's mouth then full at the mouth, every handful landed, the chicks there, the pole level on the
  shoulder with a bucket below each end, everything gone afterwards.

**Country yard** (wave 78) — the first Vietnamese countryside set.

- **`"set": { "preset": "yard" }`**: red brick tiles, a lime-washed house wall with a wooden door and blue-shuttered windows, sky and a green
  hedge at the sides; a bamboo bed `"chong"` (sit on it, a pet can `jumpOnto` it), a water jar, a banana tree, a haystack; a vertical layout.
- **New drawn props** (`createProp` / set cutouts): `banana`, `jar`, `haystack`.
- **Script words:** "bối cảnh: sân nhà" (also "sân", "nhà quê", "quê", "sân vườn"), "(trên chõng)" seats a person on the bed, "[nhảy lên chõng]".

**X-ray** (wave 77) — positioning a pet for an X-ray.

- **`xrayPosition(target, { hold })`** (person rig): the pet lies on its side with its legs stretched out, one hand on its front paw and the other on
  its hind paw (whichever way both reach), held still 1.5–6 s; half way a short blue-white flash on the pet (the picture), the person squints; then
  let go, a stroke on its back. The pet's side (runtime/pet/xray77.js) reads the person's channels `petXray77`, `petXflash77`; `carePoint('hind77')`
  is its hind paw. `set.careProbe()` reports `c77`.
- **tools/scene.py:** `["xrayPosition", "@pet", { "hold": 2.4 }]` — hands-on care like `useUltrasound`; the pet must be on a table; the person stands
  right by its head.
- **Combo `xrayVisit`** ("chụp x-quang"): position, nod. **Script words:** "→ chó: đặt tư thế chụp", "→ chó: chụp x-quang".
- **acting_check `check_xray77`:** both hands on the two paws while held, lying stretched, the flash only when the picture is taken, up afterwards.

**Cat on the laptop** (wave 76, all pets in a 3D set) — the cat that takes over the laptop you are working on.

- **`sitOnLaptop({ step, hold })`** (pet rig): steps over, sits down, pats the keys twice, slow-blinks at the viewer, swishes its tail — and stays
  sitting.
- **tools/scene.py:** `"sitOnLaptop"` / `["sitOnLaptop", 3]` — a pet standing on a box (after `jumpOnto`) with a `laptop` cutout on its top walks
  over (moved in depth while it walks) and sits right on it on the side the viewer sees, covering it. Refused on the floor, on a box with no
  laptop, for a person, for a sit shorter than 1.5 s.
- **Combo `laptopCat`** ("mèo chiếm laptop"): jump onto the box, sit on the laptop (cats).
- **Script words:** "mèo: [ngồi lên laptop]", "[ngồi lên bàn phím]", "[chiếm laptop]"; at the reception counter the first person then stands behind
  the counter at the laptop.
- **`set.actingProbe()`** reports each actor's place in the room (`room`) and how far a pet sits (`sits`).
- **acting_check `check_laptop76`:** sitting, on the box top, across the laptop, against it, all the while it sits.

**Jumping onto furniture** (wave 75, all pets in a 3D set) — the first time a character changes height in the room mid-scene.

- **`jumpOnto({ run, leap })` / `jumpDown(…)`** (pet rig): runs up, crouches, leaps along a small arc of its own, lands with a squash.
- **`set.lift(rig, y, duration, ease, { from })`, `set.elevate(rig, y)`** — a placed rig's height in the room as a tween / at once (while
  building). `set.actingProbe()` reports each actor's `lift`.
- **tools/scene.py:** `["jumpOnto", "sofa"]` (a named box; runs up if it is beside it; too high for the species is refused) and `"jumpDown"` /
  `["jumpDown", "left" | "right"]`; the pet is lifted and moved in depth while in the air, then counts as `"on"` the box for the steps that follow;
  the turn gets a full shot of the pet and the people.
- **Combo `tableCat`** ("mèo leo bàn"): jump up, push a glass off the edge, jump down (cats).
- **Script words:** "mèo: [nhảy lên sofa]", "[nhảy lên bàn]", "[nhảy lên ghế]", "[nhảy xuống]".
- **acting_check `check_perch75`:** where it stood before the leap, all four paws off the surface mid-leap, standing on the box top / the floor
  after; a depth move while the pet is in the air is no longer counted as sliding.

**Lap jump** (wave 74, a sitting person with a small pet) — the pet comes up by itself instead of being picked up.

- **`carry(pet, { jump: true })`** — the person must be sitting (a seat, the sofa, `sitOnFloor`); they pat their thigh twice with the hand the
  camera sees, open both arms, and the pet leaps into the lap along an arc (new rest channel `omJump`), then is cuddled like any carry.
  `putDown` after a jump makes it hop back down to where it stood. Standing is refused; big dogs are refused as for every carry.
- **Combo `lapCat`** ("mèo lên đùi"): jump up, a smitten face, hop down.
- **Script words:** "gọi lên đùi", "vỗ đùi gọi", "cho nhảy lên đùi" — script.py puts that pet on the floor in the sitter's plane; and the
  first words for `putDown`: "bà: [thả xuống]" / "[đặt xuống]" / "[cho xuống]".
- **tools/scene.py** checks the carry options (`{ "jump": true }` only).
- **acting_check:** a jump carry is measured for its arc — mid-way the pet's body rises ≥ 3 % of the sitter's height above the straight line
  from the floor to the chest.

**Physiotherapy** (wave 73, people with a pet) — the last clinic job from the action audit. The laser pen is drawn in hand only while it is
used; the laser spot and the "relaxed" curls are drawn on the pet only while they show.

- **New actions** (hands-on care — the person stands at the head end of the pet; the far hand stays down while working so the pet's face
  is not covered):
  - `flexLeg(pet, { reps })` — the front paw held and lifted, the leg stretched out and bent back, 2–6 times.
  - `massagePet(pet, { hold })` — small circles on the scruff; the pet half closes its eyes, curls by its head.
  - `laserTherapy(pet, { hold })` — a laser pen just over the pet's side, a glowing red spot on the fur.
- **Combo `rehabSession`** ("vật lý trị liệu"): massage, flex the leg, laser, nod.
- **Script words:** "gập duỗi chân", "tập chân", "xoa bóp", "mát xa", "chiếu laser".
- **acting_check `physio73`** (`c73` of set3d careProbe): a hand at the front paw, the leg out and bent on the beat, put down after; the hand
  at the scruff, eyes half closed and the curls showing, gone after; the pen tip just over the red spot, the laser off and the pen away after.
- **Checks:** `tools/ci/w73.py` (an exam room with a dog, a cat and a rabbit; the combo; a text script; wrong steps refused), a block in
  `tools/check.html` and catalog rows.

**Comic faces** (wave 72, people) — the expressions short comedy videos lean on, each with a cartoon mark drawn on the head only while it
shows (built the first time it is needed, so nobody else's SVG changes).

- **New expressions** for `express` and a turn's `"mood"`: `smug` (a sparkle by the eye, arms folded), `scared` (blue lines on the forehead,
  fists under the chin, trembling), `disgusted` (the lower face goes green, a palm up, leaning away), `smitten` (heart eyes, little hearts
  floating up, hands clasped). Spoken with that mood, the mark stays on through the line. They are not "strong" moods for the camera (a
  close-up of the speaker could cut the listener at the frame edge), so a spoken line keeps the usual two-shot.
- **New action** `cough({ times })` for people — a fist up by the chest, the head jerking forward, a puff from the mouth at each cough. A
  pet's `cough` is unchanged.
- **Combos** `fallInLove` ("say nắng") and `bitterMedicine` ("thuốc đắng").
- **Script words:** moods "tự đắc", "đắc ý", "vênh mặt", "sợ", "hoảng sợ", "ghê tởm", "kinh tởm", "mê mẩn", "say mê", "phải lòng"; "[ho]" (a
  person's cough; a pet keeps its own), "ho khan", "ho sù sụ".
- **acting_check `face72`** (`c72` of set3d careProbe): the person's face is on screen and the mark shows while the face is held, then it is
  gone; a puff and a forward jerk at each cough, nothing left after.
- **Checks:** `tools/ci/w72.py` (a living room with all four moods and a cough; the combos; a text script with a dog that still coughs its way;
  wrong steps refused), a block in `tools/check.html` and catalog rows.

**Follow-up visit** (wave 71, people with a pet) — the clinic jobs that were still missing. The wound, the stitches and the tartar are drawn on
the pet only while the person works on it; the gauze pad and the scaler only while they are in hand.

- **New actions** (hands-on care, like `checkGums` — the person stands at the head end of the pet):
  - `cleanWound(pet, { hold })` — a red wound with dirt on the pet's side; a gauze pad dabs it clean, the pad browning.
  - `removeStitches(pet, { stitches })` — a healed cut with blue stitches; the grooming scissors snip them out one by one.
  - `dentalScale(pet, { strokes })` — the lip lifted (as in `checkGums`), yellow tartar on the teeth, a scaler scrapes it off. Dogs and cats.
- **Combo `followUpVisit`** ("tái khám vết mổ"): clean the wound, snip the stitches, nod.
- **Script words:** "rửa vết thương", "thay băng", "cắt chỉ", "tháo chỉ", "cạo vôi răng", "lấy cao răng".
- **acting_check `clinic71`** (`c71` of set3d careProbe): the pad at the wound and the dirt gone; the scissors at the cut at each snip and the
  stitch count going down one by one; the scaler at the teeth, the tartar shown and then gone; tools put away afterwards.
- **Checks:** `tools/ci/w71.py` (an exam room with a dog and with a cat; the combo; a text script; wrong steps and a rabbit's teeth refused), a block
  in `tools/check.html` and catalog rows.

**Dog tricks** (wave 70, dogs only) — the tricks of dog videos. The props (a biscuit, a plate with a drumstick) are drawn by the dog only while
they are used.

- **New actions:**
  - `playDead(hold)` — "bang!": on its back, legs stiff in the air, tongue out, eyes shut, one peek; then springs up wagging.
  - `balanceTreat(hold)` — sits still with a biscuit on its nose, then flips it up and catches it.
  - `dashAround(laps)` — the zoomies: races away and back, ending on the same spot facing the same way (a full shot, not a close one).
    The older combo `zoomies` (chase the tail, jump, pant) is unchanged.
  - `stealFood(bites)` — sneaks up to a plate, snatches a drumstick, gulps it down, then gives the guilty look.
  - `walkOnHindLegs(distance)` — up on the hind legs (the cat's upright stance of wave 67, now also for dogs), front paws paddling; then
    back on all fours.
- **Combo `dogTricks`** ("chó làm xiếc"): balance a treat, walk on the hind legs, play dead.
- **Script words:** "giả chết", "giữ bánh trên mũi", "chạy điên", "ăn vụng"; a dog's "đi hai chân" is `walkOnHindLegs` (a cat's stays `walkUpright`).
- **acting_check `tricks70`** (`c70` of set3d careProbe): on its back with the legs up and the peek; the biscuit on the nose, flipped, caught;
  far from the spot and back on it; the drumstick on the plate, in the mouth, eaten, the guilty look, nothing left; up on the hind legs for the
  distance asked, then down. `playDead` is measured like `rollOver` (paws up, not on the floor).
- **Checks:** `tools/ci/w70.py` (a living room; a poodle facing left; the combo; a text script; wrong steps and other species refused), a block in
  `tools/check.html` and catalog rows.

**Comic reactions** (wave 69, people and pets) — the big cartoon reactions of short comedy videos. Nothing is held: the effects (a puff of
breath, a spray, steam, a ring of stars) are drawn by the character only while they last.

- **New person actions** (alone; `stompFeet` and `faint` from standing):
  - `sigh({ hold })` — a breath in, then a long sigh out: shoulders sag, the head drops, a puff of breath drifts from the mouth.
  - `sneeze({ times })` — "ah… ah… CHOO!": head back, eyes squeezing, then a snap forward with a spray of droplets. A pet's `sneeze` is unchanged.
  - `stompFeet({ stomps })` — red-faced, fists pumping, the feet stamping left and right, steam puffing off the head.
  - `faint({ hold })` — a hand to the chest, the eyes rolling up, a wobble, down onto the floor with stars circling over the head; then back up.
- **New pet actions** (cats and dogs; a rabbit is refused):
  - `stare(hold)` — the judging stare: wide eyes, big round pupils (new channel `glare69`), perfectly still but for the tail tip.
  - `turnAway(hold)` — the sulk: sits with its back turned, chin up, eyes shut, one glance back over the shoulder; then turns back.
- **Combos** `tantrum` ("ăn vạ": stomp, sigh, faint) and `sulk` ("dỗi hờn": stare, then turn away).
- **Script words:** "thở dài", "hắt xì", "dậm chân", "ngất xỉu", "lườm", "dỗi", "quay lưng" and more.
- **acting_check `react69`** (`c69` of set3d careProbe): the puff, the spray at each sneeze, a foot lifted at each stomp and the steam, lying on
  the floor with the stars and standing again, no effect left afterwards; for pets (`r69`), the wide eyes and big pupils, the back turned, the
  glance back, and the facing restored.
- **Checks:** `tools/ci/w69.py` (a living room; the same facing left, done by a man; the combos; a text script; wrong steps refused), a block in
  `tools/check.html` and catalog rows.

**Daily life in a Vietnamese home** (wave 68, people) — six everyday chores and a family meal, each drawing its own things and clearing them after.

- **New actions** (all alone, from standing; `fanSelf` also seated; items held are put away and taken out again):
  - `eatWithChopsticks({ bites })` — a rice bowl under the chin; the chopsticks carry rice to the mouth, then the person chews.
  - `cook({ times })` — a mini gas stove on a small table with a pan; the spatula stirs, the food jumps, then a taste.
  - `sweepFloor({ strokes })` — a long broom in both hands pushes a pile of dirt along the floor.
    - The bend and the broom's angle are fitted to the person's arms.
    - A person with short arms holds the broom higher up the handle (new channel `slide68`), so the head stays on the floor.
  - `fanSelf({ hold })` — a woven hand fan by the cheek, with lines of wind.
  - `waterPlants({ hold })` — a watering can tipped over a potted plant; water falls and the leaves perk up.
  - `hangLaundry({ items })` — shirts from a basket onto a washing line; they stay on the line until the end.
- **Combo `familyMeal(pet)`** ("bữa cơm gia đình"): eat, give the pet a treat, then one more bite.
- **Script words:** "ăn cơm", "nấu ăn" / "xào", "quét nhà", "quạt", "tưới cây", "phơi đồ" and more.
- **acting_check `home68`** (`c68` of set3d careProbe):
  - the chopstick tips at the mouth;
  - the spatula in the pan;
  - the broom head on the floor and the pile moved;
  - the fan by the face;
  - the spout over the pot and the plant perking up;
  - the shirts hung one by one;
  - nothing left behind afterwards.
- **Checks:** `tools/ci/w68.py`, which covers:
  - a living room;
  - the same chores facing left, done by a man;
  - the combo;
  - a text script;
  - wrong steps refused.
  - Also a block in `tools/check.html` and catalog rows.

**A cat on two legs like a person** (wave 67, cats only) — the cartoon cats of TikTok that stand and act like people.

- **New stance `standUpright`:** the cat rises onto its hind legs and stays up, the way `sitDown` stays seated.
  - The shoulders sit straight over the hips, the head is on top, and the front legs hang as arms.
  - It is a new channel (`up67`); the rig blends the hips and shoulders toward the upright pose.
  - `dropToFours` brings the cat back down, and so do `standUp`, `sitDown`, `lieDown` and `sleep`.
  - An ordinary `walk`, `enter`, `exit` or `sniff` drops to all fours first, then rises again.
- **Gestures:**
  - `walkUpright(distance)` — a two-legged walk with the arms swinging.
  - `pawPoint` — points with a front paw.
  - `crossArms` — paws folded across the chest; new elbow channels `tnCo67` / `txCo67`.
  - `facepalm` — a paw drawn over the face.
  - `pawTalk` — the mouth moves and a paw gestures; there is no voice yet.
  - A gesture started on all fours rises first and drops back down at the end.
- **Shared names:** `crossArms` and `facepalm` are also person actions. `tools/scene.py` sends them to the cat only when a pet does
  them, so a person's "khoanh tay" is unchanged.
- **Combo `catLecture`** ("mèo dạy đời"): talk, point, fold the arms, then drop to all fours.
- **Script words:**
  - "đứng hai chân" means `standUpright` for a cat; for a rabbit it is still `periscope`.
  - Other words: "đi hai chân", "chỉ tay", "khoanh tay", "ôm mặt", "khua tay", "về bốn chân".
- **acting_check:**
  - upright: the head right above the body (2 % off sideways, against 16 % on all fours);
  - point: the paw held out ahead;
  - arms folded: the paw at the chest;
  - facepalm: the paw over the face;
  - talk: the paw moving;
  - walk: the distance covered.
- **Checks:** `tools/ci/w67.py` (living room, a TikTok text script, wrong steps refused), a block in `tools/check.html`, and catalog rows.

**Cat mischief** (wave 66, cats only) — five new actions and a combo, each with props the cat draws only while it uses them.

- **`knockOff(taps = 2)`** — a glass at the edge. The cat taps it 1–4 times, stares at you, then pushes it over, and it
  tips and spills. A cat `"on"` a table knocks the glass off the edge instead: `tools/scene.py` gives `{ fall: true }`
  and a looser close shot (fill 0.68), so the table stays whole in the frame.
- **`catchMouse(hold = 1.2)`** — a toy mouse. The cat crouches, wiggles, pounces and pins it.
- **`bringGift(distance = 0)`** — the mouse in its mouth. The cat trots forward, drops it and sits proud.
- **`startledJump(hold = 1)`** — a cucumber behind the cat. It leaps straight up, then lands arched and hissing.
- **`scratchPost(times = 4)`** — a scratching post. The cat rears up and claws down it; shreds fall, and claw marks stay
  while it scratches.
- **Combo `catChaos`** — `catchMouse`, `bringGift`, `knockOff`.
- **Script words:**
  - actions: "gạt ly", "bắt chuột", "mang quà", "giật mình nhảy dựng", "cào trụ"
  - combo: "mèo nghịch", "mèo quậy"
- **Camera:** props marked `data-in-frame` are framed with the pet. The falling glass drops the mark, so the camera does
  not follow it under the table.
- **acting_check:** checks that the paw reaches the glass, the glass tips at least 60°, the cat leaves the floor, the
  paws are up on the post, and props are gone afterwards. In a vertical frame a pet also counts as "big enough" when it
  fills 45 % of the frame width.
- **Checks:** `tools/ci/w66.py` (living room, the table fall, a TikTok text script, wrong steps refused), a block in
  `tools/check.html`, and catalog rows.

**The cat no longer shows through the box** (wave 65, `sitInBox`).

- **Cause:** the light-and-shade layer on a character is masked by its body shape and drawn last, so it also
  shaded the part of the cat hidden behind the front of the box. The cat's body showed through as a faint shape.
- **Fix:** a part drawn over the body can now be marked `data-occlude`, and the shading mask cuts it out. The
  front of the box is marked this way.
- **Box shape:** the front panel reaches 8 units lower, so the paws no longer poke out under the box.
- **Check:** a test in `tools/check.html`.

**Two framing fixes for vertical videos** (wave 64).

- **A cat in a box** (`sitInBox`, its own close shot):
  - The camera now measures the box as well. The box is drawn outside the pet's body group, so before, the
    camera's sideways nudge around the sofa pushed the box (and the cat sitting in it) past the right edge.
  - In a vertical frame the camera pushes in while the cat sits in the box and pulls back before it jumps out.
    The cat is now 38 % of the frame height instead of 27 %.
- **One person's medium shot that could only be as wide as the full shot** (a child talking in front of the TV
  in a vertical frame): before keeping the full shot, the camera now tries two more things.
  - A sideways nudge of up to 240 units, at the medium distance.
  - If that does not work, a close shot.
  - Scenes that already got a medium shot are unchanged.

**A close-up hook at the start of a TikTok video** (wave 63). With `"captions": "tiktok"`, a video that opens on a
pet's own action (for example `mèo: [chui hộp]`) is in close-up from the first frame. Before, it showed the
whole room for 1.6 s first and only then cut in, and viewers swipe away in that time. In this case, the
"opening" moment in `moments.json` is marked `close`. The question about furniture being fully in the frame is
dropped, and `acting_check` lets minor furniture be cut by the edge there. Ordinary videos keep the wide
opening shot.

**TikTok-style vertical videos** (wave 62). Captions that read like TikTok / Reels / Shorts.

- **`"captions": "tiktok"`** in a scene file:
  - big bold white words with a thick black outline and no box;
  - a few words at a time (about 22 characters a chunk in a vertical frame, 34 in a horizontal one);
  - the word being said in yellow, and each chunk pops in.
  - Vertical frame: centred, 17 % down — above the characters and below the app's tab bar. Horizontal frame:
    bottom centre.
  - Any other value is refused.
- **Runtime** `captions(talk, element, { karaoke, pop })`:
  - `karaoke`: a colour, or `true` for yellow. Each word goes into a `<span data-caption-word>`. The lit word
    follows its share of the chunk's spoken time — not the extra time a chunk stays up to be read. It works when
    seeking backwards too.
  - `pop`: each chunk scales 0.86 → 1.
- **Text scripts**:
  - `khung: tiktok` gives a 1080×1920 frame with TikTok captions.
  - `phụ đề: tiktok | bật | tắt` sets the captions in any frame.
- The phone point-of-view screens keep clear of the bigger caption band.
- CI: `tools/ci/w62.py`; the check page tests the karaoke and pop.

**Inpatient ward** (wave 61). Three new person actions and a combo for pets staying in.

- **New person actions** (`runtime/person/ward61.js`, the pet's side in `runtime/pet/ward61.js`):
  - `hangDrip(pet)`: a drip stand appears behind the pet's shoulders and the IV bag is hung on its hook. The line is
    run down to the near front leg and taped there. Stand, bag and line stay on the pet. The stand sits at the
    shoulders, not the hips: from the head end the hand could not reach a hook over the hips.
  - `bottleFeed(pet, { hold })`: the chin held and a small milk bottle's teat in the mouth. The pet sucks with
    half-closed eyes while the milk goes down.
  - `testMilk({ hold })`: alone. The bottle is shaken and a drop of milk falls on the inside of the other wrist.
    The teat is placed over the wrist by measuring the drawn bottle and hand, as `fillSyringe` does.
  - The tools, stand, bag and line are built on first use. The bag has no words; no drug or dose is shown.
- **Combo** `wardRound(pet)`: test the milk, feed, hang the drip, nod.
- **Scene tool** (`tools/scenelib/ward61.py`): the two pet steps are hands-on care like `drawBlood`; `testMilk` is
  measured on its own. `acting_check` `ward61` checks:
  - the bag in hand, then at the hook, then hanging; the line taped, and everything still there two seconds later;
  - the teat at the mouth and the pet sucking;
  - the teat right above the wrist, and the drop on it.
- **Script words**: "→ chó: truyền dịch", "cho bú bình", "[thử sữa]", "→ chó: chăm sóc nội trú".
- CI: `tools/ci/w61.py`; the check page gets a wave 61 block.

**After an operation** (wave 60). Three new person actions and a combo for the recovery ward.

- **New person actions** (`runtime/person/recovery60.js`, the pet's side in `runtime/pet/recovery60.js`):
  - `takePulse(pet, { hold })`: fingers on the pet's side behind the front leg, the other wrist's watch raised; the
    eyes go from the watch to the pet while the lips count (no number shown).
  - `checkGums(pet, { hold })`: the chin held up, a finger lifts the lip at the corner of the mouth; pink gums and
    two teeth show, then hide again. Dogs and cats; a rabbit is refused.
  - `coverBlanket(pet)`: a folded blue blanket laid on the scruff and drawn down the back; it spreads over the body
    and stays on the pet. The other hand tucks it in.
  - The blanket, the gums and the folded blanket in hand are built on first use.
- **Combo** `recoveryCare(pet)`: pulse, gums, blanket, nod. It ends with a nod, not a stroke: the person stands at
  the pet's head, and a stroke from there hid the head.
- **Scene tool** (`tools/scenelib/recovery60.py`): all three are hands-on care like `drawBlood`. `acting_check`
  `recovery60` checks:
  - the fingertips on the side and the watch raised while counting;
  - the finger at the lip and the gums showing;
  - the folded blanket in hand, then spread on the pet, and still there two seconds later.
  - While counting the pulse the person looks at the watch, so gaze is measured only at the moments they look at
    the pet.
- **Script words**: "→ chó: bắt mạch", "xem lợi" / "kiểm tra nướu", "đắp chăn", "→ chó: chăm sóc hồi sức".
- CI: `tools/ci/w60.py`; the check page gets a wave 60 block.

**Before an operation** (wave 59). Four new person actions and a combo for the surgery prep room.

- **New person actions** (`runtime/person/surgery59.js`, the pet's side in `runtime/pet/surgery59.js`):
  - `shaveSpot(pet, { hold })`: the near front paw lifted, a small clipper runs down the leg (buzz lines, falling
    tufts); a pink shaved patch appears and stays on the leg.
  - `disinfect(pet, { hold })`: the paw lifted, an iodine-soaked cotton ball in forceps dabbed three times on the leg;
    a brown-orange mark appears and stays.
  - `oxygenMask(pet, { hold })`: a clear mask with a green tube held over the snout; breath fogs it, the pet's eyes
    half close; the mask is lifted off again. The other hand stays down — reaching over the pet covered its face.
  - `fillSyringe({ hold })`: alone — a vial held upside down, the needle through its cap, the syringe fills; then a
    drop pushed out at the tip. The needle is placed by measuring the drawn syringe and vial (the arm model alone
    missed by 4 % of the height), away from the spot right under the shoulder where the elbow flips.
  - The tools, the shaved patch and the iodine mark are built on first use. No drug, dose or diagnosis is shown.
- **Combo** `surgeryPrep(pet)`: fill the syringe, shave, disinfect, oxygen mask, nod.
- **Scene tool** (`tools/scenelib/surgery59.py`): the three pet steps are hands-on care like `drawBlood`;
  `fillSyringe` is measured on its own. `acting_check` `surgery59`: the clipper / swab at the leg, the paw up, the
  patch and the mark staying on the leg, the mask at the snout and the pet calm, the needle in the vial cap, the
  syringe full, the drop.
- **Script words**: "→ chó: cạo lông chân", "sát trùng", "thở oxy", "[rút thuốc]", "→ chó: chuẩn bị mổ".
- CI: `tools/ci/w59.py`; the check page gets a wave 59 block.

**Reception and software** (wave 58). Five new person actions and a combo for the front desk.

- **New person actions** (`runtime/person/desk58.js`):
  - `scanCustomerQR(customer, { hold })`: the hand-held scanner aimed at the QR code on the phone the customer holds
    out; a red beam on the code, "beep", a "✓ Check-in" card; a smile and a nod.
  - `showQR(to, { hold })`: the customer's part — a QR code on the phone screen, held out at the meeting point of the
    two (a put-away phone is taken out and put back).
  - `answerDeskPhone(text, { dur, rings, top })`: a desk phone on the counter rings; the handset is lifted to the side
    of the head, the words are said into it (or listening, nodding), then it goes back. The words are a caption line
    that starts once the handset is at the ear.
  - `takeQueueNumber({ number })`: a ticket kiosk beside the person — press the red button, tear the ticket off, hold
    up the number.
  - `labelMedicine()`: a label pressed and rubbed onto the medicine bag in hand; it stays on the bag.
  - The tools, the QR code, the label, the desk phone and the kiosk are built on first use.
- **Combo** `appointmentReminder(customer)`: the reminder of the vaccine date buzzes on the customer's phone, the
  receptionist scans the QR code they show, opens the vaccination booklet at that date, puts it away, nods.
- `vaccineCard(target, { keep: false })`: close the booklet and put it away (default: kept in hand for `handOver`).
- **`acting_check` fix**: `handOverBag` counts only medicine bags in the hands — a phone in the other hand made it
  report "2 bags drawn".
- **`vaccineCard` / `showScreen` fix**: held in the LEFT hand, the spot to point at (the next date on the right page)
  fell right in front of the right shoulder and the right index finger stopped above it (4 % of the height off). The
  booklet / tablet now moves out towards the holding hand until the spot is as far from the pointing shoulder as with
  the right hand.
- **Scene tool** (`tools/scenelib/desk58.py`):
  - `["scanCustomerQR", "@khach"]` alone in a turn: the customer steps up to the counter and does `showQR` at the
    same time; a phone put away in the hand towards the receptionist is given (a phone already held in the far hand
    moves to the near hand when it is free);
  - `labelMedicine` gets a put-away bag (in the hand towards whoever it is handed to later) and may be followed by
    `handOverBag`; `answerDeskPhone` puts its phone on the nearest counter.
  - A customer who is scanned and later takes a medicine bag keeps the put-away bag in the near hand and the phone in
    the far hand: `showQR` holds it across the chest, the scanner aims there. A person who holds something else (a phone
    for the reminder) and is handed a bag gets the bag put away in the hand towards the giver (before: an error).
- **Runtime**: `scanCustomerQR` / `showQR` in a conversation aim at where the other person stands during that turn
  (as `scanBarcode` does), so a customer who walked up first is met; the scanner aims where the customer's hand can
  actually reach.
- **`tools/acting_check.py`** measures (`desk58`): the QR code on the phone and big enough, the red beam on the code, the
  beep; the desk phone ringing, the handset at the side of the head and back on the phone; the kiosk, the fingertip on
  the button, the ticket coming out and in hand with its number; the bag, the label in hand, the label on the bag.
- **Script words**: "quét mã QR" / "quét mã check-in", "cho xem mã QR", "nghe điện thoại bàn" / "nghe máy", "lấy số" /
  "lấy số 12", "dán nhãn", "nhắc lịch tiêm" (combo).
- **Checks**:
  - CI `tools/ci/w58.py`: a reception scene with all of them, the combo and a text script build and pass
    acting_check; wrong steps are refused.
  - `tools/check.html`: the beam on the QR code, the beep, the ringing phone and the handset at the head, the button,
    ticket and number, the label staying on the bag, refusals.

**At home** (wave 57). Three new person actions and four pet actions — looking after a pet at home, and the symptoms
owners film.

- **New person actions** (`runtime/person/home57.js`):
  - `playWand(pet, { hold })`: a feather wand danced in front of the pet's face, high and low, the feather swaying.
    The pet bats at it with a front paw and its head follows the feather.
  - `scoopLitter({ times })`: squat by a litter tray (the person draws it on the floor while working), scoop the
    litter, lift a clump, sift, tip it into a bag held in the other hand; 1–4 rounds.
  - `pickUpPoop()`: a bag over the hand, squat, grab the poop on the floor, stand, tie the bag.
  - The tools (wand, scoop, bag) are built on first use and point straight down when squatting.
- **New pet actions** (`runtime/pet/home57.js`):
  - `vomit(times)` (dogs, cats): retches, then a puddle on the floor in front of the mouth; licks its lips, tired.
  - `refuseFood(hold)` (all species): sniffs the bowl, turns its head away, sits sad.
  - `useLitter(hold)` (cats): a litter tray round its paws, squats with the tail up, scratches the litter over.
  - `waitAtDoor(hold)` (dogs, cats): sits, ears up, tail sweeping, a half rise at a sound.
  - A sitting pet that stands up first now takes the same time as a standing one, so the scene tool knows when each
    part happens.
- **Scene tool** (`tools/scenelib/home57.py`): `playWand` is hands-on care (the person walks to the pet's head);
  `scoopLitter` / `pickUpPoop` are done alone from standing; options and species are checked.
- **`tools/acting_check.py`** measures:
  - the feather in front of the face, and the paw swipe;
  - the scoop in the tray, the clump on the scoop, the clump in the bag;
  - the poop on the floor, then in the bag, and the knot;
  - the pet's puddle, the head turning away from the bowl, the squat and the scratching in the tray, sitting at the door.
- **Script words**: "chơi cần câu", "xúc cát", "nhặt phân", "nôn" / "ói", "bỏ ăn" / "chán ăn", "đi vệ sinh" /
  "đi khay cát", "chờ ở cửa" / "đợi chủ".
- **Checks**:
  - CI `tools/ci/w57.py`: a living-room scene with all seven, the same facing left, and a text script pass
    acting_check; wrong steps are refused.
  - `tools/check.html`: the wand and the pet's paw, tray / clump / bag, poop / bag / knot, the puddle, the litter
    tray and the scratching, sitting at the door, refusals.

**Spa and accessories** (wave 56). Five new person actions, a combo, four pet accessories.

- **New actions** (`runtime/person/spa56.js`, the pet's side in `runtime/pet/spa56.js`):
  - `tieBow(pet, { color })`: a ribbon bow set on the head between the ears, two twists, then a look with the head
    tilted. Dogs, cats, rabbits.
  - `sprayPerfume(pet, { hold })`: three puffs of mist on the back. The pet squints, sneezes and shakes its head;
    the coat sparkles a moment.
  - `putOnBandana(pet, { color })`: a triangle bandana against the collar, tied behind the neck, the point smoothed
    down the chest.
  - `putOnHarness(pet, { color })`: over the head, the strap over the back, clipped under the chest; a ring on the
    back.
  - `dressPet(pet, { color })`: a little striped shirt over the head, pulled along the back, a paw through the
    sleeve.
- **The items stay on the pet**, in their colour: pink, red, blue, yellow, green or purple. Bandana, harness and
  shirt are for dogs and cats.
- **Colour is a timeline channel**, so two bows in two colours each show their own colour when you seek back.
- **Starting with them:** `wear('bow' | 'bandana' | 'harness' | 'shirt')` and `"wears"` give default colours. A
  person who puts the same item on replaces its colour.
- **Combo** `spaFinish(pet)`: blow-dry, bow, perfume, then a selfie with the pet.
  - Combos now fill `"$name"` inside an options object (`{ "with": "$pet" }`), in `runtime/combos.js` and the
    scene tool.
- **Camera**: in a landscape frame, `["takeSelfie", 1.6, { "with": "@name" }]` is now a medium shot of both people
  (or person and pet). Before, it was a full shot of the room with two small figures. A portrait frame keeps the full
  shot, because the medium one cuts the person taking it at the edge.
- **Scene tool** (`tools/scenelib/spa56.py`):
  - colours, holds and options are checked;
  - bandana, harness and shirt on a rabbit are refused;
  - one pet per person for each item;
  - moments.json now carries a care step's `color`.
- **`tools/acting_check.py`** measures:
  - the item in hand at the head or neck;
  - the item staying on the pet, in the right place and the right colour;
  - the mist, and the sparkle.
- **Script words**: "thắt nơ" (+ colour: "thắt nơ tím"), "xịt thơm", "đeo khăn cổ đỏ", "đeo yếm", "mặc áo vàng",
  "hoàn thiện spa" (combo). Cast-line options: "chó (poodle, đeo nơ)", "khăn cổ", "đeo yếm", "mặc áo", "rọ mõm".
- **Checks**:
  - CI `tools/ci/w56.py`: the scene, the combo (with a medium selfie shot) and a text script pass acting_check;
    wrong steps are refused.
  - `tools/check.html`: each item on the pet in its colour and place, two bows in two colours, mist and sparkle,
    worn defaults, refusals.

**Clinic procedures** (wave 55). Six new person actions, a combo, a held item and a pet accessory.

- **New actions** (`runtime/person/clinic55.js`, the pet's side in `runtime/pet/clinic55.js`):
  - `drawBlood(pet, { hold })`: the far hand lifts the front paw, the needle goes into the front leg (the pet winces),
    blood rises up the syringe.
  - `oralSyringe(pet, { hold })`: the chin tilted up, a needle-free syringe at the corner of the mouth, the dose pushed;
    the pet licks its lips after.
  - `spotOn(pet, { hold })`: fur parted, three drops between the shoulder blades; a wet mark stays on the scruff.
  - `putMuzzle(pet)` / `removeMuzzle(pet)`: a basket muzzle slipped onto the snout and buckled behind the ears; it stays
    on until removed. Dogs and cats; a rabbit, or removing a muzzle that is not on, is an error.
  - `rapidTest(to, { result, hold })`: a test kit and a dropper, two sample drops, the wait, the kit raised. Line C
    shows, and line T only for `result: 'pos'`. There are no diagnosis words on the kit. The result is a timeline
    channel, so two tests on one kit show their own lines.
- **Item** `testKit` (given put away when the person has none). **Accessory** `wear('muzzle')`, `"wears": "muzzle"`.
- **Combo** `bloodTestVisit(pet, owner)`: draw blood, rapid test for the owner, explain, nod.
- **Scene tool** (`tools/scenelib/clinic55.py`): steps, options and hold ranges are checked. A muzzle on a rabbit,
  `removeMuzzle` with no muzzle on, a test with both hands full, or a pet as the test's listener is refused.
  `tools/acting_check.py` measures the needle at the leg, the blood, the dose, the drops and the mark, the muzzle
  on and off, and the kit lines.
- **Script words**: "lấy máu", "bơm thuốc" / "cho uống thuốc nước", "nhỏ gáy" / "nhỏ ve", "đeo rọ mõm", "tháo rọ mõm",
  "test nhanh" / "test nhanh âm tính" / "test nhanh dương tính" (with or without "→"), "bác sĩ → chó → chủ: lấy máu làm test" (combo).
- **Exam-room text scripts** (`chó (corgi, trên bàn)`): the pet on the table faces the person who works on it, and the
  second person (the owner) stands across the table instead of 400 behind that person. Before, the vet walked round to
  the pet's head on the far side, and a test kit shown to the owner was cut away to a close-up of the owner.
  `putMuzzle`: the near hand drops away from the face once the muzzle is on.
- **Checks**: CI `tools/ci/w55.py` (an exam scene with all six, the combo and a text script pass acting_check; wrong
  steps are refused); `tools/check.html` (blood, dose and lick, mark, muzzle on/off, C/T lines, refusals).

**Script words for 18 more person actions**: "viết" / "ghi chép" (write), "chắp tay" (wai), "ôm đầu" (headInHands),
"giải thích" (explain), "mời" (present), "gọi điện" (call), "nhấc máy" / "đặt máy xuống", "cho xem điện thoại",
"bấm điện thoại", "có thông báo", "lấy đồ ra" / "cất đồ". A person who uses the phone in a script is given one,
shown. SKILL.md lists the wave 53 dogs and the person-action count is 159.

**Fix: two more reception text-script bugs.**

- *The customer had no free hand for the change.* "khách: [quét mã]" then "thu ngân → khách: thối tiền" stopped with "no free hand to
  receive the banknotes": only the giver of `giveChange` / `stampCard` was given the item. `tools/script.py` now also gives the
  receiver a put-away one (cash or a stamp card) in the left hand, next to what they already hold.
- *The person walked to was cut by the frame edge.* When the tool inserts a step up to a PERSON (`walk_into_reach`, "steps
  closer to": a pat on the shoulder, comfort, a hand-over) and the shot before did not have that person in it, the director now
  changes the shot after 1 s, as a written `walk` already did (`tools/scenelib/script_turns.py`). Before, the medium shot of the
  line before held 2.5 s while the speaker walked toward someone half out of the frame. A shot set by hand (`view`) or one that
  already has the person is kept (the wave 50 B till scene); steps to pets, counters, shelves and cages are unchanged.
- *Spacing with no receptionist.* Without staff the first person now stands where the receptionist would (x −380) and the next at
  x 120, as with staff. A medium shot of someone in front of the counter takes the whole counter in, so a neighbour 300 or 400 away
  was cut by the right edge.
- `tools/ci/w54.py`: parts `cashier54` and `greet54` build both text scripts and require no frame-edge note.

**Fix: where people stand at the reception** (text scripts, `bối cảnh: lễ tân`). Everyone used to be spread at x ±150,
z −560, so the person on the left stood inside the counter box and the camera cut the counter at the frame edge. Now
everyone stands in front of the counter at one depth (z −380, so hand-overs reach): a receptionist, clerk or cashier at
the end of the counter (x −380, a second one 260 further left), the others from x 120 to the right (400 apart, pets 240).
With no staff, the first person stands at x −380. A pet "trên quầy" still sets its own layout. `tools/ci/w54.py` (words54)
checks that nobody stands inside the counter.

**The front desk and the software screen** (wave 54). Four new person actions, a combo, four held items and a prop.

- **New actions** (`runtime/person/desk54.js`):
  - `showScreen(target, { hold, screen })`: a tablet goes up in front of the chest, zoomed to be readable. The index
    finger of the other hand touches the spot to look at, taps twice, and the eyes go to the listener and back.
  - `signForm(from, { hold })`: a clipboard or a tablet goes up in front of the chest. A pen (built on first use) runs
    along a signature line while the signature is drawn; then a look up and a nod. The signature stays.
  - `printReceipt(to, { printer, total })`: paper rises out of a printer's slot. The hand grips the top, tears it off
    and keeps the receipt for `handOver`.
  - `vaccineCard(target, { next })`: the vaccination booklet is opened, the finger goes on the highlighted next
    date, and the booklet is closed again and kept for `handOver`.
- **Pointing is measured on the drawing**: the fingertip and the pen nib are placed by measuring the real hand
  drawing, a few passes (within ~1 % of the person's height of the spot).
- **Items** (`runtime/desk54-items.js`):
  - `tablet`, with `screen`: `record`, `calendar`, `xray` or `sign` (generic screens, no real product UI);
  - `receipt` (fake total);
  - `vaccineCard` (fake next date);
  - `deskKit`: all three in one hand, each action picks its own. A receptionist who uses two or three of them is
    given one.
- **Prop** `printer`, a small receipt printer for a counter, with `prop.slot`.
- **Combo** `checkoutWithInvoice(customer)`: type, print, the customer pays by QR, hand the receipt over, wave.
- **Taking an item**: `take` with several put-away items takes the receipt or the booklet with the hand that holds
  it, when the giver has one. Every other case is unchanged.
- **Drawing order**: while a tablet, booklet or clipboard is in front of the chest, the shoulder strap (stethoscope)
  is drawn under the arms. Every other moment is unchanged.
- **Scene tool** (`tools/scenelib/desk54.py`):
  - items are given put away;
  - a printer is put on the counter box near the person;
  - the customer gets a put-away receipt and takes it with that hand.
- **Script words**: "cho xem lịch hẹn" / "cho xem màn hình" / "cho xem hồ sơ trên máy", "ký tên", "in hoá đơn",
  "cho xem sổ tiêm", "thanh toán in hoá đơn".
- **Checks**:
  - CI `tools/ci/w54.py`: a reception scene with all four actions and the combo scene pass acting_check; the script
    words; wrong steps are refused;
  - `acting_check` `desk54`: the fingertip on the spot, the pen on the signature line, the paper out of the printer,
    the torn receipt in hand;
  - a check page block.

**Auto camera and a pet lifted from the floor** (fix after wave 53).

- **Lifting a pet changes the shot early**: a beat where someone lifts a pet (`carry`, `weigh`, `putInCage`,
  `putInCarrier`) now changes the shot after 1 s, like a beat where someone walks. Not on the first turn of a scene:
  the opening wide shot already shows the pet.
  - Before, the medium shot of the line before held for 2.5 s, so the pet on the floor was out of the frame while the
    holder bent down.
- **A pet's close view keeps the pet in it**: the camera nudge that takes the whole TV into a pet's close view
  (`realNudge44b`) now only accepts a position where the pets of the shot stay whole in the frame.
  - Before, it could move the camera 160 units and push the cat out of its own close view.
- **Checks**: CI `tools/ci/w53b.py` builds a scene where a girl speaks, picks the dog up straight away, then the cat
  reacts; it must pass acting_check. `w53.py` uses the same order (speak, then carry).

**Four dog breeds common in Vietnam** (wave 53).

- **New species** (`loai: 'dog'`, every dog action):
  - `poodle_brown`: brown toy poodle with a curly coat all round, a curly topknot and puff ears;
  - `pomeranian` ("phốc sóc"): a round ruff, small ears, a short muzzle and a plume tail;
  - `chihuahua`: big upright ears, big eyes and a short muzzle;
  - `golden`: Golden Retriever with a long coat and feathered ears.
- **Dog head by breed** (`runtime/pet/dogs53.js`), set as data on the species:
  - `ears`: `big`, `small`, `puff` or `feathered`;
  - `ruff`, `coat: 'curly'`, `muzzle: 'short'`, `eyes: 'big'`, `blaze: false`.
  - The curly and long coat of the body use the wave 52 B body pieces.
  - A dog with none of these keeps the plain dog head: every earlier species and action is unchanged (golden markup compared).
- **The round build** works on all four.
- **Carrying**: the Golden is a big dog, so `carry` and the scene tool refuse it like a husky.
- **Script words**: "poodle nâu", "phốc sóc" / "phốc", "chihuahua", "golden".
- **Checks**: CI `tools/ci/w53.py` covers the scene and acting check, the breed features, the script words and the Golden refusal. A wrong dog ear or coat is refused.

**Pets held in the arms, cat breeds, and a round pet build** (wave 52).

- **Compact "cuddle" hold** (52 A). Every action that holds a pet in the arms uses it: `carry`, `weigh`, `offerCheek`,
  the seated and floor cuddles, `handOverPet` / `takePet`, the cage and carrier actions, and `struggle` in the arms.
  - **Pose**: the pet folds into a round bundle against the chest. Its head sits just under the holder's chin, the
    front paws rest over the forearm, the hind legs are tucked and the tail is wrapped down. Nothing sticks out sideways.
  - **Size**: taken from the holder. The pet's head is about half the holder's head, and the bundle at most about 0.9 ×
    the arms' width. The pet grows or shrinks gradually as it is lifted or put down, and children use a lowered
    forearm.
  - **Layers**: shoulder accessories (stethoscope, straps) go behind the held pet.
  - **Large dogs**: `husky`, `black_dog`, or any pet over 1.3 × the size of the yellow dog are refused by `carry` and by
    the scene tool, with a hint to kneel and stroke instead.
  - **Checks**: `acting_check` adds a `cuddle52` check for the bundle, head size, overhang, chin and layers.
  - **Camera**: framing includes the held pet.
- **Round build** (52 B). `build: "round"` works on every species: a bigger head, a shorter round body, short legs.
  - Where to set it: `createPet` / config, `rig.setBuild()`, scene `characters[].build`, or script words "dáng tròn".
  - The default build is unchanged.
  - Coat patterns are placed so they stay visible on the round body.
- **Breed features as config** (52 B), all optional:
  - ears: `fold`, `curl`, `tuft`;
  - long coat with ruff and fluffy tail (`coat: 'long'`);
  - flat face (`face: 'flat'`);
  - patterns: `mackerel`, `classic`, `spotted`, `ticked`;
  - colourpoints, mitts, bicolour, blaze and tail rings.
- **Eleven new cat species** (52 B): `tuxedo`, `american_shorthair`, `russian_blue`, `norwegian_forest`, `siamese`,
  `persian`, `maine_coon`, `ragdoll`, `bengal`, `scottish_fold`, `american_curl`. Each has Vietnamese script words
  (e.g. "xiêm", "ba tư", "tai cụp").
- **Golden**: every other action and every existing species in the normal build is unchanged.

**Cleanup: action groups register themselves** (wave 52 A). No action, pose or drawing changes. The action lists and
`list()` are identical to `main`, in the same order. So is the markup of every catalog row, sampled at six moments, for
all 12 pets and 7 people (`vet`, `nurse`, `surgeon`, `barista`, `boy`, `granny`, `pharmacist`). The one exception is
`useUltrasound`, which is not deterministic on `main` either: two runs of `main` differ in the last decimals of the
crouch.

- **Groups declare what they add.** `mix(Rig, class { … }, { lists, keep, labels })` (new `runtime/mix.js`, one copy for
  people and pets instead of two):
  - `lists` — the action lists each new action joins (`EXCHANGE: ['serveBowl']`). The ten `static { this.….push(…) }`
    blocks and three module-level pushes scattered through `rig-svg.js` / `rig-thu.js` are gone.
  - `keep` — state keys the return to rest (`_khep`) must leave alone: a bowl set down, gloves on, a trimmed coat, a
    pet in its cage. `_khep` used to name each of them by hand, so a new action that forgot to add its key there had
    its state silently snap back. They are now `RigSVG.KEEP`, filled by the groups.
  - `labels` — a pet action's display name.
  - `mix` refuses a list the rig does not have, a listed action without a method, and an unknown key.
  - Both rigs install every group in one loop, in a fixed order (the order of the lists).
- **Files named by feature, not by wave**: `runtime/person/{exam,leash,shop,feeding,phone}.js` (were `exam50a`,
  `leash49c`, `shop50b`, `feed50c`, `phone51`), `runtime/pet/{exam,leash}.js`, `runtime/shop-items.js`, and the
  first-person phone shot `runtime/phone-view.js` (was `runtime/phone51.js`, a name it shared with the `readPhone`
  group). Identifiers keep their wave suffixes for now.
- **Catalog and script words**: a `carry → handOverPet (pet → person)` demo row (the owner takes the cat). New script
  words "đi đều" / "diễu hành" (`march`), "đi thong thả" / "tản bộ" (`stroll`), "bước tại chỗ" / "dậm chân tại chỗ"
  (`stepInPlace`), "bồn chồn" / "lo âu" (`worry`).
- **Docs**: README counts (17 people, 12 pets, 12 expressions) and the group list. `shopCheckout` is added to the
  combo table in `references/actions.md`.

**Phone view: a first-person shot of a phone in the hand** (wave 51). A turn's `"view": { "phone": { … } }` cuts to the
holder's eyes in the 3D set and hides the holder for that turn, then cuts back.

- **The hand and the phone**: the hand is drawn flat in the house style, its skin and sleeve taken from the holder. It
  sways calmly; four fingers wrap the far edge and the thumb taps (with a ripple) and scrolls.
- **The screen** is HTML: a lock screen with a notification banner that expands into a generic chat thread (typing,
  bubbles, an optional chip and reply), or a home screen of generic icons. There are no real app logos, and no time,
  chip or reply unless the script gives them.
- **Framing**: the phone is about 52 % of the frame height, centred at 43 % in portrait. It moves below the scene's own
  captions automatically; `"avoid": [y0, y1]` keeps it clear of a video's subtitle band.
- **Runtime**: `VGCharacter.phoneView(el, opts)`, `set.eyeOf(rig)`, `set.hide(rig, seconds)`, and a new person action
  `readPhone(hold)`.
- **Script words**: "xem điện thoại", "[mở tin nhắn: Người gửi | tin …]".
- **Checks**: `acting_check` measures the phone in frame, the text clear of the subtitles and the fingers, the thumb on
  its target, and the holder hidden then shown. The CI case `tools/ci/w51.py` covers portrait, landscape, seeking and
  refused scripts.

**Exam room, pet shop, feeding and the pet carrier** (wave 50). Ten new person actions and one pet pose. Each comes
with script steps, Vietnamese script words, catalog rows, `tools/acting_check.py` measurements and CI cases
(`tools/ci/w50a.py`, `w50b.py`, `w50c.py`). New hand tools and parts are created on first use, so the markup of every
other character is unchanged.

- **Exam room** (50 A):
  - `palpate(pet, { part: 'belly' | 'flank' })`: both hands, fingers spread, press gently; the pet flinches a little,
    then settles.
  - `useUltrasound(pet, { screen })`: the pet lies on its side, gel goes on, a probe slides on its belly, and a generic
    scan picture appears (no numbers). The person glances at an `ultrasound_cart` picture cutout named in the script.
  - `lookMicroscope(target)`: an eye at the eyepiece of a `microscope` cutout, a hand on the focus knob.
  - New pet pose `lieOnSide()`.
  - The pet turns its tail to the person first, so the arms do not cross its face.
- **Pet shop and till** (50 B):
  - `takeFromShelf(shelf, { item, level })`: the person turns to the shelf, reaches the high, middle or low row, and
    reads the label held large in front of the chest.
  - New items `foodBag`, `treatBox` and `can`, with generic labels and fake prices.
  - `scanBarcode(item, { put })`: a hand scanner with a red beam, a beep and a price card. It takes the product from
    the customer, who hands it over automatically.
  - New combo `shopCheckout`.
  - Shelves are named set cutouts (`gondola_shelf`, `pet_food_shelf`, `medicine_wall_shelf`).
  - Faces at the till no longer cover each other; an `acting_check` row measures it.
- **Feeding and the pet carrier** (50 C):
  - `serveBowl(pet, { food: 'kibble' | 'water' })`: the person crouches, sets a bowl down and fills it. The pet comes
    and eats or drinks; the scene tool adds the pet's part. The bowl stays on the floor and can be picked up again.
  - Pet carrier props `carrierBack` / `carrierFront` and a holdable `carrier`.
  - New actions `putInCarrier(pet, carrier, { carry })`, `takeOutOfCarrier`, `pickUpCarrier` and `putDownCarrier`.
  - A pet can start in a carrier the owner is carrying (`"inCarrier"`).
  - `acting_check` now asserts that a pet stays fully opaque while it is put into or taken out of a carrier or cage.
- **Fix** (wave 49 B): `blowDry` / `trimFur` on a rabbit on the floor. The kneeling groomer now works from its tail
  end, so its face is no longer covered (it was 61–68 % covered, now 0 %).

**Boarding, grooming and dog walks** (wave 49). Five new person actions, each with pet reactions, script steps,
Vietnamese script words, catalog rows, `tools/acting_check.py` measurements and CI cases (`tools/ci/w49a.py`, `w49b.py`,
`w49c.py`).

- **Props by name in scripts** (49 A). A step can name a 3D-set cutout as `"@<name>"`, like a character.
  - `tools/scene.py` resolves it, walks the person beside it first, and refuses an unknown name, a character's name or
    a prop of the wrong kind.
  - The table is `PROP_STEPS` in `tools/scenelib/cage.py`: one row per action.
- **`putInCage(pet, cage)` / `takeOutOfCage(pet, cage)`** (49 A), for boarding check-in and check-out.
  - The person picks the pet up if needed, kneels at the cage, opens the barred door one-handed, sets the pet inside
    and closes the door. `takeOutOfCage` does the reverse and ends holding the pet.
  - New props `cage` (the inside, drawn behind the pet) and `cageFront` (the front frame with the door, drawn in front).
  - Script: a `set.cutouts` entry `{ "kind": "cage", "name": … }`, `["putInCage", "@meo", "@chuong"]`, and
    `"inCage": "chuong"` for a pet that starts inside.
- **`blowDry(pet, { hold })`** (49 B): a dryer nozzle with a visible air stream. The fur is blown about, the ears go
  back and the eyes squint; the coat turns from wet to dry and fluffy, so it follows `bathPet` / `towelDry`.
- **`trimFur(pet, { tool: 'scissors' | 'clipper', hold })`** (49 B): tufts fall as the tool passes along the back, and
  the coat ends neater.
  - The new hand tools (43–45) and the pet's tufts are created on first use, so the markup of every other character is
    unchanged.
- **`walkOnLeash(pet, steps, distance)`** (49 C): the person and the dog (or a cat on a harness) walk together.
  - The leash runs from the hand to the collar with a real length and a natural sag.
  - The dog trots ahead and sniffs once; the leash stays on, so `unleash` can follow.
  - Script: `["walkOnLeash", "@cho", 4, 300]` gives the person a leash if needed, adds the pet's part and updates both
    positions. Rabbits are refused.
  - Fixed: the leash now follows the pet it is clipped to (a state channel), so one person walking two pets in a scene
    draws the right leash.
- Every existing action is unchanged: every character × every action, hashed at 9 progress points, is identical to
  `main` for the sources and both bundles, with the new actions skipped (they shift the global id counters).
**CI checks only what a pull request touches** (wave 48). Every PR used to run the whole check, 35–45 min on the 4-core
runner: 2 scene cases at a time, and the check page sweeping every character × every action.

- New **`tools/scope.py`** splits the change by folder:
  - core (rigs, `runtime/index.js`, shared helpers, 3D set, drawing kits, scene builder, check tools, `configs/`,
    `vendor/`, the workflow, or any unknown file) → everything.
  - an action method → that action. A private helper or the file's module code → the whole group file.
  - a combo entry → that combo. A character → it and the characters built on it.
  - catalog rows → their actions. An example → that example. Docs → nothing.
- **`sh tools/check.sh --scope [BASE]`** runs only that:
  - the scene cases `--changed` picks, plus the names as words (new `check_scene.py --words`).
  - only the check-page units that test them. New page parameters: `?only=` (unit globs; skipped units are not
    listed, so the shard report still holds), `?actions=` (the sweeps test only these), `?fullCharacters=`.
- `tools/lint-examples.sh` takes example names.
- **`.github/workflows/check.yml`**:
  - A pull request runs `--scope origin/<base>` and lints only the examples it reaches.
  - A push to `main` runs everything.
  - Pushes to PR branches no longer start a second, duplicate run.
  - `.cache/` (case times and `uses`) is kept between runs, so the longest cases start first and `--changed` sees what
    each case built.
- Measured locally, one action's method changed (`thumbsDown`):
  - 60 s instead of about 5 min: 7 of 109 scene cases, and the page sweeps only that action on all 17 people.
  - A deliberate NaN in that action is caught.
- New check `scope48`.

**Combo partners run in the review sheet and the reels** (wave 48). A combo's `with` steps are what another character
does at the same time: the nurse holds the pet during `inject`, the pet opens its mouth, the kid dances along, the
customer scans the QR code. `sequence()` ran only the main character, so in `tools/actions.sh` and `tools/reel.py` the
other character stood still.

- `sequence()` now records them on the step (`line.data.steps[i].with`). The property is not enumerable, so the JSON
  of the steps and the main character's motion are unchanged.
- New `VGCharacter.partnerLines(line)` builds one sequence per other character, timed to its step.
  `tools/actions.html` and `tools/reel.py` run them.
- `tools/action-catalog.json`:
  - The `danceWithKid` and `comfortOwner` rows had copied the partner's part by hand in `personSteps`, which would now
    overlap it.
  - Their `personSteps` keep only the last move (`highFive`, `hug`), and a new `personStart` key starts them on time.
- New check-page unit `combo-with-partners`.
- `references/actions.md` documents `partnerLines`.

Catalog and docs catch up with the runtime.

- **`tools/action-catalog.json`**: ten new demo rows, so `tools/actions.sh` and `tools/reel.py` now show them.
  - People: `shine (pet)` and the combos `dischargePet` (the owner takes the pet), `assistedVaccination` (the nurse holds
    the cat), `checkoutCounter`, `partyTime`, `lazyAfternoon`, `rushToPet` and `tidyUp` (the mother takes the toy).
  - Pets: `enter → exit` and the combo `scaredPet` (it hides behind grandpa).
  - Every combo in `runtime/combos.js` and every action in the rigs' action lists now has a row.
- **`tools/reel.py`**:
  - Pet rows with a person now place that person beside the pet, as `tools/actions.sh` does. Before, `hide` and `lick`
    ran with no one there, and the new `scaredPet` row stopped every pet reel.
  - A row the character cannot do is left out and printed as `skipped`, instead of stopping the reel. The barista's
    built-in cup leaves no free hand for `stampCard`, `pourDrink` and `givePill`, so the barista reel failed before.
  - New check `reel48` (`tools/ci/w48.py`) builds the reels of `vet`, `barista`, `dog` and `rabbit`.
- **Docs**: the pet tables in `SKILL.md`, `references/slots.md` and `references/hyperframes.md` listed 5 species. They
  now list all 12: `corgi`, `poodle`, `husky`, `black_dog`, `white_cat`, `calico` and `rabbit` were missing.

## 0.87.0

Faster: the full `sh tools/check.sh` went from 8 min 11 s to **6 min 6 s** (366 s; wave 47, two Opus agents in
parallel). It now runs the same checks with more of them at once.

- **One case per scene** (47 A): the slow cases that built several scenes in a loop are split into one case per scene,
  and one per script-word check, named `group:part`. That is 105 cases instead of 63.
  - `--only combo41` still runs the whole group, and `--changed` picks parts on their own.
  - The scheduler starts the longest cases first, using the last recorded times.
  - A new `calm` tag starts a case only once the main queue is empty. `seek46` uses it.
- **Check page in shards** (47 B): `tools/check.html` runs in 3 parallel shards (`?shard=i/n`, `?characters=a,b`;
  `CHECK_PAGE_SHARDS` overrides the count), at the same time as the scene step. It is 172 s wall instead of about 3.5 min
  after the scene step.
  - `tools/check_report.py` merges the shards and fails if a check ran in no shard or in two.
  - New flags `--page` / `--no-page`. The page is skipped with `--only` / `--failed` / `--list`. With `--changed` it runs
    only when `runtime/`, `configs/`, `vendor/` or the page's own files changed.
- **Behaviour change**: a failing step no longer stops the others. Every step runs, and the script exits 1 if any failed.

Measured on a quiet machine:

| Step | Time |
|---|---|
| Cues | about 1 s |
| Scene step (105 cases, 10 at a time) | 365 s wall, 3281 s of case time |
| Check page (alongside the scene step) | 172 s |
| `tools/lint-examples.sh --check` | 148 s |

Known
- **CPU-bound now**: case time ÷ 10 workers ≈ wall time, with the page shards sharing the same cores, so more splitting
  or more workers will not help much. The scene step alone was 267 s in 0.86.0. Running the page alongside costs it
  about 100 s and saves the page's whole 3.5 min. The next gains need less work per case. The slowest is
  `example_scene:peek` (160 s), which loads up to 40 full-composition iframes in one page.
- **`seek46` under load**: it can fail on pixel differences when about ten other Chrome cases run at the same time
  (already true in 0.86.0). It passed 3 of 3 runs alone. The `calm` tag works around it. Making its capture wait until
  Chrome has finished drawing would fix it.
- **Leaked Chrome processes**: headless Chromes started by `tools/chrome_run.py` can be left running when their run is
  killed. Twelve were found after waves 45–47 and stopped.
- **The unsharded page** (`CHECK_PAGE_SHARDS=1`) can exceed `chrome_run`'s 300 s reply timeout under heavy load.

## 0.86.0

Fixed: a frame depends only on its time (wave 46). Before, what a frame showed could depend on the seeks made before it,
so a video rendered by HyperFrames could differ from a fresh preview. HyperFrames renders after many earlier seeks, and
with `--workers` each worker starts mid-scene, so layers could flip at a block boundary. There were five separate leaks:

- **Layer order** (`runtime/set3d.js` `update`): actors were ordered by a sort whose comparator is not transitive (people
  in front of a nearby pet, mixed with depth, and equal depths). V8's result depends on how hot the code is: after a few
  dozen seeks the cat's tail was drawn over the vet's arm in the `acting` scene. Now a fixed insertion sort gives the
  same order as a fresh page.
- **Shading caches** (`runtime/shading.js`, and the sky, lens and wall/floor lighting in set3d): keyed on rounded
  inputs, but the values written came from unrounded ones, so a key hit kept the previous frame's value. Keys are now
  the exact values written. TV flicker is rounded to steps of 0.01.
- **A carried pet** (`runtime/rig-svg.js` `#placeCarried`, and other rig code that reads screen positions): rigs redrew
  before set3d placed the hosts, so a pet in someone's arms used the previous frame's camera. Every rig now redraws at
  the end of `set.update`, and the emotion marks are placed after that.
- **Order inside a layer**: shadows and prop groups were moved only when their layer changed, and unused shadows stayed
  at opacity 0 in the 3D layers, splitting planes. They now sit in a fixed order, and unused ones get `display: none`.
- **Empty arm groups**: `xaCang` and `om` kept their last transform and filter. They are reset when empty.

- **New CI case `seek46`**: on three scenes (`acting`, a pet carried and handed over across a cut, a pet lying by a
  person on the sofa), the same 8 times captured in order on a fresh page must match the same times captured backwards
  after 121 shuffled seeks. Probes and pixels are compared. The case fails on 0.85.0's runtime.
- **acting_check** no longer reloads the page between passes. Its output is still identical on all 69 CI scenes.
- `sh tools/check.sh`: the scene step takes 267 s wall (63 cases).

Known
- **Chrome's own differences**: with an identical DOM, Chrome still sometimes differs by 1–2 colour levels on a few
  pixels at the edges of filtered or blurred areas, depending on what it drew before. `seek46` therefore allows up to
  2 levels on up to 1000 pixels.
- **Outline measured once**: `shading.js` measures each character's outline the first time it can. A character hidden
  for the whole load would be measured at whichever frame comes first.

## 0.85.0

Faster: `tools/acting_check.py` (wave 45). The scene step of `sh tools/check.sh` went from about 9 min to 4.5 min (271 s
wall, 62 cases). Across all 69 CI scenes, acting_check time went from 2785 s to 721 s. Old and new give identical output
on every scene, 2419 measure lines, with no differences.

- **Where the time was**: Chrome drawing each screenshot, not the Python pixel loops (1–5 s per scene). The software
  compositor took 1–3.5 s per 1920×1080 frame of a 3D set, and more at 2×.
- **Draw only what is measured**: shots now set the draw viewport to the measured region
  (`Emulation.setDeviceMetricsOverride` `viewport`) and clip to it. That is 3–7× faster per shot, with the same pixels.
- **One Chrome per scene**: `tools/chrome_run.py` has a reusable page (`Page45`) instead of several launches. The page is
  reloaded before each pass to keep results exact (see Known).
- **Pixel work**: done in memory with Pillow's C operations instead of PNG files and per-pixel Python loops. The two
  hand shots are skipped when no hand is measured. `--keep` saves only the clipped regions.
- **Slowest cases now**: combo41 211 s, example_scene 171 s, framing44b 145 s, floor42e 137 s (clinic_tools35 was 538 s).

Known
- **What a frame shows can depend on the seeks made before it.** Reusing the page after `probe` changed two scenes: at
  10.14 s in `acting` the cat's tail drew over the doctor's arm, and the hand dropped from 100 % to 86 % visible. A
  freshly loaded page gives the old result. This looks like a layering issue in `runtime/set3d.js`. A render that seeks
  out of order, or splits frames across workers, may be affected too. Not fixed yet.

## 0.84.0

Fixed: the known problems of 0.82.0 and 0.83.0 (wave 44, two Opus agents in parallel), and a faster test harness. Also
released: wave 43 group C (merged from PR #5), under "Wave 43 C" at the end of this entry.

- **Two people** (44 A):
  - `patShoulder` reached for the other person's shoulder as if they faced the camera. It now aims at the shoulder as
    turned toward the patter, so the hand lands within 1.1–2.8 % instead of 7 %, for every built-in person.
  - `hug` passes for `owner_woman`: acting_check's "above the head" limit uses the bottom of the face, not a head box
    stretched by long hair.
  - `handOverBag` uses the real arm length for scaled bodies, and the received bag starts where the giver's was. The jump
    between frames went from 3.0 % to 0.8 %.
- **Staging in scripts** (44 A):
  - In the `pharmacy` preset staff stand behind the counter and customers in front.
  - Whoever lies on the sofa starts at its front, with a sleeping pet beside it.
- **Other actions** (44 A):
  - Bathing in a floor tub: the person's face turns down into the tub, so the gaze check passes.
  - `throwBall` / `playFetch` throw the way the dog faces.
  - `zoomies` and `sleepyPet` are in the action catalog.
  - `floor42e` shows the dog lying by the sofa early in the scene.
- **Camera** (44 B):
  - Automatic pet shots and inserts get the wave 42 C pet size (≥ 35 % of the frame). A new framing is kept only if it
    cuts no more furniture or people.
  - Close shots move sideways or pull back rather than show a person as a headless torso.
  - The automatic shot for `pickUp` keeps the item and the person in frame.
  - Mid-glide frames that would cut furniture become a straight cut.
  - The first automatic pet close-up waits 1.6 s after the opening shot.
  - The `takeTemp` / `givePill` close-up in a crowded exam room pushes the neighbour out.
  - New measure: a clerk behind a counter must show their face and chest. The `pharmacy` preset's monitor moved to
    x −230 and is now 360 high, so it no longer hides the pharmacist from any angle (found when merging A and B).
- **Test harness**:
  - `tools/check_scene.py` (one 2063-line block run on one core) is split into 62 cases under `tools/ci/`, one module
    per wave, run in parallel. The scene step went from 42 min to 9 min, and the whole `check.sh` takes about 13 min.
  - `sh tools/check.sh --changed` runs only the cases a change touches (about 3 min), and says why each was picked.
    `--only <case>` and `--failed` rerun just those; `--list` lists the cases.
  - The full run is still required before merge or release, because the camera and the skeleton are shared by every
    scene.
  - Headless Chrome no longer hangs when the Mac's display turns off, and start-up is retried.
  - New waves add `tools/ci/wNN.py` instead of editing a shared file.
- **CI scenes**: `pair44a`, `mom44a`, `bag44a`, `bath44a`, `fetch44a`, `pharm44a`, `sofa44a`, `nap44a`, `auto44b`,
  `torso44b`, `desk44b`, `rec44b`, `pick44b`, `edge44b`, `open44b`, `pharm44b`, `exam44b`.

Known
- **Pets still under 35 %** in two crowded layouts: a lying cat next to a standing dog reaches 32 %, and two pets far
  apart in the pharmacy stay at 17 %.
- **Headless torso still possible** when a person's head is right above the pet (showing it would shrink the pet to
  about 25 %), and in automatic `alone` pet close-ups. The `--torso44b` measure is opt-in for that reason.
- **Scripts that still fail a camera check**: "ngủ trưa cùng thú" scripts (the pet is cut or the medium shot equals the
  full shot), and a child patting the vet (the vet is about 78 % in frame).
- **Hidden hand-over**: a child customer in the pharmacy takes the bag below the counter top.
- **Slowest check**: a single `acting_check` screenshot sweep (about 5 min) now sets the floor for the full run.

### Wave 43 C (PR #5)

Added: five more combos (wave 43, group C). They work in `sequence()`, `combo()`, scene files and Vietnamese scripts, and are
measured by `tools/acting_check.py`. That makes 36 combos. (The branch also had its own `bathTime`, `playFetch`, `welcomeHome` and
`sleepyPet`; 0.83.0's, with the same names, are kept.)

- `partyTime`: `jump(2)`, `dance('happy', 2)`, `cheer`. Scripts: "ăn mừng lớn", "quẩy mừng", "mở tiệc".
- `lazyAfternoon(pet)`: `sitOnFloor`, `stroke`, then `lieDown('floor', { sleep: true })` while the pet does `sleep(3)`. They stay
  lying until `standUp`. Scripts: "nghỉ trưa với thú", "chiều lười biếng".
- `rushToPet(pet)`: `startle`, `run` up to the pet, `stroke`, `relief`. Scripts: "hốt hoảng chạy tới", "chạy tới xem thú".
- `tidyUp(pet, person)`: `pickUp` (the toy by the pet), `handOver(person)`. Scripts: "nhặt đồ đưa", "nhặt đồ chơi đưa".
- `scaredPet(person)` (dogs and cats): `tremble(1.5)`, then `hide(person)`. In a 3D set stand the pet ~120 further back (z) than the
  person: at 80 the cat ran through the grandpa's legs. Scripts: "thú sợ hãi", "sợ nấp sau".
- **`run(rig)`**: runs up beside another character or pet, measured on screen when the step is built, as scene files'
  `["run", "@dog"]` does. `rushToPet` needs it in `sequence()`. Before, `run` took only a number and threw.
- **Handing an item over in scripts**: `tools/script.py` now gives whoever is handed an item (`handOver`) the same item put away,
  so they take it. Before, "bé → chó → mẹ: nhặt đồ đưa" left the ball floating in the air, because `take` needs one.
- **CI scenes**: `party43`, `lazy43`, `rush43`, `tidy43`, `scared43`. `tools/check_scene.py` now also refuses a combo word that is
  already a single action's word in `tools/script.py`, or another combo's.

Fixed (wave 43 C)
- **A child stroking a pet while sitting on the floor** (đợt 42 E). A pet coming over to someone sitting on the floor stopped
  as close as to someone on a chair (0.22 × their height). A child is drawn smaller in the same frame, and the pet's head ended
  up right by the child's low shoulder: the elbow folded too far and the hand stood upright beside the pet's ear. A boy's hand
  did not touch the cat on 7 of 13 moments, or a dog on any. For a child (`kit.bodies.child`: `boy`, `girl`) the pet now stops
  at 0.27 × the height. Tried from 0.22 to 0.30: 0.27–0.28 pass a boy with a cat and with a dog. A girl with a calico passes
  too. Adults keep 0.22: at 0.27 the cat stood so far from the mother in `home43a` (0.83.0) that the medium shot was almost as
  wide as the full shot. The CI scene `lazy43` uses a boy.

Known (wave 43 C)
- `scaredPet` with a dog: it hides only partly behind the person (`hide` stops short of the middle so the head can peek out).
  acting_check sees 91–95 % of a shiba (it needs at most 90 %). A plain `["hide", "@person"]` passes only just. This comes from
  `hide`, not from the combo; the CI scene uses a cat.
- `rushToPet`: when the dog faces the person, the stroking hand hides too much of its head (acting_check: 57 % of the head in
  view, it needs 60 %). The CI scene leaves the dog's facing alone.

## 0.83.0

Added: 15 combos (wave 43, two Opus agents in parallel), built only from existing actions, most of them from wave 42's.
Each one works as a step in `sequence()`, in scene files and in Vietnamese scripts. It is in the action catalog and the
Combos table of `references/actions.md`, and is measured by `tools/acting_check.py`. That makes 31 combos.

- **At home** (43 A):
  - `bathTime(pet)`: bathe, towel-dry, thumbs up.
  - `floorCuddle(pet)`: sit on the floor, stroke the pet, carry it onto the lap.
  - `napWithPet(pet)`: lie asleep on the sofa, with the pet's `sleep` beside.
  - `welcomeHome(pet)`, dogs: wave, kneel while the dog greets, stroke while it wags.
  - `playFetch(pet)`, dogs: throw the ball while the dog fetches, stroke, thumbs up.
  - `danceWithKid(kid)`: dance together, then a high five.
  - `tidyToys()`: pick a toy up, put it away, nod.
  - Scripts: "tắm cho thú", "ngồi bệt ôm thú", "ngủ trưa cùng thú", "chào thú khi về nhà", "chơi ném bóng", "nhảy cùng bé",
    "dọn đồ chơi".
- **Clinic, pharmacy and pets** (43 B):
  - `dispenseMedicine(customer)`: read the prescription, count the doses, hand over the bag, wave.
  - `newPatientCheckIn(pet, owner)`: waves, bow, scan the chip, read the chart.
  - `dentalCare(pet)`: look at the teeth while the pet opens its mouth, brush them, thumbs up.
  - `comfortOwner(owner)`: a sad face while the owner wipes tears, a pat on the shoulder, a hug.
  - `fullSpa(pet)`: bathe, towel-dry, brush the teeth, clean the ears, thumbs up.
  - `postSurgeryCheck(pet)`: listen, take the temperature, read the chart, while the pet looks unwell.
  - For pets, `zoomies` (dog: chase its tail, jump, pant) and `sleepyPet` (yawn, stretch, sleep).
  - Scripts: "phát thuốc", "tiếp nhận thú mới", "chăm sóc răng", "an ủi chủ", "spa trọn gói" / "tắm sấy trọn gói",
    "tái khám sau mổ", "chó tăng động", "ngáp rồi ngủ".
- **CI scenes**: `home43a`, `play43a`, `clinic43b`, `home43b`, `pharm43b`, plus a script-word check for each branch.

Fixed
- `handOverBag` accepts a person holding a visible bag whose other hand's item is put away (`"holdsHidden": ["L"]`).
  In scripts, a bag plus a clipboard now gives a visible bag in the right hand and a put-away clipboard in the left,
  instead of both put away.

Known
- **`bathTime` on the floor**: it passes only with the tub on a table. On the living-room floor the person's head cannot
  bend far enough toward the pet (acting_check 60–64 %, limit 50 %).
- **`playFetch`**: it throws to the right, so the dog must face right. The stroke needs the dog within about 120 units.
- **Staging the scripts don't do**:
  - `napWithPet` needs the person standing at the sofa.
  - `tidyToys` needs a full-shot `view`, or the toy is cropped out.
  - In the pharmacy preset, `script.py` places the customer behind the counter, so the handover is hidden.
- **Measured problems in older actions**:
  - With `owner_woman`, `owner_man` and `mother`, `patShoulder` misses the shoulder by about 7 % of their height, and `hug`
    fails for `owner_woman`.
  - Between the pharmacist and `owner_woman`, `handOverBag` jumps 3.0 % between frames at the usual spacing.
- **Not done**:
  - `zoomies` and `sleepyPet` are not in the action catalog.
  - Not reviewed by Gemini on rendered films.

## 0.82.0

Added: wave 42, six branches in parallel (A–F). New actions work as a rig method, in `sequence()`, in scene files, in
Vietnamese scripts and in the action catalog, and are measured by `tools/acting_check.py`.

- **Voice-over in scripts** (42 A): `mẹ (lồng tiếng) → mèo: [chui hộp] | …` speaks over a pet's action. The full form is
  `cùng lúc (quay mèo, cận): …`. An off-screen narrator is declared as `lời dẫn (lồng tiếng, giọng …)`, or in scene files as
  `{ "narrator": true }`. A `together` group with a narrator frames whoever acts.
- **Characters** (42 B): `owner_woman`, `owner_man`, `mother`, `pharmacist`.
- **Camera** (42 C):
  - Pets in pet-only views get a default fill and reach ≥ 35 % of the frame height; explicit `fill` still wins.
  - Close and medium shots move or zoom so a person or a piece of furniture is either fully in or fully out, vertical
    9:16 frames included.
  - In the `reception` preset the laptop no longer hides the clerk behind the counter.
- **Whole-body motion** (42 D): `run` (a real run with flight phases; `["run", "@dog"]` runs to someone), `jump`,
  `dance(style, beats, { bpm })`. Scripts: "chạy tới", "nhảy cẫng", "nhảy" / "quẩy".
- **On the floor** (42 E): `pickUp(target, { item })` (squat, grasp, stand up holding it), and the held stances
  `sitOnFloor()` (cross-legged; `stroke` and `carry` a pet onto the lap work in it) and `lieDown('floor' | 'sofa',
  { head, sleep })`. `standUp` gets up. Scripts: "nhặt", "ngồi bệt" / "ngồi xếp bằng", "nằm" / "nằm sofa".
- **Bathing and grooming** (42 F): `bathPet` (a pet with `"inTub": true` stands in a tub sized to it), `brushTeeth`,
  `towelDry`. The pet's wet, foamy and fluffy fur follows by itself. Scripts: "tắm", "đánh răng", "lau khô".
- **Person actions**: 133 in all.
- **CI scenes**: `mom42c`, `liv42c`, `vert42c`, `rec42c`, `motion42d`, `bad42d`, `floor42e`, `pick42e`, `bath42f`, `cat42f`.

Fixed (merging the wave 42 branches): conflicts in `SKILL.md`, `tools/script.py`, `tools/scene.py`, `runtime/rig-svg.js`,
`runtime/set3d.js` and `tools/acting_check.py` were merged by hand, keeping both sides. The floor shadow now both fades
when a person is in the air (D) and stretches under a person lying down (E).

Known
- The automatic director's own pet reaction and insert shots don't get the new pet size (C), only views.
- In 42 C's moved-in shots a person next to the pet can show as a torso without a head.
- acting_check does not measure whether the reception clerk is visible; CI only checks the laptop's position.
- In `floor42e` the dog only lies down near the end of the scene. On the sofa, the boy reads as lying on the seat only
  roughly at that camera angle.
- Branches C and E were finished by a second agent after the first ran into a usage limit.
- Not reviewed by Gemini on rendered films.

## 0.81.0

Added: pet actions (wave 40, three Sonnet agents in parallel) and combos for waves 38–40 (wave 41). Every action works as a rig
method, in `sequence()`, in scene files, in Vietnamese scripts and in the action catalog, and is measured by
`tools/acting_check.py`.

- **Dogs** (40 A): `playBow`, `howl`, `dig`, `carryToy(distance | person, { kind })`, `leanOnLeg(person)`,
  `tugOfWar(person)`. The person's `pullToy(pet)` is added by itself, and the rope stays taut between the mouth and the hand.
  Scripts: "rủ chơi", "tru", "đào đất", "ngậm đồ chơi", "dựa chân", "kéo co".
- **Cats** (40 B): `groomFace`, `loaf`, `slowBlink`, `batToy` (a ball of yarn), `archBack`, `sitInBox`.
- **Rabbits** (40 B): `binky`, `flop` (a held pose until `standUp`), `periscope`, `noseTwitch`.
- **Another species is refused** with an error naming the right one. Pet actions cut to a close shot by themselves.
- **At the clinic** (40 C): `shiverAtVet`, `struggle` (while carried, the carrier's hands shake with it), `groggy`,
  `pawAtCone` (needs the cone).
- **Clearer `lick`**: a 1.9× longer tongue reach, resting on the hand or cheek.
- **Clearer `eatCarrot`**: a bigger carrot with clear bite marks and crumbs; the last stub is held, then eaten. Both were
  "Known" since 0.76.0.
- **Combos** (41): `groomingSession`, `prepForExam`, `assistedVaccination(pet, nurse)` (the nurse's `restrain` at the same
  time), `checkoutCounter(customer)`, `farewellOwner`, `celebrateWithKid`, and for pets `happyDog`, `cozyCat`, `happyBunny`.
  That makes 16 combos. Scripts: "spa thú cưng", "chuẩn bị khám", "tiêm có người giữ", "thanh toán tại quầy", "tiễn khách",
  "ăn mừng cùng bé", "chó vui", "mèo thư giãn", "thỏ vui".
- **Person actions**: 124 in all (`pullToy`).
- **Voice-over shots**: a `"view"` on a `together` entry points the camera for the whole group, so a narrator's line plays
  over the action it describes, and the camera stays on the pet instead of cutting to the speaker. Example:
  `{ "together": [{ "who": "mom", "say": "…" }, { "who": "cat", "do": ["sitInBox"] }], "view": { "on": ["cat"], "size": "close", "alone": true } }`.
  Before, a `view` inside `together` was refused, so the narration and the action had to follow each other.
- **CI scenes**: `pets40a`, `pets40a-park`, `pets40b`, `clinic40`, `living40`, `groom41`, `vacc41`, `desk41`, `far41`, `home41`.

Trial films (`/Users/vetgo/Movies/character-skill-trials/`):
- `dot40/dot40-pets.mp4`: 5 scenes, which pass `acting_check` 82 / 82, 33 / 33, 94 / 94, 74 / 74 and 52 / 52.
- `dot41/dot41-combos.mp4`: 5 scenes, which pass 58 / 58, 47 / 47, 22 / 22, 22 / 22 and 96 / 96.

Fixed (merging the three wave 40 branches — name clashes that the block / seam checks of waves 38–39 do not catch)
- Two measure functions were named `check_pet40` (A's overrode B's), so no cat or rabbit measure ran. B's is now `check_pet40b`.
- Two pet rest channels were named `toy` (the dog's toy and the cat's yarn), so a dog carrying a bone had a ball of yarn drawn
  under it. This was seen in the trial film. B's channel is now `yarn`, and the check page reads the new name.
- Two CI scenes were named `pets40b`.
- Merges are now also scanned for duplicate function, method, channel and CI scene names.
- **An outro card in a 3D set broke the automatic camera.** The loop that draws the intro / outro cards reused the variable
  `start`, which also holds the camera's start view. A scene that cut back to its start view got `set.cut("__OUTRO_START__")`,
  and the page failed with `set.cut: unknown camera key "0"`. The video producers hit this in the living-room set. The card
  variables are now `card_start` / `card_length`, and the CI scene `outro42` checks it.

Known
- `groomingSession` ends with a thumbs up, not a stroke: a stroke on a pet standing on the exam table hides its head behind
  the person.
- `checkoutCounter` stamps the card without handing it over, because the customer holding a phone has one free hand for the
  change.
- `giveTreat` after `assistedVaccination` and `eyeDrops` depend on which side the person stands and where the pet faces.
- `sitInBox` moves the cat about 112 units, so the close shot is framed on its starting place.
- Not reviewed by Gemini on the rendered films.

## 0.80.0

Added: 19 person actions (wave 39, three agents in parallel: Opus first, then Sonnet after a usage limit). Each one works as a
rig method, in `sequence()`, in scene files, in Vietnamese scripts and in the action catalog, and is measured by
`tools/acting_check.py`. 123 person actions in all.

- **Cashier, reception and café** (A):
  - `payByQR()` / `payByCard()` hold a phone (or a new `'card'` item) to the QR code or reader of a new `paystand` prop. A
    green tick shows. The `reception` / `pharmacy` presets put a pay stand on the counter by themselves, and the payer walks up
    to it.
  - `giveChange(other)` / `takeChange` count banknotes one by one, then hand them over.
  - `stampCard(other?)` / `takeCard` press a stamp, and a red mark stays on the card.
  - `pourDrink()`: a stream falls into the cup and the level rises.
  - `wipeCounter()`: wide circles with a cloth, which is then folded.
  - New items `card`, `cash`, `stampcard`; cup options `open` / `full`. `holdsHidden` may be a list of hands.
  - Scripts: "trả tiền", "quét mã", "quẹt thẻ", "thối tiền", "đóng dấu", "rót nước", "lau quầy"…
- **Everyday gestures** (B): `laugh` (the whole body, unlike the face-only `express('laughing')`), `wipeTears`, `facepalm`,
  `shush`, `okSign` (with a one-eye wink, `nhayL/R`), `salute`.
  - Three new hand shapes: a finger at the lips, an OK circle, a flat salute hand.
  - Hands are measured onto their target at build time, so they land right for children, seated and turned people.
  - Scripts: `[cười lớn]` is the action, while `(cười)` / `(cười lớn)` stay the mood. Also "lau nước mắt", "ôm trán", "suỵt",
    "ra dấu ok", "giơ tay chào".
- **Presenter** (C):
  - `holdSign(text, hold, { color, narrow })`: a sign with 1–3 lines, held in both hands in front of the chest; the text
    shrinks to fit.
  - `showSize('small' | 'medium' | 'big' | n)`: "this big".
  - `takeSelfie(hold, { with })`: the phone at arm's length, a V sign, a flash. The partner's `joinSelfie` (a person) or
    `tiltHead` (a pet) is added, and they step up beside the taker.
  - `yawnStretch()`.
  - In vertical frames the sign and the gap come out narrow, as `cheer` does. `examples/scene-presenter` and
    `examples/scene-vertical` show `holdSign` / `showSize`.
  - Scripts: `[giơ bảng: Giảm 20%|tiêm phòng]`, "to cỡ này", "selfie", "ngáp". For a person "vươn vai" is `yawnStretch`, for
    a pet it is still `stretch`.
- **CI**: scenes `desk39a/b/c`, `talk39`, the gestures script scene, refused scene files and script tests.

Trial film: `/Users/vetgo/Movies/character-skill-trials/dot39/dot39-actions.mp4`. It has four scenes: the cashier desk, the
café counter, gestures from a Vietnamese script and the presenter. They pass `acting_check` 22 / 22, 18 / 18, 30 / 30 and
31 / 31.

Fixed
- `tools/check.html`: the prop test expected every prop on the floor line. `paystand` stands on the counter top, as `laptop`
  and `monitor` do.
- Merge: every block a branch inserted was checked to be intact, and so was the line that followed it.

Known
- A turn with both `say` and `stampCard` with a hand-over makes the `handOver` of a cup right after it fall short (12.8 %).
  Speak on a turn of its own. `handOver` also falls short when the cup is in the far hand (this was already so before).
- A clerk standing behind the counter of the 3D `reception` preset is hidden by it and the laptop, so place the clerk in
  front.
- The wipe cloth reads weakly at a full shot. A lidded cup turns into a glass cup when pouring starts.
- `laugh`: the hand on the belly reads weakly facing front.
- Chibi arms are short, so the selfie phone ends level with the eyes, not above the head, and a child's `showSize` gap is
  small. A pet partner only tilts its head.
- In the presenter trial, the sign came close to the right frame edge in the last selfie shot.
- Not looked at: 2D (non-3D) scenes with a selfie partner; cashier actions with child actors or turned.
- Not reviewed by Gemini on the rendered film.

## 0.79.0

Added: 15 person actions (wave 38, three agents in parallel). Each one works as a rig method, in `sequence()`, in scene files
(the partner's or pet's part added by itself), in Vietnamese scripts and in the action catalog, and is measured by
`tools/acting_check.py`. 104 person actions in all.

- **Vet care, hands on the pet** (A): `clipNails(pet)` lifts a front paw and clips three times; `eyeDrops(pet)` raises the
  chin, a drop falls into the eye, the pet shuts its eyes; `cleanEars(pet)` wipes inside the ear with a cotton pad, then the
  pet shakes its head; `scanChip(pet, { id })` passes a chip scanner over the neck, beeps, and a card shows the number.
  - The person turns side-on to the pet, holds it with one hand and uses the tool with the other (gadgets 10–13). The head
    turns to the work.
  - The pet's paw, chin, eyes and head follow the person's hands (`petPaw`, `petChin`, `petBlink`, `petShake`), so the pet
    never moves without a hand on it and needs no step of its own.
  - Scripts: "cắt móng", "nhỏ mắt", "vệ sinh tai", "quét chip <số>".
- **Teamwork and preparation** (B):
  - `restrain(pet, hold)`: a nurse holds the pet with both hands, on the side opposite the person working on it. It plays
    `together` with `inject`, `examine`, `takeTemp`…, and scene.py fits the hold to the partner's work.
  - `washHands()`: rubbing with soap foam, then shaking the hands dry.
  - `putOnGloves()` / `takeOffGloves()`: gloves are now per-hand timeline state (`gloveL/R`), shown as the other hand pulls
    them on, and they stay on between steps. `wear('gloves')` sets the same state.
  - Scripts: "giữ" (in a `cùng lúc:` line), "rửa tay", "đeo găng", "tháo găng".
- **Two people together** (C): `highFive`, `hug`, `patShoulder`, `whisper` (the listener's `hearWhisper`: lean in, then
  wide eyes and a nod) and `handOverBag` / `takeBag`, with a new held item `'bag'` (a medicine bag).
  - They meet at a point that suits both heights; an adult kneels or crouches to a child.
  - In 3D sets, the one in front is drawn over the other (`pairFront`).
  - `lookAt` has a new `up` option.
  - In `conversation()`, a `together` with one of these actions starts every part at the same moment.
  - The catalog can now put a second person beside a person row.
  - Scripts: "đập tay", "ôm", "vỗ vai" / "an ủi", "thì thầm", "đưa túi thuốc".
- **CI**: scenes `care38`, `team38`, `pairs38` and `exam38`, plus refused scene files for each group and script tests.

Trial film: `/Users/vetgo/Movies/character-skill-trials/dot38/dot38-actions.mp4`. It has three scenes (preparing and injecting with a
nurse restraining, grooming and chip, the reception desk), which pass `acting_check` 39 / 39, 57 / 57 and 39 / 39.

Fixed (merging the three branches)
- `check_care38` lost its `return` in the merge, so it crashed on the care scene. The CI blocks of B and C were interleaved.
  Both were rebuilt from the branch files, and every block a branch inserted was checked to be intact in the merged files.

Known
- A child kneeling to clip a dog's nails on the floor does not bend its head down far enough (the ray misses the clipper by
  75 %). A cat's head is only just in view during `cleanEars` (62 %, least 60 %).
- A chibi child's arm is short, so a child's high five meets at shoulder height. A child patting an adult touches the arm.
- With two adults, the arms in a `hug` look stiff. In flat 2D scenes the "drawn in front" order of `pairFront` is not
  applied.
- Under the window light shaft of the exam preset, a person's arms look washed out (this was already so before wave 38).
- The `takeTemp` card can overlap the restrainer's head when both stand close.
- The reception close shot of the vet and the boy has a dark green line at the right edge (the set's plant, cut close).
- Running several tools at once can make two dev servers race for the same port, so `peek.sh` captured another worktree's
  scene. Use a random `PORT`.
- Not reviewed by Gemini on the rendered film.

## 0.78.0

Added: combos (wave 37), one step for a whole short scene, built from the actions that already exist
- **`runtime/combos.js`**: seven combos, `greetCustomer` (wave, bow, introduce), `fullCheckup(pet)` (listen, examine ears,
  examine teeth with the pet's `openMouth` at the same time, takeTemp, readChart), `vaccinationVisit(pet, scale)` (weigh, inject,
  hideItem, giveTreat, thumbsUp), `goodNews` (relief, thumbsUp, cheer), `badNews` (worry, a sad face, nod), `waitingImpatient`
  (checkWatch, lookAround, crossArms) and `dischargePet(pet, owner)` (carry, handOverPet, countFingers 3, wave). One JSON table,
  read by the runtime, `tools/scene.py` and `tools/script.py`.
- **Runtime**: a combo is a step like any other. `sequence(vet, [['fullCheckup', dog]])` expands it in place.
  `VGCharacter.combo(rig, name, ...args)` gives `conversation()` turns, with the other character's part as `together`.
  `VGCharacter.COMBOS`, `list().combos`. A missing pet or owner throws with the parameter's name.
- **Scene files**: `"do": [["vaccinationVisit", "@cho", "can"]]`. Every step becomes a turn of its own, so the camera, the
  pet's answers, kneeling and stepping closer work as on hand-written turns. A `say` on the same turn is spoken first, as its own
  turn. `exit` goes on the last step. A combo inside `together`, a missing target or too many arguments are refused with a
  message.
- **Vietnamese scripts**: "bác sĩ → chó: khám tổng quát" / "tiêm phòng"; "bác sĩ → chó → bé trai: trả thú" (a combo with two
  targets); "lễ tân: [chào khách]", "[tin vui]", "[tin buồn]", "[sốt ruột]". The syringe, clipboard and scale come by themselves.
  A second item goes to the other hand (syringe right, clipboard left).
- Action catalog rows `combo …` (review sheet / reel). CI: scene `combo37` (waiting, greeting, vaccination, good news, sending
  the dog home with the boy, bad news) passes `tools/acting_check.py` 58 / 58. `checkup37` (a full check-up with the boy
  listening) passes 48 / 48.
  `check.html` checks the runtime expansion.

Fixed
- **Weighing a pet, then later handing it to someone, put it back on the table instead of the scale.** The person rig kept one
  `carried` record, written while building. The later `carry` replaced it, and the frames of the weigh lost the scale. Each
  carry or takePet now has its own entry in `rig.carriedList`, picked per frame by a new state channel `omSlot`. Before:
  "paws 25 % of height off the top of the scale", "cho moves away from the hand" (12 frames). After: 26 / 26.
- **`readChart` to a short listener: the nod did not read as a nod.** Looking at a child already bends the head about 14°, and
  the nod went to 22° in all, so it moved only 8° further. The nod now bends 22° *further* than the gaze to the listener.
  `acting_check` measures the nod from that gaze (between nods 0°, bottoms 18°).
- **`readChart` while turned three-quarters toward a pet: the head pointed past the clipboard.** The board sits just under
  the face on screen, but the head stayed turned with the body, so the ray ran toward the pet 59 % of the face height off the
  board. While reading, the head now turns to the front (`CHART_FRONT`, 0.65 of the body turn), then turns to the listener
  as before. Ray off the board: 59 % → 2 %.
- **`examine`: the vet smiled at the camera and covered the pet's head.** The head now turns and bends to the spot being
  examined (`lookAt`, as for `takeTemp` in 0.77.0). `tools/scene.py` stands the vet a little further off (0.16 → 0.2 of
  the person's height). Pet's head in view: 54–59 % → 73–77 %. The vet looks at the pet: ray off its head 15 %. Check-up scene
  with a third person in the room: 62 / 66 → 68 / 68.
- `acting_check`: new measure "head turned to the pet's head" for `examine` (in `fullCheckup` and on its own).

Known (found while trying the combos, not caused by them)
- A turn with both `say` and `weigh` measures the pet off the scale (the combo avoids it by speaking first).
- A scale standing beside the vet is cut by the frame edge in a medium shot of a person on that side (the camera keeps clear
  of furniture in use, but not this one).
- The combos have not been reviewed by Gemini on a rendered film yet.

## 0.77.0

Added — the rig itself (wave 36: two agents in parallel), for the reviewer's two standing misses in 0.76.0
- **`rig.lookAt(target, { head = 1, eyes = 1, dur = 0.35, hold })`** (person): turns and bends the HEAD, not only the eyes,
  toward a point (`{ x, y }`, another rig, the own hand `'L'` / `'R'`, `set.target(...)` in a 3D set); `null` looks back. New
  head channels `headTurn`, `headPitch`, `headTilt`; held like `face` until the next action. Scene files: `["look", "@cho"]`,
  `{ "hold": 1.5 }`. `rig.lookAngles(target)`. Used by `takeTemp` (turns to the raised thermometer while reading),
  `readChart` (bends to the board, then turns to the listener and nods), `showXray` (to the spot, then the listener),
  `givePill`, `weigh`, `bandage`. 89 person actions.
- **Pet channel `gape`** (dog, cat, rabbit): a wide open mouth — the lower jaw drops, dark cavity up to 32 % of the skull
  height, tongue and fangs. Used by `openMouth`, `chew` (0.45 s a chew), `bark`, `yawn`, `eat`; small mouths (`meow`, `pant`,
  `lick` …) unchanged. `set.careProbe()` gives `jawRatio`.
- `tools/acting_check.py`: **head direction** — a ray from the face along the head's direction must pass within 50 % of the
  face height of the target (thermometer, clipboard, X-ray spot, listener, pet), with the head really turned or bent;
  **mouth wide open** at the pill (`jawRatio` ≥ 25 %) and **visible chewing** (≥ 2 open → shut beats of ≥ 0.35 s);
  **the other hand holds the chin** while giving a pill; `knead` paw lift ≥ 20 %.

Fixed
- `takeTemp`: reading the thermometer "looks at the camera" — the head now turns three-quarters to it (ray 11 % of the face
  height off the thermometer).
- `givePill`: the pet opens its mouth wide around the pill (31–33 % of the skull, held 1.45 s) and chews 3 beats; the other
  hand holds the chin, under the dropped jaw while it is open, then at the chin for the strokes.
- `bandage`: both hands at the leg (the person turns side-on to the pet). `readChart`: the page turn is bigger and stops
  half-turned for 0.35 s; a clear nod after looking up. `putCone`: the person steps back after, no longer covering the cat.
- `knead`: each front paw is raised from the shoulder and the head drawn back, so both paws show (26 % of the cat).
- A pet's emotion mark sits behind its head, not over the face of a person in front of it.

Review — Gemini 4 Hydrogen, same questions as 0.76.0, on the dot35 trial scenes rebuilt on each branch
(`/Users/vetgo/Movies/character-skill-trials/dot36/`): clinic hands-on (weigh / temperature / pill) 8 → 12 / 16 on either
branch — the `lookAt` branch passes reading the thermometer (0 → 2 / 2), the `gape` branch the open mouth (0 → 2 / 2);
clinic tools 7 → 7 / 9 (the misses moved: page turn and gaze to the listener now pass; the nod and a head over the cat
failed, both fixed after). The pets film scored 3 / 8 at 720p (6 / 8 in 0.76.0) with identical frames except `knead` —
the reviewer's spread, not a change. Not yet reviewed on the merged code.

Known
- The head-direction measure reads the rig state, not the pixels. In a 3D set with a yawed camera a listener far to one side
  may look less turned on screen than three-quarters.
- The pill hand covers part of the open mouth for about 0.3 s while pushing the pill in.
- Park trial: the girl is cut by the right frame edge in the rabbit's close shot (from 0.76.0).
- Reviewer misses still open from 0.76.0 on the pets: the dog's and the cat's lick read as small, the carrot as vanishing.

## 0.76.0

Added — 15 ready-made actions (wave 35: three agents in parallel; every one measured by `tools/acting_check.py`
and reviewed by Gemini 4 Hydrogen on a rendered film)
- **Clinic, hands on the pet** (person): `weigh(pet, scale)` kneels, lifts the pet onto a floor scale, the scale and a
  card show the weight, then puts it back; `takeTemp(pet)` holds a digital thermometer to the pet's rear, then reads it at
  eye level beside the face (a card shows the reading); `givePill(pet)` holds the chin, puts a pill to the mouth, the pet
  opens its mouth and chews.
- **Clinic, tools and records** (person): `bandage(pet)` kneels and wraps the front leg with both hands, the bandage stays;
  `putCone(pet)` lifts a recovery cone with both hands onto the pet's neck, the cone stays; `readChart()` looks down at a
  clipboard, turns a page, looks up and nods; `showXray(film)` turns to an X-ray viewer, points at a spot, turns back to the
  listener.
- **Pets**: `rollOver` (dog, cat), `chaseTail` (dog: circles on the floor, then dizzy), `knead` (cat), `lick` (dog, cat:
  a person's offered hand or cheek — `offerHand` / `offerCheek` for the person), `hide` (runs behind a person or object and
  peeks out), `eatCarrot` (rabbit: the carrot gets shorter bite by bite).
- All of them in scene files (`"do": ["weigh", "@pet", "<scale>"]` …), in Vietnamese scripts (`tools/script.py`: "cân",
  "đo nhiệt độ", "cho uống thuốc", "băng chân", "đeo loa", "đọc bệnh án", "chỉ phim X-quang" …), the action catalog, the
  test page and `tools/check_scene.py` (CI scenes `care35`, the clinic tools scene and `pets35`). 88 person actions.
- `tools/acting_check.py` measures more: a pet that jumps place without a hand on it; where the person looks (thermometer,
  listener) and how far the head bends to read; the pill at the mouth and the mouth open; tools appearing only where the
  hands are; hands on target at several moments of an action, not one; a pet's own action shot close enough to see
  (pet ≥ 35 % of the frame height); the lick reaching the hand or cheek; turns of `chaseTail`; paw lift of `knead`.
- Pet actions and close-up reactions cut to a close shot automatically; key poses hold ≥ 1 s so a sparse viewer (about one
  frame a second) still sees them.

Review — Gemini 4 Hydrogen on the trial films (`/Users/vetgo/Movies/character-skill-trials/dot35/`), per pass:
clinic hands-on (s1) 8 → 10 → 7 → 8 / 16; clinic tools (s2) 4 → 6 → 7 / 9; pets (s3) 3 → 2 → 6 → 6 / 8. The first passes
showed the result without the action (a bandage or cone appearing, a pill vanishing) and pets too small in a wide shot;
`acting_check` passed them — the new measurements above catch both.

Known
- `takeTemp`: the reviewer still says the person "looks at the camera" while reading — the eyes turn, the head barely does.
  Needs a real `lookAt(point)` for heads and eyes in the person rig.
- `givePill`: the pet's open mouth is too small to read at clinic shot sizes ("mouth stays closed, no chewing") — the pet
  rig needs a wider, longer mouth-open pose.
- `readChart`: the page turn is seen in one pass, missed in the next (borderline at one frame a second).
- `bandage`: in the last pass one hand reaches the leg, the other bends across the chest.
- `knead`: paw lift is borderline (passed in one pass, missed in the next).
- Minor: a cone floats a beat before the hands take it; the person's arm rests over the cat after `putCone`; frame edges cut
  a person in a few close shots (00:50 of the clinic-tools film, the boy's head in the pets film).

## 0.75.0

Added — riding a scooter
- **`ride` / `getOff`** — a held stance for people: astride a scooter or motorbike, full side-on (the
  current side; from the front, right), thighs level, shins down to the footboard, a slight forward
  lean, both fists on a handlebar in front of the chest. The rig draws no vehicle: stand a picture
  under it with its seat at **`rig.rideSeatY()`** (frame y, like `seatY()` for a chair). Speaking,
  nodding, looking keep the hands on the bars; `wave` / `point` let go of that hand and take it back.
  A new state channel `ride`; `#khep` keeps it like `seat`, so following actions play riding.
  In a scene file: `"do": ["ride"]`, … `"do": ["getOff", "wave"]`.
- **Prop `scooter`** (side view, life size next to a person, `color`, `facing`): `rideLift(rig)` — how far to raise
  a rider in the `ride` stance so the hips sit on the seat and the feet on the footboard; `roll(distance, duration,
  ease)` — a timeline turning both wheels (spoked `[data-wheel]` groups). Also a scene-file cutout and 2D prop kind.
- **Scene files — driving in and riding** (`examples/scene-ride/scene.json`): `"drive": { "from", "dur", "ease" }` on
  a set cutout slides it in at the start, wheels turning; the conversation (turns, views, voice clips) starts when
  every vehicle has stopped. `"rides": "<scooter>"` on a person seats them on it from the first frame, moving with it;
  their `"getOff"` steps them down beside the scooter exactly when it plays.
- `ride → getOff` in the action catalog (review sheet / reel).

## 0.74.1

Added
- **SVG pictures in 3D sets get their size too.** `tools/scene.py` reads an SVG's size from its root `<svg>` tag
  (`width` / `height` when they are numbers or px, else the `viewBox`) and writes it on the `<img>` of a
  `set.cutouts` picture, as it does for PNG, JPEG, GIF and WebP — so an SVG cutout is centred before it loads and the
  "could not read the size" note is gone.

Fixed
- **A picture cutout drawn stretched sideways when its file size differed from its scene size.** `set.stand` cleared
  the width with `style.width = ''`, which leaves the `<img>`'s width attribute in force: a 2x PNG (or an SVG scaled
  in the set) stood at its scene `height` kept its file width. `stand` now sets `width: auto`, so the picture keeps
  its own proportions at any resolution or scale.

## 0.74.0

Added
- `cheer({ narrow: true })`: a narrow cheer for vertical frames — two fists pumped beside the shoulders (upper arm 70°,
  forearm up) instead of the wide V; about as wide as the head. `tools/scene.py` uses it for every person who cheers in a
  vertical frame (height > 1.2 × width) unless the script gives the step its own arguments. Catalog row `cheer narrow`.
- `tools/check_scene.py`: the vertical park scene (the vet waves, the boy cheers, the vet points) must give the boy the
  narrow cheer and no full shot chosen for the gesture; granny and the boy at two depths reaching for one cat, with a still
  camera (no cut at all), must move the cat during its own walk. The 0.73.0 code fails both.

Fixed
- **The two-handed cheer cut to the full shot in the middle of the medium shots** (Known 0.73.0). The V-shaped cheer
  needed ~1.02 × the full shot; the narrow one fits the medium shot. Vertical park, the boy's cheer: full shot 116 %
  (`how: 'gesture'`) → medium shot 82 % of the full shot; his left hand 58 % → 51 % of its width inside the edge (least 5 %);
  the other medium shots unchanged (71 %, 83 %, 79 %).
- **A pet slid in depth with neither a cut nor a walk** (Known 0.73.0, `how: 'slide'`). Trial scene: granny on the sofa
  strokes the cat, then the boy feeds it, with a still camera (`"camera": false`, no cut) — 13 frames of the cat drifting
  toward the camera standing still (15.3–15.75 s). Now `tools/scene.py` gives the pet a short walk toward the next reacher
  (40 frame units, a few steps) before that person's turn, whenever it must change plane; `set.settleDepths` spreads the
  move over that walk and makes the depth follow the pet's own x (sampled every frame of the walk), so the depth stands
  while the feet stand (turning round, settling). Spread evenly over the walk it still slid 15 frames (the turn and the
  settle); following x: 0 frames. With a cut in the span the move still happens on the cut (the living-room CI scene: on
  the cut at 12.96 s). Side effect in the still scene: the boy's hand on the cat 43 % in view → passes (the cat stands
  40 units nearer him).

Fixed (second pass — the Known item of the first pass)
- **A small stroking hand "sank" because of its antialiased edge, not the drawing.** Still camera, very wide room shot:
  granny's hand on the cat measured 8–12 % sunk past its outline (limit 10 %). Captured again at a device pixel ratio of 2
  and 3, the same 13 moments: at most 6.2 % (2×) and 7.2 % (3×); zoomed, the hand lies on top of the cat's head. The hand
  is ~459 px there (about 21 × 21), so its 1–2 px antialiased rim is a large share of it; in a medium shot (living-room
  CI scene) the two scales agree (at most 3.4 % / 2.3 %). `acting_check` now measures a hand smaller than 1000 px again at
  2× (`tools/chrome_run.py --scale`; the probe's coordinates and the px thresholds — the 3 px contact band, the 80 px gap
  search, the 30-pixel minimum — scale with it) and says so in the note ("measured at 2× — the hand is 432 px"). Still
  scene: 12 % → 6 %, 19 of 19 pass. `tools/check_scene.py`: the still-camera scene must now pass `acting_check` in full,
  with the stroke measured at 2×. No runtime change.

Checked — the 20 3D scenes (`examples/scene-3d`, the three `examples/lighting` scripts, the 11 distinct trial scenes of
dot29–33, the 4 lighting trials of dot31, and the still-camera scene above), rebuilt on this code: `acting_check` 293 of
293 pass (only the still scene needed the 2× capture), 0 medium shots kept as the full shot; `light_side` 24 of 24 judged
pass (4 more — backlit, or at night without a lamp — reported, not judged).

Known
- Nothing open from this round.

## 0.73.0

Added — the machine measures the gesturing hands in the frame and the pet's reaction in its insert
- **Hands in the frame**: `tools/scene.py` gives every hand gesture of a person (wave, point, thumbs up, cheer, call out,
  V sign… — `GESTURES`) a moment at 40 / 55 / 70 % of the step, and `tools/acting_check.py` fails when a hand of that person
  lies past the left, right or top edge of the frame at the moment asked about (a hand below the bottom edge, hanging under
  a medium shot, is left out). On the 0.72.0 code, two vertical trial scenes: the boy waving then pointing in the street —
  the pointing hand 60 % of its width past the right edge; the vet and the boy in the park — 3 of 3 gestures out (wave 2 %,
  cheer 33 %, point 24 %).
- **The pet's reaction**: a pet's own turn (`mood` / `do`) gets a moment; `acting_check` asks ≥ 70 % of the pet in the frame at
  its middle, and when it starts within 3 s of an insert of that pet (`shotLog[…].then`) the insert must hold until the turn
  ends (`then.until`). On the 0.72.0 code the vertical power cut fails: the insert of the cat ended with the shine, the
  cat's fright (7.7–10.05 s) played in a new close shot of the same cat.
- `set.depth(rig, z, duration)`: a tween that moves a placed rig to another depth.
- `tools/check_scene.py`: granny on the sofa strokes the cat, then a boy standing 40 units nearer the camera feeds it (the cat
  must move into his plane, granny's hand stay on its head through the strokes); a boy waving and pointing in a vertical
  frame (both hands in the frame, no medium shot kept as the full shot); the vertical power cut must hold the insert of the
  cat through its fright.

Fixed — measured on the 14 trial scenes and examples of 0.72.0 (rebuilt): 198 of 198 pass (with the new measurements), 0
medium shots kept as the full shot
- **Two people at two depths reach for one pet**: the pet now stands in the plane of whoever reaches for it — first the
  first one, then, 0.45 s before each later reacher's turn, it moves to theirs (`set.depth`, written by `tools/scene.py` for
  a floor pet whose reachers stand more than 5 units apart in depth; added to the timeline before the camera is planned, so
  shots are framed with the pet where it stands). Granny on the sofa (plane −848) strokes the cat, the boy (−780) kneels
  to feed it: granny's hand 13 of 13 moments off the cat's head (least contact 0 %) → 0 of 13 (least 25 %, at most 3 %
  sunk); the boy's treat 0.6 % → 0.5 % of height; the cat in view 99 % → 96 %.
- **Gesturing hands leave the vertical frame**: a medium shot was kept across turns of the same person, framed on the
  first turn (head and shirt), so a later wave or point went out at the edge. A beat with a gesture now tells `direct` the
  moments (`hands`); the shot is kept only if both hands are inside it then (measured on the screen with a trial camera),
  otherwise it glides to a new one. `frameOn({ hands })` takes in both hands (plus 15 % of a hand) at those moments — a hand
  only has to fit the frame (92 % of the height, 94 % of the width), not the share of a person — up to the medium shot's
  distance limit (80 % of the full shot); past it, it slides toward the hand as far as the head and shirt stay in. A hidden
  host (out of the frame of the camera at the time of planning) is shown while its hands are measured. Street (boy): point
  60 % out → in, medium shots 74 % / 80 % of the full shot; park: vet wave 2 % out → in, vet point 24 % out → in (80 %).
- **The insert of the pet waits for its reaction**: when the beat right after the single shot holds only the pet(s) of the
  insert, the insert lasts until that beat ends and is framed at both moments (and nudged off the furniture at the edges,
  like the main shot — framed wider for the cat's startled jump, the sofa showed 16 % at the left edge). Vertical power cut:
  the cat's fright 7.7–10.05 s now plays in the insert cut at 5.97 s (before: a cut to a close shot of the cat at 7.7 s).

Fixed (second pass — the three Known items of the first pass) — the 14 trial scenes and examples rebuilt: all pass, 0
medium shots kept as the full shot
- **A two-handed cheer in a vertical medium shot**: a child's V-shaped cheer needs about 1.02 × the full shot to hold both
  hands, so no medium shot can. When the chosen medium shot of a beat with a gesture still does not hold the hands, the
  camera now takes the full shot with both hands in it (`frameOn(…, 'full', { hands })`, `shotLog` `how: 'gesture'`;
  `acting_check` reports it as a full shot chosen for the gesture, not as a medium shot kept as the full one; `scene.py`
  does not warn about it). Park, vet and boy: the boy's left hand 33 % of its width past the edge → 58 % inside.
- **Hands with room to spare**: `acting_check` now asks every gesturing hand to be at least 5 % of its width inside the
  edge (was: 2 px), and `direct` keeps a shot only when the hands are 6 % inside. A beat with a gesture may back the medium
  shot off to 83 % of the full shot (was 80 %; still under 85 %). The boy pointing in the street: 2 % → 17 % inside (medium
  83 % of the full shot); the vet pointing in the park: 25 % → 34 % (83 %).
- **The pet no longer slides in view when it changes depth**: `set.depth(…, { between })` records when the move may happen
  (from the end of the previous reacher's turn to the start of the next one's); after `direct`, `set.settleDepths(cuts,
  walks)` makes it instant on the latest cut in that span, or spreads it over the pet's own walk there; only with neither
  does it keep the 0.45 s tween. `acting_check` steps every frame (1/30 s) around each move in `set.depthLog` and fails a
  frame where the pet's depth changes while it stands still in view with no cut in between. Granny strokes, the boy feeds:
  13 frames of sliding (18.35–18.8 s) → 0 (moved on the cut at 13.36 s).
- `tools/check_scene.py`: the two-depth scene must move the cat unseen; a vertical park scene (the vet waves, the boy
  cheers, the vet points) must hold every hand ≥ 5 % inside the frame.

Known
- A full shot chosen for a gesture is a cut to a wider frame in the middle of a talk between medium shots (the boy's cheer
  in the park); a narrower cheer drawn for vertical frames would keep the medium shot.
- With neither a cut nor a walk of the pet between two reachers, the pet still slides 0.45 s in view (`how: 'slide'`,
  `acting_check` fails it); none of the trial scenes has that case.

## 0.72.0

Added — the machine follows the stroking hand, counts medium shots kept as full shots, and reaches the bottom-edge rule
- **The stroke is measured all the way through**: `tools/scene.py` gives each stroke of a pet a `track` of moments every
  0.1 s over the three strokes, and `tools/acting_check.py` measures each from the pixels (the captures of 0.71.0): the
  hand must stay on or against the pet (at least 5 % of it within 3 px of the pet's shape) and no more than 25 % of it may
  sink past the pet's outline (behind its head or back). On the 0.71.0 code: granny strokes the cat (b1) — the hand off
  the head at 4 of 13 moments, up to 64 % of it behind the cat's head; grandpa and the dog (b2) — off at 3 of 13, 40 %
  sunk; the living-room CI scene — 67 % sunk.
- **A medium shot kept as the full shot fails** `acting_check` (it was only noted), with what was tried (`set.shotLog`
  now carries each retry: its width and the furniture it cut, measured as the reviewer sees it), and the last line counts
  them; `tools/scene.py` says so too. On the 0.71.0 code: 5 in the 14 trial scenes and examples (the vertical clinic
  opening 97 %, the vertical power cut 98 %, the vertical park 93 %, `dem-mat-dien` 100 %, `toi-xem-tv` 106 %).
- `set.ruleLog`: which framing rules ran (the bottom-edge rule for pets: `petBottom`, `widen` / `shift`).
- `tools/check_scene.py`: a vertical power-cut scene (granny on the sofa speaks, shines the torch at the cat across the
  room — no medium shot may be kept as a full shot, the torch must point at the cat), a close shot of the vet next to a
  husky on a high stand (the bottom-edge rule must run and the dog stay whole: without it its box ends 16 % below the
  frame), and the living-room scene must follow the hand through the strokes. The 0.71.0 code fails the first and the
  last.

Fixed — measured on the 10 trial scenes of 0.69.0–0.71.0 and the 4 3D examples: 169 of 169 pass, 0 medium shots kept as
the full shot (the 0.71.0 code: 5 kept, and the stroke track fails in b1 and b2)
- **Why the medium shots were kept**: none of the five were people walking in — all were in vertical frames, where the
  width decides. (1) A medium shot was framed on the whole drawn width of the person, knees included: granny seated is
  912 px wide, her head and body 610 px — the vertical medium shot backed off exactly as far as the full shot (100 %). Now
  medium and close shots of a person take the width of the upper body (head, body, arms — `rig.el.than`). (2) A chibi
  head is about 0.44 × the person's height wide and must fit 90 % of a 1080 px frame: no single-person shot can be
  tighter than ~93 % of a full shot that fills 80 % of the height. The vertical full shot now fills 66 % (floor and wall
  around the person). (3) The retries (a medium shot no further back than 80 %, at the moment of the action) were thrown
  away because the flat estimate of `frameOn` said the TV or a table was cut — in the real picture nothing was (`direct`
  now places a trial camera and asks `propFraming()`, as `acting_check` does). (4) Two subjects far apart in a vertical
  frame (granny on the sofa shining the torch at the cat in the middle of the room: every two-shot cut the TV) — the
  camera takes a single shot of the person acting (`how: 'single'`); the pet has its own close shot next. Vertical clinic
  97 % → 71 %, park 93 % → 77 %, `dem-mat-dien` 100 % → 81 %, power cut 98 % → 54 % (granny alone), `toi-xem-tv`
  106 % → 81 % (at the moment, now that the real picture shows the TV whole).
- **A torch aimed at a pet off the frame**: the aim is corrected on the screen every frame, but a pet outside the frame
  is hidden and was not measured — the arm kept the angle set at build time and the beam went up to the ceiling across
  granny's face (the single shot above). Now the pet's head is projected from where it stands.
- **The stroking hand glides along the head**: the strokes rocked the shoulder and elbow (±4°, ±9°), so the hand drew
  an arc — up off the head, then down past its outline. Now the hand moves between two points 20 % of the head's width
  either side of the target (at most 10 frame units), each with its own two-joint solution, with the underside of the
  hand on one line: the wrist is raised or lowered by how far the hand hangs below it along the forearm (the hand lay flat
  at one end and dipped 26° at the other), 4 units above the target, and a point beyond the arm's reach (granny already
  leans her 25°) is brought in until the elbow bends. `set.target` gives the pet's head width (`span`). b1: off at 4 of 13
  → 0 of 13 (least contact 7 %), sunk 64 % → 16 %; b2: 3 of 13 → 0, 40 % → 6 %; living-room CI scene: 67 % → 21 %; the boy
  kneeling to the dog (acting-2, he is drawn in front) stays at 93 % contact, 0 % sunk.

Fixed (second pass — the three Known items of the first pass) — the 14 trial scenes and examples: 169 of 169 pass, 0
medium shots kept as the full shot
- **The stroking hand follows the pet's head frame by frame, and lies on top of it.** Each character's actions are
  sampled into frames once (`sequence`), so the hand cannot read the pet as it plays: the pet's sequence is now sampled
  first, and while the person's is sampled (`rig.bakeTime`) the stroke seeks the pet's sampled sequence to the same second
  and reads its head as drawn — the outline of its filled shapes, ears included (`RigThu.crownPoints`, cached per shape).
  Every frame the wrist height is searched (around the last frame's) for the hand, as drawn with the breathing that the
  sequence adds afterwards, to cover the head enough: column by column (2 units) the part of the hand over the head plus a
  1.2-unit band ≥ 16 % of the hand. The middle of the glide follows the head as drawn (a purring cat shifts it half a head
  sideways); a point the straight arm cannot bring down to the head moves back toward the person. A pet drawn over a
  seated person (`over`, so it is not hidden behind the shins) also hid the hand on its head: the hand always counted as
  "sunk" (contact ≈ sunk + 6 %, no height gave ≥ 15 % contact with ≤ 10 % sunk). While stroking (`onTopL/R`), the 3D set
  now draws that hand again in a layer just above the pet — a host copying the person's place, size and light, with a
  `<use>` of the wrist group and of the person's shading cut to the hand's shape — the same pixels as the real hand.
  `tools/scene.py` gives such a pet the depth of the seated person (only when nobody else reaches for it): 28–48 units
  nearer the camera, its head showed 4–6 units lower and to the side of the hand in a medium shot. `acting_check` now asks
  ≥ 15 % contact at every moment of the track and ≤ 10 % sunk (was 5 % and 25 %). Least contact / most sunk: b1 7 % / 16 %
  → 25 % / 3 %; b2 6 % sunk → 28 % / 4 %; living-room CI scene 5 % / 21 % → 16 % / 5 %; acting-2 (the boy is drawn in front)
  74 % / 0 %.
- **The single shot cuts to the pet within the turn**: after the single shot of the person acting (vertical, two subjects
  far apart), the camera cuts to a medium shot of the pet for the second half of the beat (`shotLog[…].then`); the next
  beat waits only 1 s after this insert, not 2.5 s (the vertical power cut lost its power-back-on full shot). Power cut:
  granny with the torch 4.1–5.6 s, then the cat 5.6–7.1 s.
- **The vertical full shot fills 80 % again**; 66 % only where the 80 % shot still cuts important furniture (`roomy`,
  `set.ruleLog` `roomyFull`). A vertical medium shot that is not narrower than 85 % of the full shot now has another retry:
  the width of the person's core — head and shirt, not the gesturing arms (`how: 'core'`, widened to 75 % of the full
  shot when that still works). Opening of one standing person, height of the person's frame on screen: street 0.86 →
  1.03, park 0.38 → 0.43; the CI scene (a boy alone in the street) 0.86 → 1.03 with its medium shot at 0.71.
- **Framing tries no longer move the camera**: `direct` placed a trial camera by copying it over the real one and never
  put the real one back — every later measurement was taken from the last trial's angle (the close shot of the cat in
  `dem-mat-dien` slid over and cut the TV, 97 %). And a chosen shot that still cuts important furniture is nudged
  sideways (0–80 units, either way) and back (up to 45 %) until it does not, without cutting its subjects (`set.ruleLog`
  `nudge`); retries are nudged before they are judged.
- `tools/check_scene.py`: the vertical power cut must cut from granny's single shot to the whole cat within the turn; a
  vertical opening of one person standing must fill ≥ 0.95 of the height (0.72.0 first pass: 0.86); the living-room
  stroke is held to the new limits. The first-pass code fails all three.

Known
- A pet stroked by a seated person keeps its own depth when someone else reaches for it too: in a medium shot its head
  then shows 4–6 frame units off where the hand is placed (the hand is placed in the stroker's plane).
- The core-width medium shot lets gesturing hands leave the vertical frame at its edges.
- The insert of the pet after a single shot is a fixed medium shot of the pet; it does not wait for its reaction (a
  reaction step on the next turn plays in the next shot).

## 0.71.0

Added — the machine sees a pet hidden behind a person, a hidden hand, and a medium shot that is really a full shot
- `tools/acting_check.py` measures **how much of a touched pet shows** (stroke, examine, treat…, at the moment asked
  about), from the pixels: it captures the frame as is, without the pet, and with the pet drawn on top of everything
  (characters are flat layers ordered by z-index); the pet's shape is where the last two differ, what shows is where the
  first two differ, inside its drawn head and body. At least 70 % of the pet and 60 % of its head must show. Two more
  captures (the toucher drawn on top, then with the hands painted magenta) give the **touching hand**: at least 70 % of
  it must show, and at least 5 % of it must lie on or against the pet (within 3 px of its shape) — a hand in full view
  that hovers beside the pet is not a touch. And a **seated person leans at most 25°** to reach a pet on the floor (`actingProbe` now gives each
  person's `lean` and each hand's drawn box). On the 0.70.0 code: granny on the sofa — cat 66 % shown (head 72 %), leaning
  40°; grandpa on the bench — his hand 1 % shown (wholly behind the dog's face, which no check saw), leaning 40°.
- **Medium shots are measured against the full shot**: `set.direct` logs every automatic medium shot with the width of
  the full shot of the same subjects at the same moments (`set.shotLog`); `tools/scene.py` warns when a medium shot is
  ≥ 85 % as wide, and `acting_check` fails it. With the camera code of 0.70.0 (only the log added), 12 medium shots in
  the 10 trial scenes were 88–100 % as wide as the full shot — 8 of them because the camera backed off to keep furniture
  whole (the same shot before the furniture step: 57–80 %), 4 because two subjects stood far apart.
- `set.place(pet, { over: person })` draws a pet over that person when they stand close (by default a person close to a
  pet is always drawn in front of it); `set.target(from, to, 'crown')` aims at the top of the head. `set.propFraming()`
  marks furniture nobody uses as `minor`.
- `tools/check_scene.py`: the living-room scene must measure the cat and granny's hand in view, the lean and the medium
  shot, and aim at the top of the cat's head; the park scene, grandpa's hand on the dog and his lean.

Fixed — measured on the 10 trial scenes of 0.69.0 / 0.70.0 (4 dot29 scenes, 2 acting scenes, 4 lighting scenes) and the
4 3D examples: with the new checks the 0.70.0 code fails 4 acting measurements (cat hidden, hand hidden, two 40° leans)
and 12 medium shots (and, with the contact check, the boy stroking the exam table in acting-1); now 140 of 140 pass in the trial scenes and 16 of 16 in the examples (the 0.70.0 code: 10 of 11 —
`examples/lighting/dem-mat-dien` cut the TV and the sofa)
- **A pet that walks over to a seated person stops on the side it comes from**, 0.22 × their height away (was 0.3,
  always on the knee side, behind the shins). On the knee side it stands in front of the shins, drawn over that person,
  and the hand rests just over the top edge of its head (`'crown'`), in front of the ears' outline, not behind them; on
  the hip side (no legs there) the person is drawn in front and the hand rests on the top of the head (`'top'`, 15 %
  down — aimed at the middle of the face it hid the face: 57 % of the cat's head showed). The lean is at most 25° (was
  40°). Granny strokes the cat: 66 % → 99 % of the cat shows, head 72 % → 99 %, lean 40° → 24°, 92 % of the hand shows
  (16 % on the cat); grandpa on the bench: hand 1 % → 97 % shown (7 % on the dog), lean 40° → 1°; the living-room CI
  scene: hand 88 %. A cat or dog that comes from the hip side (trial variants): cat 98 %, head 97 %, hand 100 %;
  dog 100 %, hand 91 %. The pet keeps its depth (moving it nearer the camera instead left the boy who later strokes it
  with his hand hovering above its head — hands reach in their own plane).
- **A medium shot almost as wide as the full shot** (≥ 85 %): the camera builds it again no further back than 80 % of
  the full shot, letting furniture nobody uses (the coffee table — never the TV or the sofa someone sits on) touch or
  cross the frame edge; if the subjects stand too far apart even so, it keeps the full shot rather than cut to a near
  copy. b1 99 % → 79 %, b2 100 % → 77 %, a1 97 % → 62 %, a2 94 % → 82 %, acting-1 90 % → 71 %, the lighting scenes 88 %
  → 79–84 %. Before keeping the full shot it tries the medium shot of the person acting and the pet **at the moment of
  the action** (the middle of the beat — a long beat merges every place they stood: the boy walks up, kneels, stands
  up): acting-2 92 % / 89 % → 82 % / 82 %, the boy and the dog both whole, at the stroke and the treat. An alternative
  medium shot is taken only when every pet in it is whole (`lastFrame.whole`), and the step that raises the bottom of
  the frame to the knees no longer does it when that cuts a pet that is a subject (the dog showed only its ears).
  Still the full shot: one-person shots while walking in (clinic, park openings) and granny with the cat in the vertical
  power cut. `acting_check` allows
  such a cut except at the opening moment, where the reviewer is asked about the furniture.
- **Reaching from the real shoulder when standing**: `#reachLow` aimed from the shoulder of the standard adult figure —
  the boy's shoulder is about 150 frame units lower, so the cat on the exam table at his head height counted as below
  the shoulder and he stroked the table edge by its tail (0 % of the hand on the cat — the new contact check; "hand
  reaches" passed at 1.3 % because the cat's body box includes the tail). He also stands 0.16 × his height from a pet on
  a table to stroke or brush it, as for examining (was 0.24). Now 0.1 %, 100 % of the hand on the cat.
- **A pet cut by the bottom edge of the frame** (seen by `tools/scene.py`): the camera takes it in whole if that means
  backing off at most 1.8×, or moves sideways so it is wholly out.
- **A close shot that widens into a two-shot** (a person next to the pet could not be pushed out of the frame) is framed
  as the medium shot of both, so the furniture step runs: in `examples/lighting/dem-mat-dien` the close shot of the cat
  took in granny's head with the TV 15 % shown at the right edge and the sofa cut at the left (the power-cut moment);
  now both are whole.

  In the `acting-1` trial scene the cat on the table was cut by the bottom edge of the vet's close shot (67 %, 1.8–4.8 s,
  `tools/scene.py` warned): gone with the change above — that shot is now the medium shot of the vet and the cat.

Known
- The new bottom-edge rule for pets is not reached by any trial scene or example any more (the case that needed it went
  with the two-shot change); it is not exercised by CI.
- Medium shots kept as full shots: one person walking in (clinic, park, the vertical power cut's opening) and, in the
  vertical power cut, granny with the cat.
- A pet on the knee side shows the stroking hand over its head's outline (7–16 % of the hand on it); during the strokes
  the hand rises a little off the head before coming down again.

## 0.70.0

Added — the machine sees what the reviewers saw in 0.69.0
- `tools/acting_check.py` measures a hand to the parts of a pet **you can see**: a grid over the drawn head and body,
  less what the legs of a person in front of it hide (`set.actingProbe()` now gives each pet its drawn head / body
  boxes and each person's thighs and shins as capsules). The framing box of the cat by granny on the sofa reached
  behind her knee, so her hand resting on her own knee measured 0.0 % — "pass" — while both reviewers saw it miss; now
  15.7 % of her height, fail. A seated person's hand must also not rest on their own thigh / knee.
- **Put down** is measured: `moments.json` has a `putDown` moment (the pet, who put it down — `carry` and
  `handOverPet` are followed), and `acting_check` checks that from the release to 0.8 s after the step the pet is on
  the floor next to that person (within 12 % of their height, across) and does not slide (1.5 %).
- **Furniture at the frame edges** is measured at every moment of `moments.json` (`set.propFraming()`: boxes — sofa,
  tables, stands — and TV / table / counter / chair cutouts; whole inside means 3 % of the half-frame clear of the
  edge, as `frameOn` uses). On the 0.69.0 camera code it fails 7 moments in the 8 trial scenes, among them the
  landscape living-room opening (TV 49 % shown — the reviewers' miss) and the vertical flashlight shot (TV 48 %,
  coffee table 82 %). Boxes take a `name` (`set.box({ …, name })`; `tools/scene.py` passes the preset names).
- `tools/check_scene.py` builds a living-room scene (granny on the sofa strokes and picks up a cat that walks over) and
  asks for the put-down in the park scene; with the 0.69.0 runtime both fail (stroke 16.0 %, hand on the lap, coffee
  table cut 90 %; dog put down 19.9 % of the boy's height away, by the bench).

Fixed — measured on the 4 dot29 trial scenes (clinic hand-over, living-room hand-over, sofa, bench), the 4 lighting
trial scenes, the two 0.68.0 acting scenes and the park CI scene: with the new checks the 0.69.0 code fails 6 acting
measurements (in 4 scenes) and 7 furniture moments (in the 8 trial scenes); now 99 of 99 pass, and 30 of 30 on the
two CI scenes
- **A seated person reaches the pet past their knees**: they lean over their knees towards it — up to 40°, just enough
  for its head to come within reach — and the arm is aimed from the real, seated shoulder (it was aimed from the
  standing one, 56 units higher, so the hand came down on the person's own knee); the other arm hangs instead of
  swinging up behind. Granny strokes the cat: 15.7 % → 0.6 % of her height; grandpa on the bench, whose hand rested on
  his thigh beside the dog's head: 1.0 %, off the lap.
- **A pet handed over and put down by the receiver lands by the receiver's feet**, on the side away from the giver,
  instead of sliding back to where it was first picked up: clinic (vet puts the dog down) 33.9 % → 0.0 % of the
  height from her, park CI scene 19.9 % → 0.0 %. The offset belongs to the receiver (`petDrop`, read by the pet's
  `dropX()`), so seeking anywhere in the timeline gives the same place; `tools/scene.py` tells `takePet` where a pet
  that walked earlier stood (`{ petAt }`) — at build time its state is back at frame 0.
- **A later turn finds the pet where it was put down**: `tools/scene.py` follows `carry` → `handOverPet` → `putDown`
  and stores where the receiver puts the pet (the same spot as the rig), so a later stroke / pick-up / walk-over aims
  there. Before, the boy who had just put the dog down by his feet walked over to the bench, where grandpa had picked
  it up, to stroke it: 12.2 % of his height from the dog → 0.9 %, no step. The park CI scene ends with that stroke.
- `acting_check`: "stays put" compares the pet's place with the person who put it down (a camera cut between the
  moments read as a 39.6 % slide), and its last moment is before the next turn; a kneeling person is no longer taken as
  seated on the bench behind them (seat line "+6.7 % sunk in").
- **Furniture no longer cut by the frame edge**: `frameOn` fixed one piece at a time, and the last pass of the full
  shot re-centred the camera to take in the coffee table, which put the TV it had just pushed out back on the right
  edge (49 %). Now, when something is still cut, it tries a range of camera positions (and, for a full or medium
  shot, up to 1.35 / 1.45 × further back; vertical 1.6) with the subjects still whole and takes the one with the least
  cut; boxes are measured by their nearer face, not their middle. All 7 furniture misses above pass.

Known
- Stroking from a sofa, granny leans far over her knees (up to 40°) and the cat stands partly behind her shins.
- To keep the furniture whole a medium shot of two subjects far apart can be almost as wide as the full shot.

## 0.69.0

Added — handing over, seated people and the lit side, measured
- **`tools/light_side.py <scene dirs…>`**: measures from the pixels whether the half of each character facing the main
  light is brighter than the other half — the one lighting question the reviewer kept failing (0.68.0). It captures
  the opening frame three times (as is, without the characters — their pixels are what differs —, and without the body
  shading), and compares the brightness of the two halves of each person's head and upper body: the half facing the
  light must be 8 % brighter (or the shading must add 8 %). Backlit people (a bright window or lamp behind ≥ 20 % of the
  head and upper body) and people at night with no lamp near are reported, not judged; `--all` also measures at the acting moments. `tools/chrome_run.py --steps` runs several
  evaluations and screenshots in one page load for it.
- `tools/acting_check.py` measures more: **`carry`** (the hand reaches the pet, and at the end of the turn the pet is in
  the arms, against the body), and a **seated** person's seat line against the top of the sofa / bench under them
  (within 3 % of their height; above is floating, below sunk in). Seated people's feet are checked too.
- `["handOver", "@other"]` alone makes the other **take** it at the same time when they have the item put away;
  `["handOverPet", "@other"]` alone adds the other's `takePet` (alone it broke the scene: a later `putDown` said
  "not carrying a pet").
- `tools/check_scene.py` builds a park scene (the boy hands his cup to grandpa on the bench, the dog walks over,
  grandpa strokes it, picks it up and hands it to the boy) and runs both tools on it.

Fixed — measured on 4 trial scenes (clinic: hand over the dog, hand over pills; living room: cup, carry, hand over the
cat; sofa: stroke and carry a cat that walks over; bench: the same with a dog): 1 of 4 hand measurements passed with
the 0.68.0 code (the clinic scene did not build: `handOverPet` alone), 18 of 18 now (hands, pet in the arms, seat);
with the two 0.68.0 acting scenes and the CI scene, 37 of 37
- **Handing over** aims at the point between the two shoulders, as the handshake does (a fixed pose held the item at the
  belly): the hands come within 2.8–3.8 % of the height of each other, against 18.8–19.9 %. The givers stand 0.28 × the
  height apart (0.45 before) and 0.34 for a carried pet (0.42 before: 7.8 % → 2.1–2.9 %); the pet is handed to where the
  receiver stands at that turn. A single `"holds"` item sits in the hand on the side of the person it goes to or comes
  from (the right hand reached across the belly towards someone on the left).
- **Carrying**: the camera no longer flies back while someone holds a pet. The pet's body shading is a 4400-unit
  rectangle cut by a mask, and measuring the carrier's drawing counted it — the carrier "was" ten times wider; the full
  shot also warned that the frame cut the vet.
- A pet that walked over before being picked up is held in the arms, not at the distance it walked (the cat flew out of
  the frame when granny on the sofa picked it up).
- A pet handed over and put down by the receiver goes down to the floor (it floated at the receiver's chest height,
  then dropped).
- A **seated** person reaches for where a pet that walked over stands at that turn, not where it stood when the scene
  began (grandpa on the bench held his hand out level, 6.7 % of the height above the dog's back → 0.0 %).
- The park bench is 100 high, a seated person's seat height (85: grandpa floated 3.5 % of his height above it; 0.9 % now).
- **A seated person looks seated**: on a sofa or bench, with no `"faces"`, they turn three-quarters into the room, and
  seated three-quarters the thighs lie level on the seat, pointing the way they face, with the shins hanging straight
  down (facing the camera the thigh was a short stub in line with the shin: they seemed to stand in front of the seat).
  The upright part of the thigh stays what it was, so the seat line and the feet do not move (feet within 1.7 % of the
  floor; turning half-way left the knee too low, feet 4.5 % into the floor, before the thigh length was matched to the
  turn). Picking up a pet while seated keeps a slight turn (0.22) so the thighs stay on the seat; a pet that walks over
  to the side the knees point to stops 0.3 × the height away, not behind the knees.
- **Pets keep their colour**: the shade on a pet's far side was the cool blue of a person's daylight shade at 0.58–0.70
  (×1.45 for pets, ×1.5 again when small on screen) — the grey cat on the sofa and the orange corgi turned blue-grey,
  most of all in someone's arms. A pet's shade is now a warm neutral dark, at most 0.45; in someone's arms at most 0.2,
  with no floor bounce.
- **Light on one side**: the light and shade across a character's body followed where they stood when the scene began —
  someone who had walked a few steps stood wholly in the dark (or light) half of it. And in daylight the side facing
  the light got nothing, only the far side darkened: people in daylight are now warmed by the sun / window on that side
  (0.32) and a little darker on the other (0.34, was 0.24). Night, evening and lamp-lit shading are unchanged.
  Measured with `light_side.py` on 21 people in 8 scenes (the 4 above and the 4 lighting trial scenes from 0.66.0):
  6 passed before; median shading in daylight +4.7 % → +12.2 % of the brightness, visible difference between the
  halves +5.9 % → +11.7 %. A window only partly behind someone (up to ~20 % of the head and upper body) no longer
  dims the lit side as much as a window right behind them (grandpa in the living room +6.1 / +6.5 % → +6.9 / +6.5 %).
  He stands right in front of that window (21–24 % of his head and upper body), so `light_side.py` now counts a bright
  window or lamp behind ≥ 20 % as backlit and says so instead of judging it (0.3 before): 18 of 18 judged pass. Not
  judged: 5 backlit (living room, 21–50 %) and 2 night scenes with no lamp near (shading +4 %, as before).

- **The acting is measured at the moment the reviewer sees** (Gemini on 0.69.0: grandpa on the bench "strokes" the dog
  with both hands at his sides; granny "picks up" the cat while it still sits on the floor; grandpa only touches the
  dog by his knee). The moments came from 30 / 50 / 70 % of the whole turn, and `acting_check` passed on the closest
  of the three: the stroke turn waits for the camera before the hand moves (at 50 %: 6.7 % of the height away, at
  70 %: 5.5 % — "pass"), and a pet is only in the arms from about 75 % of `carry`. Now the moments come from the action
  itself (`window.__sceneTimings.reaches`): 40 / 55 / 70 % of it, a pick-up 35 / 82 / 95 %; the hand is judged at the
  middle one, the moment asked about, and a picked-up pet must be against the chest (above 60 % of the body; seated:
  above the seat line) at the middle and the last. On the 0.69.0 builds the new check fails exactly where the reviewers
  did (4 misses); rebuilt: 42 of 42 on the 7 trial scenes (grandpa's hand 2.5 % from the dog at the moment asked).
- A pet that walked and is then picked up sits in the arms in every frame, also when the player jumps straight to a
  time (rendering, measuring): the carrier placed it using the pet's old position before the pet redrew itself — the
  cat on the sofa was a third of the frame to the left of granny's arms. A carried pet now ignores its own walk offset.
- A piece of furniture counts as inside the frame only with 3 % of the half-frame to spare: 97 % shown — or all of it,
  touching the edge — was taken as inside. The vertical power-cut opening, with granny now seated three-quarters,
  left the TV stand touching the right edge (Gemini); now it stands clear.

Known
- A pet handed over and put down by the receiver goes back to the spot it was first picked up from, sliding across
  the floor if the receiver stands elsewhere.
- In the preset hints a pet on the floor stands at z -500, nearer the camera than the sofa: a seated owner cannot
  reach it (the tool says so). The hints now say to give it the sofa's / bench's z.
- Granny on the sofa stroking a cat that walked over rests her hand on her own knee, just short of the cat (both
  reviewers; `acting_check` passes it — the cat's box reaches behind the knee). In the landscape living room the TV
  is cut by the right edge in the opening shot, and in the vertical one the TV stand still touches the edge in the
  medium shot of the flashlight.

Audit of the same frames (4 lighting scenes from 0.66.0, the 2 acting scenes from 0.68.0, the 2 seated scenes; 93
questions): Gemini 4 Hydrogen 81 / 85 (8 n/a), against 73 / 85 before the last fixes in this release — the seated
carry, stroke and the light-facing side now pass. Gemini 3.8 Flash answered "no shadows, flat shading" for every
frame in the final run (65 / 85), while the frames show them; its run before the last fixes gave 70 / 86 and agreed
with Hydrogen on the seated carry.

## 0.68.0

Added — the acting is measured
- **`tools/acting_check.py <scene dirs…>`**: opens each 3D scene, seeks to 30 / 50 / 70 % of every turn where a hand
  must reach something, and measures from the drawing itself (`set.actingProbe()`): the closest palm must come
  within 6 % of the person's height of the pet's head or body, or of the other person's hand; every standing
  person's feet within 3 % of the floor; a walking person's feet on the floor all the way. Exit code 1 on a miss.
  `tools/check_scene.py` runs it on a small clinic scene (kneel, make room, handshake).
- `moments.json` holds these moments too, with questions for a reviewer: `tools/light_audit.py` now asks about the
  acting as well as the light.
- A turn that needs something in the hand gets it: `tiêm` (inject) gives the vet a syringe, kept out of sight until
  the injection; `dắt` (leash) a leash.

Fixed — measured on two trial scenes (clinic: examine, listen, inject, treat, brush, stroke, handshake; park: walk,
stroke, treat): 2 of 11 measurements passed before, 10 of 10 now
- A person **kneels** to stroke, feed, examine or brush a pet on the floor; standing, the hand stopped at the dog's
  back, 12 % of the height from its head.
- A person who walks to a pet where someone already stands no longer stands **inside** them: the one already
  there steps aside first (the boy stroking the cat on the exam table overlapped the vet and touched the table).
- Stroking aims at the pet's back, as people do, and is measured there.
- **Handshake**: `A → B: bắt tay` makes B shake hands back (alone, B's arm hung down); A uses the hand on B's side
  and aims at where B stands at that moment, not at the start of the scene (the vet held out the far hand towards
  where the boy had been); they stand 0.22 × height apart, close enough for the short arms to meet (0.38 left the
  hands 24 % of the height apart); and the shot is a full one, so the hands are in it.
- A calico cat purrs when stroked (it wagged its tail like a dog: only breeds with "cat" in the name counted).
- An explicit `walk` step moves the person for the turns after it (a later "step closer" was computed from the old
  spot and stopped a whole frame short).
- Vertical living room: the sofa is shorter and nearer the middle as well as the TV, so the full shot holds both
  (the 0.67.0 known issue).

Audit of the same frames (4 lighting scenes from 0.66.0 + the 2 acting scenes, 75 questions):

| Reviewer | Score | Acting questions | Fails |
|---|---|---|---|
| Gemini 4 Hydrogen | 59 / 67 (8 n/a) | 16 / 16 (5 n/a: feet below the frame) | the side facing the light not brighter (5), shadow / pool / walk brightness (3) |
| Gemini 3.8 Flash | 70 / 74 | 21 / 21 | long evening shadows (1), park daylight (3) |

Hydrogen's answers about the lighting change between two runs on identical sheets (Q10, Q23, Q31 yes → no; Q6 no →
yes): single fails there are noise. Steady across both runs: "is the side facing the light brighter" fails in
daylight scenes.

## 0.67.0

Changed — no network needed to render, and lighter films
- **GSAP is pinned and shipped with the composition**: `vendor/gsap-3.15.1.min.js` is copied next to every
  composition `tools/scene.py` and `tools/reel.py` write (as `gsap.min.js`), and the examples and test pages load
  it from `vendor/`. They used to load `gsap@3` from a CDN: CI failed when the CDN did not answer (0.65.0), and a
  new GSAP release could change how a scene renders. 3.15.1 is what `gsap@3` served until now — the 7 trial scenes
  render identically, pixel for pixel. The docs show the pinned CDN URL for your own projects.
- **Film grain is added when a film is joined** (`tools/film.py`, `"grain": "post"`, the default): the scenes are
  built with `--no-grain` and FFmpeg adds the grain (`noise=alls=3`) while it prepares each part. Measured on a
  14.2 s vertical scene: the page's grain layer costs about a quarter of the render time (22.9 s against 16.8 s,
  median of 3) and makes the file about 10 times larger (43 MB against 4.2 MB), and after compression it is
  barely visible (standard deviation over the sky 19.31 against 19.18 without). FFmpeg's grain at strength 3
  gives the same amount (19.26) in a 9 MB file. `"grain": "page"` keeps the old layer, `"none"` leaves grain out.
  Without the page's grain (blended `overlay`) the picture is a touch darker, as night scenes were meant to be.
  `tools/scene.py --no-grain` drops the layer from any 3D scene.
  A 5-scene vertical film (park → night, a walk past street lamps, watching TV, a power cut, the clinic; 77 s)
  built and rendered in 183 s and came out at 56 MB (0.73 MB per second, against 1.38 for the 0.63.0 trial film
  with the page's grain).

Added
- `tools/light_audit.py --report -o audit/` writes `audit/report.html`: each sheet with every reviewer's answers
  (every `answers*.json` in the folder), failures in red, and the score history — quicker to read than JSON.

Fixed
- In the shading on a character the light comes from the strongest source in front of or beside them; a lamp
  behind them (the exam lamp behind the table) only gives a rim — its direction left the body shaded evenly.
- A piece of furniture cut by only 3 % at the frame edge counts as cut (it used to need 12 %); a full shot that
  still cuts some after placing each one moves back to take them all in, within the same limit. A piece wider than
  half the frame (the sofa in a vertical frame) is no longer skipped.

Known
- In the vertical living room the sofa and the TV do not both fit a full shot within the 1.6 × pull-back limit: the
  power-cut opening still cuts the sofa at the left edge.

## 0.66.0

Changed — the lighting in its own module
- **`runtime/lighting.js`**: everything about light (time of day, lamps, windows, sun, shadows, light in the hand,
  bounce light, beams) moved out of `set3d.js` (1,669 → 1,145 lines) into `createLighting(S)`, which reads the
  set's shared arrays and the current lighting state through `S`. No change in behaviour: 7 trial scenes
  captured before and after are identical pixel for pixel (the captures were first checked to be repeatable).

Added
- **`references/lighting.md`**: a guide to the light for people writing scenes — times of day, lamps, screens,
  windows, the sky changing, power cuts, the flashlight and the examining light, shadows, the lens and grain
  switches — each with the script line, the scene-file key and a picture (`references/img/`).
- **`examples/lighting/`**: three scripts ready to run — `dem-mat-dien.txt` (a power cut, granny shines a
  flashlight at the cat), `chieu-cong-vien.txt` (evening to night in the park), `toi-xem-tv.txt` (watching TV at
  night). `tools/check_scene.py` checks they parse.

Fixed — framing people at different depths
- A person farther from the camera than the subject (granny on the sofa behind the cat) is now measured where she
  appears on screen, not where she stands: a close shot of the cat either leaves her out completely or takes her
  whole head in — a strip of her hair used to show at the frame edge, or half of her.
- Moving the camera sideways to push someone out of the frame is worked out from where they stand, so they do
  not slide back in after the move.
- Someone entirely above or below the frame no longer counts as cut by the side edge (a close shot of granny was
  pushed off-centre by the cat on the floor below the frame).
- Widening a close shot to take in a person's head leaves 12 % above it (4 % touched the top edge).

Measured — the final lighting check (park → night, a walk past street lamps, a power cut with a flashlight, the
clinic; vertical; same 42 questions as 0.65.0)
- Gemini 4 Hydrogen: 37 / 39 (3 n/a) — was 31 / 39. Gemini 3.8 Flash: 31 / 39 — was 28 / 39.
- Both still say no to: a piece of furniture cut by the edge in the power-cut opening, and which side of the vet
  faces the light in the clinic.
- Render time (3 runs each, vertical 1080 × 1920 unless noted, under load 10–28 from the renders themselves):

  | Scene | Video | Render (min / median / max) |
  |---|---|---|
  | park, evening → night | 12.6 s | 24.0 / 24.6 / 24.7 s |
  | street at night, walking | 14.2 s | 20.5 / 22.9 / 24.5 s |
  | the same with `"grain": false` | 14.2 s | 15.0 / 16.8 / 17.6 s |
  | power cut, flashlight | 11.9 s | 18.2 / 21.9 / 21.9 s |
  | clinic, day | 15.9 s | 18.7 / 22.3 / 22.9 s |
  | living room, TV (landscape) | 9.3 s | 19.9 / 22.1 / 22.7 s |

  About 1.2–2.4 s of rendering per second of video; dropping the film grain saves about a quarter.

## 0.65.0

Fixed — light that reads at small sizes
- **Which side faces the light**: the shading on a character is stronger the smaller it is on screen (up to 1.5 ×
  below 700 px tall), the dark half starts right after the middle of the body (0.95 of the darkness instead of
  0.75), the lit side glows a little more, and in the day the far side turns cool blue-grey instead of just
  darker. With no lamp near, a thin rim of light sits on the edge facing the sun or the sky.
- **Under a lamp at night** a character is lit 1.7 × more by the lamp (the lamp is the only light), has a faint glow
  of the lamp's colour round them, and their shadow is at least their own height and darker — it used to sit
  right under the feet.
- **The flashlight follows the pet on every frame**: the arm holding it is turned each frame so the beam, measured
  on the screen (lens → pet's face, through each SVG element's screen matrix), points at the pet under whatever
  camera angle is on. It used to be aimed once, when the timeline was built.
- A vertical full shot may pull back up to 60 % to take in a piece of furniture the edge would cut in half (35 %
  in a landscape frame).

Measured — the same frames (park → night, a walk past street lamps, a power cut with a flashlight, the clinic)
checked by two models
- Gemini 4 Hydrogen: 31 / 39 (3 n/a). Gemini 3.8 Flash: 28 / 39. They agree on 37 of the 42 answers.
- Both say no to: which side faces the light (three scenes), shadows pointing away from the street lamp (twice),
  the walking boy's shadow changing, an object cut by the edge in the power-cut opening. The shading and
  lamp-shadow changes above were made after these runs and checked on the frames, not re-scored.
- They disagree on long evening shadows, a character brighter near the lamp (twice), the cat lit by the beam, and
  the cat's shadow — treat single answers to those as noise.
- Gemini 4 Carbon is a paid model in AI Studio; it was not used.

## 0.64.0

Fixed — the camera and the light it is meant to show
- After the sky turns to night the wide shot is held until the change is three quarters done, so the lamps are
  seen switching on — the next close shot came first and the street lamp head was out of the frame.
- A turn where someone walks may cut away from the previous shot after 1 s, like a spoken line: holding the
  shot for 2.5 s let the boy walk out of a medium shot, half his head left at the frame edge.
- A pet squints when the flashlight beam crosses its face ON THE SCREEN (the beam is aimed on the screen): measured
  in the room, a pet nearer the camera than the person was off the beam's line even when the beam hit its face.
- The soft shadow under a box spreads 40 further to each side, and the exam lamp hangs behind and to the right
  of the table: its shadow falls diagonally to the front left and shows even in a vertical frame, where the
  strip of floor in front of the table is very thin.

Added
- `"grain": false` in a scene's `"set"` (`set.light({ grain: false })`): drop only the film grain. Measured on a
  13.6 s vertical scene: about 17.5 s to render with grain, 14 s without (the grain is the costly part of the
  lens layer; the colour grade, vignette, body shading and blurred shadows cost little). Use it for drafts.
- Walking past lamps at night: two moments in `moments.json` (start and end of the walk) asking whether the
  shadow changed direction or length and whether the character is brighter nearer a lamp.

Measured
- `light_audit.py` on park → night, a walk past two street lamps, a power cut with a flashlight, the clinic
  (vertical): 32 / 39 (3 n/a). The new walking questions pass (the shadow turns from right to left past the lamp;
  he is brighter next to it), the lamp is seen lit after nightfall, the exam table shows its shadow. Failing:
  which side faces the light (three times — the shading is too soft to read at that size), the TV cut by the edge
  in the power-cut opening, the cat's squint in the power cut (fixed after the run, above), the boy under the lamp
  not brighter than the lit ground, flat characters in the clinic.
- Tried and dropped: aiming the flashlight through a fixed straight-on camera instead of the camera at build
  time — in a vertical frame the real camera is nearer and tilted more, and the beam went over the cat's head.
- Per-frame update (seek + `set.update` + style and layout) is about 0.35 ms — the time goes into painting, not
  into the script.
- Two replacements for the grain did not render faster (a noise tile drawn once on a canvas; the same noise with
  normal blending), and the machine's load made later timings noisy (the same render 17 s, then 29 s), so the
  grain stays as it was, with the switch to turn it off.

## 0.63.0

Added — the light outdoors, on the TV, and in a vertical frame
- **The sky follows the time of day**: the part of the frame above the walls (the set's background) gets a layer
  that turns warm and dim in the evening and dark blue at night. A vertical frame shows half its height above
  the walls, and that was bright blue in the middle of the night. A sky painted on a wall (the park:
  `"skyline": 0.58` in `room`) darkens the same way.
- **Street lamps throw a pool of light** on the ground below them in the evening and at night, and their shadows
  are darker (people's shadows used to sit right under their feet).
- **The TV glows on the wall** behind it at night, in the colour of the picture it is showing, flickering with it.
- **Shadows soften with distance**: dark and sharp at the feet, paler and blurred towards the tail; long shadows
  blur more.
- **`set.aimAt(from, to)`**: a target where `to` really appears on the screen, for `shine` — a pet nearer the
  camera than the person looks lower than it would in the person's plane, and the beam went over its head. The
  flashlight beam is also longer and lights what lies along it further away.
- In the evening the side of a character facing the sun is a little warmer and the far side darker.
- A wide (full) shot moves back up to 35 % to take in a piece of furniture the frame edge would cut in half (the
  TV in a vertical living room); a vertical frame may move further sideways for it.

Changed — the lighting check
- Harder questions: long evening shadows pointing the same way, a pool of light under a street lamp, a person
  near a lamp brighter than the dark around, shadows pointing away from the lamp, the TV's glow, which side of a
  character faces the light, and the place getting darker than at the start of the sky change (named by time).
- A question about something that is not in the frame can be answered "n/a"; it is left out of the score and
  listed. Questions about lamps go in the wide opening shot when nothing changes the light, after nightfall when
  the sky turns, and never while the power is off.

Measured — `light_audit.py` on a 5-scene vertical film (park evening → night, street at night, TV, power cut,
clinic)
- With the 0.62.0 lighting and the new questions: 28 / 49 — many of them asked about lamps out of the frame.
- After the sky layer, lamp pools, TV glow and the question fixes: 37 / 45 (3 n/a). Still failing: furniture cut
  by the edge of the vertical frame (fixed after this run for full shots, checked on the frame), the TV glow
  (made brighter after this run), the lamp head out of frame at the end of the sky change, the exam table's
  shadow in the vertical clinic shot.

## 0.62.0

Added — checking the light from still frames
- **`tools/light_audit.py`**: a lighting check that asks one yes / no question about one still frame at a time,
  instead of a score for a whole video. `tools/scene.py` now writes `moments.json` next to a 3D scene: the moments
  that matter for the light (the opening, a power cut, the power coming back, the sky turning, a lamp switched,
  a flashlight, an examining light), each with questions whose right answer is "yes" ("Are the animal's eyes
  narrowed in the light?"). `light_audit.py scene-dirs… -o audit/` captures a sheet of those frames per scene and
  writes `prompt.txt`; `--score answers.json` counts the yes answers, lists the failures and appends the run to
  `history.json`. Scoring the whole video, the reviewer contradicted the frames (wave 21); on stills it agreed
  with them.
- **Exam room**: an examining lamp hangs behind the table, lit in the day: a cone of light, a lit area on the
  table, shadows of the table and the people towards the camera.

Fixed — after the still-frame check
- Furniture shadows: the soft shadow under a box is now an even, blurred dark patch reaching just past its
  edges (a round gradient had its dark middle hidden under the box and almost nothing showed), and a long
  shadow stays dark up to the edge of the box before it fades — the exam table no longer floats.
- Walls get slightly darker towards the ceiling in the day and the evening: a white room is no longer flat as
  paper.
- The examining light shows in a bright room: a bigger glint at the lamp with a faint grey ring round it, and a
  hotspot laid over the fur rather than blended (blending with `screen` vanishes on white).
- A flashlight makes the pet it lights cast a shadow, mostly sideways away from the hand (the geometric
  direction, towards the camera, falls out of the frame).
- Close shots keep 8 % headroom above the head and cut just below the shoulders, not across the chest.
- Things cut in half by the side of the frame (a TV, a table): the camera moves sideways, at most a third of
  half the frame, so that they are fully in or fully out; a sliver of a foreground plant is pushed out.
- Character shading in the day is a little stronger (0.24): in a bright clinic they read less pasted on.

Measured — `light_audit.py` on the trial film (living room evening → night, power cut with a flashlight, clinic)
- 0.61.0: 22 / 23 yes — the exam table had no shadow.
- First draft of 0.62.0, with 4 new questions (27): 23 / 27 — a sliver of the foreground plant at the frame
  edge (twice), no shadow of the cat in the flashlight, flat characters in the clinic.
- Second draft: 26 / 27 — the cat's shadow fell towards the flashlight; fixed after that run (it now follows the
  direction of the beam), checked on the frame, not re-scored.

## 0.61.0

Added — light you can hold, light that bounces
- **A real light beam for the examining light**: bright at the lamp, fading out, soft-edged, with a white
  hotspot where it lands (it used to be a flat yellow wedge). In a 3D set the beam is a light source that moves
  with the hand: the pet it reaches is lit from that side and **squints** (eyes half-closed, pupils narrow).
- **Flashlight**: `shine(target, hold = 2)` on a person (`["shine", "@cat"]` in a scene file, `bà → mèo: rọi đèn`
  or `[rọi đèn pin]` in a script). In a dark room (a power cut) the beam lights the pet, throws a pool of light on
  the floor or on the back wall, and shows bright against the dark.
- The beam is drawn as its own layer over the characters (blended with `screen`), not inside the drawing of
  the person holding it — there it was greyed by that person's own darkness and shading.
- **Shadows climb walls**: a long shadow (of a character or a piece of furniture) that reaches a wall goes on
  up the wall instead of running through it.
- **Bounce light**: a lit floor reflects its colour onto legs, skirts and bellies — strongest in a patch of
  sunlight (floor colour mixed with sunlight), weaker under a lamp, faint at night.
- **The camera sees the room change**: a turn with `"sky"` or `"power"` is always a wide shot of everyone and
  the lamps, even when someone speaks on it; while the sky turns the camera slowly pulls back (`drift`).

Fixed — framing
- A close shot of a pet with a person standing right behind it no longer shows a body without a head: when the
  camera cannot move sideways it widens to a two-shot that takes the head in (up to 2.5 × further back). It
  also catches a head of which only the chin shows at the top edge.
- A pet nearer the camera than the others in a two-shot is no longer cut at the bottom edge: the frame leaves
  room for how much lower it falls on screen.
- The bottom edge of a medium or full shot no longer cuts a person at the ankles: the frame drops to show the
  feet, or rises to the knees when the head would not fit.
- Lamps are off at the start of a scene whose sky turns to night, and switch on as it gets dark (they used to
  burn in full afternoon sun). `set.shift` now switches on lamps that are off whenever the sky gets darker.
- The white frame of a window stayed bright in a power cut: the darkness of the room now covers it too.
- Contact shadows under characters are darker: in a bright clinic they read as standing on the floor.

Measured
- Gemini lighting review of the trial film (3 scenes): 5 / 3 / 2, then 4 / 3 / 2 after the fixes above —
  the target of 6 was not reached. Several points of that review contradict the frames (it reports no squint and
  no pool of light where both are visible), so the scores are noisy; the remaining real issues are the thin
  examining beam on a white background and a flat-looking clinic.

## 0.60.0

Added — the whole frame in the light
- **Things in the room take the light**: tables, sofas, counters cast long shadows away from each lamp above
  them, along the evening sun, and along the sun when they stand in a patch of sunlight. Flat props (plant,
  TV) get a rim of light like the characters.
- **Lens**: a colour grade for the time of day (cool at night, warm in the evening), darker corners, a fine
  film grain that moves every frame (from the timeline, so seeking is exact), a wide soft glare round every
  bulb and round a sunny window. `set.light({ lens: false })` turns it off.
- **The light changes within a scene**: `tl.add(set.shift('night', 6), t)` — the sun fades, the room darkens
  and changes colour, and the lamps switch themselves on (flickering) when it is dark enough. In a scene file
  `"sky": "night"` (or `{ "to": "night", "dur": 6 }`) on a turn; in a script `[trời tối dần]`, `[hoàng hôn]`,
  `[trời sáng]`, or `ánh sáng: chiều → tối` in the scene line (the sky turns halfway through the scene).
- **Power cut**: `"power": "off"` / `"on"` on a turn (`[mất điện]` / `[có điện]` in a script) — every lamp and
  screen goes out at once, then they come back one after the other, each with a flicker.
- **The camera sees the light**: the opening shot and a lamp turn in the evening or at night take the TV in
  too; a full shot reaches further for a lamp. A close shot of a pet moves sideways so that a person standing
  behind is out of the frame rather than cut at the neck, when it can.
- `"lens": false` in a scene file's `"set"` turns the lens layer off.

Fixed — after a Gemini review of the lighting
- In a power cut the characters stayed lit as if a lamp shone on them: at night with no lamp on they now sink
  into the dark.
- A lamp right behind a person: the face is a little darker, the rim of lamplight thicker, with a touch of light
  spilling over the edge.
- Bright windows behind people (the clinic): a clearer white rim, and a soft shadow on the floor away from the
  window.
- Shadows on the floor are softer and fade towards the tail; the film grain was invisible after video
  compression and is stronger.

Measured
- The lens layer costs about 15 % of the render time (a 13 s scene: 20.8 s with it, 18.0 s without).

## 0.59.0

Added — light that lives in the room
- **Two lights on a character**: a window is a light too (cool sky in the day, sunlight in the evening). A
  character between a window and a lamp gets a warm side and a cool side: the shading on the body ends in
  the second light's colour (`rig.lightShade(…, fill, fillAmount)`), with a thin rim of it.
- **Backlight**: a bright window right behind a character darkens them a little, with a rim on both sides
  and a soft glow of light round the hair and shoulders. A lamp behind them gives only a thin rim, and no
  longer lights the front of the body (light from behind does not reach the face we see).
- **Standing in the sunlight**: inside the patch of sun from a window a character is brighter and warmer,
  has a rim of sunlight and a hard shadow along the sun, in the day as well as the evening.
- **Clouds** pass over the sun every ~11 s: the sun patch, the shaft, the dust and the light on the
  characters dim and come back (`set.light({ clouds: false })` to turn them off).
- **Lamps flicker when switched on** (at least 0.9 s) before they come up (`set.lamp(…, { flicker: false })`
  for a smooth fade).
- **TV** prop (`"kind": "tv"`, in the living room): in the evening and at night it and the screens light the
  room and the characters with a flicker that changes colour every couple of seconds, on the walls and the
  floor too.
- **Shadow on the wall behind**: a character standing near the back wall darkens a soft patch of it, offset
  away from the light.
- At night the window glass is dark blue; the lamps in the room no longer lighten it.

Fixed — after a Gemini review of the lighting
- The warm tint of the evening made the characters grey: the tint now keeps their colours (less sepia, more
  saturation).
- The glow of a lamp right behind a person showed as a dirty orange outline round the head: only windows
  give that glow now.

## 0.58.0

Added — a whole film from one script
- **`tools/script.py`, scenes**: each line `=== name · bối cảnh: … · ánh sáng: … · máy: …` opens a scene. The
  part before the first `===` is shared — frame, music (for the whole film), opening (first scene), closing
  (last scene), logo, cast (a scene keeps only who appears in it; a cast line inside a scene adds or changes
  people for it, e.g. the cat "on the table" only in the clinic). It writes `kich-ban-1.scene.json`, …,
  `kich-ban.film.json` and builds the film with `tools/film.py` (fades, music ducked under speech, `.srt`,
  poster).
- **Hook opening**: `"hook": { "title", "text", "dur" }` in a scene file (`mở đầu: hook | … | …` in a script) —
  big words pop over the first moments of the scene, which starts at once, instead of a static card.
- **App notifications in a script**: `thông báo: Tiêu đề | nội dung` slides a notification card in on the
  next turn.
- `"set": { "shading": false }` turns the shading on the characters off.
- **Floor lamp** prop (`"kind": "floorlamp"`, in the living room): a real light source beside the sofa.

Fixed — after a Gemini review of a 3-scene vertical film
- **Auto camera, examine / give a pill** in a vertical frame: one medium shot of the person with the pet for
  the whole action (`mid` beats), measured at the times it covers only, instead of a close shot of the pet
  with half a face at the edge.
- **Close shots**: a person beside the subject who cannot be pushed out of the frame is taken in up to the
  head, never cut through the face; a medium two-shot (`tight`) takes in a third person when that widens it
  by 30 % at most.
- **Where people stand (script)**: whoever examines or treats the pet stands nearest it, so they never walk
  across the owner; people stand farther apart.
- In a vertical frame the notification card sits at 27 % of the height, clear of the captions.
- Pets: stronger shading and a wider rim of light.

Not done
- Reflections of the characters on a shiny floor: `-webkit-box-reflect` does not render in the capture
  path; dropped.

Measured
- The shading on the characters (0.57.0) costs about 3 % of the render time (a 29.5 s film: 39.0 s with it,
  37.8 s without); the slower figure reported for 0.57.0 was the machine being busy.

## 0.57.0

Added — characters in the light, the air of the room
- **Shading on the characters**: in a lit 3D set every person and pet is lit from the side of the nearest lamp
  (or of the main light / evening sun) and darker on the other side, cut exactly to the drawing
  (`runtime/shading.js`: a gradient masked by the figure itself; `rig.lightShade()`); the lamp's colour
  tints the lit side.
- **Switching a lamp by hand**: a turn with only `"lamp"` makes the person reach for the switch on the lamp
  (`set.targetPoint`, `set.lampPoint`) and the light changes as the hand gets there; `"camera": "auto"`
  frames the person with the lamp for that turn.
- **The light source stays in the shot**: `set.frameOn` takes a lit lamp's bulb into the frame when that
  widens the shot only a little (up to 30 %, 60 % for a full shot).
- **Haze** on the walls in the evening and at night; **dust** sparkling in a shaft of sunlight (it follows
  the timeline, so seeking is exact); **screens** (laptop, monitor) give a soft blue light in the evening
  and at night (`"kind": "screen"` lamps).
- **Shiny floors** (`"room": { "gloss": true }`, on in the exam room and the pharmacy): lamps and windows are
  reflected as a soft streak on the floor.

## 0.56.0

Added — light in 3D sets
- **`"set": { "light": "day" | "evening" | "night" }`** (`set.light({ mood, lamps, windows })`): walls, floor
  and boxes are shaded by the direction of the main light, room corners and the foot of the walls are
  darker (ambient occlusion), boxes sit on a soft contact shadow; evening is orange with long shadows,
  night is dark and blue.
- **Lamps**: `"lamps": [{ "name", "x", "y", "z", "color", "power", "on", "kind": "point" | "ceiling" }]`, and every
  `"lamp"` cutout (street lamp, the living room's standing lamp) is a light by itself. A lamp has a
  glowing bulb (a ceiling light also a faint cone of light), a warm pool on the floor and the walls that
  fades with distance, makes people and pets near it brighter and warmer (each frame, as they walk), gives
  them a rim of its colour on the side facing it, and throws long shadows away from it.
- **Windows**: a back-wall panel with `"window": true` glows and casts a patch of sunlight on the floor,
  with a faint shaft of light through the air (day and evening).
- **Switching lamps**: `"lamp": "on"` / `"off"` / `{ "name", "on", "dur" }` on a turn (`set.lamp(name, on)` in
  code). A lamp the script switches on starts off.
- Presets: the exam room's window is a window; the living room has a standing lamp by the sofa (and a lower
  sofa, so a seated person fits it); the park's street lamp lights up in the evening.
- `tools/script.py`: `ánh sáng: ngày | chiều | tối` in the header, `[bật đèn]` / `[tắt đèn]` in a turn.

## 0.55.0

Added — scripts in plain words, vertical video
- **`tools/script.py kich-ban.txt`**: write the scene as plain Vietnamese text — a header (`bối cảnh: phòng
  khám · máy: tự động · khung: dọc`, opening / closing cards, logo, music), one line naming the cast
  (`bác sĩ (vet) · chó (corgi, trên bàn, đeo loa)`), then one line per turn: `bác sĩ (vui): lời`,
  `chó: [sợ, run]`, `bác sĩ → chó: cho thuốc`, `cùng lúc: … | …`. It places everyone for the set (a pet
  "on the table" on it, the first person beside it, the rest along the room), writes `kich-ban.scene.json`
  (still editable by hand) and builds it. Errors name the line, in Vietnamese. Actions and moods are
  written in Vietnamese or by their own names.
- **Vertical video with `"camera": "auto"`** (1080 × 1920): a speaker is shown alone at chest height —
  shot / reverse shot instead of two small people side by side — and the opening wide shot takes only the
  group around the first turn.

Fixed (Gemini review of the vertical trial film)
- Vertical captions sat at the very top, under the app's tabs, and were cut into one-line scraps: they now
  sit at 17 % of the height above the characters' heads (the camera places people lower in a vertical
  frame to leave that space), on up to two lines.
- In a vertical frame, examining / giving a pill / stroking a pet is a close shot of the pet (the hand
  comes in), not two small people far away; a pet's shot leaves room for its emotion mark.
- Vertical shots of people are smaller (a medium shot was one big head filling the frame); a vertical wide
  shot uses more of the width, so less empty wall above.
- Hyphens do not break across lines in cards and captions ("sô-cô-la").

Changed
- `set.frameOn`, close shots: when someone standing right beside the subject cannot be moved out of the
  frame, the shot stays close (they are cut at the edge) instead of widening into a small two-shot.

## 0.54.0

Added — automatic direction
- **`"camera": "auto"`** in a 3D set: the camera chooses every shot. The scene opens on a wide shot; a speaker
  is framed with the one they answer (or with whoever acts with them in a `together`); a strong mood is a
  close shot of the speaker; a pet's expression is a close shot of the pet; an action toward someone frames
  both. A shot lasts at least 2.5 s (1.2 s before someone speaks — the speaker is always shown), turns that
  want the same shot share it, and a change of size on the same people pans instead of cutting. Turns with
  their own `"view"` keep it. Runs as `set.direct(tl, beats)` when the scene is built.
- **`chew`** for pets (munch, then lick the lips). A turn `["giveTreat", "@dog"]` on its own makes the pet
  chew what it was given, at the moment it leaves the hand.
- `captions({ cuts })`: the extra time a caption stays on screen for reading ends at the next camera cut —
  `tools/scene.py` passes every cut, so a line no longer lingers over the next shot.

Fixed (Gemini review of the trial scene)
- A person who walks up to a pet (to give a pill) and back stays in the shot: the steps closer and back
  belong to that turn's shot, and the shot is measured at its start and its end (`frameOn(…, { at, seek })`).
- The listener of a line is whoever the speaker just acted with (the dog just given a pill), else the
  last other speaker, else whoever just acted (the vet calming the frightened dog).
- A pet's `chew` opens the mouth wider and bobs the head, so it reads in a medium shot.

Changed
- `set.frameOn` also keeps others from peeking in at the bottom of the frame (a dog's ears under a close
  shot of the vet): it raises the frame, moves sideways, or tightens the shot. `set.lastFrame` holds the
  measurements of the last call.

## 0.53.0

Added — automatic camera, emotion marks, sounds on actions
- **Automatic views** in a 3D set: `"view": "close"` (or `"medium"`, `"full"`) on a turn frames that turn's
  character and cuts back to the previous view on the next turn; `"view": { "on": ["vet", "dog"], "size":
  "medium" }` frames several. The camera is worked out when the scene is built, from the drawn figures where
  they stand at that moment (`set.frameOn(subjects, size)`), and moves so that nobody else is cut in half by
  the frame edge (fully out, or taken in).
- **Emotion marks** over the head, for people and pets: `!`, `?`, heart, `zzz`, sweat drop, anger vein, music
  note — readable in a wide shot where a face is too small. `rig.mark(kind)` / `rig.mark(null)`; `"mark"` on
  a turn holds it through that turn. A pet's expression brings its own mark (scared `!`, curious `?`, sleepy
  `zzz`, happy heart, angry vein, guilty / pain sweat); `"marks": false` in the scene file turns that off.
- **Sounds on actions**: `"sounds": { "bark": "bark.wav", "cat.meow": { "file": "meow.wav", "volume": 0.8,
  "at": 0.1 } }` places the sound each time that step plays (of anyone, or of that character), at its start.
- `pet.mood(name, { mark })` holds a mark with the face.

Fixed (Gemini review of the trial scene)
- In a 3D set a mark is drawn on top of everything: a person standing in front of a pet no longer hides the
  pet's `!` or heart.
- `mood(null)` always takes the mood's mark away (a heart stayed over a dog for ten seconds: `sequence()`
  builds every step twice, and a flag flipped in the draft).
- A blink returns to the held face: a sleepy cat no longer opens its eyes wide under its `zzz`.
- A sad or guilty pet's mouth turns down instead of still curving like a smile.
- A pet's expression keeps its mark until the expression ends.
- `"sounds"` no longer plays when `mood` / `mark` ends (`mood(null)`).

## 0.52.0

Added — pet expressions
- **`pet.express(name, hold)`**: nine faces for every species and breed — happy, excited, sad, scared,
  angry, curious, guilty, pain, sleepy. Ears, eyes, pupils, mouth, head and tail act together (a dog wags
  when happy, bares its fangs when angry; a cat arches and hisses; a rabbit's ears spread out when sad).
- **`pet.mood(name)`** holds a face through the actions that follow; `mood(null)` ends it.
- Three new face channels: `lanh` (wet, shining "puppy eyes"), `nhan` (eyes squeezed shut, > <) and
  `nanh` (bared fangs).
- Scene files: `"mood"` on a pet's turn — one beat alone, or held through that turn's `"do"`.
- The action catalog (`tools/actions.sh`, `tools/reel.py`) has a row for each pet expression.

Changed
- `tools/scene.py`: a person who **sits** (bench, waiting-room chair) no longer stays out of reach of a pet
  they carry or stroke — the pet walks over first (it used to jump into their arms in 0.6 s).
- After `examine` / `giveTreat`, for which a person steps right up to the pet, they step back to where
  they stood — standing that close they hid the pet's face for the rest of the scene.
- `tools/scene.py` warns about long stretches with nothing said or shown (more than 8 s without a line, a
  toast or a popup).
- Framing check: measures the head and body that are drawn (not the whole 400 × 470 frame, nor a leash
  or a held item); a person cut at the knees by the bottom edge is a normal medium shot, a pet cut there
  is not.

Fixed
- A rabbit's long ears crossed over each other when they drooped (`unwell`, `tremble`); they now spread
  out to the sides.

## 0.51.0

Added — finishing a film
- **`tools/film.py`:** `"music"` (+ `"musicVolume"`) lays background music under the whole film —
  looped to length, faded in and out, lowered about 10 dB while someone speaks (side-chain ducking on
  the film's own sound); `"subtitles"` (default on) writes `film.srt` with every spoken line at its time
  in the film; `"poster"` (default 1.0 s) writes `film.jpg`.
- `tools/scene.py` writes `timings.json` next to each composition (length and spoken lines).
- `tools/film.py` keeps only the first scene's `"intro"` card and the last scene's `"outro"` card — a
  "download the app" card no longer cuts into the middle of the film — and says so when that leaves the
  film without one. It builds every scene before rendering any, so a broken scene fails at once.
- `tools/scene.py --no-intro / --no-outro` leave a scene's cards out.

Added — framing check (3D sets)
- `set.framing()` (runtime/set3d.js): who the frame edge is cutting through right now, with how much of
  them shows and which edge.
- `tools/scene.py` sweeps the whole scene every 0.25 s and warns when a "view" leaves a character half in
  the frame for 2 s or more, e.g. `14.2–27.8 s: the left edge of the frame cuts through "boy" (about 61 %
  shows)`. Passing through the edge during a pan is not reported.

## 0.50.0

Added — more pets, opening and closing cards, films
- **Breeds:** dogs `corgi` (short legs, long body), `poodle`, `husky`, `black_dog`; cats `white_cat`,
  `calico` (with black and orange patches — a new pet colour `patches`). A breed may now carry its
  own default `shape`.
- **Rabbit** (`rabbit`): a new species — long ears, round body, big hind legs, a cotton tail; rests
  sitting; **hops** wherever a dog trots (`walk`, `enter`, `exit`); `hop`, `thump`, and the shared
  actions (eat, sleep, unwell, scratchItch, play, carrier …).
- **`"intro"` / `"outro"`** in scene files: a full-frame opening card (the scene starts after it) and
  a closing card after the last turn — brand colour, logo, title, a line of text, a call-to-action
  button. Every turn-based time (camera, captions, toasts, popups, sound) is shifted by the opening.
- **`tools/film.py film.json`** — builds and renders several scene files and joins them into one film
  with `fade`, `slide` or `cut` transitions, sound in step (a silent scene gets a silent track).

## 0.49.0

Added — notifications on screens in a set
- **`prop.notify(message, { hold })`** — `createProp` returns it for a `monitor` and a `laptop` facing
  the viewer: a timeline that pops a notification card (icon, title, a line of text, cut with "…" to fit)
  up on the screen. It is drawn inside the prop, so in a 3D set it stays on the screen as the camera
  moves. A laptop facing away refuses with a clear message.
- **`"popup"`** on a turn in a scene file with a 3D set: `{ "on": "<cutout name>", "title", "text",
  "hold" }`; cutouts take a `"name"`.

## 0.48.0

Added — waiting room, outdoors, accessories for people
- **People's accessories:** `rig.wear('mask' | 'gloves' | 'cap')` — a medical mask (below the eyes,
  over the mouth, follows the face as it turns), exam gloves (the hands turn blue), a surgical cap over
  the hair. `createCharacter(host, { wear })` and `"wears"` on a person in a scene file.
- **Carry while seated:** a seated person stays seated while picking a pet up — it lies on the lap.
- **Pets:** **`greet`** (rear up toward the owner, tail wagging), **`play`** (a play bow, then hops —
  two pets `together`), **`goIn` / `comeOut`** (into a pet carrier and lie down; out again).
- **Outdoor 3D sets:** `set.preset` **`park`** (sky, hills, grass, a bench, trees, a lamp) and
  **`street`** (shop fronts, a sidewalk, lamps, a tree); new props **`tree`** and **`lamp`**.

Fixed
- **A person "seated" "on" a box sat on top of it like squatting.** `tools/scene.py` put their feet on
  the box top; a seated person now has the feet on the floor at the box's front edge, the hips at its
  top, and a note says when the box height does not match the character's seat height.

## 0.47.0

Added — phone calls on a split screen, notifications
- **`"layout": "split"`** in scene files: a phone call between two places. The frame splits in two
  halves with their own backgrounds (`"sides"`: a preset or wall / floor colours), a divider between
  them; every character has `"side"` and an `x` within its half. The half that is not speaking dims.
- **`"toast"`** on a turn: an app notification card (icon, bold title, a line of text) slides in at
  the top of the frame as the turn starts and stays 2.5–4 s.
- **`notify(text)`** for a person holding a phone: the phone buzzes and a notification card with the
  text pops up above it.

## 0.46.0

Added — passing a pet, kneeling, play
- **`handOverPet(other)` / `takePet(giver)`** — pass a carried pet from one person's arms to
  another's, run `together`: the giver holds it out to the point half way between them, the taker
  reaches, takes it and holds it (the `carry` stance). A new state channel `omGive`.
- **`kneel`** — a stance: down on the knees, level with a pet on the floor (a new `kneel` channel
  foreshortens the shins as `seat` does the thighs); `standUp` gets up.
- **`throwBall(direction, distance)`** with a dog's **`fetch(distance)`**: a ball flies in an arc; the
  dog runs out, brings it back in its mouth, wags.
- **`rub`** for pets — rubbing against the legs of the person beside it.
- **Prop `carrier`** (pet carrier, door left or right), also as a cutout and a scene prop.

Fixed
- **A pet's "home" could be recorded as someone's arms.** `carry` read where the pet's SVG was at
  build time; with two people carrying the same pet, the draft of one could leave it in the other's
  arms, and the pet then showed in that person's arms for the whole scene. `carry` now uses the pet's
  own host (`pet.host`, `pet.homeAttrs`) and measures it at home.
- `throwBall` and the generic action sweeps: a hand holding an item throws with the other hand.
- CI: the check page yields during its long catalog loop, and `tools/chrome_run.py` waits up to
  300 s for a reply (the runner timed out reading the page title).

## 0.45.0

Added — do / don't gestures, aftercare and grooming
- **Gestures:** **`thumbsDown`** (new hand shape: thumb pointing down), **`stopSign`** (palm held
  up), **`fingerWag`** ("no, no"), **`beckon`** ("come here"), **`fingerHeart`** (new hand shape
  with a red heart that pops up and beats), **`vSign`**.
- **Pet accessories:** `rig.wear('cone' | 'bandage')` — a recovery cone round the head, a bandage
  on the near front leg; on at once and through every action. `createPet(host, { wear })`, and
  `"wears"` on a pet in a scene file.
- **Grooming and medicine:** **`brush(pet)`** (a brush appears in the hand), **`giveTreat(pet,
  { kind: 'pill' })`**.
- **Pets:** **`shakeOff`** (with water drops), **`sneeze`**, **`pant`**, **`yawn`**.
- The action catalog (review sheet, reel) takes `wear` on an entry.

Fixed
- **3D sets flickered during camera moves.** The camera was applied only from the master
  timeline's `onUpdate`, which GSAP skips when a renderer seeks with `seek(t)`; such a frame kept
  the camera of the frame drawn before it, and with frames rendered in parallel, neighbouring frames
  alternated between two camera positions (a character jumping back and forth while the camera
  pans). New **`set.drive(tl)`** applies the camera on every frame however it is reached;
  `tools/scene.py` writes it. Re-run `tools/scene.py` on 3D scenes built with an earlier version.
- **3D sets: a pet popped in front of the person beside it during a camera move.** A person and a
  pet standing side by side at the same depth were stacked by their distance to the camera, which
  changes as the camera turns — mid-pan the order swapped in one frame (the dog on the exam table
  jumping over the vet's hand). They are now stacked by where they stand in the room: the person
  stays in front at every camera angle.
- **3D sets: a table jumped in front of and behind the person beside it.** A box was stacked by the
  camera distance of its centre; a person standing beside an exam table, level with the middle of its
  depth, is at the same distance, so every camera move or small step swapped them. Near a box (overlapping
  it across the room), "behind" now goes by position in the room — behind its front face is behind the
  box, at any camera angle. A character standing on the box, and a person tending it, are always above
  the box.
- **Camera moves in a scene file were too fast to look smooth.** A `"view"` without `"dur"` took 1.5 s
  however far the camera went; a long move then swept 40+ px a frame and juddered at 30 fps.
  `tools/scene.py` now gives each move time for its distance (at most 220 units, 18° of yaw, 420 of
  distance a second; 1.5–4 s) and notes a `"dur"` that is too short.
- **A short walk turned the whole body sideways and back.** `walk(steps, d)` with `d` up to 70 units
  (the step closer `tools/scene.py` inserts before `examine` / `giveTreat`) now steps sideways
  without turning (`RigSVG.SIDESTEP`).

## 0.44.0

Added — symptoms, care and gestures
- **Pet symptoms and care** (dogs and cats): **`scratchItch`** (sit, scratch the neck with a hind
  paw), **`limp`** (a front paw held up, the head dipping each step; walks a distance like
  `walk`), **`tremble`** (crouched, ears pinned, tail tucked, shaking), **`eat`** / **`drink`**
  (head down to a bowl on the floor, chewing / lapping), **`cough`**, **`openMouth`** (for a
  dental exam).
- **People with pets:** **`examine(pet, 'ears' | 'eyes' | 'teeth')`** with a penlight that
  appears in the hand; **`giveTreat(pet)`** (a bone treat, gone when the pet takes it);
  **`leash(pet)` / `unleash()`** — a stance: a leash line from the held handle (new item
  **`'leash'`**) to the pet's collar, following both while they `walk` together.
- **Gestures:** **`ponder`** (hand to the chin), **`crossArms`**, **`handsOnHips`**,
  **`introduce`** (hand on the chest), **`callOut`** (a hand raised high, calling out),
  **`relief`** (a long breath out), **`startle`**, **`lookAround`**, and **`hurry`** — a walk with
  quicker steps.
- **Props `bowl`** (`fill`: food, water, empty) and **`scale`** (`reading`: '4.2 kg'), also as
  cutouts in a 3D set and as `props` in a scene file.
- `tools/actions.sh --zoom 2` for bigger cells.

Fixed
- **A hand reaching for something closer than the arm's length overshot it**: `stroke`,
  `listen`, `inject` and the new actions straightened the arm toward the target, so the hand
  ended below a pet's head standing on the exam table right beside the person. The elbow now
  bends (two-link reach) so the hand stops at the target.
- **3D sets:** a person and a pet at the same depth (within 12 units — a pet on the exam table
  beside the vet) draw the person in front, so the hand that examines, injects or gives a treat
  is not hidden behind the pet.
- `tools/scene.py` walks a person to 0.16 × its height from a pet before `examine` /
  `giveTreat` (pet's head, higher and further than its body).

## 0.43.0

Added — gestures, greetings and moods
- **`clap`**, **`countFingers(n)`** (new hand shapes `mot` / `hai` / `ba`: one, two, three fingers,
  drawn upright like the thumbs-up, the hand enlarged 1.7× and each count held 0.8 s so they read), **`checkWatch`** (a big
  watch appears on the wrist, raised to the chest), **`scratchHead`** (elbow up by the head, the
  hand behind it — the arm is drawn behind the head, and on the way down the forearm folds in
  and the hand relaxes, so no fist flashes beside the head), **`headInHands`** (elbows down, both hands on
  the cheeks, head sunk — a chibi's arms do not reach the top of the head), **`bow`**, **`wai`**
  (Thai greeting). The two-handed and "show" gestures turn the character to face the viewer for
  their length (turned three-quarter, the far hand is hidden behind the body) and back.
- Two new arm channels for gestures that need one exact pose: `ovL/R` + `ovBatL/R`, `ovCangL/R`
  (screen angles applied last, after the elbow rules), and `sauDauL/R` (draw the arm behind the
  head); `handZoomL/R` enlarges the upright hand shapes.
- **`handshake(other)`** — both people reach to ONE shared point half way between them at waist
  height, so an adult and a child of different heights still meet; run it `together`.
  `tools/scene.py` walks the person close enough first.
- **Expressions `crying`** (tears that run down the cheeks, sobbing shoulders), **`embarrassed`**
  (deeper blush, a big sweat drop, looking away) and **`sleepy`** (a yawn held open about a
  second, drooping eyes, nodding off). New face
  state channels: `khoc` / `khocY` (tears), `moHoi` (sweat drop), `doMa` (blush).
- **`set.preset`** in scene files: `reception`, `exam`, `pharmacy`, `living-room` — a furnished
  room in one key; your own boxes, panels and cutouts are added after it.

Added — look at every action before it goes into a scene
- **`tools/actions.sh <id> [--turned] [--only labels]`** — a review sheet: one row per action, six
  moments through it, each action run through `sequence()` exactly as `tools/scene.py` runs it
  (with the item in hand or the pet within reach it needs). A row whose action throws is red and
  listed on the terminal; the run then exits 1.
- **`python3 tools/reel.py <id> [--turned] [--render] [--clips]`** — a HyperFrames composition in
  which the character performs every action in turn, its name on screen; `--render` makes the mp4,
  `--clips` also cuts one mp4 per action (`clips/NN-name.mp4`).
- Both read **`tools/action-catalog.json`**: every action as a ready demo (steps, items, a pet).

Fixed
- **Inside `sequence()` an action's first instant was lost**: a hand shape or pose set at the
  very start of a step (`thumbsUp`'s fist, `point`, `cheer`, `march`, `walkForward`,
  `countFingers`, `checkWatch`, `stroke`, `listen`) was not drawn for its first part — the hand
  stayed open until the next change. `sequence()` measured each step by playing it to the end
  and back, which made GSAP treat those zero-time sets as already drawn; it now measures a draft
  and adds the real step untouched. `tools/check.html` now runs every single-step catalog action
  through `sequence()` and compares it, key by key and frame by frame, with a direct call.
- With `seed()`, `sequence()` now gives the same random choices (blinks, gestures, mouth shapes)
  as calling the action directly; building its draft no longer draws from the random sequence.
  Seeded scenes therefore blink and gesture differently than in 0.42.

Not added
- A high five was tried and left out: standing close, the big chibi heads sit exactly where the
  two hands would meet; standing further apart, the arms do not reach.
## 0.42.1

Fixed
- **Pictures in a 3D set rendered in the wrong place.** `tools/scene.py` stood every `set.cutouts`
  image as an `<img>` without a size; until the picture loaded it measured 0 wide, `set.update()`
  centred it on that, and HyperFrames captured those frames with the picture half its width off to
  the right (in a close shot, a bench at the back of the room landed across a person in front).
  The tool now reads each picture's size from the file (PNG, JPEG, GIF, WebP) and writes `width` /
  `height` on the element; a file it cannot read gets a note. `references/hyperframes.md` says to do
  the same in a composition written by hand.
- **Two pictures with the same file name overwrote each other.** Pictures are copied next to the
  composition by file name, so `props/table/sprite.png` and `props/bench/sprite.png` became one
  picture shown twice. A second file with a name already taken is now copied as `sprite-2.png`
  (cutouts, panels, screens, phone screens and `show` images alike); the same file used twice is
  still copied once.

## 0.42.0

Added — the vet's work and pets in the clinic
- **`listen(pet, hold)`** — bend to the pet and put a stethoscope on its body (it appears in the
  hand, tube up to the neck), listen with the head tilted, move it once, nod.
- **`inject(pet)`** with a new held item **`'syringe'`**: needle toward the pet's body, the plunger
  goes down (a `plunger` state channel), pull back, smile. The pet must be on the side of the
  syringe hand; otherwise a clear error. New item **`'pills'`** (a medicine bottle).
- **`carry(pet)` / `putDown()`** — a held stance: bend down, take the pet in both hands and hold it
  in front of the chest, its head between the arms, front paws tucked, slightly enlarged (1.15×)
  so it reads, both hands closed around it; the carrier turns to face the viewer while carrying
  (a three-quarter hug put the far arm across the pet's face) and back on `putDown`. Speech and other steps
  play while carrying, and the pet keeps doing its own actions in the arms. The pet's SVG moves
  into a slot of the person's SVG between the torso and the arms (the hands hug it), as a function
  of the state, so any frame renders the same. `putDown` returns it to where it was picked up;
  putting it down after walking away is refused. In a 3D set the carried pet's floor shadow hides.
- **Pets: `lieDown()`** (a held stance, like `sitDown`), **`sleep(dur)`** (lies down, head down,
  eyes closed, slow breathing; stays lying when it wakes) and **`unwell(hold)`** (ears down, sleepy
  eyes, head low, tail drooping, a sigh).
- `set.target(from, to, 'body')` aims at the pet's body instead of its face; `tools/scene.py`
  uses it for `listen` and `inject`, and walks the person up to the pet first for `listen`,
  `inject` and `carry`, as for `stroke`.

Fixed
- **Reaching down to a pet while turned three-quarter toward it** (stroke, listen, inject, carry):
  the arm angles were blended with the turn, so the arm came out short and low — at an exam table
  the hand stopped at the table's edge, 80 px short of the cat. The reaching arm now uses screen
  angles (`aim`), like pointing and handing over.
- A tilted held item is only lifted in the palm if it is a cup (to bring its rim to the lips); a
  tilted syringe floated away from the hand.

## 0.41.0

Added — phones and computers, for videos about software
- **`call(text, dur)`** — put the held phone to the cheek and say a line (or listen, nodding,
  with no text). The phone turns its back to the viewer and the head tilts to it. A chibi's
  short arm cannot reach the ear from the front, so the phone goes to the cheek. With empty
  hands it mimes the call. The upper arm goes out to the side (100°), the elbow at chin level
  outside the face, the forearm back up to the cheek, and the head tilts 15° to meet the phone.
  With the elbow raised (two earlier tries), the upper arm ran under the jaw and the big head hid
  the shoulder: the granny seemed to have lost her right arm.
- **`phoneUp()` / `phoneDown()`** — the same, as a held stance: the steps in between (`explain`,
  `speakCues` with a recorded voice, `nod`) play on the phone while the other hand gestures.
  In a scene file, `"phone": true` on a turn with `say` wraps its line this way.
- **A far arm no longer gestures with its upper arm hidden.** Turned three-quarter, the free hand
  that gestures while speaking is the far one when the near one is busy (holding a phone at the
  cheek). One of its poses folds the forearm in across the chest, and a far arm folded in hides
  its upper arm (so the sleeve does not lie on the chest): only a forearm across the belly was
  left, coming out of the side of the top. A far leading arm now only opens out toward the
  listener. Applies to every spoken line, not only phone calls.
- **`showPhone(hold)`** — hold the phone up beside the face with the screen to the viewer,
  enlarged (2.6×) so an app on it reads. **`tapPhone(dur)`** — phone up in front of the chest,
  the other index finger tapping and swiping.
- **A picture on the phone's screen**: `items: { R: { kind: 'phone', image: 'app.png' } }`
  (`"holds": { "R": { "kind": "phone", "image": "app.png" } }` in a scene file).
- **`typing(dur)`** and two props: **`laptop`** (on a table or counter top; facing away, its lid
  hides the typing hands, or facing the viewer with `image` on the screen) and **`monitor`**
  (a desktop screen showing `image`). Both are also 3D-set cutouts (`"screen"`, `"facing"`).
- **Pictures on 3D-set panels**: `"image"` fills a panel — a TV or wall screen with the app,
  a poster, an X-ray, a sign.
- After a Gemini audit of the first test video: `typing` and `tapPhone` bow the head and look
  down at the screen (head down 14, pupils at the bottom of the eye, lids half down — a chibi's
  big eyes need the lowered lids to read as looking down; the first version read as staring at
  the lens, "frozen"), `typing` bobs the shoulders with the keystrokes, and the laptop lid is
  lower. `tapPhone` followed by `showPhone` in a sequence keeps the phone up and enlarged, so it
  goes straight from the chest to the face instead of shrinking back in between.
  `tools/scene.py`: in a 3D set, a turn without a line whose camera pans in waits for the camera
  before its hand action (the person was half out of the frame while tapping) — and
  `conversation()` now starts a turn that opens with a pause at its scheduled time, so the
  camera move tied to that turn is not delayed along with the action — and a
  `"phone": true` line keeps the phone at the cheek until its caption is gone.
- Held items got two state channels: `itemZoomL/R` (scale about the palm) and `itemBackL/R`
  (show the item's `data-back` side, hide its `data-front` side).

Fixed
- **A box near the camera lost a piece of its front face when depth blur was on.** Chrome draws
  a 3D plane with a CSS filter with pieces missing when it spills out of the frame: the front of
  a reception counter vanished from the middle on, and the receptionist behind it showed her
  legs as if she stood in front of it. Faces of a box that spill out of the frame are no longer
  blurred (a sharp foreground box instead of a broken one). Present since 0.39.0.

## 0.40.0

Added — 3D sets, after an audit of 0.39.0
- **Characters walk, enter and leave in a 3D set.** A rig's walk moved its drawing inside its
  own frame, so in a 3D set its shadow stayed behind, its depth and stacking did not change,
  and it could not leave the room. The set now turns the rig's walking offset into movement
  along the room's x axis; the shadow, the depth order and the depth blur follow. `"enter"` and
  `"exit"` in a scene file walk through a side wall (put a door panel there); a character
  outside the room fades out over a quarter of its width either side of the wall.
- **Seated people in a 3D set.** `"seated": "chair"` or `"stool"` stands the ready-made seat
  right behind the character.
- **Vertical frames in a 3D set.** The camera starts closer, aims lower in the frame (62 %),
  and captions go to the top of the safe area, above the characters' heads — they covered the
  faces. The wide shot in a vertical frame crops the sides of the room instead of shrinking it
  to a strip, and the generated floor reaches 1500 units in front of the room so a camera far
  back does not see an empty band under it.

Fixed
- `"shot"` on a turn of a 3D scene was accepted and did nothing; it is now an error pointing
  to `"view"`.
- **A character that steps closer (to hand over or stroke) no longer starts where it ends.**
  `tools/scene.py` placed the character at the spot it reaches after the approach walk, then
  walked it further — it ended up standing on the other person. The initial facing toward
  `"faces"` used the same final spots; both now use the starting spot.
- **A character is in place as soon as it is placed** (`set.place`, `set.stand`), not only once
  the timeline runs: a preview of frame 0 (`tools/peek.sh`) showed the hosts piled in the top
  left corner. Sizes are measured before the walking offset is applied, so the first frame
  rendered no longer depends on which frame a renderer seeks to first.
- **`point()` at a character or pet works.** It accepted only an element, a DOMRect or a frame
  point; given a rig (as `tools/scene.py` passes for `["point", "@cat"]`) every arm angle
  became NaN and the whole figure shrank and twisted for the length of the gesture — in flat
  scenes as well as 3D. A rig now means its head; anything else unusable is an error.
- **Handing over with the far arm in a three-quarter stance no longer pops.** The arm held out
  stayed in the layer in front of the body while it held the item and moved to the masked far-arm
  layer the frame the item left the hand, so the upper arm vanished behind the jacket for an
  instant. An outstretched far arm now keeps the masked layer, item or not. And the hand fades in
  as the held item (with the fingers drawn on it) fades out: they switched at half way, which left
  a ghost cup floating next to an open hand for a few frames. Applies to flat scenes too.
- **The free near arm hangs while the far hand carries something in a three-quarter stance.** A
  character that rests with folded hands (the vet) kept its near arm folded across the chest
  with nothing to fold into — the sleeve lay diagonally over the jacket, the hand floated at the
  chest above the cup. The same after handing the item over, when the far arm rests hanging. The
  near arm now blends to hanging as the body turns (only while it is at rest); with both hands
  empty the folded hands stay as they were.
- **Walking sideways with a cup, the cup arm comes from the shoulder.** The upper arm hung straight
  down behind the torso, so the elbow was hidden and only a level stub of forearm stuck out of the
  middle of the chest. Near full profile the upper arm now goes forward about 26° (the forearm folds
  less, the cup stays at belly height); in a three-quarter stance it is unchanged, where a forward
  upper arm would put the elbow out on the hip. The near arm's hang (above) also lets go
  gradually over 10–60° instead of 10–20°, so the first steps of a walk no longer bend it across
  the belly for a frame.
- **The shoulder joins the jacket.** On an outlined character with long sleeves (the vet and
  the other `tayDai` characters) the outline filter sat on the whole arm group, so the sleeve cap carried a closed
  black ring wherever it lay over the jacket. Walking sideways, the near arm (in front of the
  middle of the torso) looked like a paper cut-out pasted on, with a knob at the shoulder pivot.
  The arm outline is now a separate copy under the arm, masked out over the shoulder cap where
  it overlaps the jacket and fading in down the upper arm from the armpit; where the cap sticks
  out past the jacket it keeps its outline, so the shoulder contour stays closed. The same idea
  as a weighted-mesh shoulder in skeletal editors, done with a mask. Front views change by a few
  pixels at the shoulders (`docs/characters.png` re-rendered).
- **The far arm carrying an item in a three-quarter stance no longer runs down the chest.** The
  whole arm was drawn in front of the torso so the item would not hide behind the body: the
  sleeve ran straight down over the jacket and covered half the name badge (2 s into the
  hand-over scene). Now only the hand and the item are in front; the upper arm and forearm are in
  the masked far-arm layer and show only where they stick out past the jacket. The hand is placed
  with the arm's and forearm's transforms, so it stays on the end of the forearm. This holds while
  the arm starts to reach out (aim already past half, forearm still folded), where a single frame
  used to drop the whole arm back over the chest. Side-on (walking)
  is unchanged: the whole arm behind the body.
- **`set.target(from, to)`** — an aim point for `point` / `stroke` taken from positions in the
  room instead of the screen, and computed when the action reads it (after earlier walks).
  Those actions aimed from screen positions at build time, i.e. for the first camera angle; a
  camera that turns later (even on that turn) left the hand reaching for empty floor.
  `tools/scene.py` uses it for `point` and `stroke` in a 3D set, and notes when the target
  stands at another depth (z): a hand only reaches in the character's own plane.
- `captions({ follow: true })` throws a clear error for a character in a 3D set: the bubble is
  placed once per line from the page layout, and in a set the camera moves the speakers.

## 0.39.0

Added
- **3D sets.** `VGCharacter.createSet(view)` builds a room out of flat CSS 3D planes (floor,
  walls, panels, boxes) with a camera you move — `yaw`, `pitch`, `distance`, `lens`, aim point,
  `zoom` — while the characters stay the 2D rigs and always face the lens. A person turns to
  compensate for the camera's angle; each character's shadow lies on the 3D floor under its
  soles. In a scene file: `"set"` (room, boxes, panels, camera), `"z"` and `"on"` on characters,
  `"view"` on turns, `"wide": true` for an overview of the whole room
  (`examples/scene-3d/scene.json`; `references/hyperframes.md` → 3D sets).
- **Foregrounds and depth of field in 3D sets.** `set.stand(element)` stands a flat picture in
  the room like a character — a ready-made prop, an image — and `"cutouts"` in a scene file
  does the same; placed near the camera it slides past faster than the room when the camera
  pans. A `blur` camera value blurs whatever lies away from the point the camera aims at (the
  floor is built in strips so that it blurs with depth). New ready-made prop: `plant`.
- **The camera stays near eye level.** `pitch` is limited to −8…15° and `yaw` to ±60°
  (`VGCharacter.CAMERA_LIMITS`); a camera outside them is an error. A trial isometric view
  (looking down 35°) showed the characters as cards standing on the floor. The wide shot is
  `VGCharacter.OVERVIEW` instead: a very long lens at a low angle.

How it is put together, and why
- A rig placed inside a `preserve-3d` element is drawn once and then only stretched while the
  camera moves, so it comes out pixelated in a close shot — nothing a page can do makes Chrome
  redraw it. The set therefore projects each character's spot itself and places the host as a
  plain 2D element, and gets occlusion by stacking copies of the 3D world between the
  characters, each holding the boxes that lie at that depth.
- The camera is a function of time: `move` and `cut` are markers on the timeline, replayed from
  the starting camera every frame. Built as GSAP `set()` tweens, two cuts in a row recorded each
  other's values, and HyperFrames rendered the frame at 3 s with the long lens of a shot at 10 s.
- Limits: no view from behind a character, occlusion per box rather than per pixel, and the
  backdrop should stay plain.

## 0.38.7

Fixed — two regressions from 0.38.2, found by auditing 0.38.2–0.38.6
- **Chest details no longer vanish for a character created while its host is hidden.** The
  width of the shirt, used to cut chest details at the edge of a turned body, was measured
  once; inside a `display: none` host it measured 0, and from then on every pocket, zip and
  stethoscope was cut away whenever the character turned. It is now measured only when it
  can be, and again after the character is rebuilt. (A HyperFrames clip that starts late
  was not affected.)
- **`point`, `wave` and `cheer` no longer snap at the elbow.** The minimum bend of a raised
  arm jumped from −9° to +9° as the forearm passed through a slight reverse bend: the largest
  step between two frames at 60 fps went from 5.9° to 20.4° for `point`, 4.2° to 18.4° for
  `wave` and 8.7° to 12.6° for `cheer`. The added bend is now a continuous function of the
  bend already there, and the steps are back under 9°, 9° and 11°.

Changed
- `speak`: a character resting with folded hands takes 0.5 s instead of 0.35 s to open its
  forearm (it travels more than 100°).

## 0.38.6

Fixed
- **`stroke`: the hand on the pet is a hand.** It was the relaxed, side-on hand, and it
  flipped over with every stroke, passing through zero width — a spike at the end of the arm.
  The stroking hand is now the open hand and keeps its width.
- **Open hands no longer thin out at arm angles gestures hold.** The thumb changes side
  between 20° and 30° from a hanging arm (0.38.2 put it at 34–46°, where an arm held out
  diagonally sits), and the far hand no longer narrows while the body is only partly turned.
- **`speak` no longer reads as a hand on the hip.** Every character opens the forearm out to
  the side with an open hand; turned toward someone, it gestures with the arm on the
  listener's side and keeps its stance (0.38.5 did this only for characters that rest with
  folded hands). If the listener-side hand holds an item, the other hand gestures.
- **`point()` with no target is level with the character's own shoulder.** The default
  target sat at an adult's shoulder height, so children pointed upward, hand over the face.
- **`speakCues`: the first gesture comes with the first words.** Gestures were anchored only
  to pauses inside the line, so every line began with the arms at rest — 1.5 s on a 7.5 s
  line. Lines longer than 2.4 s now also gesture on their opening.

## 0.38.5

Fixed
- **Lip-sync: the mouth no longer trails the voice.** Measured on three spoken lines (two
  Vietnamese, one English, cues from `tools/cues.py`): the mouth opening matched the
  loudness of the voice best when shifted 67 ms earlier — the mouth was about two frames
  late. `speakCues` now starts every mouth shape 60 ms before its cue; the same three lines
  now match best at 0–17 ms.
- **`speak` in a turned stance gestures toward the listener.** A character that rests with
  folded hands opened its near hand, which points away from the person it is talking to.
  It now keeps its three-quarter stance and gestures with the arm on the listener's side,
  like `explain`. (If that hand holds an item, it opens toward the viewer as before.)

## 0.38.4

Fixed
- **The hand on a cup has a thumb.** It shows above the index finger, pointing toward the
  lid; four fingers alone read as four pills stuck on the cup.
- **The legs turn with the body.** In a three-quarter stance the zip moved toward the facing
  side but the gap between the trouser legs stayed in the middle. Both hips now shift the
  same way, by less than the chest.

## 0.38.3

Fixed
- **Clipboard and phone are gripped too.** A thumb lies over the front of the item, coming
  from the cuff; the phone also shows three fingertips at its far edge. The fist behind the
  item is hidden, as for the cup (`grip: false` leaves the thumb out).
- **An item in the left hand is no longer covered by the right hand.** A character that rests
  with folded hands kept its free right hand at the belly, on top of the cup. That hand now
  hangs at the side. (With the item in the right hand the left hand lies behind it and reads
  as a supporting hand — unchanged.)
- **`speak` for characters that rest with folded hands.** The gesture moved the forearm to
  where it already was, so only the elbow swung out and the pose read as a hand on the hip.
  These characters now open the forearm out to the side, hand open — a small `explain`.

## 0.38.2

Fixed
- **`thumbsUp` shows a thumb pointing up.** The thumb was drawn along the forearm, so with
  the forearm across the chest it pointed sideways and read as "pointing at the pocket". The
  fist is redrawn (four curled fingers as bands, thumb rising from its top edge) and is kept
  upright whatever the angle of the arm.
- **Open hand while speaking: the thumb is on top.** With the forearm held out level, the
  thumb pointed at the floor and the hand read as a lumpy fist; on the left hand it was
  already on top, so the two hands did not match. The side of the thumb now follows the real
  on-screen angle of the forearm, the same for both hands.
- **A held cup is gripped.** The whole hand was drawn under the cup, so only fingertips
  showed at one edge and the cup read as stuck to the belly, or to the end of the wrist when
  handed over. `kit.parts.cup` now draws four fingers across the front of the cup, starting
  at the cuff on the side the arm comes from; the fist behind the cup is hidden
  (`grip: false` leaves the fingers out). Custom items get the same with a
  `<g data-grip="1">` group.
- **Hands redrawn.** Open hand: a narrower palm, fingers of different lengths that fan out
  slightly, and a thumb that stands clear of them — it was a square palm with four short
  equal fingers. Relaxed hand: one tapered shape instead of a blob with scalloped tips.
  Pointing finger: thicker and shorter.
- **`vet` wears light closed shoes with a dark sole.** The skin-coloured flats with a bare
  instep read as bare feet.
- **The chest turns with the body.** In a three-quarter stance the zip, pockets, badge and
  stethoscope only got narrower with the shirt, so the torso read as a frontal torso squeezed
  flat. They now move toward the side the character faces (the collar follows by half as
  much) and are cut off at the far edge of the body. Applies to every character.
- **A raised arm is never ruler-straight.** Pointing, handing over and presenting put the
  forearm exactly in line with the upper arm. An arm raised more than 40° now keeps at least
  9° of bend at the elbow; the upper arm gives back part of it so the hand stays close to
  where it was. Hanging arms and rest poses are untouched.
- **No flap of cloth under a raised arm.** The gusset left at the armpit when an arm goes up
  ended in a point below the shoulder; it is now a small rounded shape.

## 0.38.1

Fixed
- **The near arm no longer lies over the chest in a three-quarter stance.** The near shoulder
  moved toward the middle of the body in a straight line with the turn, so at three-quarter
  the whole near arm covered the chest pocket and, facing left, half of the stethoscope. It
  now follows the cosine of the turn and stays at the edge of the body. Applies to every
  character.
- **Folded hands, far arm:** more of the far sleeve shows beyond the edge of the body, and
  the far hand lies under the near hand at the middle of the belly, its cuff visible.
- **`vet` jacket:** the hem is wider than the hips (the trousers showed as a ridge beside
  the hem when the body turned); the wrist joint of long sleeves is smaller.

## 0.38.0

Changed
- **`vet` wears a new long-sleeve zip jacket.** The wrap scrubs are gone: their short, flared
  sleeves turned into two flaps of cloth with thin bare arms when the arms spread, and into
  blocks over the cheeks when they were raised. The whole arm is now cloth with an outline
  (`longSleeves: true`); round ribbed collar, front zip, rounded chest pocket with the badge
  text, slanted hip pockets, hem band. Grey, purple stitching and the stethoscope stay.
  Characters built on other outfits are unchanged.
- **`vet` rests with its hands at the belly** (upper arm 14°, forearm −82°; was 19°, −97°).
  In a three-quarter stance the hands used to ride up against the chest pocket.
- **Folded hands in a three-quarter stance show the whole far arm.** The far arm is drawn in
  two layers: the upper arm behind the body, its sleeve showing beyond the far edge with the
  elbow at waist height, and the forearm and hand in front of the body under the near hand.
  0.37 hid the upper arm and drew a short forearm stub, which read as a missing arm. The far
  forearm is shaded like its upper arm, so the two hands do not merge.

## 0.37.2

Fixed
- **One-arm speech gestures in a three-quarter stance.** When only the listener-side arm
  opened and the other stayed folded, its forearm lay level at the height of the folded
  forearm: the two lined up and read as one long arm through the body. That arm now reaches
  diagonally down toward the listener, the open hand at hip height.

## 0.37.1

Fixed
- **The far hand of folded hands faded while the character spoke.** In a three-quarter
  stance the far hand was almost transparent during speech: the resting arm moves a few
  degrees with every stress beat, and the fade meant for leaving the pose started at the
  first degree. The hand is now solid within ten degrees of the rest pose.

## 0.37.0

Changed
- **Folded hands in a three-quarter stance.** A character that rests with its hands folded
  and is turned toward someone used to lose its far arm behind the body. Now the far upper
  arm is hidden behind the body and the forearm comes forward across the belly
  (foreshortened), its hand under the near hand.
- **Chest-level gestures use the near hand when turned.** `thumbsUp`, `worry` and `speak`
  bring a hand up in front of the chest; while the character faces left or right they now
  use the hand nearer the viewer (the far one would be hidden behind the body). Pass
  `thumbsUp('L' | 'R')` to choose the hand yourself.

Fixed
- Since 0.36.3 a far arm in any folded pose, not only the rest pose, was tucked behind the
  body in a turned stance. Only a resting arm, or one leaving the rest pose for a gesture, is
  tucked now.
- The far leg keeps its shading while the far arm gestures.

## 0.36.5

Fixed
- **The hidden far arm in a three-quarter stance.** Its hand showed below the hem beside the
  thigh; the arm is now shortened while it is tucked behind the body. And when the arm left
  that pose for a gesture the forearm was pulled back before it opened (the hand dropped,
  rose and dropped again within three frames); it now unfolds in one sweep.

## 0.36.4

Fixed
- **The first frames of a far-arm gesture in a three-quarter stance.** The hand of the far
  arm was nearly edge-on for the first frames (it turned gradually as the gesture began), and
  the upper arm showed beside the waist again for a few frames before the forearm opened.
  The hand now switches to its full shape at once, and the arm stays behind the body until
  the forearm has opened.

## 0.36.3

Fixed
- **No arm stump at the waist in a three-quarter stance.** A character that rests with its
  hands folded and is turned by about 0.3–0.45 showed the far upper arm sticking out beyond
  the shirt while the forearm was hidden behind the body. The resting far arm now hangs
  straight, tucked behind the body and legs (a far arm that carries an item is unchanged).

## 0.36.2

Fixed
- **The far arm no longer lies on the chest.** Since 0.36.0 a far arm that gestured in a
  three-quarter stance was drawn in front of the body: its sleeve covered the chest, the
  stethoscope and the name badge. It now sits in a layer above the head that is masked by
  the shirt, so the arm comes out from behind the edge of the body. A hand laid on the chest
  still passes in front.
- **Caption chunks break at punctuation.** `captions({ maxChars })` cuts at the last full stop
  or comma that fits the line, also when that makes a short chunk; without punctuation in
  reach it splits the clause evenly instead of filling the line and leaving a few words over.

## 0.36.1

Changed
- **Scene files: captions are one line.** `tools/scene.py` puts the caption at the bottom
  centre of a landscape frame (mid-frame in a vertical one, as before), one line at a time;
  a long sentence is cut into chunks that fit the line, each shown when the speech reaches
  it. The caption no longer moves to avoid heads. A two- or three-line box covered short
  characters and their gestures. `"captions": false` still removes it.

## 0.36.0

Changed
- **Gestures keep the three-quarter stance.** A character turned toward someone (`face`) used
  to swing back toward the viewer for every hand gesture. `point`, `wave`, `present`,
  `handOver`, `take` and the gestures of `explain` / `speakCues` now keep the body turned and
  draw the acting arms at their on-screen angles; the far arm comes in front of the body,
  undimmed, with a full hand. A speaker whose listener-side hand holds an item still opens
  toward the viewer (its free hand would otherwise gesture behind its back).
- `wave` in a three-quarter stance moves the elbow outward so the hand stays beside the head.

Fixed
- `point` aims from the character's own shoulder height. Short characters (the boy) pointed
  about ten degrees below the target.

## 0.35.0

Added
- **Scene files: walk up before reaching.** A character that strokes a pet or hands an item
  over (`["stroke", "@pet"]`, `["handOver", "@other"]`) first walks up to the target if it
  stands out of reach — arms reach only about 0.2 × the host height. Seated characters and
  pets do not move. `examples/scene-interact` now shows it.

Changed
- The camera goes back to the wide shot when a character walks to another spot (`walk`),
  as it already did for `enter` and `exit`; a close-up used to stay on the place it left.

## 0.34.1

Fixed
- **An item in the far hand vanished in a three-quarter stance.** Since 0.33.0 the far arm
  carrying an item is drawn behind the body, which is right when walking side-on but hid the
  item when the character merely faces someone. The arm goes behind only when the character
  is turned nearly side-on.
- **`stroke` with the far arm.** When the hand on the pet's side holds an item, the other arm
  now folds across the body toward the pet instead of hanging down.

## 0.34.0

Added
- **`write(dur)`** — the free hand comes over to the held clipboard or phone and writes a few
  lines.
- **A pet answers when it is stroked.** In a scene file, a turn without `say` that has
  `["stroke", "@pet"]` runs the pet's reaction at the same time: a cat purrs, a dog wags.
- **`examples/scene-interact`** — a clinic visit with voices that uses `stroke`, `write`,
  `handOver` and `take`, and a character created holding an item.

Changed
- The camera goes back to the wide shot for `write`, and for a reach (`handOver`, `take`,
  `stroke`) that follows speech in the same turn — a close-up hides the hands.
- When checking whether a bystander is cut by the edge of a close-up, the camera allows for
  hair that sticks out beyond the face (a ponytail used to show at the edge).

Fixed
- **A put-away item reappeared on `enter`.** A character created with `itemsHidden` walked in
  holding the item, so it could not `take()` it afterwards.

## 0.33.0

Added
- **Interaction actions for people.**
  - `drink()` — raise the held cup to the mouth, tilt it, lower it. A turned character faces
    the viewer for the sip.
  - `stroke(target)` — lean toward a pet and stroke it with the hand on that side.
  - `handOver(target)` and `take(source)` — pass a held item from one character to another;
    run them `together`.
- **Any character can hold an item.** `createCharacter(host, { id, items: { R: 'cup' } })`
  (`'cup'`, `'clipboard'`, `'phone'`, or your own drawing), with `itemsHidden: true` to start
  with it put away. Scene files: `"holds": "cup"` and `"holdsHidden": true` on a character.
  On a rig: `rig.setItem(side, draw, { shown })`.

Changed
- **`hideItem` / `showItem` are a move, not a fade.** The hand goes down to the hip, the item
  disappears or appears there, then the arm relaxes or takes its carrying pose. **Timing:**
  0.74 s instead of 0.25 s.
- In `conversation()` the camera goes back to the wide shot for a wordless turn that reaches
  for someone (`handOver`, `take`, `stroke`).

Fixed
- **A carrying arm drawn across the chest.** Walking sideways with the item in the far hand,
  the whole arm was drawn in front of the body (since 0.24.0), so the forearm seemed to grow
  out of the chest. The far arm is behind the body again; the hand and the item show in front
  of it.
- **A moved caption jumped sideways.** Since 0.31.0 a caption moved off a head lost its own
  CSS `transform` (usually the horizontal centring). It is now moved with the separate
  `translate` property.

## 0.32.0

Changed
- **A wordless entrance no longer waits for silence.** In `conversation()` (and scene files)
  a turn with no speech that begins with `enter` — a pet running in, someone walking in
  before doing something — starts up to 1.2 s before the previous speaker's line ends,
  instead of after it. Other wordless turns (a bark, a nod) still wait for the line to end.
  Scenes with such a turn get slightly shorter.

Added
- `tools/scene.py` notes when a pet stands inside the width of a table or counter, which
  will overlap it, and says where to move it.

## 0.31.2

From a first-time-user trial (a fresh agent building a new scene from the docs alone).

Changed
- Scene files, horizontal frame with captions: the speaker sits a little higher in a close-up
  (`centerY: 0.45`), so the chin clears the caption box.
- Captions sample the start of each line every 0.08 s while the camera is still moving in,
  instead of at one moment, and appear once nothing is in the way.

Docs
- `references/hyperframes.md`: any id from the Pets table is a valid `species`; `who`, `faces`
  and `shot` take a character's `name`, not its `id`; which characters the examples use; and
  `rotation_pivot_drift` on any `#thuN-…` / `#rigN-…` part is a known false positive.

## 0.31.1

Fixed
- **A caption covered the speaker's face while the camera was still moving in.** Captions
  now also check where the heads are at the moment the caption appears, before the camera
  has reached the speaker. If no place is free for the whole line but the overlap is only at
  the start, the caption appears a little later (up to one second), once the camera has
  arrived. In a vertical frame a caption is only moved within 12–78% of the height, clear of
  the area that video apps cover with their own controls.

## 0.31.0

Added
- **Captions keep off the characters' heads.** With a `conversation()` as the source,
  `captions()` measures where every visible head is during each line (camera included) and
  moves the caption up or down to the nearest free place inside the safe area. If there is
  none it stays where it is. `captions(talk, element, { avoid: false })` turns this off.

Changed
- **The camera keeps a real close-up when a pet stands beside the speaker.** Since 0.30.0 a
  pet cut by the bottom edge of a chest shot was brought into the frame, which turned the
  close-up into a group shot. The camera now first tries a tighter face shot, which leaves
  the pet below the frame, and widens only if that does not work.

## 0.30.0

Fixed
- **The camera stayed on an empty close-up after the speaker walked out.** In a
  `conversation()` turn that speaks and then exits, the camera now goes back to the wide
  shot when the character starts walking. It used to do so only if it was already on a
  close-up before that turn.
- **A pet beside the speaker was cut by the edge of a close-up.** A bystander cut by the
  bottom or top edge is now brought into the frame (only the left and right edges were
  handled), and after widening a shot to include a bystander the remaining characters are
  checked again against the new frame.

## 0.29.0

Changed
- **Scene files: one walk from the edge to the mark.** `tools/scene.py` used to put an
  entering character's host at the edge of the frame and chain `enter` with a `walk` to its
  `x`. The host now sits at `x` and `enter` gets the exact distance, so the character walks
  in one go and arrives sooner. Exits get an exact distance too, so a character far from the
  edge leaves the frame completely instead of fading out after 700 units. Regenerate a scene
  (`tools/scene.py scene.json --force`) to pick this up; timings shift slightly.
- `references/hyperframes.md` describes entrances and exits as they work since 0.26.0 (the
  270-unit recipes are gone).

## 0.28.0

Added
- **Scene files: enter and exit by the nearer edge.** `"enter": true` (on a character or a
  turn) and `"exit": true` pick the edge closer to where the character stands, so it no
  longer crosses the other characters on its way. Pets can now enter from the right and
  exit to the left in scene files, like people.
- **`hand` for spoken gestures.** `explain(text, dur, { hand: 'L' })` and
  `speakCues(cues, dur, { hand })` choose the arm that leads the gestures.

Changed
- In the `presenter` layout (horizontal frame) the presenter gestures with the arm on the
  side of the content panel; it used to open its right arm away from the content.
- `examples/scene-vertical`: the cat stands on the right and now runs in from the right
  (`"enter": true`) instead of running through the girl from the left.

## 0.27.0

Changed
- **Pets cross a wide frame faster.** Since 0.26.0 a pet runs in from the real edge of the
  frame, which took over five seconds on a wide stage. Runs longer than 380 units now use a
  longer, quicker stride (about three seconds for the longest run); shorter runs keep their
  timing.
- **`present`** raises the forearms with the palms up; it used to hold both arms out and
  down, palms turned in. A hand holding an item now stays put and the other arm presents.
- A dog's **`bark`** dips, then tosses the head higher, and the mouth opens over three frames
  instead of one. A cat's **`hiss`** pins the ears back, narrows the eyes and curls the tail.

## 0.26.0

Changed
- **`enter` and `exit` reach the real edge of the frame.** They used to travel a fixed
  270–300 units, so in a wide scene a character faded out halfway across the stage and
  walked in from the middle. The distance is now measured to the edge of the composition
  (`data-composition-id`), between 270 and 700 units, for people and pets. **Timing
  changes:** in a wide scene these steps now take longer (up to about 5 s). Pass a distance
  to keep the old behaviour: `['exit', 'right', 300]`, `['enter', 'left', 270]`.
- While gesturing, a character facing left or right opens up less toward the audience (to
  0.3 instead of 0.2 of a turn) and more slowly, so it reads less as turning away and back.

Fixed
- `exit` started from the centre of the character's box even after a `walk`; it starts from
  where the character stands.

## 0.25.0

Fixed
- **A worried or angry character smiled every time it opened its mouth.** While speaking
  with a `mood`, wide mouth shapes pulled the corners of the mouth up to level, and an open
  mouth with level corners reads as a smile. The corners now stay close to the mood for the
  whole line.
- **A cup held in the right hand was upside down** (lid pointing down) — the item drawing
  for the right hand is not mirrored, and the upright reference introduced in 0.22.0 kept
  that orientation. Items now stand lid-up in either hand.
- **The cup dropped to the hip when the character turned sideways.** A carrying arm keeps
  its forearm folded in front of the body in side view, so the item stays at belly height.

Changed
- `express('laughing')` shakes the shoulders and head visibly (and bobs the body when
  standing); it moved about one pixel in a 720p full-body shot before.

## 0.24.0

Added
- **Sequences breathe.** `sequence()` (and so `conversation()` and scene files) lays slow
  breathing and a very slight sway over every frame, so a character holding a pose for a
  second or two is no longer a statue. It fades in and out over 0.6 s, so sequences still
  start and end on the exact rest state. `sequence(rig, steps, { breathe: false })` turns it
  off.

Changed
- `nod` and `shake` are large enough to read in a full-body shot (head dips 15 units instead
  of 8, with the shoulders and body; head swings ±16 instead of ±9).
- A dog's `wagTail` and a cat's `tailSwish` swing wider.

Fixed
- **The cup vanished while walking across.** When the carrying arm was the far arm it went
  behind the body with the item. An arm carrying a shown item now stays in front.

## 0.23.0

Fixed
- **A sliver of skin between the thighs.** Turned three-quarters, the far arm was drawn behind
  the torso but in front of the legs, so its hand showed between the thighs. The far arm is
  now behind both legs.
- **Pets squashed to a line when turning round.** `face` (and walking the other way) scaled
  the pet through zero width. It now narrows to 30% and swaps sides.

Changed
- `express('happy')` hops high enough to be seen in a full-body shot (15 units, then a small
  second bounce and a head sway when the hold is long enough).
- Seated knees splay less (12° instead of 22°): without a chair the wider pose read as a
  squat. A seat still needs a `createProp('chair')` under it to read well.

## 0.22.0

From a second outside review of the 80-action film.

Fixed
- **A cat ran in sitting.** Pets that rest seated slid into the frame in their sitting pose
  (hidden until 0.21.0, when `enter` after `exit` became visible). They stand to run.
- **Speech gestures stopped halfway through the line.** The last gesture of a line was
  dropped when there was no room for it to return to rest, so a four-second `explain` moved
  its hands for a second and a half and then stood still. The last gesture now holds to the
  end of the line and the closing move brings the arm home.
- **Held items stay upright.** A cup followed the forearm: tilted about 30° at rest for some
  characters and lying sideways when the character turned or walked across the frame. Items
  are now kept upright on screen, turning about the palm.

## 0.21.0

More from the outside review of all 80 actions.

Fixed
- **`enter` after `exit` walked in invisible.** A character that had left the frame came back
  unseen and popped up at centre at the end of the walk (people and pets). It is now visible
  for the whole walk, with a 0.2 s fade-in at the start.

Changed
- **Sitting reads as sitting.** Seated, the thighs splay and the shins stay upright, so there
  is a bend at the knee; before, the legs only got shorter.
- **`march`, `stroll` and `stepInPlace` differ from the front.** `march` pumps the forearms in
  front of the chest; `stroll` is slower with low steps and loosely swaying arms (3.2 s →
  3.65 s for six steps); `stepInPlace` keeps the arms still. A hand holding an item stays put.
- **Expressions move the body**, not only the face: `happy` hops (not when seated),
  `surprised` flings the arms out, `thinking` raises a hand to the chest, `angry` makes
  fists, `tired` sighs, `laughing` shakes more.

## 0.20.0

From an outside review of a film chaining all 80 actions.

Fixed
- **`explain` could show no gesture at all.** A character resting with clasped hands could
  draw the "hand on chest" pose, 15° away from its rest pose, and a 4–5 s line had room for
  only that one gesture. Poses too close to the rest pose are skipped, and gestures are now
  placed from every syllable instead of every fifth.
- **Pets ran out backwards.** After `face('left')`, `exit` still ran right, tail first. Pets
  now turn toward the way they run, start from where they stand, and accept
  `exit('left')` / `enter('right')`.
- **Gestures behind the back.** Facing left, `wave`, `thumbsUp` and speech gestures used the
  right arm — opening away from the person faced. They use the arm on the facing side.
- **Held items.** The arm holding an item no longer swings while walking (the cup rocked like
  a pendulum). After `hideItem` the arm relaxes instead of gripping thin air; `showItem`
  brings the holding pose back.

## 0.19.0

Added
- **Stress beats.** While speaking, the free arm gives a small beat on stressed syllables —
  from the cues with audio (the widest mouth shapes and the first syllable after a pause),
  every third syllable with `explain` — on top of the big gestures at phrase breaks. Beats
  only land where the arm is free (during a hold, or at rest between gestures).

Changed
- `wave` is softer: it starts from the character's rest pose (from clasped hands the old
  wind-up whipped the forearm at about 1,800°/s), raises without overshoot, swings with a
  shrinking amplitude while the upper arm sways behind the forearm, and raises the arm to
  128° so a short-armed character's hand is not hidden behind its head. Same length (2.25 s).

## 0.18.0

Arm gestures while speaking (`speakCues`, `explain`) were rebuilt after an audit of the film.

Fixed
- The arms snapped into a generic "hands at the belly" pose in a single frame when a line
  started (a boy with his arms down jumped 60° in one frame).
- The "open hand" gesture raised the elbow sideways with the forearm hanging down — it read
  as a chicken wing. Gestures now open the forearm outward so the hand faces the listener.
- Arms froze for up to 1.4 s while a gesture was held. The forearm now drifts a few degrees
  and the upper arm breathes during the hold.
- Gestures overlapped when cues were close together, making an arm jump mid-gesture
  (`explain` moved a joint 57° in one frame). Gestures are spaced so their phases never overlap.

Changed
- Gestures start from and return to the character's own rest pose (clasped hands, arms down,
  one arm carrying an item…) instead of one pose for everyone.
- A hand holding an item does not gesture; the other hand does. With both hands full only the
  head and torso move.
- The stroke takes longer the further the arm travels, without overshoot; torso, shoulders
  and head lean into the gesture.

## 0.17.0

From a 2 min 41 s film made by an agent from a 25-beat script (three scenes, four voices).

Added
- `tools/scene.py`: `"enter"` / `"exit"` on a turn — a character comes in or leaves mid-scene
  (off stage until then); room presets `"background": { "preset": "clinic" | "lobby" | "home" }`;
  `"music"` / `"musicVolume"`; a line that names a pet frames the speaker with the pet;
  on presets and images the content panel gets a light card and dark text.
- `shot(…, { avoid })`: a close-up no longer leaves a neighbour half-cut at the frame edge.
- Automatic camera: goes wide while a character walks in or out.
- Docs: order inside a turn, joining scenes with ffmpeg, the render frame rate.

Changed
- `conversation()`: after a spoken line the next turn starts when the words end, overlapping
  the speaker's 0.55 s of settling (`overlap: false` for the old timing); a character may
  speak several turns in a row.
- `tools/scene.py`: characters present from the first frame are already turned toward the
  one they `faces` (no opening "everyone turns" beat); landscape close-ups are looser.
- Speaking with a mood keeps the eyes mostly open (a "happy" line looked like a smirk).

## 0.16.0

Added
- **Voices from text.** `tools/scene.py`: `"voice"` on a character or a turn speaks the line
  with the `voice-tts` command ([voice-process](https://github.com/tinhthanh/voice-process),
  Vietnamese, CPU). Each line is synthesised once into `voice/` beside the scene file and
  reused, so a scene keeps its timing; a scene whose voice files exist builds without
  `voice-tts`.
- The examples now speak: `examples/voiceover/voice.wav` is real speech (it was a synthetic
  hum), and the `scene` and `scene-presenter` samples carry generated voice lines.

Changed
- `tools/cues.py` writes accented text unescaped, and analyses audio at up to 12 kHz.

## 0.15.0

Added
- **Explainer layout.** `tools/scene.py`: `"layout": "presenter"` keeps the characters to one
  side and gives the other side to a content panel; `"show": { "title", "bullets", "image" }`
  on a turn puts a title, bullet points (one by one while the line is spoken) and a picture
  there. Works in horizontal and vertical frames. `examples/scene-presenter/scene.json`.
- `captions(…, { maxChars })` splits a long line into chunks shown one after another, broken
  at sentence ends; scenes made by `tools/scene.py` use it.
- `tools/scene.py --retime` also re-times the content clips.

## 0.14.1

Changed
- `SKILL.md` is rewritten around two jobs — make a character, make a scene — with the scene
  file as the starting point for scenes and a "where things are" table; README and
  `_template.js` follow. Both code samples in it are run as written.

From a fourth independent agent trial (Sonnet; a vertical clinic scene rendered to MP4):

Fixed
- Automatic camera: a turn without speech by a character outside the current close-up
  (a dog barking during someone's close-up) was not shown. The camera now returns to the wide
  shot for it, and stays put when the character is already in frame.
- Vertical scenes from `tools/scene.py`: close-ups were as tight as face shots and the wide
  shot left the characters at the very bottom. Close-ups are looser and the floor sits higher.
- `tools/peek.sh` always wrote `peek.png` in the current folder, so one preview overwrote the
  last. Without a file name it now saves next to the composition, as `peek.png` or
  `peek-mouth<N>.png`.
- `tools/scene.py --help` prints the scene-file format.

Added
- Docs: spacing in a vertical frame; how silent turns are framed; where `check` shows the
  warning it counts.

## 0.14.0

Added
- **Tone of voice.** `speak`, `explain` and `speakCues` take `{ mood }`: the whole line is
  delivered with that expression — brows, eyes and mouth corners — while the mouth still
  follows the words. Until now every line was spoken with a smile.
- Four expressions: `laughing`, `worried`, `confused`, `tired` (nine in all).
- `tools/scene.py`: `"mood"` on a turn with `say` applies to the line itself (it used to be a
  1.6 s beat before the line); on a turn without `say` it is still a beat.

## 0.13.0

Changed
- **Mouths open wider when speaking.** The two shapes that fill most of a spoken line were
  barely open (checked with `tools/peek.sh --mouth` on lines with and without audio). In the
  cue table "teeth" goes from 0.22 to 0.36 and "open" from 0.48 to 0.66; in the estimated
  table (`speak` / `explain`) the mid vowel goes from 0.46 to 0.64 and the consonant from 0.15
  to 0.26. This changes how every spoken line looks, with Rhubarb cues too.
- `tools/scene.py`: the prop key `height_units` is now `tabletop`.

Added
- `tools/scene.py`: `"mood"` on a turn (an expression beat before the line or actions);
  `background.image`; a note when a seated character would be hidden behind a tall `front`
  counter, with a `tabletop` value that fits.

## 0.12.3

Added
- `tools/peek.sh … --mouth[=N]`: a dense strip of mouth close-ups (10 a second) for the Nth
  spoken line, labelled with time and cue shape — a way to judge lip-sync without rendering.
- `conversation(…, { leadIn })`: when the first turn opens with a line, it starts after 0.6 s
  instead of on the first frame (the camera has time to arrive). `leadIn: 0` restores the old
  timing. Scenes made by `tools/scene.py` get it too.

Changed
- `tools/cues.py --method spectral` opens the mouth more: loudness is judged against the
  phrase it belongs to, not only the loudest moment of the file, and the closed-lips shape is
  kept for near-silence. On three test lines the share of open shapes rose modestly; the
  timing of pauses is unchanged.

## 0.12.2

Fixed
- Inside `conversation()`, `face(otherRig)` looked at where the other character **started**,
  not where it stood by then — a character that had walked past was faced the wrong way.
  Targets are now resolved to the other character's position at that turn.
- A pet walking a long distance took close to ten seconds to cross the frame; beyond 160 units
  it now trots.
- `tools/scene.py` in a vertical frame: captions were sized from the frame height (four lines
  over the speaker) and default character heights ignored the frame. Both follow the frame now;
  vertical captions sit inside the platforms' safe area (`hyperframes check` flags text in the
  bottom third) and the camera frames the speaker above them (`shot(…, { centerY })`).
- `tools/scene.py`, `shot.sh` and `gallery.sh` waited out a 45 s timeout when the page threw
  an error; they stop at once (`chrome_run.py --fail-on-error`). `tools/check.sh` is back to
  about 15 s from 60 s.

Added
- `examples/scene-vertical/scene.json`: a 9:16 scene (a girl and a cat, Vietnamese captions).

## 0.12.1

Fixed
- `tools/scene.py` crashed with a traceback when a scene file used the key `seat` (a likely
  misspelling of `seated`): the tool kept its own data next to the user's keys.
- `tools/scene.py` ignored keys it did not know, so a misspelt `faces`, `dur` or `captions`
  silently did nothing. Unknown keys are now errors that suggest the nearest valid name.
- Running `tools/scene.py` again silently overwrote an `index.html` that had been edited by
  hand. It now stores a fingerprint of what it wrote and refuses to overwrite an edited (or
  foreign) file unless `--force` is given.
- `tools/chrome_run.py` could fail with "Directory not empty" on Linux while removing its
  temporary Chrome profile.

From a third independent agent trial (a baker, a three-person scene with three voice lines):

Fixed
- Tools used fixed ports, so two runs at once (or another program on the port) produced
  unrelated failures. Each tool now takes a free port; `PORT=` still overrides.
- `tools/shot.sh` left the previous PNG in place when the sheet failed to render; it now
  removes it first, prints the page error and exits non-zero.
- `tools/peek.sh` paired `<audio>` clips with lip-sync steps by nearest time, so after a hand
  edit it could tell you to move one speaker's audio onto another's line. Clips are matched by
  the sound file their cues were made from.
- `tools/scene.py`: characters with `enter` walked in one after another, the later ones
  standing in frame while they waited — they now enter together; hosts are placed far enough
  out that the head starts off-frame; `shot` on a `together` entry is an error instead of
  being dropped, and works on a turn inside it.
- `kit.bodies.stocky` did not look stocky (the torso outline stayed narrow); it now sets
  `torsoWidth`.
- `top` given as a string, or returning nothing (`kit.outlines.stocky`), failed late with an
  internal name; it is now a clear registration error.
- `kit.parts.apronBib`: the straps stay attached when `width` changes.

Added
- `torsoWidth`: the width of the torso relative to its height (shoulders, belly and arms; the
  head keeps its shape).
- `cheer`: both arms up with two hops — a whole-body "happy".
- `tools/scene.py`: `"front": true` on a prop (a counter someone stands behind), and
  `--retime index.html` to fix the audio clips and total duration after hand edits.
- Docs: what `kit.outlines` holds, `apronBib` options, the height of a counter top in px.

## 0.12.0

Added
- `tools/scene.py scene.json`: a complete HyperFrames composition from a short scene
  description — characters and where they stand, furniture, and a script of who says or does
  what. It writes hosts and clips, a `conversation()` with the automatic camera and captions,
  mouth cues for every voice file, and `<audio>` clips timed by loading the result once in
  headless Chrome. `examples/scene/scene.json` is a sample; `tools/check.sh` runs its
  self-test and `tools/lint-examples.sh` builds, lints and checks the sample.
- `captions(…, { readable })`: each line stays long enough to read (0.5 s + 0.3 s per word, the
  film's last line at least 3 s) even when the speech is shorter. On by default.
- `tools/chrome_run.py --wait-js` / `--eval`.

Changed
- Docs: "22 actions" now reads "22 actions and 5 stance actions".

## 0.11.0

Added
- `VGCharacter.captions(source, element, options)`: the words of each spoken line shown while
  it is spoken — a fixed caption, or a speech bubble above the speaker (`follow: true`). The
  words come from the `speak` / `explain` steps, from `['speakCues', cues, null, { text }]`,
  or from cues made with `tools/cues.py --text`.
- `conversation(turns, { camera })`: an automatic camera that cuts to whoever speaks and
  returns to the wide shot; `{ turn: […], shot }` overrides one turn.
- Sequence steps that speak carry `text` and `speech` (the audible length).
- `tools/lint-examples.sh --check` also runs `hyperframes check` and fails on errors and on
  warnings outside the documented false positives; CI runs it.
- `examples/conversation` uses the automatic camera and captions.

Fixed
- Camera shots made `hyperframes check` warn `panel_out_of_canvas` on the zoomed scene
  elements; `shot()` now marks them `data-layout-allow-overflow`.

## 0.10.0

Added
- `VGCharacter.conversation(turns, { gap, waiting })`: turns of several characters chained
  and timed automatically (`{ together: […] }` for simultaneous turns); waiting characters
  idle instead of freezing. Returns `{ sequences, turns, duration, of, addTo }`.
- `shot()` frames several subjects at once and accepts pets: `shot(scene, [vet, dog], 'full')`.
  `time` alone is enough to aim at where a subject will be (the rig remembers its sequence).
- `tools/cues.py --method spectral`: a dependency-free lip-sync that picks mouth shapes from
  where the sound's energy lies (open, spread, rounded, closed, teeth). It is the default when
  Rhubarb is not installed; `amplitude` remains available.
- `tools/peek.sh` checks audio against lip-sync: an `<audio>` clip that starts early or late,
  has the wrong length, or is missing for a `speakCues` step — and audio nobody lip-syncs to.
- `examples/conversation` is rewritten with `conversation()` and a two-person shot;
  `examples/voiceover` adds a vet-and-dog shot.

Changed
- `shot(scene, rig, …)`: the second argument may now be an array; person boxes for `'chest'`
  and `'full'` are narrower than tall (they were square), so two-person frames sit tighter.

## 0.9.1

From a second independent agent trial (two characters, two voice lines, camera shots).

Fixed
- `tools/peek.sh` could capture tiles that had not been seeked yet — a contact sheet with the
  right time labels over frame-0 pictures, no warning — and sometimes failed with "returned
  nothing" on unchanged input. Chrome was stopped after a fixed virtual-time budget whether
  or not the page was ready. All tools (`check`, `shot`, `gallery`, `describe`, `peek`) now run
  through `tools/chrome_run.py`, which drives Chrome over the DevTools protocol and waits for
  the page's own "finished" signal. A failed preview no longer leaves the previous PNG behind.
- `kit.hair.curly({ volume })` below 1 left highlight strokes floating above the hair.
- The overlapping-speech warning counted the 0.55 s settling tail of a speaking step.

Added
- `tools/peek.sh` prints a ready-to-paste `<audio data-start data-duration>` next to every
  `speakCues` step.
- Docs: ranges and defaults of the hair options; `hostScale` is read as
  `VGCharacter.kit.bodies.<preset>.hostScale`.

## 0.9.0

Added
- `tools/cues.py <audio>`: mouth cues for `speakCues` from a voice file — Rhubarb Lip Sync when
  installed, a dependency-free loudness method otherwise; `--js` writes a script that sets
  `window.VOICE_CUES`. `tools/check.sh` runs its self-test.
- `VGCharacter.shot(scene, rig, 'face' | 'chest' | 'full' | 'wide', options)`: camera pushes
  and cuts. It moves flat scene elements together (no wrapper) and can aim at where the
  character will be at a given time of its sequence. `rig.shotBox(kind)`.
- `examples/voiceover/`: lip-sync to an audio clip with three camera shots (its `voice.wav` is
  a synthetic placeholder).
- Docs: "Voice-over and lip-sync" and "Camera shots" in `references/hyperframes.md`.

Fixed
- `speakCues` shifted the character's weight around the middle of its host, so a character
  that had walked slid back to the centre when it started to speak, and stayed there.
- `speakCues` could end slightly off the rest pose (position, head tilt) when a sway or drift
  beat outlasted the line.
- The vet's chest-badge text made `hyperframes check` report `text_occluded`,
  `text_below_floor` and `line_unread`; it is now marked as texture.

Changed
- `tools/lint-examples.sh` copies each example's whole folder (audio, cue scripts).

## 0.8.1

Fixed
- The far arm and far leg lost their cartoon outline when the character turned (the darkening
  filter replaced the outline filter).
- At a three-quarter turn the far arm showed as a thin sliver beside the torso; it now tucks
  behind the body.
- `wave` and `thumbsUp` with an item in both hands waved the item. They are now a head
  gesture of the same length; `wave('L')` / `wave('R')` still force a hand.

Changed
- Pose sheet: the "chest close-up" panel is now "torso close-up" — chin to below the hips, so
  collar, pockets, held items and the top of a skirt or apron are all in view.
- `references/hyperframes.md` lists `rotation_pivot_drift` on the shin and on a pet's withers
  as a known false positive of `hyperframes check` (both rotate about a joint by design).

## 0.8.0

Added
- `kit.hair`: eleven ready-made hairstyles — `crop`, `sidePart`, `bob`, `long`, `ponytail`,
  `bun`, `pigtails`, `curly`, `spiky`, `tufts`, `bald` — used as `hair: kit.hair.bob()`.
- `kit.outfits.dress`, `hoodie` and `suit` (`colors.tie`, `colors.drawstrings`).
- `kit.bodies`: proportion presets `child`, `teen`, `adult`, `tall`, `stocky`, each with a
  suggested `hostScale` for scenes shared with adults.
- Sample characters `girl`, `boy` and `manager`, built from kit presets with no SVG.
- `tools/check.sh` tries every hairstyle, outfit and body preset on every built-in base.

Fixed
- Spreading `kit.outfits.scrubs` on a character without a hat colour threw "backSkullColor
  names a colour that is not in colors"; a valid colour name the character does not define now
  falls back to the hair colour.
- Outfits on `base: 'default'` produced `fill="undefined"`: the accent and hair-highlight
  colours are now derived when a character does not define them.
- The back hair of `backHair: 'low'` had a pointed, star-like front edge when turned.

## 0.7.1

Fixed
- The last frame of a `sequence()` stopped a fraction short of the final state (a pet ending
  a walk faced 0.998 instead of 1). The end of a sequence is now exact.

Added
- `tools/lint-examples.sh` runs `hyperframes lint` on every example; CI runs it on each push.
- `tools/describe.sh` reports a character's `skirt` and whether it holds items.
- README and `characters/_template.js` cover skirts, posture, held items, stance and props.

## 0.7.0

Added
- Scene props: `VGCharacter.createProp(host, 'chair' | 'stool' | 'table' | 'counter', options)`,
  drawn in the person frame so they line up with a character that shares `bottom` and
  `height`; `for: rig` puts the seat at that character's sitting height (`rig.seatY()`).
- Pets hold a stance: `sitDown()`, `standUp()`, `face(direction | element | rig)`; `walk`
  returns to the held facing. People and pets can `face` each other.
- Config group `posture`: `stoop`, `skirtLength`, `skirtFlare`.
- Studio: a **Dáng & váy** group (stoop, skirt length and flare) and stance buttons in the
  bottom bar (sit, face left / right, put the held item away) that stay in force while
  actions play.
- `tools/peek.sh`: `PEEK_WIDTH` and `PEEK_COLS` for bigger frames.
- `examples/conversation` uses the chair and table props.

Changed
- Pet actions now end in the `seated` / `facing` they started with (as people do since 0.5.0).
  Nothing changes for compositions that never sit a dog down or turn a pet.

## 0.6.0

An independent agent trial of 0.5.2 produced most of the fixes and documentation changes below.

Added
- A hand that holds an item keeps its grip: actions that would open or point that hand
  (`present`, `shrug`, `explain`…) leave it closed around the item instead of showing the item
  stuck to an open palm.
- `wave(hand)` and `thumbsUp(hand)` take `'L'`, `'R'` or `'auto'` (default): the right hand,
  unless it holds an item and the left does not.
- `rig.centerX()`: the character's centre on screen in px, including the distance walked.
- `examples/conversation/`: two characters taking turns — one seated from the first frame,
  each facing the other.
- Docs: starting a scene already seated or turned; seated heights for counters; L / R are
  screen sides; every option of `kit.parts.*`; adding to an outfit's `accessories`.
- `tools/peek.sh` warns when a character that did `face(other)` later has `other` on the
  opposite side (someone walked past).
- `tools/peek.sh` also warns when an `enter` starts with the head already inside the frame,
  and its default frames now include 0 s.

Fixed
- Hand gestures while turned (`face` then `wave`, `present`, `explain`…) drew the raised arm as
  a flat spike. Arm actions now open the body to at most 0.2 for their duration and return to
  the held facing.
- Both examples started with the entering character already visible mid-frame; they now enter
  from outside the frame and walk to their mark. `examples/hyperframes` is 17 s.
- `face(rig)` / `face(element)` ignored the distance a character had walked and could turn it
  the wrong way after `walk` with a distance.

## 0.5.2

Fixed
- A config with rest arm angles (`arms.restUpperArm` / `restForearm`, written by the studio)
  set both arms to the same angle, flattening characters whose arms rest differently
  (`barista`, `clerk`). The numbers are now the right arm's; the left arm keeps the offset the
  character defines. Symmetric characters are unchanged.

Added
- `registerCharacter` rejects wrong values instead of drawing something else: `skirt` that is
  not `{ kind: 'skirt' | 'apron', length, flare }` (strings, unknown or misspelt keys, values
  out of range), `stoop` outside 0…1, and drawing keys (`hair`, `accessories`, `heldItemR`, …)
  that are not functions or do not return a string.
- `tools/check.sh` loads the pose sheet and the gallery and counts their panels, so a broken
  review tool fails the check (0.5.0 shipped a pose sheet with no action panels).

## 0.5.1

Added
- Sample characters in `characters/`, each showing a different part of the vocabulary:
  `barista` (T-shirt, apron, cup), `granny` (grey hair, wrinkles, stoop, long skirt),
  `grandpa` (bald crown, moustache, glasses, cardigan), `clerk` (shirt, clipboard). They are
  registered, so they can be used as `id` or as a `base`.
- `tools/gallery.sh`: one picture of every registered character (`docs/characters.png`).

Fixed
- The pose sheet (`tools/shot.sh`) lost its action panels in 0.5.0; they are back, and the
  picture is tall enough to show the two stance panels.

## 0.5.0

Added
- Held stance: `sitDown()`, `standUp()` and `face(target, amount)` change how the character
  stands and keep it — actions that follow (speak, nod, wave…) play seated or turned. `face`
  takes `'left'`, `'right'`, `'front'`, a DOM element or another rig.
- `skirt: { kind: 'skirt' | 'apron', length, flare }`: a lower garment generated over the legs
  that follows the walk, the seat and the turn. Colour `colors.skirt`.
- `heldItemL` / `heldItemR` drawing keys (wrist space) with state keys `itemL` / `itemR` and the actions
  `hideItem(side)` / `showItem(side)`;
  ready-made `kit.parts.cup`, `clipboard`, `phone`.
- `stoop` (0…1): bent-back posture.
- Everyday outfits `kit.outfits.tee` and `kit.outfits.shirt` (`colors.buttons`); parts
  `kit.parts.wrinkles` and `kit.parts.apronBib`.
- The pose sheet shows "sitDown → explain" and "face left → wave".

Fixed
- `registerCharacter` with `base: 'default'` threw "backSkullColor names a colour that is not in
  colors" (the default base has an empty palette).

Changed
- Every action now ends in the `seat`, `facing` and held-item visibility it started with rather
  than resetting them. Nothing changes for compositions that never set them; `enter` still ends standing and
  facing front.

## 0.4.1

Fixed
- `tools/check.sh`, `shot.sh`, `describe.sh` and `peek.sh` exited with status 143 even on
  success: the cleanup added in 0.4.0 let the stopped dev server's status become the script's
  own. Exit codes are now 0 on success and 1 on failure, under `sh`, `bash` and `dash`. (This
  is what the first CI run caught.)

## 0.4.0

Fixed
- `restPose.headTilt` and `restPose.handL` / `handR` are honoured: `idle` no longer returns the
  head to upright and actions return hands to the character's own rest shape.
- `sit` keeps the ground shadow under the feet.
- `sequence()` returns a pre-sampled timeline. Seeking to a time from before and from after
  now gives the same state for every action (previously `enter`, `walkForward` and `walkAway`
  placed mid-sequence could differ in position and opacity).
- `tools/shot.sh` applies `configs/<id>.json` (`--no-config` to skip it).

Added
- `backHair: 'full' | 'low' | 'none'` for bald or balding heads.
- `tools/describe.sh <id>`: a character's current definition in the public schema, as JSON.
- `tools/peek.sh` warns when two characters speak at the same time.
- A GitHub Actions workflow that runs `tools/check.sh`.

Changed
- Error messages, tool output, pose-sheet labels and the character template are in English;
  check failures name keys by their public names. `list()` returns English display names.
- Pose-sheet expression panels are labelled with the expression.
- `tools/doc-kq.py` is now `tools/check_report.py`; tools take `PORT=` instead of `CONG=`.

## 0.3.0

**Breaking: the public API, the definition schema and the config schema are now English.**

| Before | Now |
|---|---|
| `taoNhanVat(host, { khoa, config })` | `createCharacter(host, { id, config })` |
| `taoThuCung(host, { loai })` | `createPet(host, { species })` |
| `kichBan(rig, steps)` | `sequence(rig, steps)` |
| `gieo(n)` · `danhSach()` · `napBoSo(rig, c)` | `seed(n)` · `list()` · `applyConfig(rig, c)` |
| `dangKyTuyChinh({ id, dua, dinhNghia })` | `registerCharacter({ id, base, define })` |
| ids `bac_si_thu_y` `bs_nam` `dieu_duong` `bs_kinh` `le_tan` `mac_dinh` | `vet` `surgeon` `nurse` `doctor` `receptionist` `default` |
| species `cho` `meo` | `dog` `cat` |
| actions `giaiThich` `loLang` `noiTheoCue` | `explain` `worry` `speakCues` |
| `enter('trai' / 'phai')`, `exit('phai' / 'trai')` | `enter('left' / 'right')`, `exit('right' / 'left')` |
| definition keys `toc`, `mu`, `mau`, `nghi`, `coDau`, … | `hair`, `hat`, `colors`, `restPose`, `headSize`, … (full table: `references/slots.md`) |
| required ids `-tocTruoc`, `-mat${ben}`, `-nguoi${ben}`, `-phuKien`, `-ban${ben}` | `-hair-front`, `-eye-${side}`, `-pupil-${side}`, `-accessories`, `-shoe-${side}` |
| config groups `than`, `tay`, `khuon`, `mau`, … | `proportions`, `arms`, `faceShape`, `colors`, … |
| `kit.boDo.doMo / aoDauChan / aoBlouse` | `kit.outfits.scrubs / pawTunic / coat` |

The rigs' internals keep their Vietnamese names; `runtime/schema.js` translates.

Added
- `beard` slot, drawn between glasses and mouth.
- `kit.partsOf(id)` to borrow any part from another character; `kit.parts.roundGlasses`,
  `shortBeard`, `moustache`.
- Actions `express(name, hold)` (happy, sad, surprised, angry, thinking), `turn(direction,
  hold, amount)` and `sit(hold)`.
- Pets: breeds `shiba`, `orange_cat`, `black_cat`; seven-dial body shape via
  `config.shape` / `rig.setShape()`; shape panel in the studio.
- Configs in `configs/` are baked into the bundle; `createCharacter(host, { id })` returns the
  tuned character with no inline config.
- `dist/character.slim.js`: the bundle without comment lines (about 40% smaller).
- `rig.state` (named live state), `rig.setColors()`, `rig.reset()`, `rig.render()`,
  `rig.actions`, `VERSION`.

Changed
- Config files written by the studio use the English schema. Configs saved by 0.2.0 must be
  re-saved.
- Comments no longer point at files that are not in this repository.
- The repository is now under the MIT License.

## 0.2.0

- Invalid configs, non-hex colours and duplicate character ids throw instead of rendering a
  broken character.
- `tools/peek.sh`: preview a HyperFrames composition without rendering.
- Sequences carry their step timings in `.data`.
- Fixed: characters snapping back after `enter` when rendered by a frame-seeking renderer;
  the back of the head keeping a removed hat's colour.

## 0.1.0

- First release: people rig, pet rig, studio, single-file bundle, HyperFrames example.
