// COMBO — CẢNH NHỎ DỰNG SẴN (đợt 37): một tên gọi cho cả một chuỗi động tác đã có.
//
//   sequence(vet, [['fullCheckup', dog]])          → listen, examine tai, examine răng, takeTemp, readChart
//   conversation(combo(vet, 'fullCheckup', dog))   → như trên, và con chó há miệng đúng lúc soi răng
//   scene.json: { "who": "vet", "do": [["fullCheckup", "@cho"]] }   → mỗi bước một lượt (máy quay, con vật đáp lại…)
//
// Mỗi combo: `params` (tên tham số theo thứ tự), `steps` (bước như trong `sequence()`, "$tên" là chỗ của tham số) và
// `vi` (cách nói trong kịch bản chữ, tools/script.py). "$self" (đợt 50 B) là chính nhân vật làm combo — để phần "with" của người kia nhắm vào nó. Một bước có thể là { "step": [...], "with": { "$pet": [ bước… ] } }:
// nhân vật kia diễn CÙNG LÚC (con vật há miệng khi soi răng). `sequence()` chỉ dựng phần của chính nhân vật; `combo()`,
// tools/scene.py và tools/script.py dựng cả phần kia. Tham số không truyền: bước bỏ nó và các đối số sau nó.
//
// Khối giữa hai dòng BEGIN / END là JSON thuần — tools/scene.py và tools/script.py đọc thẳng nó (một bảng cho cả ba nơi).
// BEGIN COMBOS
export const COMBOS = {
  "greetCustomer": {
    "params": [],
    "about": "welcome someone: wave, bow, then a hand on the chest — \"welcome, I am…\"",
    "steps": ["wave", "bow", "introduce"],
    "vi": ["chào khách", "đón khách", "chào đón"]
  },
  "fullCheckup": {
    "params": ["pet"],
    "about": "a whole check-up: stethoscope, ears, teeth (the pet opens its mouth), temperature, then read the chart and nod",
    "steps": [
      ["listen", "$pet"],
      ["examine", "$pet", "ears"],
      { "step": ["examine", "$pet", "teeth"], "with": { "$pet": [["openMouth", 2.2]] } },
      ["takeTemp", "$pet"],
      "readChart"
    ],
    "vi": ["khám tổng quát", "khám tổng thể", "khám toàn diện", "khám sức khoẻ", "khám sức khỏe"]
  },
  "vaccinationVisit": {
    "params": ["pet", "scale"],
    "about": "a vaccination: weigh the pet, inject (held syringe), put the syringe away, give a treat, thumbs up",
    "steps": [
      ["weigh", "$pet", "$scale"],
      ["inject", "$pet"],
      "hideItem",
      ["giveTreat", "$pet"],
      "thumbsUp"
    ],
    "vi": ["tiêm phòng", "tiêm ngừa", "chích ngừa", "tiêm vắc-xin", "tiêm vaccine"]
  },
  "goodNews": {
    "params": [],
    "about": "hearing good news: a relieved breath, thumbs up, a cheer",
    "steps": ["relief", "thumbsUp", "cheer"],
    "vi": ["tin vui", "báo tin vui", "mừng rỡ", "mừng quá"]
  },
  "badNews": {
    "params": [],
    "about": "giving or hearing bad news: worried hands, a sad face, a slow nod",
    "steps": ["worry", ["express", "sad", 1.4], "nod"],
    "vi": ["tin buồn", "báo tin buồn", "buồn bã"]
  },
  "waitingImpatient": {
    "params": [],
    "about": "waiting too long: check the watch, look around, fold the arms",
    "steps": ["checkWatch", "lookAround", ["crossArms", 1.6]],
    "vi": ["sốt ruột", "sốt ruột chờ", "chờ lâu", "đợi lâu", "nóng ruột"]
  },
  "dischargePet": {
    "params": ["pet", "owner"],
    "about": "send a pet home: pick it up, hand it to the owner, count off three instructions, wave goodbye",
    "steps": [
      ["carry", "$pet"],
      ["handOverPet", "$owner"],
      ["countFingers", 3],
      "wave"
    ],
    "vi": ["trả thú", "trả về", "giao thú", "xuất viện", "trả bé về"]
  },
  "bathTime": {
    "params": ["pet"],
    "about": "bath time: bath the pet standing in its tub (shower, lather, rinse — it shakes off), towel it dry, thumbs up (the tub needs to stand raised — on a table; a stroke at the end would hide the pet's head behind the person)",
    "steps": [
      ["bathPet", "$pet"],
      ["towelDry", "$pet"],
      "thumbsUp"
    ],
    "vi": ["tắm cho thú", "tắm cho bé cưng", "tắm rửa cho thú"]
  },
  "floorCuddle": {
    "params": ["pet"],
    "about": "a cuddle on the floor: sit down cross-legged, stroke the pet (it comes over), take it onto the lap",
    "steps": [
      "sitOnFloor",
      ["stroke", "$pet"],
      ["carry", "$pet"]
    ],
    "vi": ["ngồi bệt ôm thú", "ôm thú vào lòng", "ngồi ôm thú"]
  },
  "napWithPet": {
    "params": ["pet"],
    "about": "a nap with the pet: lie down on the sofa and fall asleep while the pet lies down and sleeps beside",
    "steps": [
      { "step": ["lieDown", "sofa", { "sleep": true }], "with": { "$pet": [["sleep", 3]] } }
    ],
    "vi": ["ngủ trưa cùng thú", "nằm nghỉ cùng thú", "ngủ cùng thú"]
  },
  "welcomeHome": {
    "params": ["pet"],
    "about": "coming home: wave, kneel while the pet rears up to greet, stroke it while it wags",
    "steps": [
      "wave",
      { "step": "kneel", "with": { "$pet": [["greet", 1.4]] } },
      { "step": ["stroke", "$pet"], "with": { "$pet": ["wagTail"] } }
    ],
    "vi": ["về nhà", "chào thú khi về nhà", "đi làm về"]
  },
  "playFetch": {
    "params": ["pet"],
    "about": "play fetch: throw a ball the way the dog faces (left or right) while it runs after it and brings it back, stroke it, thumbs up",
    "steps": [
      { "step": ["throwBall", "$pet"], "with": { "$pet": [["fetch", 260]] } },
      ["stroke", "$pet"],
      "thumbsUp"
    ],
    "vi": ["chơi ném bóng", "chơi đón bóng", "ném bóng cho chó"]
  },
  "danceWithKid": {
    "params": ["kid"],
    "about": "dance with a child: both turn to the viewer and dance at the same time, settle a moment, then a high five",
    "steps": [
      { "step": ["face", "front"], "with": { "$kid": [["face", "front"]] } },
      { "step": ["dance", "happy", 2], "with": { "$kid": [["dance", "happy", 2]] } },
      ["idle", 0.6],
      ["highFive", "$kid"]
    ],
    "vi": ["nhảy cùng bé", "quẩy cùng bé", "nhảy múa cùng bé"]
  },
  "tidyToys": {
    "params": [],
    "about": "tidy up the toys: pick a toy up from the floor, put it away (whichever hand took it), nod",
    "steps": ["pickUp", ["hideItem", "both"], "nod"],
    "vi": ["dọn đồ chơi", "cất đồ chơi", "dọn dẹp đồ chơi"]
  },
  "groomingSession": {
    "params": ["pet"],
    "about": "a grooming session: trim the nails, put eye drops in, clean the ear, then a thumbs up (a final stroke leaves the pet half hidden behind the person when it stands on the exam table)",
    "steps": [
      ["clipNails", "$pet"],
      ["eyeDrops", "$pet"],
      ["cleanEars", "$pet"],
      "thumbsUp"
    ],
    "vi": ["chăm sóc tổng hợp", "spa thú cưng", "làm đẹp cho thú"]
  },
  "prepForExam": {
    "params": [],
    "about": "get ready to examine: wash the hands, put on gloves (they stay on afterwards)",
    "steps": [["washHands", 2], "putOnGloves"],
    "vi": ["chuẩn bị khám", "rửa tay đeo găng", "rửa tay mang găng"]
  },
  "assistedVaccination": {
    "params": ["pet", "nurse"],
    "about": "a vaccination with a helper: wash hands, gloves on, inject while the nurse holds the pet (restrain at the same time), gloves off, a treat",
    "steps": [
      ["washHands", 2],
      "putOnGloves",
      { "step": ["inject", "$pet"], "with": { "$nurse": [["restrain", "$pet"]] } },
      "takeOffGloves",
      ["giveTreat", "$pet"]
    ],
    "vi": ["tiêm có người giữ", "tiêm có phụ tá giữ", "tiêm có y tá giữ"]
  },
  "checkoutCounter": {
    "params": ["customer"],
    "about": "the cashier's side of paying: the customer scans the QR code while the cashier waits, change is handed back, the loyalty card is stamped, a wave",
    "steps": [
      { "step": ["idle", 2.6], "with": { "$customer": [["payByQR"]] } },
      ["giveChange", "$customer"],
      "stampCard",
      "wave"
    ],
    "vi": ["thanh toán tại quầy", "tính tiền tại quầy", "thu ngân tính tiền"]
  },
  "farewellOwner": {
    "params": ["owner"],
    "about": "see an owner off: hand over the medicine bag, a pat on the shoulder, a wave",
    "steps": [
      ["handOverBag", "$owner"],
      ["patShoulder", "$owner"],
      "wave"
    ],
    "vi": ["tiễn khách", "dặn dò ra về", "tiễn chủ về"]
  },
  "celebrateWithKid": {
    "params": ["kid"],
    "about": "celebrate with a child: a high five, a cheer, a thumbs up",
    "steps": [
      ["highFive", "$kid"],
      "cheer",
      "thumbsUp"
    ],
    "vi": ["ăn mừng cùng bé", "ăn mừng với bé", "mừng với bé"]
  },
  "happyDog": {
    "params": [],
    "about": "a happy dog: a play bow, a wag, then trots off with a toy and drops it",
    "steps": [["playBow", 1.2], "wagTail", ["carryToy", 120]],
    "vi": ["chó vui", "chó vui vẻ", "chó rủ chơi"]
  },
  "cozyCat": {
    "params": [],
    "about": "a relaxed cat: washes its face, settles into a loaf, slow-blinks",
    "steps": [["groomFace", 3], ["loaf", 2], ["slowBlink", 1]],
    "vi": ["mèo thư giãn", "mèo thảnh thơi", "mèo lim dim"]
  },
  "catChaos": {
    "params": [],
    "about": "a naughty cat: catches the toy mouse, brings it as a gift, then pushes a cup off — looking straight at you (đợt 66)",
    "steps": [["catchMouse", 1], "bringGift", ["knockOff", 2]],
    "vi": ["mèo nghịch", "mèo quậy", "mèo phá phách", "mèo phá"]
  },
  "catLecture": {
    "params": [],
    "about": "a cat that stands up like a person and lectures you: talks with its paws, points at you, then folds its arms (đợt 67)",
    "steps": ["standUpright", ["pawTalk", 2], ["pawPoint", 1.2], ["crossArms", 1.6], "dropToFours"],
    "vi": ["mèo dạy đời", "mèo giảng bài", "mèo lên lớp", "mèo ra vẻ"]
  },
  "familyMeal": {
    "params": ["pet"],
    "about": "a family meal at home: eating rice with chopsticks while the pet waits nearby, a treat for it, one more bite (đợt 68)",
    "steps": [
      ["eatWithChopsticks", { "bites": 2 }],
      ["giveTreat", "$pet"],
      ["eatWithChopsticks", { "bites": 1 }]
    ],
    "vi": ["bữa cơm gia đình", "ăn cơm cùng mèo", "ăn cơm cùng thú", "bữa cơm nhà"]
  },
  "tantrum": {
    "params": [],
    "about": "a comic tantrum: stamp the feet with steam off the head, a long sigh, then faint onto the floor with stars circling (đợt 69)",
    "steps": [["stompFeet", { "stomps": 4 }], ["sigh", { "hold": 0.6 }], ["faint", { "hold": 1.2 }]],
    "vi": ["ăn vạ", "làm mình làm mẩy", "diễn sâu", "làm loạn"]
  },
  "sulk": {
    "params": [],
    "about": "a pet in a huff: a long judging stare, then it turns its back and sulks (đợt 69; cats and dogs)",
    "steps": [["stare", 1.6], ["turnAway", 2]],
    "vi": ["dỗi hờn", "giận lẫy", "mèo dỗi", "chó dỗi", "lườm rồi dỗi"]
  },
  "fallInLove": {
    "params": [],
    "about": "love at first sight: heart eyes and a blushing smile, hands clasped and swaying, then a finger heart (đợt 72)",
    "steps": [["express", "smitten", 1.8], "fingerHeart"],
    "vi": ["say nắng", "tiếng sét ái tình", "trúng tiếng sét ái tình", "tim đập thình thịch"]
  },
  "bitterMedicine": {
    "params": [],
    "about": "a spoonful of bitter medicine: a cough, a disgusted grimace with the face going green, then a shudder of a shake (đợt 72)",
    "steps": [["cough", { "times": 2 }], ["express", "disgusted", 1.4], "shake"],
    "vi": ["thuốc đắng", "uống thuốc đắng", "nhăn mặt vì thuốc đắng"]
  },
  "dogTricks": {
    "params": [],
    "about": "a dog showing off its tricks: a biscuit balanced on the nose and caught, walking on the hind legs, then playing dead (đợt 70; dogs)",
    "steps": [["balanceTreat", 1.5], ["walkOnHindLegs", 90], ["playDead", 1.5]],
    "vi": ["chó làm xiếc", "chó biểu diễn", "chó làm trò", "khoe tài", "chó diễn xiếc"]
  },
  "happyBunny": {
    "params": [],
    "about": "a happy rabbit: a binky leap, stands up to look around, twitches its nose",
    "steps": [["binky", 2], ["periscope", 1.6], ["noseTwitch", 1.6]],
    "vi": ["thỏ vui", "thỏ vui vẻ", "thỏ tung tăng"]
  },
  "dispenseMedicine": {
    "params": ["customer"],
    "about": "the pharmacist hands out medicine: reads the prescription (held clipboard), counts off the doses, hands the medicine bag over, waves",
    "steps": [
      "readChart",
      ["countFingers", 3],
      ["handOverBag", "$customer"],
      "wave"
    ],
    "vi": ["phát thuốc", "giao thuốc", "bán thuốc"]
  },
  "newPatientCheckIn": {
    "params": ["pet", "owner"],
    "about": "check in a new patient: wave (the owner waves back at the same time), a bow, scan the pet's microchip, read the new record (held clipboard)",
    "steps": [
      { "step": "wave", "with": { "$owner": ["wave"] } },
      "bow",
      ["scanChip", "$pet"],
      "readChart"
    ],
    "vi": ["tiếp nhận thú mới", "đăng ký khám", "nhận bệnh mới"]
  },
  "dentalCare": {
    "params": ["pet"],
    "about": "dental care: look at the teeth (the pet opens its mouth at the same time), brush them, thumbs up (no treat: after brushing, and a treat walk back to the front would hide the pet)",
    "steps": [
      { "step": ["examine", "$pet", "teeth"], "with": { "$pet": [["openMouth", 2.2]] } },
      ["brushTeeth", "$pet"],
      "thumbsUp"
    ],
    "vi": ["chăm sóc răng", "vệ sinh răng", "chăm sóc răng miệng"]
  },
  "comfortOwner": {
    "params": ["owner"],
    "about": "comfort a worried owner: a sad, sympathetic face (the owner wipes tears at the same time), a pat on the shoulder, a hug",
    "steps": [
      { "step": ["express", "sad", 1.6], "with": { "$owner": ["wipeTears"] } },
      ["patShoulder", "$owner"],
      ["hug", "$owner"]
    ],
    "vi": ["an ủi chủ", "động viên chủ nuôi", "động viên chủ"]
  },
  "fullSpa": {
    "params": ["pet"],
    "about": "a full spa: bath (the pet stands in a tub — \"inTub\": true), towel-dry, brush the teeth, clean the ears, thumbs up (no nail trim: in the tub the lifted paw stays hidden behind the rim)",
    "steps": [
      ["bathPet", "$pet"],
      ["towelDry", "$pet"],
      ["brushTeeth", "$pet"],
      ["cleanEars", "$pet"],
      "thumbsUp"
    ],
    "vi": ["spa trọn gói", "tắm spa trọn gói", "tắm sấy trọn gói"]
  },
  "postSurgeryCheck": {
    "params": ["pet"],
    "about": "a check-up after surgery: listen to the drowsy pet (it looks unwell at the same time — ears down, sleepy eyes), take its temperature, read the chart",
    "steps": [
      { "step": ["listen", "$pet"], "with": { "$pet": [["unwell", 2]] } },
      ["takeTemp", "$pet"],
      "readChart"
    ],
    "vi": ["tái khám sau mổ", "kiểm tra sau mổ", "khám sau mổ"]
  },
  "zoomies": {
    "params": [],
    "about": "a dog with the zoomies: chases its tail, hops for joy, pants",
    "steps": [["chaseTail", 3], ["jump", 2], ["pant", 1.4]],
    "vi": ["chó tăng động", "chạy lung tung", "chó quậy"]
  },
  "sleepyPet": {
    "params": [],
    "about": "a sleepy pet (dog or cat): a yawn, a stretch, then lies down and sleeps",
    "steps": ["yawn", "stretch", ["sleep", 3]],
    "vi": ["ngáp rồi ngủ", "lăn ra ngủ", "díp mắt"]
  },
  "partyTime": {
    "params": [],
    "about": "celebrate big: jump for joy twice, a short dance, then a cheer",
    "steps": [
      [
        "jump",
        2
      ],
      [
        "dance",
        "happy",
        2
      ],
      "cheer"
    ],
    "vi": [
      "ăn mừng lớn",
      "quẩy mừng",
      "mở tiệc",
      "tiệc mừng"
    ]
  },
  "lazyAfternoon": {
    "params": [
      "pet"
    ],
    "about": "a lazy afternoon on the floor: sit down cross-legged, stroke the pet (it comes over), then lie down and doze off while the pet sleeps — they stay lying; \"standUp\" gets up",
    "steps": [
      "sitOnFloor",
      [
        "stroke",
        "$pet"
      ],
      {
        "step": [
          "lieDown",
          "floor",
          {
            "sleep": true
          }
        ],
        "with": {
          "$pet": [
            [
              "sleep",
              3
            ]
          ]
        }
      }
    ],
    "vi": [
      "nghỉ trưa với thú",
      "nằm nghỉ với thú",
      "chiều lười biếng"
    ]
  },
  "rushToPet": {
    "params": [
      "pet"
    ],
    "about": "a scare: startle, run to the pet, stroke it, then a relieved breath",
    "steps": [
      "startle",
      [
        "run",
        "$pet"
      ],
      [
        "stroke",
        "$pet"
      ],
      "relief"
    ],
    "vi": [
      "hốt hoảng chạy tới",
      "chạy tới xem thú",
      "lo lắng chạy tới"
    ]
  },
  "tidyUp": {
    "params": [
      "pet",
      "person"
    ],
    "about": "tidy up: pick up the toy by the pet, then hand it to someone",
    "steps": [
      [
        "pickUp",
        "$pet"
      ],
      [
        "handOver",
        "$person"
      ]
    ],
    "vi": [
      "nhặt đồ đưa",
      "nhặt đồ chơi đưa"
    ]
  },
  "scaredPet": {
    "params": [
      "person"
    ],
    "about": "a frightened pet: it trembles, then runs to hide behind the person and peeks out (it stays there) — in a 3D set stand it 60–120 further back (z) than the person",
    "steps": [
      [
        "tremble",
        1.5
      ],
      [
        "hide",
        "$person"
      ]
    ],
    "vi": [
      "thú sợ hãi",
      "sợ chạy trốn",
      "sợ nấp sau"
    ]
  },
  "shopCheckout": {
    "params": ["customer"],
    "about": "ring up a product at the till: take it from the customer (they hand it over at the same time) and scan its barcode — red scan line, bíp, the price shows —, the customer pays by QR, hand the product back, wave (the customer took it off a shelf first — takeFromShelf — and has a phone put away)",
    "steps": [
      { "step": ["scanBarcode", "$customer", { "put": "keep" }], "with": { "$customer": [["handOver", "$self"]] } },
      { "step": ["idle", 2.6], "with": { "$customer": [["payByQR"]] } },
      { "step": ["handOver", "$customer"], "with": { "$customer": [["take", "$self"]] } },
      "wave"
    ],
    "vi": ["tính tiền món hàng", "quét mã tính tiền", "thanh toán món hàng"]
  },
  "checkoutWithInvoice": {
    "params": ["customer"],
    "about": "check out at the front desk with a printed receipt: type the bill in, print the receipt and tear it off, the customer pays by QR, hand the receipt over (the customer takes it at the same time), wave (đợt 54 — the customer has a phone put away)",
    "steps": [
      ["typing", 1.4],
      ["printReceipt", "$customer"],
      { "step": ["idle", 2.6], "with": { "$customer": [["payByQR"]] } },
      { "step": ["handOver", "$customer"], "with": { "$customer": [["take", "$self"]] } },
      "wave"
    ],
    "vi": ["thanh toán in hoá đơn", "in hoá đơn thanh toán", "tính tiền in hoá đơn"]
  },
  "bloodTestVisit": {
    "params": ["pet", "owner"],
    "about": "a blood test at the exam table: draw blood from the pet's front leg, run a rapid test and show the owner the kit (one line, C: negative), then explain and nod to the owner (đợt 55)",
    "steps": [
      ["drawBlood", "$pet"],
      ["rapidTest", "$owner"],
      "explain",
      "nod"
    ],
    "vi": ["lấy máu làm test", "lấy máu xét nghiệm nhanh", "khám lấy máu test"]
  },
  "appointmentReminder": {
    "params": ["customer"],
    "about": "a vaccine reminder that ends at the front desk: the customer's phone buzzes with the reminder of the vaccine date, the receptionist scans the QR code the customer shows to check in, opens the vaccination booklet at that date for them, puts it away and nods (đợt 58 — the customer holds a phone)",
    "steps": [
      { "step": ["idle", 2.6], "with": { "$customer": [["notify", ["Nhắc lịch tiêm", "15/12 · 9:00"], 1.8]] } },
      { "step": ["scanCustomerQR", "$customer"], "with": { "$customer": [["showQR", "$self", { "hold": 1.4 }]] } },
      ["vaccineCard", "$customer", { "next": "15/12", "keep": false }],
      "nod"
    ],
    "vi": ["nhắc lịch tiêm", "nhắc lịch tiêm rồi check-in", "nhắc hẹn tiêm phòng"]
  },
  "surgeryPrep": {
    "params": ["pet"],
    "about": "get a pet ready for an operation: draw the medicine from a vial into a syringe, shave a patch on its front leg, swab it with iodine, hold the oxygen mask over its snout, then nod (đợt 59)",
    "steps": [
      ["fillSyringe"],
      ["shaveSpot", "$pet"],
      ["disinfect", "$pet"],
      ["oxygenMask", "$pet"],
      "nod"
    ],
    "vi": ["chuẩn bị mổ", "chuẩn bị trước mổ", "chuẩn bị ca mổ"]
  },
  "recoveryCare": {
    "params": ["pet"],
    "about": "look after a pet waking up from an operation: take its pulse against a wristwatch, lift its lip to check the gums, cover it with a blanket, then nod (đợt 60)",
    "steps": [
      ["takePulse", "$pet"],
      ["checkGums", "$pet"],
      ["coverBlanket", "$pet"],
      "nod"
    ],
    "vi": ["chăm sóc hồi sức", "chăm sóc sau mổ", "theo dõi hồi sức"]
  },
  "wardRound": {
    "params": ["pet"],
    "about": "look after a pet staying in the ward: test the milk on the wrist, feed it from the bottle, hang its IV drip, then nod (đợt 61)",
    "steps": [
      ["testMilk"],
      ["bottleFeed", "$pet"],
      ["hangDrip", "$pet"],
      "nod"
    ],
    "vi": ["chăm sóc nội trú", "chăm sóc nằm viện", "đi buồng"]
  },
  "spaFinish": {
    "params": ["pet"],
    "about": "finish a spa visit: blow-dry the pet, tie a bow on its head, spray it with perfume (it sneezes, the coat sparkles), then a selfie with it (đợt 56 — the groomer has a phone put away)",
    "steps": [
      ["blowDry", "$pet"],
      ["tieBow", "$pet"],
      ["sprayPerfume", "$pet"],
      ["takeSelfie", 1.6, { "with": "$pet" }]
    ],
    "vi": ["hoàn thiện spa", "làm đẹp xong chụp ảnh", "spa xong chụp hình"]
  },
  "followUpVisit": {
    "params": ["pet"],
    "about": "a follow-up visit: clean the wound on the pet's side with a gauze pad, snip out the stitches of its healed cut, then nod (đợt 71)",
    "steps": [
      ["cleanWound", "$pet"],
      ["removeStitches", "$pet"],
      "nod"
    ],
    "vi": ["tái khám vết mổ", "chăm sóc vết mổ", "tái khám cắt chỉ"]
  },
  "rehabSession": {
    "params": ["pet"],
    "about": "a physiotherapy session: massage the pet's shoulders, bend and stretch its front leg, a red therapy laser on its side, then nod (đợt 73)",
    "steps": [
      ["massagePet", "$pet"],
      ["flexLeg", "$pet"],
      ["laserTherapy", "$pet"],
      "nod"
    ],
    "vi": ["vật lý trị liệu", "tập vật lý trị liệu", "tập phục hồi", "phục hồi chức năng"]
  },
  "xrayVisit": {
    "params": ["pet"],
    "about": "an X-ray: lay the pet on its side on the table, hold its legs stretched while the picture is taken (a flash), let it up, stroke it, nod (đợt 77; the film itself: a separate \"showXray\")",
    "steps": [
      ["xrayPosition", "$pet", { "hold": 3 }],
      "nod"
    ],
    "vi": ["chụp x-quang", "chụp phim x-quang", "chụp x quang", "chụp phim"]
  },
  "yardChores": {
    "params": [],
    "about": "chores in a country yard: scatter grain for the chicks, carry two buckets of water on a shoulder pole, then a cool drink from the water jar with a coconut-shell ladle (đợt 79)",
    "steps": [
      ["scatterGrain", { "throws": 3 }],
      ["carryYoke", { "hold": 2 }],
      ["scoopWater", { "sips": 1 }]
    ],
    "vi": ["việc nhà quê", "làm việc ngoài sân", "trưa ở quê", "việc ở quê"]
  },
  "singAlong": {
    "params": ["pet"],
    "about": "a person sings and the pet sings along on the same line (a cat on two legs, a dog howling — music notes around both), then a happy cheer (đợt 85)",
    "steps": [
      { "step": ["sing", "La la la, mình cùng hát nào!", 3.2], "with": { "$pet": [["sing", null, 3.2]] } },
      "cheer"
    ],
    "vi": ["hát cùng thú", "hát cùng mèo", "hát cùng chó", "song ca với mèo", "song ca với chó", "hát với mèo", "hát với chó"]
  },
  "danceWithPet": {
    "params": ["pet"],
    "about": "a person and the pet dance together on the same beat: the person's dance, the pet dancing beside (a cat on two legs, a dog bouncing, music notes) — then a high cheer (đợt 84)",
    "steps": [
      { "step": ["dance", "happy", 2], "with": { "$pet": [["dance", "happy", 2]] } },
      "cheer"
    ],
    "vi": ["nhảy cùng thú", "nhảy cùng mèo", "nhảy cùng chó", "quẩy cùng thú cưng", "nhảy với mèo", "nhảy với chó"]
  },
  "birthdayParty": {
    "params": [],
    "about": "a birthday party: pops a party popper (confetti), then blows out the candles on a birthday cake after a wish, then a happy cheer (đợt 87; \"wears\": \"partyHat\" for the hat)",
    "steps": ["popConfetti", ["blowCandles", { "candles": 3 }], "cheer"],
    "vi": ["tiệc sinh nhật", "mừng sinh nhật", "sinh nhật vui vẻ", "đón sinh nhật", "tổ chức sinh nhật"]
  },
  "midAutumn": {
    "params": [],
    "about": "the Mid-Autumn festival (Trung thu): holds up a glowing star lantern that sways, then eats a mooncake, a happy cheer (đợt 93)",
    "steps": [["carryLantern", { "secs": 3 }], ["eatMooncake", { "bites": 2 }], "cheer"],
    "vi": ["trung thu", "vui trung thu", "tết trung thu", "đón trung thu", "chơi trung thu", "phá cỗ trung thu"]
  },
  "tetGreeting": {
    "params": ["elder"],
    "about": "a child wishes an elder a happy Tết: bows with palms pressed together, receives a red envelope (lì xì) from them with both hands, bows again to thank them (đợt 89)",
    "steps": ["bowWish", { "step": ["takeLixi", "$elder"], "with": { "$elder": [["giveLixi", "$self"]] } }, ["bowWish", { "times": 1 }]],
    "vi": ["mừng tuổi", "chúc tết nhận lì xì", "xin lì xì", "chúc tết lấy lì xì", "mừng tuổi ông bà"]
  },
  "jamSession": {
    "params": ["pet"],
    "about": "a person plays the guitar and the pet plays a toy piano beside them on the same beat (the strums and the keys together, music notes around both) — then a happy cheer (đợt 86)",
    "steps": [
      { "step": ["playGuitar", { "bars": 2 }], "with": { "$pet": [["playPiano", { "bars": 2 }]] } },
      "cheer"
    ],
    "vi": ["đàn cùng thú", "đàn cùng mèo", "đàn cùng chó", "chơi nhạc cùng mèo", "chơi nhạc cùng chó", "song tấu với mèo", "song tấu với chó", "lập ban nhạc"]
  },
  "catAsksForFood": {
    "params": [],
    "about": "a talking cat asks for its dinner: stands up on two legs, says \"Meo! Con đói rồi, cho con ăn đi mà!\" with its front paws, points at you, then drops back to four legs (đợt 82; its own words: a \"say\" on the cat's turn)",
    "steps": ["standUpright", ["explain", "Meo! Con đói rồi, cho con ăn đi mà!", 2.6], ["pawPoint", 1.2], "dropToFours"],
    "vi": ["mèo đòi ăn", "mèo xin ăn", "mèo nói đói", "mèo biết nói"]
  },
  "lapCat": {
    "params": ["pet"],
    "about": "a sitting person pats their lap, the pet jumps up into it and is cuddled — a smitten face with little hearts — then hops back down (đợt 74; the person sits first)",
    "steps": [
      ["carry", "$pet", { "jump": true }],
      ["express", "smitten", 1.6],
      "putDown"
    ],
    "vi": ["mèo lên đùi", "ôm mèo trên đùi", "nằm trên đùi", "lên đùi nằm"]
  },
  "tableCat": {
    "params": ["furniture"],
    "about": "a cat jumps onto a piece of furniture (a box of the set — \"coffee-table\"), pushes a glass off its edge looking straight at you, then jumps back down (đợt 75; cats)",
    "steps": [
      ["jumpOnto", "$furniture"],
      ["knockOff", 2],
      "jumpDown"
    ],
    "vi": ["mèo leo bàn", "mèo nhảy lên bàn phá", "mèo trèo bàn"]
  },
  "laptopCat": {
    "params": ["furniture"],
    "about": "a cat jumps onto the desk / counter (a box of the set with a \"laptop\" cutout on it), walks over to the laptop and sits right on it, pawing the keys and slow-blinking at you (đợt 76; cats)",
    "steps": [
      ["jumpOnto", "$furniture"],
      ["sitOnLaptop", 3]
    ],
    "vi": ["mèo chiếm laptop", "mèo ngồi lên máy tính", "mèo phá làm việc"]
  }
};
// END COMBOS

const isPlaceholder = (value) => typeof value === 'string' && /^\$[A-Za-z_]\w*$/.test(value);

/** Thay "$tên" trong một bước bằng giá trị thật; tham số không có → bỏ nó và mọi đối số sau nó. */
function fill(step, values) {
  const parts = Array.isArray(step) ? step : [step];
  const out = [];
  for (const part of parts) {
    if (isPlaceholder(part)) {
      const value = values[part.slice(1)];
      if (value === undefined || value === null) break;
      out.push(value);
    } else if (part && typeof part === 'object' && !Array.isArray(part)) {
      // Đợt 56: "$tên" trong một bảng tuỳ chọn (`{ "with": "$pet" }`) — thay bằng giá trị; tham số không có → bỏ khoá ấy.
      const opts = {};
      for (const [key, v] of Object.entries(part)) { if (!isPlaceholder(v)) opts[key] = v; else if (values[v.slice(1)] !== undefined && values[v.slice(1)] !== null) opts[key] = values[v.slice(1)]; }
      out.push(opts);
    } else out.push(part);
  }
  return Array.isArray(step) ? out : out[0];
}

/** Các giá trị tham số của combo `name` theo tên. Ném lỗi nếu thiếu tham số bắt buộc (mọi tham số trừ cái cuối có thể bỏ). */
function bind(name, args) {
  const combo = COMBOS[name];
  const values = {};
  combo.params.forEach((param, n) => { values[param] = args[n]; });
  // Tham số dùng làm ĐÍCH đầu tiên của một bước (con vật, người nhận) là bắt buộc.
  for (const raw of combo.steps) {
    const step = raw && !Array.isArray(raw) && typeof raw === 'object' ? raw.step : raw;
    if (Array.isArray(step) && isPlaceholder(step[1]) && (values[step[1].slice(1)] === undefined || values[step[1].slice(1)] === null)) {
      throw new Error(`[character] combo "${name}" needs ${combo.params.map((p) => `"${p}"`).join(', ')} — missing "${step[1].slice(1)}"`);
    }
  }
  return values;
}

export const isCombo = (name) => typeof name === 'string' && Object.prototype.hasOwnProperty.call(COMBOS, name);

/** Các bước của CHÍNH nhân vật làm combo (phần "with" của nhân vật khác bị bỏ) — `sequence()` dùng. */
export function expandCombo(name, args = []) {
  if (!isCombo(name)) throw new Error(`[character] no combo "${name}" (available: ${Object.keys(COMBOS).join(', ')})`);
  const values = bind(name, args);
  return COMBOS[name].steps.map((raw) => fill(raw && !Array.isArray(raw) && typeof raw === 'object' ? raw.step : raw, values));
}

/**
 * Combo thành các LƯỢT của `conversation()`: mỗi bước một lượt `[rig, bước]`, bước có "with" thành
 * `{ together: [[rig, bước], [nhân vật kia, …bước của nó]] }`.
 *
 *   conversation([...combo(vet, 'fullCheckup', dog), [vet, ['explain', 'Bé khoẻ lắm!', 2]]])
 */
export function combo(rig, name, ...args) {
  if (!isCombo(name)) throw new Error(`[character] no combo "${name}" (available: ${Object.keys(COMBOS).join(', ')})`);
  const values = bind(name, args);
  // Đợt 50 B: "$self" trong phần "with" là CHÍNH nhân vật làm combo (khách đưa món hàng cho thu ngân: ["handOver", "$self"]).
  if (!COMBOS[name].params.includes('self')) values.self = rig;
  return COMBOS[name].steps.map((raw) => {
    if (raw && !Array.isArray(raw) && typeof raw === 'object') {
      const together = [[rig, fill(raw.step, values)]];
      for (const [key, steps] of Object.entries(raw.with || {})) {
        const other = values[key.slice(1)];
        if (other) together.push([other, ...steps.map((step) => fill(step, values))]);
      }
      return together.length > 1 ? { together } : together[0];
    }
    return [rig, fill(raw, values)];
  });
}
