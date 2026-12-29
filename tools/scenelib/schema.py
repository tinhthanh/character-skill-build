"""The keys and kinds a scene file may use (unknown keys are errors — see `known`)."""

TOP_KEYS = ('id', 'width', 'height', 'seed', 'gap', 'background', 'characters', 'props', 'script', 'camera', 'captions', 'layout', 'music', 'musicVolume', 'set', 'sides', 'intro', 'outro', 'marks', 'sounds', 'hook')
CARD_KEYS = ('title', 'text', 'cta', 'logo', 'dur', 'color')
CHARACTER_KEYS = ('narrator', 'name', 'id', 'species', 'x', 'height', 'enter', 'seated', 'faces', 'voice', 'holds', 'holdsHidden', 'shows', 'z', 'on', 'wears', 'side', 'rides')
CHARACTER_KEYS = CHARACTER_KEYS + ('inTub',)               # đợt 42 F: con vật đứng trong chậu tắm (tự thêm, cỡ vừa nó)
CHARACTER_KEYS = CHARACTER_KEYS + ('inCarrier',)           # đợt 50 C: con vật ở trong lồng vận chuyển (tên cutout "carrier", hay người đang xách lồng)
CHARACTER_KEYS = CHARACTER_KEYS + ('inCage',)              # đợt 49 A: con vật ở trong chuồng (tên một cutout "cage") từ đầu cảnh
CHARACTER_KEYS = CHARACTER_KEYS + ('build',)               # đợt 52 B: dáng thú — "normal" (mặc định) hay "round" (chibi: đầu to, thân tròn, chân ngắn)
PET_BUILDS = ('normal', 'round')                           # đợt 52 B: RigThu.BUILDS
NARRATOR_KEYS = ('narrator', 'name', 'voice')            # đợt 42 A: người dẫn không hiện hình chỉ có tên, giọng đọc
NARRATOR_TURN_KEYS = ('who', 'say', 'audio', 'dur', 'voice', 'view')
NARRATOR_RIG = 'vet'                                     # rig vô hình mượn để có miệng / cue / phụ đề; không bao giờ `set.place`


WEARABLES = ('cone', 'bandage', 'muzzle', 'bow', 'bandana', 'harness', 'shirt', 'partyHat')      # phụ kiện thú đeo suốt cảnh (rig.wear) — đợt 55: rọ mõm; đợt 56: nơ, khăn, yếm, áo
PERSON_WEARABLES = ('mask', 'gloves', 'cap', 'partyHat')              # phụ kiện người: khẩu trang, găng tay, mũ phẫu thuật
PROP_KEYS = ('kind', 'x', 'height', 'color', 'width', 'tabletop', 'back', 'front', 'fill', 'reading', 'door', 'facing')
CAT_SPECIES = ('cat', 'orange_cat', 'black_cat', 'white_cat', 'calico')
CAT_BREEDS = ('calico',)                                 # giống mèo mà tên không có chữ "cat" (runtime/rig-thu.js LOAI)
# đợt 52 B — 11 giống mèo (runtime/pet/shared.js LOAI, `loai: 'cat'`); không id nào có chữ "cat"
CAT_BREEDS_52B = ('tuxedo', 'american_shorthair', 'russian_blue', 'norwegian_forest', 'siamese', 'persian', 'maine_coon', 'ragdoll', 'bengal', 'scottish_fold', 'american_curl')
CAT_SPECIES = CAT_SPECIES + CAT_BREEDS_52B
CAT_BREEDS = CAT_BREEDS + CAT_BREEDS_52B
GSAP_FILE = 'gsap-3.15.1.min.js'                          # vendor/ — GSAP ghim phiên bản (đợt 27)
TURN_KEYS = ('who', 'say', 'audio', 'dur', 'do', 'shot', 'mood', 'show', 'voice', 'enter', 'exit', 'view', 'phone', 'toast', 'popup', 'mark', 'lamp', 'power', 'sky', 'sing')
MARKS = ('!', '?', 'heart', 'zzz', 'sweat', 'anger', 'music', 'dizzy')         # runtime/marks.js
SHOW_KEYS = ('title', 'bullets', 'image')
PET_MOODS = ('happy', 'excited', 'sad', 'scared', 'angry', 'curious', 'guilty', 'pain', 'sleepy')      # RigThu.EXPRESSIONS
MOODS = ('happy', 'sad', 'surprised', 'angry', 'thinking', 'laughing', 'worried', 'confused', 'tired', 'crying', 'embarrassed', 'sleepy', 'smug', 'scared', 'disgusted', 'smitten')      # đợt 72: bốn nét cuối
BACKGROUND_KEYS = ('wall', 'wallDark', 'floor', 'floorHeight', 'image', 'preset')
# BỐI CẢNH 3D ("set"): phòng dựng bằng mặt phẳng, máy quay đổi góc theo từng lượt ("view"). Xem runtime/set3d.js.
SET_KEYS = ('sky', 'room', 'boxes', 'panels', 'cutouts', 'camera', 'origin', 'preset', 'light', 'lamps', 'shading', 'lens', 'grain')
LIGHT_MOODS = ('day', 'evening', 'night')
LAMP_KEYS = ('name', 'x', 'y', 'z', 'color', 'power', 'range', 'on', 'kind')
ROOM_KEYS = ('width', 'depth', 'height', 'front', 'floor', 'floor2', 'tile', 'wall', 'sideWall', 'gloss', 'skyline')
BOX_KEYS = ('name', 'x', 'z', 'width', 'depth', 'height', 'y', 'color', 'top', 'side')
PANEL_KEYS = ('wall', 'at', 'y', 'width', 'height', 'color', 'border', 'image', 'window')
CUTOUT_KEYS = ('kind', 'image', 'x', 'z', 'y', 'height', 'color', 'shadow', 'screen', 'facing', 'fill', 'reading', 'door', 'name', 'on', 'drive', 'spot')
DRIVE_KEYS = ('from', 'dur', 'ease')               # một cutout CHẠY VÀO đầu cảnh: từ x `from` tới x của nó trong `dur` giây
CUTOUT_KINDS = ('plant', 'chair', 'stool', 'table', 'counter', 'laptop', 'monitor', 'bowl', 'scale', 'carrier', 'tree', 'lamp', 'floorlamp', 'tv', 'scooter', 'xray', 'banana', 'jar', 'haystack')
SCREEN_KINDS = ('laptop', 'monitor')                     # đạo cụ có màn hình: nhận `screen` (ảnh) — laptop thêm `facing`
FLOOR_KINDS = ('bowl', 'scale', 'carrier', 'tree', 'lamp', 'floorlamp', 'tv', 'scooter', 'banana', 'haystack')                           # đồ thú y đặt trên sàn: bát (`fill`), cân (`reading`)
ITEM_KINDS = ('cup', 'clipboard', 'phone', 'syringe', 'pills', 'leash', 'bag')
# ĐỢT 39 A — QUẦY THU NGÂN & QUẦY CÀ PHÊ: quét QR / quẹt thẻ (cần một đế thanh toán `paystand` trên quầy — cảnh dựng sẵn tự thêm), thối tiền, đóng
# dấu thẻ (đưa cho người kia nếu có đích), rót đồ uống, lau quầy. `giveChange` / `stampCard` với đích là bước HAI NGƯỜI (như đưa túi thuốc): người
# kia nhận (`takeChange` / `takeCard`) cùng lúc, có sẵn món đồ đang cất.
ITEM_KINDS = ITEM_KINDS + ('card', 'stampcard', 'cash')
ITEM_KINDS = ITEM_KINDS + ('carrier',)          # đợt 50 C: lồng vận chuyển xách ở quai
ITEM_KINDS = ITEM_KINDS + ('toy', 'bowl')            # đợt 42 E: quả bóng đồ chơi, bát ăn — `pickUp` nhặt lên, người kia `take` (holds + holdsHidden)
ITEM_KINDS = ITEM_KINDS + ('foodBag', 'treatBox', 'can')      # đợt 50 B: món hàng của cửa hàng thú cưng (takeFromShelf, scanBarcode)
ITEM_KINDS = ITEM_KINDS + ('tablet', 'receipt', 'vaccineCard', 'deskKit')      # đợt 54: quầy lễ tân (showScreen, printReceipt, vaccineCard; signForm dùng bìa kẹp / máy tính bảng)
ITEM_KINDS = ITEM_KINDS + ('testKit',)      # đợt 55: khay test nhanh (rapidTest — rig tự cho nếu tay rảnh)
ITEM_KINDS = ITEM_KINDS + ('lixi',)
ITEM_KINDS = ITEM_KINDS + ('teddy',)      # đợt 119: gấu bông (giveTeddy / takeTeddy — trao bằng hai tay như túi thuốc)      # đợt 89: bao lì xì (giveLixi / takeLixi — trao bằng hai tay như túi thuốc)
ITEM_KINDS = ITEM_KINDS + ('mic',)      # đợt 85: micro cầm tay (`sing` đưa lên miệng)
CUTOUT_KINDS = CUTOUT_KINDS + ('paystand',)
CUTOUT_KINDS = CUTOUT_KINDS + ('printer',)                 # đợt 54: máy in hoá đơn trên quầy (printReceipt — tools/scenelib/desk54.py tự đặt)
CUTOUT_KINDS = CUTOUT_KINDS + ('tub',)                     # đợt 42 F: chậu tắm (con vật trong chậu: "inTub" trên con vật — chậu tự thêm vừa cỡ nó)
CUTOUT_KINDS = CUTOUT_KINDS + ('cage',)                    # đợt 49 A: chuồng lưu trú (hai lớp: lòng chuồng + khung trước có cửa) — tools/scenelib/cage.py
CUTOUT_KEYS = CUTOUT_KEYS + ('size',)                      # đợt 49 A: cỡ chuồng [rộng, cao] trong khung 400 × 470 của nó
CAMERA_KEYS = ('yaw', 'pitch', 'distance', 'lens', 'x', 'y', 'z', 'zoom', 'blur')
VIEW_KEYS = CAMERA_KEYS + ('dur', 'ease', 'cut', 'wide', 'on', 'size', 'back', 'alone', 'fill', 'pair')
VIEW_SIZES = ('close', 'medium', 'full')
