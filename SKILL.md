---
name: character-build
description: Create custom 2D SVG characters (people, plus dogs and cats) on a shared GSAP rig, and build HyperFrames video scenes with them — characters that walk in, sit, talk in turn with lip-sync, captions and camera shots. Use when the user asks to create, design, restyle or customise a character, mascot, avatar or presenter ("tạo nhân vật", "thêm nhân vật", "đổi trang phục", "nhân vật cho video"); to give a character a new outfit, hair, beard, glasses, colours, proportions or rest pose; to make characters act or hold a conversation in a HyperFrames composition ("dựng cảnh", "hội thoại", "video có nhân vật"); or to add a dog or cat to a scene.
---

# Character build

A library of **100% SVG characters driven by GSAP** and the tools to put them in a
[HyperFrames](https://github.com/heygen-com/hyperframes) video. A character is a small JS
definition on a shared skeleton, so every character can already wave, talk, walk, sit,
cheer, drink, write, stroke a pet, hand an item to someone, talk on the phone, show an app on
the phone, type on a laptop, examine a pet with a stethoscope, give an injection, pick a pet up,
clap, count on fingers, check the time, bow, greet with a wai, shake hands, ponder, fold the arms, call out,
startle, hurry, give a thumbs-down, a stop sign, a finger heart or a V sign, shine a penlight in a pet's ears
or mouth, give it a treat or a pill, hold out a hand for it to lick, brush it, bandage its leg, put a recovery cone on it, walk it on a leash (`walkOnLeash`: the dog trots ahead, sniffs, looks back), kneel to it,
sit cross-legged on the floor or lie down (on the floor or a sofa) with a pet beside or on the lap, pick something up off the floor,
hand it to someone, throw it a ball, weigh it on a scale, take its temperature, give it a pill by hand (one hand on its chin),
read a patient chart (flipping a page), point at an X-ray film, trim its nails (holding the paw up), put drops in its eye,
clean its ear with a cotton pad, scan its microchip (the number shows on a card),
hold a pet still while someone else examines or injects it, wash the hands (soap foam), put exam gloves on and take them off,
bath a pet standing in a tub (shower spray, foam, rinse — it shakes off water), brush its teeth, towel it dry (the fur turns fluffy),
blow-dry it (a dryer nozzle with a visible air stream, the fur blown about, then fluffy), trim its coat with scissors or a clipper (tufts fall, the coat ends neater),
feel its belly or flanks, scan it with ultrasound (it lies on its side, gel, a probe, a generic scan picture), look into a microscope at the lab bench,
take a product off a shop shelf (on tiptoe, reaching, squatting — then reads its label), scan its barcode at the till (a red scan line, bíp, the price),
draw blood from a pet's front leg, give a liquid dose with a needle-free syringe, put spot-on drops on its scruff, put a basket muzzle on and take it off,
run a rapid test kit (one line C, or C and T — no diagnosis words), tie a ribbon bow on a pet's head, spray it with pet perfume (it sneezes, the coat sparkles),
tie a bandana round its neck, put a harness or a little shirt on it (they stay on), dangle a feather wand for a cat to bat at, scoop the litter tray, pick up dog poop with a bag,
scan the QR code a customer shows to check in, answer the desk phone, take a queue ticket at a kiosk, stick a label on the medicine bag,
shave a patch on a pet's leg and swab it with iodine, hold an oxygen mask over its snout, draw medicine into a syringe,
get a notification on the phone (210 person actions in all — `VGCharacter.list().personActions`) and hold a stance (sit down, face someone, look at something — `lookAt` turns the head, put an item
away, keep the phone at the cheek, carry a pet, hold a leash). Pets can also lie down, sleep, look unwell, scratch an
itch, limp, tremble with fear, eat and drink from a bowl, cough, sneeze, pant, yawn, shake off water, open the
mouth for an exam, rub against a leg, fetch a ball, greet their owner, play, go into a carrier, roll over belly up, chase
the tail (dogs), knead (cats), lick a held-out hand or the face of whoever carries them, run and hide behind someone, nibble a
carrot (the rabbit), vomit, turn away from the food bowl, use the litter tray (cats), sit waiting at the door, and wear a recovery cone or a leg bandage; people can wear a mask, exam gloves and a surgical cap. 3D sets include outdoor places (`park`,
`street`). Pets: dogs `dog`, `shiba`, `corgi`, `poodle`, `husky`, `black_dog`, `poodle_brown`, `pomeranian`, `chihuahua`, `golden`; cats `cat`, `orange_cat`, `black_cat`,
`white_cat`, `calico`, `tuxedo`, `american_shorthair`, `russian_blue`, `norwegian_forest`, `siamese`, `persian`, `maine_coon`, `ragdoll`,
`bengal`, `scottish_fold`, `american_curl`; and a `rabbit` that hops. Any pet can take `build: "round"` (chibi).

There are two jobs. Do the one you were asked for; most videos need both.

- **[Make a character](#make-a-character)** — a definition file, checked and looked at.
- **[Make a scene](#make-a-scene)** — a HyperFrames composition where characters act and talk.

Everything you read and write is English: definitions, scene files, API, errors, tool
output. (The two rig source files and the studio's UI are Vietnamese; you need neither.)

## What exists already

| Kind | Built in | Customisable |
|---|---|---|
| People | `default`, `vet`, `surgeon`, `nurse`, `doctor`; samples `receptionist`, `barista`, `granny`, `grandpa`, `clerk`, `girl`, `boy`, `manager`, `owner_woman`, `owner_man`, `mother`, `pharmacist` | everything: face, hair, hat, beard, glasses, outfit, accessories, colours, proportions, rest pose |
| Pets | dogs `dog`, `shiba`, `corgi`, `poodle`, `husky`, `black_dog`, `poodle_brown`, `pomeranian`, `chihuahua`, `golden`; cats `cat`, `orange_cat`, `black_cat`, `white_cat`, `calico` + 11 breeds (`siamese`, `persian`, `maine_coon` … — references/slots.md); `rabbit` | body shape (seven dials), `build: "round"`, colours, breed features |

`docs/characters.png` shows them all; `sh tools/gallery.sh out.png` regenerates it.

## Make a character

Steps 4 and 5 are not optional: a character that renders at rest can still break
mid-action, and some failures are silent (see [Pitfalls](#pitfalls)).

1. **Pin down the brief.** Role, age feel, outfit, colours, signature accessory, rest pose.
   Ask only for what you cannot infer.
2. **Pick the closest base** — the new character inherits everything it does not override.

   | Base | Gives you |
   |---|---|
   | `vet` | woman, hair bun, long-sleeve zip jacket, stethoscope, hands clasped |
   | `surgeon` | man, short hair + surgical cap, boxy V-neck scrubs, arms down |
   | `nurse` | young woman, ponytail, round-neck tunic with flared sleeves |
   | `doctor` | woman with glasses, long-sleeved white coat with lapels |
   | `default` | plain adult proportions, T-shirt, no outline |

3. **Write the definition.** `cp characters/_template.js characters/<id>.js`, edit, add it to
   `characters/index.js`. **Assemble from the kit before drawing anything:**

   | Want | Use |
   |---|---|
   | clothes | `...kit.outfits.<name>` — `scrubs`, `pawTunic`, `coat`, `plainCoat`, `tee`, `shirt`, `dress`, `hoodie`, `suit` |
   | hair | `hair: kit.hair.<style>()` — `crop`, `sidePart`, `bob`, `long`, `ponytail`, `bun`, `pigtails`, `curly`, `spiky`, `tufts`, `bald` |
   | build | `...kit.bodies.<preset>` — `child`, `teen`, `adult`, `tall`, `stocky`; or `torsoWidth`, `stoop` |
   | glasses, beard, wrinkles | `kit.parts.roundGlasses(c)`, `shortBeard(c)`, `moustache(c)`, `wrinkles(c)` |
   | skirt or apron | `skirt: { kind: 'skirt' \| 'apron', length }` (+ `kit.parts.apronBib(c)`) — never a decal in `accessories` |
   | something in the hand | `heldItemL` / `heldItemR: (p, c) => kit.parts.cup(c)` (`clipboard`, `phone`) |
   | a part of another character | `kit.partsOf('doctor').faceExtras` |

   Draw your own SVG only for what the kit lacks, and read
   [references/slots.md](references/slots.md) first: coordinate systems, required element
   ids, what each base carries and how to remove it. `sh tools/describe.sh <id>` prints a
   character's current numbers. `characters/girl.js`, `boy.js`, `manager.js` are built from
   kit pieces alone; `receptionist.js`, `barista.js`, `granny.js`, `grandpa.js`, `clerk.js`
   show custom drawing, aprons, age cues and held items.
4. **Run the check.** `sh tools/check.sh` rebuilds the bundle and runs every action of every
   character in headless Chrome. It must print `PASS`. While iterating, use the fast loop:
   `sh tools/check.sh --changed` (only the scene cases your change touches, plus a smoke set),
   `--only <case,glob,wNN>`, `--failed` (what failed last time); `python3 tools/check_scene.py --list`
   lists the cases. The full run (no arguments) is still required before merge or release — a
   change to a shared engine (camera, skeleton) can break scenes that `--changed` did not pick.
   New checks for a wave go in a NEW module `tools/ci/wNN.py` (`@case('name')` functions taking
   `work, problems`) — never append to another wave's module. See README, "The check".
5. **Look at it.** `sh tools/actions.sh <id> out.png`, then open the PNG — the rest row (rest,
   close-ups, turns; with `configs/<id>.json` applied, `--no-config` for the bare definition) and
   one row per action, six moments each (`--only rest` for just the first row). Check that nothing is
   covered that should show, that the outfit reads when arms move and when the character
   turns, and that hands land where the rest pose intends. Fix and repeat from step 4.
6. **Optional: tune numbers in the studio.** `python3 tools/serve.py`, open
   `http://127.0.0.1:8300/studio/?nv=<id>`, adjust, press **Lưu** (Save). That writes
   `configs/<id>.json`, which the next build bakes into the bundle.

```js
// characters/pharmacist.js — then add it to characters/index.js
export default {
  id: 'pharmacist',
  base: 'surgeon',                                     // his head and proportions
  define: (base, kit) => ({
    ...base,
    ...kit.outfits.plainCoat,                          // long-sleeved coat instead of scrubs
    name: 'Pharmacist',
    hat: () => '',                                     // drop the inherited surgical cap
    hair: kit.hair.sidePart(),
    faceExtras: (p, c) => kit.parts.roundGlasses(c),
    colors: { ...base.colors, hair: '#8d9199', top: '#f6f7f9', topShadow: '#c9d0d9', innerShirt: '#2f9e8f' },
    restPose: { upperArmL: 10, upperArmR: 10, forearmL: -13, forearmR: -13, smile: 0.9 },
  }),
};
```

## Make a scene

**Start from a scene file** unless you have a reason not to. You describe who is there and
who says or does what; the tool writes the whole composition — hosts, furniture, turns timed
automatically, the camera on whoever speaks, captions, lip-sync cues and timed `<audio>`
clips for every voice file.

1. **Write `scene.json`** (full key list: `references/hyperframes.md` → The short way;
   samples: `examples/scene/scene.json`, `examples/scene-vertical/scene.json`):

   ```json
   {
     "id": "clinic-visit",
     "characters": [
       { "name": "vet",   "id": "vet",  "x": 640,  "enter": "left", "faces": "boy" },
       { "name": "boy",   "id": "boy",  "x": 1380, "height": 570, "seated": "chair", "faces": "vet" },
       { "name": "bella", "species": "dog", "x": 1050, "faces": "vet" }
     ],
     "props": [ { "kind": "counter", "x": 250 } ],
     "script": [
       { "who": "vet", "say": "Good morning! Bella is due for her check-up.", "audio": "line1.wav" },
       { "who": "boy", "say": "Is it going to hurt her?", "mood": "worried", "dur": 2.2 },
       { "who": "vet", "say": "Not at all.", "shot": ["vet", "bella"] },
       { "together": [ { "who": "bella", "do": ["bark"] }, { "who": "boy", "do": ["cheer"] } ] }
     ]
   }
   ```

   `say` + `audio` lip-syncs to the file; `say` + `dur` estimates the mouth; with the
   `voice-tts` command installed, `"voice": "maichi"` on a character speaks its lines for you
   (Vietnamese; made once into `voice/` and reused); with `"captions": "tiktok"` the karaoke word follows the real voice — each word's
   time is measured from the audio by `tools/cues.py` (đợt 81). A PET can talk too (đợt 82): `"say"` on its turn (and `"voice"` on it, e.g.
   `"hamy"` for a child-like cat) — the mouth opens and closes with the words, the head nods, a cat standing on two legs talks with its paws; in
   a vertical frame the camera goes close on it; combo `"catAsksForFood"` ("[mèo đòi ăn]"); script line "Muop (buồn): Con đói rồi!" (see
   examples/scene-talking-cat; in a vertical living room put the pet on the side away from the TV — tools/script.py does, đợt 83 — so its
   close shots need not cut the TV). `mood` is the
   tone of the line (`happy`, `sad`, `surprised`, `angry`, `thinking`, `laughing`, `worried`,
   `confused`, `tired`); on a pet's turn it is the pet's face (`happy`, `excited`, `sad`, `scared`, `angry`,
   `curious`, `guilty`, `pain`, `sleepy`), held through that turn's `do` — give it a close `"view"`. `do` takes any action step; `"enter"` / `"exit"` on a turn bring a
   character in or out mid-scene; `"background": { "preset": "clinic" }` (`lobby`, `home`)
   draws a room. Vertical video: `"width": 1080,
   "height": 1920`; **TikTok captions** `"captions": "tiktok"` (big white words with a black outline, a few at a time,
   the word being said in yellow, each chunk popping in). **Opening and closing cards:** `"intro"` / `"outro"` (title, text, a call-to-action button, a logo).
   **A whole film from plain words:** the same script with `=== tên cảnh · bối cảnh: …` lines — one scene each,
   built and joined into one film (`mở đầu: hook | …` for a hook opening, `thông báo: … | …` for an app notification).

**A scene from plain words:** `python3 tools/script.py kich-ban.txt` — a header (`bối cảnh: phòng khám · máy: tự
   động · khung: dọc`; `khung: tiktok` = vertical + TikTok captions; `phụ đề: tiktok | bật | tắt`), the cast (`bác sĩ (vet) · chó (corgi, trên bàn)`), then `bác sĩ (vui): lời`, `chó: [sợ]`,
   `bác sĩ → chó: cho thuốc`, `cùng lúc: … | …` — written to a `.scene.json` and built (`--help` for every word).
   **Country yard** (đợt 78): `bối cảnh: sân nhà` (`"set": { "preset": "yard" }`) — brick tiles, a house wall, a bamboo bed: cast `bà (granny,
   trên chõng)` sits on it, `chó: [nhảy lên chõng]` jumps onto it; a water jar, a banana tree, a haystack (cutout kinds `jar`, `banana`, `haystack`).
   **Voice-over** (a line over an action, the camera stays on the action): `mẹ (lồng tiếng) → mèo: [chui hộp] | Mèo nhà mình thích chui hộp lắm.`
   or `cùng lúc (quay mèo, cận): mẹ: … | mèo: [chui hộp]`. **Off-screen narrator** (voice + captions, no body, never framed): cast
   `lời dẫn (lồng tiếng, giọng baotrang)`, then `lời dẫn: …`; scene file `{ "name": "loi_dan", "narrator": true, "voice": "baotrang" }`.

**Several scenes into one film:** `python3 tools/film.py film.json` (transitions, sound in step, background
   music that dips under speech, an `.srt` of every spoken line, a poster frame).
   **Phone call between two places:** `"layout": "split"` (two halves, each its own background; a
   `"side"` on every character), and `"toast"` on a turn for an app notification card. **Explainer with one presenter:** `"layout": "presenter"` and
   `"show": { "title", "bullets", "image" }` on a turn put titles, bullet points and pictures
   beside the character as they speak (`examples/scene-presenter/scene.json`).
   For a room with depth and a camera that changes angle (pan, push in, wide shot), add
   `"set"` and put `"view"` on turns (`examples/scene-3d/scene.json`; `references/hyperframes.md` → 3D sets).
   Someone arriving on a scooter: a `scooter` cutout with `"drive"` and `"rides"` on the person
   (`examples/scene-ride/scene.json`).
   Clinic care: `["bandage", "@pet"]`, `["putCone", "@pet"]` (both stay on the pet), `["readChart", 2]` (with
   `"holds": "clipboard"`), `["showXray", "<name>"]` at an `"xray"` viewer cutout standing beside the person.
   Hands on the pet: `["clipNails", "@pet"]`, `["eyeDrops", "@pet"]`, `["cleanEars", "@pet"]`, `["scanChip", "@pet", { "id": "900 123 456 789" }]`
   — the person goes to the pet's head end and the turn cuts to a close shot; the pet's paw / chin / eyes / head follow the hands
   by themselves (nothing to add for the pet). Scripts: "cắt móng", "nhỏ mắt", "vệ sinh tai" / "lau tai", "quét chip <số>".
   Whole body: `["run", "@dog"]` (or `["run", 300]` — a real run with a flight phase), `["jump", 2]` (jump for joy, both feet off the floor),
   `["dance", "happy", 2, { "bpm": 120 }]` (on the beat, for social videos) — their turns get a full shot. Scripts: "chạy tới", "nhảy cẫng", "nhảy" / "quẩy".
   A PET dances too (đợt 84): the same `["dance", style, bars, { bpm }]` on a cat, dog or rabbit — a cat stands up and dances on two legs
   (back on four after), a dog / rabbit bounces on all fours, music notes around the head; same beat times as a person's, so
   `{"together": [{"who": "be", "do": [["dance","happy",2]]}, {"who": "Muop", "do": [["dance","happy",2]]}]}` keeps them in step; combo
   `["danceWithPet", "@Muop"]` ("be → Muop: nhảy cùng mèo"); script "Muop: [nhảy múa]" / "[quẩy]" (a pet's "[nhảy]" is still a jump).
   MID-AUTUMN (đợt 93): `["carryLantern", { "secs": 3 }]` — a person (standing) holds up a red star lantern on a stick beside the head,
   glowing, swaying (1.5…6 s), on the side away from the nearest character (`"side": "left"` / `"right"` to choose — đợt 94);
   `["eatMooncake", { "bites": 2 }]` — a mooncake brought to the mouth, a bite (a notch), chewing (1…3 bites).
   Combo `"midAutumn"` (lantern, mooncake, cheer); script "[rước đèn]", "[ăn bánh trung thu]", "[trung thu]".
   TẾT (đợt 89): `["bowWish", { "times": 2 }]` — a person (standing) presses the palms together at the chest and bows (1…3 times);
   `["giveLixi", "@be"]` — a red envelope (item `"lixi"`) handed over with both hands, the child takes it with both hands and pockets it (the
   envelopes are added for you, put away until the give — đợt 90; an elder can give again, to children on both sides). Combo
   `["tetGreeting", "@ba"]` ("bé → bà: mừng tuổi"); script "[chúc Tết]", "bà → bé: lì xì". The auto camera takes a bow in a medium shot
   with the person standing beside (alone in a vertical frame; the full shot if every medium cuts that person).
   BIRTHDAY (đợt 87): `["blowCandles", { "candles": 3, "wish": 1.2 }]` — a person (standing) holds up a birthday cake (1…5 candles), shuts the
   eyes for a wish (0.5…4 s), blows — the flames go out, smoke curls up; `"popConfetti"` — a party popper, a burst of coloured paper;
   `"wears": "partyHat"` on a person or a pet — a striped cone hat. Combo `"birthdayParty"` ("bé: [tiệc sinh nhật]"); script "[thổi nến]",
   "[bắn pháo giấy]", cast "bé (girl, mũ sinh nhật)". On "camera": "auto" a person's own turn of the cake, the popper or the guitar gets a
   medium shot of them that takes the prop whole (đợt 88; the guitar in a vertical frame stays in the full shot) — no "view" needed.
   PLAYING MUSIC (đợt 86): `["playGuitar", { "bars": 2, "bpm": 120 }]` — a person (standing) holds an acoustic guitar across the belly,
   one hand on the neck, the other strumming over the sound hole on every beat; `["playPiano", { "bars": 2 }]` — a cat / dog / rabbit sits
   at a toy keyboard on the floor (drawn by the pet) and taps a key on every beat with its front paws in turn, the key lighting up. Music
   notes around the head; the beat times of a dance, so `{"together": [{"who": "be", "do": [["playGuitar", {"bars": 2}]]}, {"who": "Muop",
   "do": [["playPiano", {"bars": 2}]]}]}` plays in time. Combo `["jamSession", "@Muop"]` ("be → Muop: đàn cùng mèo"); script
   "bé: [đàn guitar]", "Muop: [đàn piano]" ("[đàn]": a person's guitar, a pet's piano).
   SINGING (đợt 85): `"sing": true` on a turn with a "say" line — a person or a pet SINGS it (the step `["sing", text, dur]`): the mouth stays
   open on each syllable, the last word of a phrase is a long trembling note with the eyes shut, the head sways, music notes float around the
   head, the captions show ♪ … ♪; "dur" 0.8…20 (default 0.8 + 0.55 s a word). A person with `"holds": "mic"` sings into the microphone. No
   voice for sung lines (voice-tts speaks, it cannot sing — a character's "voice" is left out of them). In a "together" turn two singers sing
   at once; `["sing", null, 3]` sings without words (no caption). Combo `["singAlong", "@Muop"]` ("bé → Muop: hát cùng mèo"); script
   "bé (hát): Một con vịt…", "bé (hát, micro): …", "Muop (hát): Meo meo…".
   Grooming (đợt 42 F): `["bathPet", "@pet"]` on a pet with `"inTub": true` (it stands in a bath tub sized to it — 3D sets), `["towelDry", "@pet"]`,
   `["brushTeeth", "@pet"]` — the pet's wet / foamy / fluffy fur, open mouth, shake-off and lip-lick follow the person by themselves.
   Scripts: "tắm" (the tub comes by itself), "lau khô" / "lau khô lông", "đánh răng"; cast option "trong chậu".
   Props by name (đợt 49 A): a step may name a set cutout as `"@<name>"`. Boarding: a cutout `{ "kind": "cage", "name": "chuong", "x", "z", "size": [170, 140] }`
   (two layers — inside behind the pet, barred front with a door in front), `["putInCage", "@meo", "@chuong"]` (picks the pet up if needed, walks beside
   the cage, opens the door one-handed, sets it in, closes), `["takeOutOfCage", "@meo", "@chuong"]` (ends holding it); `"inCage": "chuong"` starts a pet
   inside. The person stands just in front of the cage (z 12–60 more). Rig: `putInCage(pet, cageFrontProp | { at, scale, door })`, props `cage` + `cageFront`.
   Feeding (đợt 50 C): `["serveBowl", "@cho", { "food": "kibble" | "water", "hold": 0.6 }]` — walks to the side the pet faces, squats, sets a bowl down in
   front of its muzzle, pours kibble / water from a scoop / jug (the bowl fills), steps back; the pet walks to the bowl and eats / drinks by itself. The
   bowl stays (`["pickUp", "@cho", { "item": "bowl" }]` picks it up). Pet carrier: a cutout `{ "kind": "carrier", "name": "long", "x", "z" }` (two layers,
   door end `"door"`, sized to the pet), `["putInCarrier", "@meo", "@long", { "carry": true }]`, `["takeOutOfCarrier", "@meo", "@long"]` (the pet walks out),
   `["pickUpCarrier", "@long"]`, `["putDownCarrier"]`; `"inCarrier": "chu"` on a pet = the person carries it in a carrier from the start (enters with it,
   then `["takeOutOfCarrier", "@meo"]` sets it down in front and opens it), `"inCarrier": "long"` = it starts in that carrier. Dogs, cats, rabbits.
   Scripts: "cho ăn", "đặt bát", "cho uống nước", "cho vào lồng" (… "rồi xách"), "thả ra khỏi lồng", "[xách lồng]", "[đặt lồng xuống]".
   Grooming 2 (đợt 49 B): `["blowDry", "@pet", { "hold": 2.4 }]` (dryer nozzle aimed down at its back, air stream, the other hand fluffs the fur —
   fur ripples, ears back, eyes squint; wet → dry and fluffy, so it follows `bathPet` / `towelDry`), `["trimFur", "@pet", { "tool": "clipper" }]`
   (`"scissors"` by default — long tufts trimmed along the back fall to the floor / table, the other hand steadies it, the coat ends neater).
   A sitting cat / rabbit stands up for both. Scripts: "sấy lông" / "sấy khô", "tỉa lông" / "cắt tỉa" (scissors), "cạo lông" / "tông đơ" (clipper).
   Exam room (đợt 50 A): `["palpate", "@pet", { "part": "belly" | "flank" }]` (both hands, fingers spread, pressing gently; a small flinch, then calm),
   `["useUltrasound", "@pet", "@cart"]` (the pet lies on its side, gel, a probe slid on its belly, a generic scan picture; the person glances at the cart's
   screen — a picture cutout named "cart"; optional; the pet must be on a table), `["lookMicroscope", "@kinh"]` (walks up beside a microscope picture cutout,
   leans in, eye at the eyepiece, turns the knob). The pet turns its tail to the person first. Pet pose `lieOnSide`. Scripts: "sờ bụng", "sờ nắn", "khám bụng",
   "sờ sườn", "siêu âm", "[soi kính hiển vi]", pet "[nằm phơi bụng]".
   Pet shop / till (đợt 50 B): `["takeFromShelf", "@ke_hang", { "item": "foodBag" | "treatBox" | "can", "level": "high" | "middle" | "low" }]` — the shelf is
   a sets-repo picture (`gondola_shelf`, `pet_food_shelf`, `medicine_wall_shelf`) with a "name"; the person walks beside it (stand z 10–160 in front),
   reaches the row, turns the product to read the label and keeps it (no shelf: `["takeFromShelf", { … }]` mimes it). `["scanBarcode", "@khach",
   { "put": "down" | "keep" | "bag" }]` — the cashier takes the product the customer hands over (added for you), a hand-held scanner, red scan line,
   bíp and a price card; `["scanBarcode"]` scans the product already in the other hand. Combo `["shopCheckout", "@khach"]` (scan → QR pay → hand it
   back → wave; the customer needs a put-away phone and a pay stand). Scripts: "[lấy túi hạt trên kệ cao]", "[lấy hàng]", "[quét mã vạch]",
   "thu ngân → khách: quét mã", "→ khách: tính tiền món hàng". Items `foodBag`, `treatBox`, `can` for `holds` too.
   Front desk (đợt 54): `["showScreen", "@khach", { "screen": "record" | "calendar" | "xray" | "sign" }]` (a tablet held up, the index finger on the spot to
   look at), `["signForm", "@le_tan"]` (a pen on a clipboard, the signature drawn), `["printReceipt", "@khach", { "total": "350.000đ" }]` (paper out of a
   printer put on the counter for you, torn off, kept — then `["handOver", "@khach"]`), `["vaccineCard", "@khach", { "next": "15/12" }]` (the booklet
   opened, the finger on the next date, kept for `handOver`). The items are given for you, put away (a receptionist using two or three of them gets one
   `deskKit`). Combo `["checkoutWithInvoice", "@khach"]` (type → print → QR pay → hand the receipt → wave; the customer needs a put-away phone). Scripts:
   "→ khách: cho xem lịch hẹn" / "cho xem màn hình" / "cho xem hồ sơ trên máy", "→ lễ tân: ký tên", "→ khách: in hoá đơn", "→ chủ: cho xem sổ tiêm",
   "→ khách: thanh toán in hoá đơn".
   Procedures (đợt 55): `["drawBlood", "@cho", { "hold": 1.6 }]` (the paw lifted, the needle at the front leg, blood up the syringe), `["oralSyringe",
   "@meo", { "hold": 1.2 }]` (a needle-free syringe at the corner of the mouth, the dose pushed — it licks its lips after), `["spotOn", "@cho"]` (fur parted,
   three drops between the shoulder blades, a wet mark stays), `["putMuzzle", "@cho"]` / `["removeMuzzle", "@cho"]` (a basket muzzle on the snout — it
   stays until taken off; dogs and cats, not rabbits; `"wears": "muzzle"` starts with one), `["rapidTest", "@chu", { "result": "neg" | "pos", "hold": 2 }]`
   (a test kit and a dropper — both hands free or put away —, two sample drops, the wait, the kit raised to the owner: one line C, or C and T; no words on
   it). Combo `["bloodTestVisit", "@cho", "@chu"]` (draw blood → rapid test → explain → nod). Scripts: "→ chó: lấy máu", "→ mèo: bơm thuốc", "→ chó: nhỏ
   gáy" / "nhỏ ve", "→ chó: đeo rọ mõm" / "tháo rọ mõm", "→ chủ: test nhanh" / "test nhanh dương tính", "[test nhanh]", "bác sĩ → chó → chủ: lấy máu làm test"
   (combo).
   Spa and accessories (đợt 56): `["tieBow", "@cho", { "color": "pink" }]` (a ribbon bow set on the head between the ears), `["sprayPerfume", "@cho",
   { "hold": 1.2 }]` (three puffs of mist on the back, the bottle held above it nozzle down — it squints, sneezes, the coat sparkles a moment), `["putOnBandana", "@cho", { "color": "red" }]`
   (a triangle bandana round the neck), `["putOnHarness", "@cho", { "color": "blue" }]` (over the head, strap over the back, clipped under the chest),
   `["dressPet", "@cho", { "color": "yellow" }]` (a little shirt pulled along the back, a paw through the sleeve). Colours: pink, red, blue, yellow,
   green, purple. The items STAY on the pet; `"wears": ["bow", "bandana", "harness", "shirt"]` starts with them. Bandana, harness and shirt are for
   dogs and cats. Combo `["spaFinish", "@cho"]` (blow-dry → bow → perfume → a selfie with the pet, in a medium shot of both; the groomer needs a
   put-away phone). Scripts: "→ chó: thắt nơ" / "thắt nơ tím", "→ chó: xịt thơm", "→ chó: đeo khăn cổ đỏ", "→ chó: đeo yếm", "→ mèo: mặc áo vàng",
   "→ chó: hoàn thiện spa" (combo); cast line "chó (poodle, đeo nơ)" / "khăn cổ" / "đeo yếm" / "mặc áo" / "rọ mõm".
   At home (đợt 57): `["playWand", "@meo", { "hold": 2 }]` (a feather wand danced in front of the pet's face — it bats at it with a front paw),
   `["scoopLitter", { "times": 2 }]` (squat by a litter tray the person draws on the floor, scoop clumps, tip them into a bag), `["pickUpPoop"]` (a bag
   over the hand, grab the poop on the floor, tie the bag). Pets: `["vomit", 2]` (dogs, cats — retches, a puddle on the floor), `["refuseFood", 1.6]`
   (sniffs the bowl, turns away, sits sad), `["useLitter", 1.6]` (cats — a litter tray round its paws, squats, scratches the litter over),
   `["waitAtDoor", 2.4]` (dogs, cats — sits, ears up, a half rise at a sound). Scripts: "→ mèo: chơi cần câu", "[xúc cát]", "[nhặt phân]", "mèo: [nôn]",
   "[bỏ ăn]", "mèo: [đi vệ sinh]", "chó: [chờ ở cửa]".
   Cat mischief (đợt 66, cats only): `["knockOff", 2]` (taps a glass at the edge 1–4 times, then pushes it over — it tips and spills; a cat
   `"on"` a table knocks it off the edge), `["catchMouse", 1.2]` (a toy mouse: crouch, wiggle, pounce, pin it), `["bringGift"]` (carries the
   mouse in its mouth, drops it, sits proud; `["bringGift", 200]` trots 200 units forward first), `["startledJump", 1]` (a cucumber behind it: leaps
   straight up, lands arched, hissing), `["scratchPost", 4]` (rears up at a post, claws down it 2–8 times, shreds fall); combo `catChaos`.
   Scripts: "mèo: [gạt ly]", "[bắt chuột]", "[mang quà]", "[giật mình nhảy dựng]", "[cào trụ]", "[mèo nghịch]".
   Jumping onto furniture (đợt 75, all pets, 3D sets): `["jumpOnto", "sofa"]` (a named box of `set.boxes` — the pet, on the floor in front of it,
   runs up if it is beside the box, crouches and leaps onto the top in an arc; it then counts as `"on"` the box: a `knockOff` there pushes the glass
   off the edge), `"jumpDown"` / `["jumpDown", "left"]` (back to the floor just in front). Too high is refused (cats up to 1.6 × their height,
   dogs 1.0, rabbits 0.8). The turn gets a full shot of the pet and the people. Combo `["tableCat", "sofa"]` (jump up, push a glass off, jump
   down; cats). Scripts: "mèo: [nhảy lên sofa]", "[nhảy lên bàn]", "[nhảy lên ghế]", "[nhảy xuống]". Known limits: a person SITTING on the
   same sofa cannot stroke a pet that jumped up beside them (the chibi arm does not reach its back); on the living-room coffee table a close-up
   of the cat ("knockOff", "loaf") cuts the TV next to it — use the sofa, or give that turn a "view".
   Sitting on the laptop (đợt 76, all pets, 3D sets): `"sitOnLaptop"` / `["sitOnLaptop", 3]` — a pet standing on a box with a `laptop` cutout
   on its top (reception counter; or add one: `{ "kind": "laptop", "x": -90, "z": -900, "y": 110, "facing": "viewer" }` on the living-room
   sofa) walks over, sits right on it on the side the viewer sees (covering the lid / the screen), pats the keys, slow-blinks, and stays sitting.
   Combo `["laptopCat", "counter"]` (jump up, sit on it; cats). Scripts: "mèo: [nhảy lên quầy]", "[ngồi lên laptop]", "[ngồi lên bàn phím]",
   "[chiếm laptop]" — in a text script at the reception counter the first person then stands BEHIND the counter at the laptop (x -300, z -620)
   and the cat on the floor in front of it. The laptop cutout is drawn larger than people (a cat behind its lid shows only its ears), so the cat
   sits in front of the lid rather than on the keyboard behind it.
   A cat on two legs like a person (đợt 67, cats only): `["standUpright"]` rises and STAYS up (a held stance, like `sitDown`) for the steps
   after it; `["walkUpright", 200]` (two-legged walk, −600…600 units, negative backs up), `["pawPoint", 1.2]`, `["crossArms", 1.6]`,
   `["facepalm", 1.4]`, `["pawTalk", 2]` (mouth moving, paw gestures, no words — for real words give the cat a "say", đợt 82); `["dropToFours"]` (or `standUp`, `sitDown`) ends it. The
   gestures rise by themselves and drop back when the cat was on all fours; an ordinary walk drops to all fours and rises again. Scripts:
   "mèo: [đứng hai chân]" (a rabbit's is still `periscope`), "[đi hai chân]", "[chỉ tay]", "[khoanh tay]", "[ôm mặt]", "[khua tay]",
   "[về bốn chân]", combo "[mèo dạy đời]" (`catLecture`).
   Reception (đợt 58): `["scanCustomerQR", "@khach", { "hold": 1 }]` (the customer steps up to the counter and shows a QR code on a phone at the same
   time — `showQR`, a phone put away in the hand towards the receptionist is given for you; red beam, beep, "✓ Check-in"), `["answerDeskPhone", "Phòng
   khám xin nghe ạ.", { "dur": 2, "rings": 2 }]` (a desk phone rings on the counter, the handset to the ear; leave the words out to listen),
   `["takeQueueNumber", { "number": 12 }]` (a ticket kiosk beside the person: press, tear, the number in hand), `["labelMedicine"]` (a label on the
   medicine bag — given put away — it stays; then `["handOverBag", "@khach"]`). Combo `["appointmentReminder", "@khach"]` (the reminder buzzes on the
   customer's phone → QR check-in → the vaccination booklet at the date → nod; the customer `"holds": "phone"`). Scripts: "→ khách: quét mã QR" /
   "quét mã check-in", "→ lễ tân: cho xem mã QR", "[nghe điện thoại bàn]", "[lấy số]" / "[lấy số 12]", "[dán nhãn]", "→ khách: nhắc lịch tiêm".
   Before an operation (đợt 59): `["fillSyringe", { "hold": 1.2 }]` (alone, both hands: a vial held upside down, the needle through its cap, the
   syringe fills, a drop at the tip; things held are put away and taken out again), `["shaveSpot", "@cho", { "hold": 1.4 }]` (the paw lifted, a small
   clipper down the front leg — the shaved patch stays), `["disinfect", "@cho", { "hold": 1.2 }]` (an iodine swab in forceps dabbed there — the mark
   stays), `["oxygenMask", "@cho", { "hold": 2 }]` (a clear mask on the snout, breath fogging it, the pet calm with half-closed eyes; the mask does not
   stay). Combo `["surgeryPrep", "@cho"]` (all four, then a nod). Scripts: "→ chó: cạo lông chân", "→ chó: sát trùng", "→ chó: thở oxy", "[rút thuốc]",
   "→ chó: chuẩn bị mổ". No drug, dose or diagnosis is written anywhere.
   After an operation (đợt 60): `["takePulse", "@cho", { "hold": 2 }]` (two fingers on the pet's side behind the front leg, the other wrist's watch
   raised, counting — no number shown), `["checkGums", "@cho", { "hold": 1.2 }]` (the chin held, a finger lifts the lip — pink gums and teeth show;
   dogs and cats, not rabbits), `["coverBlanket", "@cho"]` (a folded blue blanket laid on the scruff and drawn down the back — it stays on the pet).
   Combo `["recoveryCare", "@cho"]` (all three, then a nod). Scripts: "→ chó: bắt mạch", "→ chó: xem lợi", "→ chó: đắp chăn", "→ chó: chăm sóc hồi sức".
   Inpatient ward (đợt 61): `["hangDrip", "@cho"]` (an IV stand behind the pet's shoulders, the bag hung on its hook, the line run down and taped to
   the front leg — stand, bag and line stay), `["bottleFeed", "@cho", { "hold": 2 }]` (the chin held, a small milk bottle's teat in its mouth; it sucks
   with half-closed eyes, the milk goes down), `["testMilk", { "hold": 1 }]` (alone, both hands: the bottle shaken, a drop of milk on the inside of the
   other wrist, a nod). Combo `["wardRound", "@cho"]` (test the milk, feed, hang the drip, nod). Scripts: "→ chó: truyền dịch", "→ chó: cho bú bình",
   "[thử sữa]", "→ chó: chăm sóc nội trú". The IV bag has no words; no drug or dose anywhere.
   Follow-up visit (đợt 71): `["cleanWound", "@cho", { "hold": 1.5 }]` (a red wound with dirt on the pet's side, near the shoulder; a white gauze pad
   dabs it for `hold` s, 0.8–4 — the dirt goes, the pad browns; the wound fades when done), `["removeStitches", "@cho", { "stitches": 3 }]` (a healed
   cut with 2–5 blue stitches on the side; small scissors snip them out one by one), `["dentalScale", "@cho", { "strokes": 3 }]` (the chin held up, the
   lip lifts — yellow tartar on the teeth; a scaler scrapes 2–6 times until they are white; dogs and cats, not rabbits). The far hand stays down
   while working so the pet's face is not covered. Combo `["followUpVisit", "@cho"]` (clean the wound, snip the stitches, nod). Scripts:
   "→ chó: rửa vết thương", "→ chó: cắt chỉ", "→ chó: cạo vôi răng", "→ chó: tái khám vết mổ".
   Physiotherapy (đợt 73): `["flexLeg", "@cho", { "reps": 3 }]` (the far hand under the front paw lifts it, the near hand at the elbow; the leg is
   stretched out, then bent back, 2–6 times), `["massagePet", "@cho", { "hold": 2 }]` (the near hand rubs small circles on the scruff for 1–6 s; the pet
   half closes its eyes, little purple curls by its head), `["laserTherapy", "@cho", { "hold": 2 }]` (a laser pen held just over the pet's side, a
   glowing red spot on the fur, the pen circling slowly for 1–6 s; nothing is touched). Dogs, cats, rabbits. Combo `["rehabSession", "@cho"]`
   (massage, flex the leg, laser, nod). Scripts: "→ chó: gập duỗi chân", "→ mèo: xoa bóp", "→ chó: chiếu laser", "→ chó: vật lý trị liệu".
   X-ray (đợt 77): `["xrayPosition", "@cho", { "hold": 2.4 }]` — the pet must be ON A TABLE; it lies on its side with its legs stretched, the
   person holds its front paw with one hand and its hind paw with the other for 1.5–6 s, a short blue-white flash on the pet half way (the
   picture), then lets it up. Dogs, cats, rabbits. Combo `["xrayVisit", "@cho"]` (position, nod). Point at the film with a separate
   `["showXray", "@film"]` (place the viewer near where the person stands AFTER positioning — right by the pet's head). Scripts:
   "→ chó: đặt tư thế chụp", "→ chó: chụp x-quang".
   Lap jump (đợt 74): `["carry", "@meo", { "jump": true }]` — the person must be SITTING (on the sofa, a chair, or `sitOnFloor`; standing is
   refused): they pat their thigh twice, open the arms, and the pet leaps up in an arc into the lap and is cuddled; a later `"putDown"` makes it
   hop back down. Small pets only, like any carry. Combo `["lapCat", "@meo"]` (jump up, a smitten face, hop down). Scripts: "bà → mèo: gọi lên
   đùi" / "vỗ đùi gọi" — script.py then puts the pet on the floor in the sitter's plane so it only walks a step before jumping; "bà: [thả
   xuống]" (or "[đặt xuống]", "[cho xuống]") is `putDown`.
   Daily life at home (đợt 68, people, alone — each draws its own things and clears them after): `["eatWithChopsticks", { "bites": 3 }]` (a rice
   bowl under the chin, chopsticks carry rice to the mouth, chewing; 1–6), `["cook", { "times": 3 }]` (a mini gas stove on a small table, the other
   hand on the pan, the spatula stirs, the food jumps, a taste; 1–6), `["sweepFloor", { "strokes": 4 }]` (bent over a long broom in both hands, a pile
   of dirt pushed along; 2–8), `["fanSelf", { "hold": 2 }]` (a woven fan by the cheek, the other hand at the collar; 1–8 s, also seated),
   `["waterPlants", { "hold": 2 }]` (a watering can tipped over a potted plant, water falls, the leaves perk up; 1–6 s), `["hangLaundry", { "items": 2 }]`
   (a washing line on two poles, a basket; each shirt picked up, shaken and hung — they stay on the line till the end; 1–4). Combo
   `["familyMeal", "@meo"]` (eat, a treat for the pet, one more bite). Scripts: "[ăn cơm]", "[nấu ăn]", "[quét nhà]", "[quạt]", "[tưới cây]",
   "[phơi đồ]", "→ mèo: bữa cơm gia đình".
   **Yard chores** (đợt 79, people, alone — the things are drawn for you): `["scoopWater", { "sips": 2 }]` (a clay water jar in front, a
   coconut-shell ladle: squat, scoop, stand, drink; 1–4), `["scatterGrain", { "throws": 3 }]` (a flat basket of grain at the belly, handfuls flung
   out land on the floor, two chicks run in and peck; 2–6), `["carryYoke", { "hold": 2 }]` (a shoulder pole across the shoulder, a bucket of water
   hanging at each end, bouncing in step; 1–6 s). Combo `"yardChores"` (grain, pole, a drink). Scripts: "[múc nước]", "[rải thóc]", "[gánh nước]",
   "[việc nhà quê]".
   The camera keeps the things these chores draw (stove, plant, washing line, jar, chicks, buckets) in the frame — a `"view": "medium"` on such a
   turn widens to take them in, and the automatic camera cuts to a full shot of the person for it (đợt 80).
   Comic reactions (đợt 69). People, alone: `["sigh", { "hold": 1 }]` (a breath in, a long sigh out — shoulders sag, a puff of breath from the mouth;
   0.5–3 s), `["sneeze", { "times": 1 }]` ("ah… CHOO!", a spray of droplets; 1–3), `["stompFeet", { "stomps": 4 }]` (red-faced, fists down, stamping,
   steam off the head; 2–8) and `["faint", { "hold": 1.5 }]` (a hand to the chest, down onto the floor, stars circling; 0.5–4 s, then back up) — the
   last two from standing. Cats and dogs: `["stare", 2]` (wide eyes, big pupils, still but for the tail tip; 1–6 s) and `["turnAway", 2]` (sits with its
   back turned, chin up, eyes shut, one glance back; 1–6 s). Combos `"tantrum"` (stomp, sigh, faint) and `"sulk"` (stare, then turn away). Scripts:
   "[thở dài]", "[hắt xì]", "[dậm chân]", "[ngất xỉu]", "mèo: [lườm]", "mèo: [dỗi]", "[ăn vạ]", "mèo: [dỗi hờn]" (combos without a target need the
   brackets). A rabbit's "giậm chân" stays its own `thump`.
   Comic faces (đợt 72). Four more moods for a person (a turn's `"mood"`, or `["express", "smug", 1.4]`): `smug` (eyes half shut, one brow up, chin
   up, arms folded, a sparkle by the eye), `scared` (wide eyes, mouth open, fists under the chin, trembling, blue lines on the forehead and a sweat
   drop), `disgusted` (a grimace, leaning away with a hand up, the lower face tinted green, a wavy mouth), `smitten` (a big blushing smile, hands
   clasped under the chin, swaying, heart eyes and little hearts floating up). With `"say"` the mark stays on through the line. A person's
   `["cough", { "times": 3 }]` (a fist up by the chest — chibi arms don't reach the mouth —, the head jerks forward, eyes shut, a puff from the mouth;
   1–5); a pet's `cough` is unchanged. Combos `"fallInLove"` (smitten, then a finger heart) and `"bitterMedicine"` (cough, disgusted, a shake).
   Scripts: "bé (tự đắc): …", "mẹ (mê mẩn): …", "(sợ)", "[ghê tởm]", "[ho]", "[say nắng]", "[thuốc đắng]". A mood-only turn right after someone
   else's short turn can start before the camera cuts to the person (a shot lasts at least 2.5 s) — give it a line, or put it after a longer turn.
   Dog tricks (đợt 70, dogs only): `["playDead", 2]` ("bang!" — on its back, legs stiff in the air, tongue out, eyes shut, one peek; 1–5 s, then up
   wagging), `["balanceTreat", 2]` (sits with a biscuit on its nose, cross-eyed and still; 1–5 s, then flips it up and catches it), `["dashAround", 2]`
   (the zoomies — races away and back, 1–4 runs, ends on the same spot facing the same way; shown in a full shot), `["stealFood", 2]` (a drumstick on a
   plate, snatched and gulped in 1–4 bites, then the guilty look by the empty plate), `["walkOnHindLegs", 120]` (−400…400 units on the hind legs, front
   paws paddling, then down on all fours). Combo `"dogTricks"` (treat, hind legs, play dead). Scripts: "chó: [giả chết]", "chó: [giữ bánh trên mũi]",
   "chó: [chạy điên]", "chó: [ăn vụng]", "chó: [đi hai chân]" (a cat's "[đi hai chân]" stays `walkUpright`), "chó: [chó làm xiếc]". The older combo
   `"zoomies"` ("chó tăng động": chase the tail, jump, pant) is unchanged.
   Two people together: `["highFive", "@boy"]`, `["hug", "@owner"]`, `["patShoulder", "@owner"]` (comfort), `["whisper", "@nurse"]`,
   `["handOverBag", "@owner"]` (with `"holds": "bag"` — a medicine bag held out in both hands; the owner gets a put-away bag to take it).
   Cashier / café (đợt 39 A): `["payByQR"]` / `["payByCard"]` (phone / bank card to a pay stand on the counter — added for you on the `reception` / `pharmacy` presets),
   `["giveChange", "@customer"]` (counts notes, hands them over), `["stampCard"]` / `["stampCard", "@customer"]`, `["pourDrink"]`, `["wipeCounter", 2]`.
   The other person's part is added at the same time and the two step to the right distance; an adult kneels or crouches to a child.
   Script words: "đập tay", "ôm", "vỗ vai" / "an ủi", "thì thầm" / "nói nhỏ", "đưa túi thuốc" / "đưa thuốc".
   **First-person phone shot (đợt 51):** `"view": { "phone": { "from": "PHÒNG KHÁM THÚ Y MẪU", "messages": ["Nhắc lịch: …"], "chip": "Xác nhận" } }` on the
   turn of a person who holds a phone (put away is fine) cuts to their eyes for that turn and back after: the camera at eye height looking into
   the room (darkened a little), the person hidden, their own hand (flat, their skin and sleeve) holding a phone in the lower middle — lock screen,
   the notification slides in with a buzz, the thumb taps it, it opens into a chat (bubbles one by one, "typing…", the quick reply chip, the reply).
   Keys: `screen` (`lock` / `home` / `chat`), `time`, `date`, `app`, `avatar`, `reply`, `hand` (`left`), `size`, `top`, `x`, `dim`, `labels`, `steps`
   (own flow — `references/actions.md` → `phoneView`), `avoid` ([y0, y1] px: the video's own subtitle band — the screen must clear it and the scene's
   captions, or the build stops; portrait default: centred at 43 % of the height, moved just below the scene's own captions if they overlap), `yaw`, `pitch`, `ahead`, `lens`, `near`. The turn gets `["readPhone", <flow length>]` unless it has a "do"; a "say"
   is spoken over it. On a `together` entry (a narrator over the shot) name the person with `"holder"`. Pair with the third-person phone actions
   before / after: `["notify", "Tin nhắn mới", 1]`, `["readPhone", 1]` (new: reads a phone held at the chest, its back to us). No real app logos — a
   generic message app; fake data only. Scripts: "[xem điện thoại]", "[mở tin nhắn: PHÒNG KHÁM THÚ Y MẪU | Nhắc lịch: … | nút: Xác nhận | trả lời: Dạ]".
   `scene.py` warns when a view leaves someone half out of the frame — frame them in or leave them out.
   Light: `"set": { "light": "night", "lamps": [ … ] }` (`day`, `evening`, `night`), `"window": true` on a
   back-wall panel, `"lamp": "on"` on a turn — lamps glow (and flicker when switched on), light the room and the
   characters, cast shadows; windows light the characters too (backlight, sunlight patch, passing clouds); a
   `"tv"` cutout flickers in the evening / at night; furniture casts long shadows; a lens layer grades the
   frame (`"grain": false` in `"set"` drops the film grain — about 20 % faster to render, for drafts). `"sky": "night"` on a turn darkens the scene gradually; `"power": "off"` / `"on"` is a power cut;
   `["shine", "@cat"]` shines a flashlight that lights the room in a power cut (all of the light, with pictures and
   ready-to-run scripts: `references/lighting.md`, `examples/lighting/`). Long shadows climb the walls
   they reach; a lit floor reflects its colour onto legs and bellies.
   Easiest: `"camera": "auto"` at the top — the camera chooses every shot (speaker with listener, close on
   a pet's expression — big enough to read, no furniture cut at the edge —
   a full shot when someone picks something up from the floor, never cutting faster than every 2.5 s). Or per turn: `"view": "close"` (a close shot of that turn's character, then back) or `{ "on": ["vet", "dog"],
   "size": "medium" }` — worked out for you; add `"pair": true` for a two-shot of an action between them (measured across the turn, no
   lamp or furniture pulled in — a pet licking a person's hand in a vertical frame gets `{ "on": [pet, person], "size": "full", "pair": true }` for you, đợt 156).
   `"mark": "?"` puts a comic mark over a head; `"sounds": { "bark":
   "bark.wav" }` plays a sound each time an action plays.
   **Look at the moves first.** Before you write the script, see what each action looks like on the
   characters you cast: `sh tools/actions.sh <id> [--turned]` saves a review sheet (one row per
   action, six moments through it, run through `sequence()` exactly as the scene will — or browse them all
   at `/tools/actions.html` under `python3 tools/serve.py`), and
   `python3 tools/reel.py <id> [--turned] [--render | --clips]` builds a reel in which the
   character performs every action with its name on screen (and, with `--clips`, one mp4 per
   action). Both read `tools/action-catalog.json`; add an entry there for a new action. What the scene
   builder knows about an action (reach target, pair part, timings, gaps, moments.json questions) is in ONE
   file, `tools/scenelib/actions.py`; `tools/scene.py` is the CLI over the phases in `tools/scenelib/`.
2. **Build it.** `python3 tools/scene.py scene.json` → `<id>/index.html` next to the scene
   file, with the bundle, cues and audio beside it. Read its notes (lines starting `!`).
3. **Preview and look.** `sh tools/peek.sh <id>/index.html` prints every step's timing and
   every warning, and saves a contact sheet (`peek.png` next to the composition) — open it. Fix warnings; they say what to change.
   For details use bigger frames (`PEEK_WIDTH=960 PEEK_COLS=2 … 4,9`); for lip-sync use
   `--mouth=N` (a dense strip of mouth close-ups of the Nth spoken line).
   Lighting of a 3D scene: `python3 tools/light_audit.py <id> -o audit/` captures the moments that matter for
   the light (`moments.json`: power cut, sky turning, flashlight…) and writes yes / no questions in
   `audit/prompt.txt` — answer them from the frames (or hand both to a reviewer), then `--score answers.json`.
   The same moments carry the acting (hands reaching the pet or the other person, feet on the floor), and
   `python3 tools/acting_check.py <id>` measures it without anyone looking: palm-to-target distance and
   feet-to-floor offset as a share of the character's height, a carried pet held against the body, a seated person's
   seat on the sofa / bench, a pet put down next to the feet of whoever put it down, no furniture cut by the frame edge
   at any moment, a touched pet in view (≥ 70 %, head ≥ 60 %, measured from the pixels) with the touching hand in view
   (≥ 70 %) and on it, a seated person leaning no more than 25° to reach it, every automatic medium shot narrower than 85 % of the
   full shot, exit code 1 when a hand misses or a foot floats. `python3 tools/light_side.py <id>` measures
   from the pixels whether the half of each character facing the main light is brighter than the other half.
4. **Change what the scene file cannot say** by editing `index.html` — it is plain,
   commented HTML. Finish with the scene file first: after a hand edit the tool will not
   overwrite `index.html` (`--force` would discard your edit); if your edit moved the timing,
   run `python3 tools/scene.py --retime <id>/index.html` to fix the audio clips.
5. **Validate and render** with HyperFrames (`hyperframes lint`, `check`, `render`) —
   `references/hyperframes.md` → Validate and render.

**Writing a composition by hand** uses the same API the tool emits — setup, rules and
recipes are in [references/hyperframes.md](references/hyperframes.md); complete examples in
`examples/hyperframes/`, `conversation/`, `voiceover/`. Four rules that are easy to get wrong:

- **Classic `<script>`, synchronous, no fetch.** Load `dist/character.slim.js`, not the ES modules.
- **Seed first:** `VGCharacter.seed(n)` before any timeline, or two renders differ.
- **One `sequence()` (or `conversation()`) per character, never one `tl.add()` per action.**
- **Give a host a height, not a width.** Arms reach about 0.45 × height to each side.

### Where things are

| To… | Use | Details |
|---|---|---|
| chain one character's actions | `VGCharacter.sequence(rig, steps)` | `references/actions.md` |
| play a ready-made short scene (check-up, vaccination, greeting, sending a pet home, a bath, fetch, coming home to a pet, a party, a nap on the floor with a pet, rushing to a pet, tidying a toy away, a sleepy pet, a scared pet hiding) | a combo step: `['fullCheckup', pet]` | `references/actions.md` → Combos |
| have characters take turns | `VGCharacter.conversation(turns, { camera })` | `hyperframes.md` → Staging recipes |
| speak without audio / with audio | `['explain', text, dur]` / `['speakCues', cues]` + `tools/cues.py voice.wav --js` | `hyperframes.md` → Voice-over |
| set the tone of a line | `{ mood }` on the speaking step | `actions.md` → Tone of voice |
| show the words | `VGCharacter.captions(talk, element)` | `hyperframes.md` → Staging recipes |
| cut or push the camera | `VGCharacter.shot(scene, subject, 'face' \| 'chest' \| 'full' \| 'wide')` | `hyperframes.md` → Camera shots |
| keep someone seated or turned | `sitDown`, `standUp`, `['face', otherRig]`; `rig.state.seat = 1` to start seated | `actions.md` → Stance |
| add a chair, table, counter | `VGCharacter.createProp(host, kind, { for: rig })` | `actions.md` → Scene props |
| know every action and its length | — | `references/actions.md` |

## Pitfalls

The library throws on a duplicate id, an invalid config, non-hex colours and malformed
definition keys. These still go wrong without an error:

- **Missing required ids.** `hair` must contain `<g id="${p}-hair-front">`; `eye` must
  contain `<g id="${p}-eye-${side}">` wrapping `<g id="${p}-pupil-${side}">`; `accessories`
  must wrap everything in `<g id="${p}-accessories">`; `shoes` must have
  `id="${p}-shoe-${side}"`. `tools/check.sh` reports missing ones. (`kit.hair` and
  `kit.outfits` already satisfy this.)
- **Hats go in `hat`, not `hair`** — otherwise a dark wedge is painted across the hat when
  the head turns.
- **You inherit more than you see.** A base may carry a hat, glasses or a stethoscope:
  `references/slots.md` lists what each base sets and how to remove it.
- **Things draped over the shoulders go in `shoulderAccessories` as well as `accessories`**,
  or the sleeves cover them.
- **Always spread the base palette:** `colors: { ...base.colors, top: '#…' }`.
- **Long sleeves need `longSleeves: true`**, or the forearm is skin-coloured.
- **A bald head needs `backHair: 'low'` or `'none'`.**
- **`L` / `R` are screen sides**, not the character's own left and right.
- **A stale bundle.** Compositions load a copy of `dist/character.slim.js`. After changing a
  character, rebuild (`tools/check.sh` does) and re-copy it — or re-run `tools/scene.py`.
- **Do not overlap two actions on one character.** They tween the same joints.

## Files

```
SKILL.md        this file
references/     slots.md (definition keys, kit) · actions.md (actions, stance, props, API) ·
                hyperframes.md (scene files, composing, voice, camera, validate)
characters/     _template.js · samples · index.js (registry)
configs/        tuned numbers written by the studio, baked into dist/
dist/           character.slim.js (use this) · character.iife.js (same, commented) — generated
runtime/        the library sources (ES modules)
studio/         visual editor (Vietnamese UI)
examples/       hyperframes/ · conversation/ · voiceover/ · scene/ · scene-vertical/ · scene-presenter/ · scene-interact/
tools/          check.sh (everything, must PASS) · actions.html / actions.sh (every character, every action) · describe.sh · gallery.sh ·
                scene.py (scene file → composition; --retime) · cues.py (mouth cues from audio) ·
                peek.sh (preview; --mouth) · lint-examples.sh (hyperframes lint / check; needs Node) ·
                build.py · serve.py · chrome_run.py
```

Requirements: Python 3; Chrome or Chromium for the tools that render (`CHROME=` if it is not
in a standard place); network access to load GSAP from the CDN. Node only for HyperFrames
itself and `lint-examples.sh`; `ffmpeg` only for non-WAV audio.
