#!/usr/bin/env python3
"""KỊCH BẢN BẰNG CHỮ THƯỜNG → tệp cảnh (scene.json) → composition HyperFrames.

    python3 tools/script.py kich-ban.txt              → kich-ban.scene.json, rồi dựng bằng tools/scene.py
    python3 tools/script.py kich-ban.txt --no-build   → chỉ viết kich-ban.scene.json (sửa tay tiếp được)

Một tệp kịch bản:

    bối cảnh: phòng khám · máy: tự động · khung: dọc
    mở đầu: Đặt lịch khám trong 30 giây | Nhắc lịch tái khám tự động
    kết thúc: VetGo | Phòng khám thú y trong túi bạn | Tải app VetGo ngay
    logo: logo.png
    bác sĩ (vet) · bé trai (boy) · chó (corgi, trên bàn) · mèo (calico)

    chó: [sợ]
    bác sĩ: Đừng sợ, cô khám nhẹ thôi mà!
    bác sĩ → chó: cho thuốc
    bác sĩ (vui): Giỏi lắm!
    bé trai (lo lắng): Dạ... hôm qua bé ăn vụng sô-cô-la ạ.
    chó: [hối lỗi, vẫy đuôi]
    cùng lúc: bác sĩ: [gật đầu] | chó: [vẫy đuôi]

  Dòng đầu (khoá: giá trị, nối nhau bằng " · "):
    bối cảnh   phòng khám · lễ tân · nhà thuốc · công viên · đường phố · phòng khách · sân nhà (sân nhà quê: gạch tàu, chõng tre — "trên chõng")
    ánh sáng   ngày (mặc định) · chiều (chạng vạng, nắng xiên, bóng dài) · tối (đèn là nguồn sáng)
               · "chiều → tối" (trời tối dần từ giữa cảnh, đèn tự bật)
    máy        tự động (mặc định: máy tự chọn mọi góc) · cố định (một góc toàn cảnh)
    khung      ngang (1920×1080, mặc định) · dọc (1080×1920: TikTok, Reels, Shorts) · tiktok (dọc + phụ đề tiktok)
    phụ đề     bật (mặc định: hộp chữ) · tắt · tiktok (chữ to trắng viền đen giữa khung, vài chữ một cụm, chữ đang nói tô vàng)
    mở đầu / kết thúc   tiêu đề | dòng phụ | nút (thẻ đầu / cuối phim) · logo  tệp ảnh · nhạc  tệp nhạc nền
  Dòng nhân vật: tên (mã, tuỳ chọn, …) nối bằng " · ". Mã: vet, boy, granny… hoặc loài thú dog, cat, corgi, calico,
    rabbit… Tuỳ chọn: "trên bàn" / "trên ghế" / "trên quầy" (đứng / ngồi trên hộp của bối cảnh), "ngồi" (người ngồi
    trên ghế), "đeo loa", "băng chân", "trong chậu" (thú đứng trong chậu tắm), "giọng maichi" (tự tạo giọng đọc bằng voice-tts).
    Đợt 52 B — giống mèo: tuxedo, siamese, persian, maine_coon, ragdoll… hoặc tên tiếng Việt "xiêm", "ba tư", "xanh nga", "rừng na uy",
    "mỹ lông ngắn", "mèo bò", "mèo báo", "tai cụp", "tai xoăn"; tuỳ chọn "dáng tròn" (chibi: đầu to, thân tròn, chân ngắn) cho mọi thú.
  Dòng kịch bản:
    tên: lời thoại                     tên (tâm trạng): lời thoại
                                       thú cũng nói được (đợt 82): "mèo (buồn): Con đói rồi!" — mõm mấp máy theo lời,
                                       "giọng hamy" ở dòng nhân vật cho tiếng thật; mèo đang đứng hai chân thì vung tay nói
                                       HÁT (đợt 85): "bé (hát): Một con vịt xòe ra hai cái cánh!" — người hay thú hát lời ấy
                                       (miệng mở theo nốt, nốt ngân, nốt nhạc bay); "bé (hát, micro): …" — cầm micro hát;
                                       "Muop (vui, hát): Meo meo…"; combo "bé → Muop: hát cùng mèo" (song ca)
    tên: [hành động, hành động]        thú: [sợ] — một cảm xúc; [sợ, run] — giữ nét mặt sợ trong lúc run
                                       TẾT (đợt 89): "bé: [chúc Tết]" — chắp tay vái; "bà → bé: lì xì" — trao bao lì xì bằng hai tay;
                                       GẤU BÔNG (đợt 119): "chú → bé: đưa gấu bông" — người đưa cầm con gấu (hiện) từ đầu, người nhận đỡ
                                       bằng hai tay rồi giữ; dòng nhân vật "bé (girl, cầm gấu bông)" — chỉ cầm;
                                       combo "bé → bà: mừng tuổi" (vái, nhận lì xì, vái cảm ơn)
                                       SINH NHẬT (đợt 87): "bé: [thổi nến]" — bưng bánh kem, ước, thổi tắt nến; "[bắn pháo giấy]";
                                       dòng nhân vật "bé (girl, mũ sinh nhật)" / "Muop (cat, mũ sinh nhật)"; combo "[tiệc sinh nhật]"
                                       ĐÀN (đợt 86): "bé: [đàn guitar]" — ôm đàn gẩy theo nhịp; "Muop: [đàn piano]" — đàn đồ chơi
                                       dưới sàn, hai chân trước bấm phím; "[đàn]": người là guitar, thú là piano; combo "bé → Muop:
                                       đàn cùng mèo" (cùng nhịp)
    tên: [bật đèn] / [tắt đèn]         bật / tắt cây đèn của bối cảnh (phòng khách, công viên…)
    tên: [mất điện] / [có điện]        mọi đèn và màn hình tắt phụt / bật lại
    tên: [trời tối dần] / [hoàng hôn] / [trời sáng]   trời chuyển giờ trong 6 giây
    tên: [giơ bảng: Giảm 20%]          người giơ tấm bảng chữ trước ngực (1–3 dòng ngắn, ngắt bằng |; chữ có dấu phẩy thì đặt trong "…")
    tên: [to cỡ này] [nhỏ cỡ này] [ra dấu kích thước]   hai bàn tay ra dấu kích thước · [selfie] [chụp ảnh tự sướng] [chụp hình] (tự có điện
                                       thoại) · [ngáp] [vươn vai] (người: ngáp + vươn hai tay qua đầu; thú vẫn ngáp / vươn vai kiểu thú)
    tên → tên khác: selfie             chụp ảnh tự sướng CÙNG người / con vật kia (họ nghiêng vào khung hình, bước lại gần)
    tên → tên khác: hành động          cho thuốc, cho bánh, vuốt ve, khám, bế, chải lông, tiêm, nghe tim, bắt tay, chỉ vào, rọi đèn (đèn pin),
                                       cân (tự có cái cân cạnh người cân), đo nhiệt độ, cho uống thuốc (giữ đầu, đưa viên thuốc vào mõm)
                                       băng chân, đeo loa (băng / loa còn lại trên con vật)
                                       cắt móng, nhỏ mắt, vệ sinh tai / lau tai, quét chip (hay "quét chip 900 123 456 789": mã hiện trên thẻ)
                                       giữ (giữ con vật cho người khác: "cùng lúc: y tá → chó: giữ | bác sĩ → chó: tiêm")
                                       tắm (con vật tự đứng trong chậu tắm: xối nước, xoa bọt, xả, rũ nước), đánh răng, lau khô (khăn tắm, lông bông)
                                       sấy lông / sấy khô (vòi máy sấy, lông khô bông), tỉa lông / cắt tỉa (kéo, túm lông rụng), cạo lông / tông đơ (tông-đơ)
                                       sờ bụng / sờ nắn / khám bụng, sờ sườn (hai tay ấn nhẹ), siêu âm (con vật nằm nghiêng, gel, đầu dò, ảnh siêu âm;
                                       liếc xe đẩy siêu âm của bối cảnh nếu có — con vật phải ở trên bàn)
    tên: [soi kính hiển vi] [xem kính hiển vi]   cúi vào kính hiển vi của bối cảnh (bước tới cạnh nó), vặn núm, gật · thú: [nằm phơi bụng] (nằm nghiêng)
                                       quét mã / quét mã vạch (thu ngân nhận món hàng khách đưa rồi quét: tia đỏ, bíp, giá) · combo: tính tiền món hàng
    tên: [lấy hàng] [lấy túi hạt trên kệ cao] [lấy lon pate kệ dưới] [lấy bánh thưởng]   lấy một món hàng trên kệ (kiễng chân / với / ngồi xổm), xoay đọc nhãn, cầm
                                       · [quét mã vạch] quét món hàng đang cầm (máy quét cầm tay, tia đỏ, bíp, giá)
    tên → khách: cho xem lịch hẹn / cho xem màn hình / cho xem hồ sơ trên máy / cho xem phim trên máy   máy tính bảng trước ngực, ngón trỏ chỉ vào
                                       chỗ cần xem · ký tên / ký giấy (bìa kẹp, bút, chữ ký hiện dần) · in hoá đơn (giấy ra từ máy in trên quầy, xé, cầm
                                       — "đưa" sau đó trao cho khách) · cho xem sổ tiêm (mở sổ, chỉ dòng hẹn tiêm nhắc) · combo: thanh toán in hoá đơn
    tên → chó: lấy máu / bơm thuốc / nhỏ gáy / nhỏ ve / đeo rọ mõm / tháo rọ mõm   thủ thuật (ống tiêm ở chân trước, máu lên ống · ống bơm không kim ở
                                       khoé miệng · giọt thuốc trên gáy · rọ mõm, chó và mèo) · tên → chủ: test nhanh / test nhanh dương tính (khay test: vạch C;
                                       dương tính: C và T) · [test nhanh] · combo: tên → chó → chủ: lấy máu làm test
    tên → chó: thắt nơ / xịt thơm / đeo khăn cổ / đeo yếm / mặc áo (+ màu: hồng, đỏ, xanh, vàng, xanh lá, tím — "thắt nơ tím")   nơ trên đầu,
                                       sương thơm (hắt hơi, lông lấp lánh), khăn tam giác, yếm, áo — CÒN LẠI trên con vật · combo: tên → chó: hoàn thiện spa
                                       (sấy, thắt nơ, xịt thơm, chụp ảnh cùng) · dòng nhân vật: chó (poodle, đeo nơ / khăn cổ / đeo yếm / mặc áo / rọ mõm)
    tên → mèo: chơi cần câu            cần câu lông vũ múa trước mặt con vật, nó vồ theo · tên: [xúc cát] (khay cát mèo, xẻng, túi) · [nhặt phân] (túi
                                       bọc tay, nhặt, buộc túi) · con vật: [nôn] (chó, mèo — vũng trên sàn) · [bỏ ăn] (ngửi bát rồi quay đi) · mèo: [đi vệ sinh]
                                       (khay cát quanh chân, cào cát) · chó / mèo: [chờ ở cửa] (ngồi, tai dựng, đợi chủ)
    tên → chó: cạo lông chân / sát trùng / thở oxy   trước ca mổ (tông đơ nhỏ dọc ống chân trước — mảng da cạo còn lại · bông i-ốt chấm chỗ cạo —
                                       vệt nâu cam còn lại · mặt nạ oxy úp lên mõm, con vật lim dim) · tên: [rút thuốc] (lọ dốc ngược, kim qua nắp, thuốc
                                       dâng vào xi lanh, giọt ở đầu kim) · combo: tên → chó: chuẩn bị mổ
    tên → chó: bắt mạch / xem lợi / đắp chăn   sau ca mổ (hai ngón trên sườn, tay kia giơ đồng hồ đeo tay, miệng đếm · tay đỡ cằm, ngón vén môi — lợi
                                       hồng, chó và mèo · chăn xanh trải dọc lưng — còn lại trên con vật) · combo: tên → chó: chăm sóc hồi sức
    tên → chó: truyền dịch / cho bú bình   nằm viện (cây treo dịch sau vai, túi trên móc, dây dán ở chân trước — còn lại · bình sữa ở miệng, con vật
                                       lim dim bú) · tên: [thử sữa] (giọt sữa trên cổ tay) · combo: tên → chó: chăm sóc nội trú
    mèo: [gạt ly] [bắt chuột] [mang quà] [giật mình nhảy dựng] [cào trụ]   mèo nghịch: nhìn thẳng người xem, khều rồi đẩy cái ly đổ (mèo
                                       "trên bàn" thì ly rơi khỏi mép) · vồ con chuột đồ chơi, đè dưới chân · ngậm chuột kiệu tới, nhả trước mặt, kêu
                                       · thấy quả dưa leo sau lưng thì bật lên, quay ngoắt, khè · đứng lên cào trụ cào · combo: mèo: [mèo nghịch]
    mèo: [đứng hai chân] [đi hai chân] [chỉ tay] [khoanh tay] [ôm mặt] [khua tay] [về bốn chân]   mèo đứng hai chân như người (đứng rồi GIỮ
                                       dáng ấy cho các cử chỉ sau, tới [về bốn chân]) · [khua tay]: miệng mấp máy, chân trước vung theo câu nói (chưa
                                       có tiếng) · combo: mèo: [mèo dạy đời]
    tên: [chạy] [nhảy lên] [nhảy cẫng] [nhảy] [nhảy múa] [quẩy]   chạy tại chỗ, nhảy mừng (hai chân rời sàn), nhảy múa theo nhịp (người;
                                       "[nhảy]" của thú vẫn là nhảy chồm; thú cũng [nhảy múa] / [quẩy] được — đợt 84: mèo nhảy hai chân, nốt nhạc bay)
                                       · bé → mèo: nhảy cùng mèo (người và thú nhảy cùng nhịp) · tên → tên khác: chạy tới (chạy lại đứng cạnh người / con vật ấy)
    tên → con vật: dắt đi dạo           dắt chó (hay mèo đeo yếm) đi dạo — tự móc dây, chó kiệu trước, đánh hơi, ngoái lại; "dắt chó đi dạo",
                                       "dắt đi", "dắt đi dạo sang trái", "dắt đi dạo 200" (quãng, đơn vị khung); dây vẫn móc ("tháo dây" sau)
    tên → con vật: đặt bát / cho ăn / cho uống nước   đặt bát xuống trước mõm, đổ hạt (hay nước — "cho uống", "đặt bát nước"), lùi lại; con vật
                                       tự tới ăn / uống, bát ở lại dưới sàn ("bé → chó: nhặt bát" nhặt nó lên)
    tên → con vật: cho vào lồng / bỏ vào lồng   cho vào lồng vận chuyển (tự đặt một cái lồng cạnh người ấy): mở cửa lưới, đặt vào, đóng; "cho vào lồng
                                       rồi xách" — xách lồng lên luôn · thả ra khỏi lồng / cho ra khỏi lồng — mở cửa, con vật tự bước ra (đang xách thì đặt
                                       lồng xuống trước) · tên: [xách lồng] [đặt lồng xuống]
    tên: [rửa tay] [đeo găng] [tháo găng]   rửa tay (bọt xà phòng, vẩy khô), đeo / tháo găng tay y tế (găng còn đeo tới khi tháo)
    tên: [viết] [ghi chép]             viết vài dòng lên món đồ đang cầm (hay lòng bàn tay) · [chắp tay] chào · [ôm đầu] · [giải thích] · [mời] (hai tay mở)
    tên: [gọi điện] [nghe máy]         áp điện thoại lên má (tự có điện thoại đang cầm) · [nhấc máy] … [đặt máy xuống] (giữ máy ở má giữa hai lượt)
                                       · [cho xem điện thoại] [bấm điện thoại] [có thông báo] · [lấy ra] / [cất đi] món đồ đang cầm
    tên: [đọc bệnh án]                 cầm bìa hồ sơ (tự giao), đọc, lật trang, ngẩng lên gật
    tên: [chỉ phim]                    quay sang đèn đọc phim X-quang (tự đặt cạnh người ấy), chỉ vào chỗ rạn, quay lại
                                       con vật → người: liếm (tay; người bế nó thì liếm mặt), nấp (chạy nấp sau người ấy)
    con vật: [lăn ngửa] [đuổi đuôi] [nhào] [gặm cà rốt]   chó / mèo lăn ngửa, chó đuổi đuôi, mèo nhào, thỏ gặm cà rốt
    COMBO (cả một chuỗi):              bác sĩ → chó: khám tổng quát · bác sĩ → chó: tiêm phòng (cân, tiêm, cho bánh) · bé → chó: chơi ném bóng · bé: [quẩy mừng]
                                       bác sĩ → chó → bé trai: trả thú (bế, trao cho chủ, dặn ba điều, vẫy chào)
                                       lễ tân: [chào khách] · bé trai: [tin vui] / [tin buồn] / [sốt ruột]
    cùng lúc: tên: … | tên: …          các lượt diễn cùng một lúc
    LỒNG TIẾNG (lời dẫn đè lên hình):  máy quay vào ĐỘNG TÁC, không cắt sang người nói
      mẹ (lồng tiếng) → mèo: [chui hộp] | Mèo nhà mình thích chui hộp lắm.     người (hay người dẫn) nói câu sau dấu "|", con vật làm động tác
      cùng lúc (quay mèo): mẹ: Mèo nhà mình … | mèo: [chui hộp]                 dạng đầy đủ — "quay …" chọn ai vào khung; thêm cận / trung / toàn
                                                                                  (cùng lúc (quay mèo, cận): …). Không ghi "(quay …)" mà trong nhóm có người dẫn
                                                                                  không hiện hình thì máy tự vào những ai đang diễn (không nói).
      Cỡ cảnh tự chọn: một con thú → cận (một mình, scene.py chọn độ choán khung theo động tác: 0,62–0,95); thú + người, hay nhiều thú → trung.
    NGƯỜI DẪN KHÔNG HIỆN HÌNH (chỉ có giọng + phụ đề, không có thân trên màn hình, máy không bao giờ quay vào):
      khai ở dòng nhân vật với mã "lồng tiếng" (hay "không hiện"):   lời dẫn (lồng tiếng, giọng baotrang) · mèo (calico) · chó (corgi)
      rồi:  lời dẫn: Chào mừng các bạn tới nhà bé Mốc.       (lượt riêng: máy giữ góc đang có)
            cùng lúc (quay mèo): lời dẫn: Mèo thích chui hộp. | mèo: [chui hộp]       hay      lời dẫn (lồng tiếng) → mèo: [chui hộp] | Mèo thích chui hộp.
      Người dẫn chỉ nói (không [hành động], không tâm trạng); "giọng …" nếu muốn có tiếng đọc (voice-tts), không thì phụ đề ước lượng giờ.
    thông báo: Tiêu đề | nội dung      thẻ thông báo của ứng dụng trượt vào khung ở lượt kế tiếp
    tên: [xem điện thoại]              cúi đọc điện thoại cầm trước ngực (lưng máy quay ra ngoài) — cũng "đọc điện thoại", "đọc tin nhắn"
    tên: [mở tin nhắn: Người gửi | tin 1 | tin 2 | nút: Xác nhận | trả lời: Dạ em cảm ơn]   GÓC NHÌN CẦM ĐIỆN THOẠI suốt lượt (bối cảnh 3D):
                                       bàn tay của chính người ấy cầm máy, thông báo trượt vào, chạm mở, khung chat; rồi cắt về (tự có điện thoại)
  Dòng bắt đầu bằng # là ghi chú. Hành động / tâm trạng viết tiếng Việt hay tên gốc (wave, happy…) đều được.

  "mở đầu: hook | Tiêu đề | dòng phụ" — chữ lớn bật lên trên cảnh đầu đang diễn, thay cho thẻ tĩnh (video ngắn).

  PHIM NHIỀU CẢNH: mỗi dòng "=== tên · bối cảnh: … · ánh sáng: … · máy: …" mở một cảnh. Phần trước dòng === đầu tiên
  là phần chung: khung, nhạc (nhạc nền cả phim), mở đầu (cảnh đầu), kết thúc (cảnh cuối), logo, dàn nhân vật (mỗi cảnh
  chỉ giữ ai có mặt; một dòng nhân vật trong cảnh thêm / đổi người cho cảnh ấy). Viết kich-ban-1.scene.json,
  kich-ban-2.scene.json…, kich-ban.film.json rồi dựng cả phim (tools/film.py → kich-ban.mp4, .srt, .jpg).
"""
import argparse, json, os, re, subprocess, sys, unicodedata

HERE = os.path.dirname(os.path.abspath(__file__))
PET_SPECIES = ('dog', 'cat', 'rabbit', 'shiba', 'orange_cat', 'black_cat', 'corgi', 'poodle', 'husky', 'black_dog', 'white_cat', 'calico')
# ĐỢT 52 B — 11 giống mèo, và tên tiếng Việt của chúng dùng được làm mã: "mèo (xiêm)", "mèo Mướp (ba tư, dáng tròn)".
PET_SPECIES = PET_SPECIES + ('tuxedo', 'american_shorthair', 'russian_blue', 'norwegian_forest', 'siamese', 'persian', 'maine_coon', 'ragdoll', 'bengal', 'scottish_fold', 'american_curl')
PET_WORDS_52B = {'mèo bò': 'tuxedo', 'đen trắng': 'tuxedo', 'mỹ lông ngắn': 'american_shorthair', 'xanh nga': 'russian_blue', 'nga mắt xanh': 'russian_blue',
                 'nga': 'russian_blue', 'rừng na uy': 'norwegian_forest', 'na uy': 'norwegian_forest', 'xiêm': 'siamese', 'ba tư': 'persian',
                 'maine coon': 'maine_coon', 'mèo báo': 'bengal', 'tai cụp': 'scottish_fold', 'tai xoăn': 'american_curl'}
# ĐỢT 53 — 4 giống chó: "chó Bông (phốc sóc)", "chó (poodle nâu, dáng tròn)".
PET_SPECIES = PET_SPECIES + ('poodle_brown', 'pomeranian', 'chihuahua', 'golden')
PET_WORDS_52B.update({'poodle nâu': 'poodle_brown', 'phốc sóc': 'pomeranian', 'phốc': 'pomeranian', 'pom': 'pomeranian', 'chihuahua': 'chihuahua',
                      'chi hua hua': 'chihuahua', 'golden': 'golden', 'golden retriever': 'golden'})
BUILD_WORDS_52B = {'dáng tròn': 'round', 'tròn': 'round', 'chibi': 'round', 'dáng thường': 'normal'}
PRESETS = {'phòng khám': 'exam', 'khám': 'exam', 'lễ tân': 'reception', 'quầy lễ tân': 'reception', 'nhà thuốc': 'pharmacy', 'quầy thuốc': 'pharmacy',
           'công viên': 'park', 'đường phố': 'street', 'phố': 'street', 'phòng khách': 'living-room', 'nhà': 'living-room',
           'sân nhà': 'yard', 'sân': 'yard', 'sân nhà quê': 'yard', 'nhà quê': 'yard', 'quê': 'yard', 'sân vườn': 'yard'}          # đợt 78: sân nhà quê
# Hộp của từng bối cảnh (theo tools/scene.py SET_PRESETS) mà một nhân vật có thể đứng / ngồi lên.
BOXES = {'exam': {'table': (100, -480, 200, 160)}, 'reception': {'counter': (-520, -430, 440, 140), 'bench': (330, -820, 360, 120)},
         'pharmacy': {'counter': (-260, -420, 520, 130)}, 'park': {'bench': (220, -880, 340, 110)},
         'living-room': {'sofa': (-560, -860, 520, 180), 'coffee-table': (80, -700, 220, 120)}, 'street': {},
         'yard': {'chong': (120, -820, 320, 130)}}       # x, z, rộng, sâu
COUNTER_STAFF_IDS = {'pharmacist', 'clerk', 'receptionist', 'barista'}       # đợt 44 A: người đứng sau quầy nhà thuốc
PHARMACY_STAFF_SPOT, PHARMACY_GUEST_SPOT = (0, -620), (150, -380)          # quầy x −260…260, z −420…−550; chỗ gợi ý của preset (màn hình x −230 — đợt 44 B)
# Sảnh lễ tân: quầy x −520…−80, z −430…−570. Mọi người đứng TRƯỚC quầy, cùng một độ sâu (trao đồ qua quầy không tới — tay chỉ với người cùng độ sâu);
# lễ tân ở đầu quầy, khách bắt đầu từ x 120. Không có ai là lễ tân: người đầu đứng ở chỗ lễ tân.
RECEPTION_Z, RECEPTION_STAFF_X, RECEPTION_GUEST_X = -380, -380, 120
ON_WORDS = {'bàn': ('table', 'coffee-table', 'counter'), 'bàn nước': ('coffee-table',), 'quầy': ('counter',), 'ghế': ('bench', 'sofa', 'chong'), 'sofa': ('sofa',), 'ghế đá': ('bench',), 'ghế dài': ('bench',), 'băng ghế': ('bench',), 'chõng': ('chong',), 'chõng tre': ('chong',)}
PERSON_MOODS = {'vui': 'happy', 'buồn': 'sad', 'ngạc nhiên': 'surprised', 'giận': 'angry', 'tức giận': 'angry', 'suy nghĩ': 'thinking', 'cười': 'laughing',
                'cười lớn': 'laughing', 'lo': 'worried', 'lo lắng': 'worried', 'bối rối': 'confused', 'mệt': 'tired', 'khóc': 'crying', 'ngượng': 'embarrassed',
                'buồn ngủ': 'sleepy'}
PET_MOODS = {'vui': 'happy', 'hào hứng': 'excited', 'phấn khích': 'excited', 'buồn': 'sad', 'sợ': 'scared', 'sợ hãi': 'scared', 'giận': 'angry', 'tò mò': 'curious',
             'hối lỗi': 'guilty', 'có lỗi': 'guilty', 'đau': 'pain', 'buồn ngủ': 'sleepy'}
# ĐỢT 40 A — sáu động tác của chó (gộp vào ACTIONS / TARGETED ngay sau khi hai bảng ấy được định nghĩa). "rủ chơi" giờ là `playBow` (chổng mông, một mình);
# "chó → bé: kéo co" / "dựa chân" / "tha đồ chơi" cần người làm đích.
ACTIONS_DOG = {'rủ chơi': 'playBow', 'chổng mông': 'playBow', 'tru': 'howl', 'hú': 'howl', 'đào': 'dig', 'đào đất': 'dig', 'bới': 'dig',
               'ngậm đồ chơi': 'carryToy', 'tha đồ chơi': 'carryToy'}; TARGETED_DOG = {'kéo co': ('tugOfWar', None), 'dựa chân': ('leanOnLeg', None), 'dựa vào chân': ('leanOnLeg', None),
               'tha đồ chơi': ('carryToy', None), 'ngậm đồ chơi': ('carryToy', None)}
ACTIONS = {'vẫy tay': 'wave', 'chào': 'wave', 'gật đầu': 'nod', 'lắc đầu': 'shake', 'vỗ tay': 'clap', 'giơ ngón cái': 'thumbsUp', 'like': 'thumbsUp',
           'suy nghĩ': 'ponder', 'khoanh tay': 'crossArms', 'chống nạnh': 'handsOnHips', 'nhún vai': 'shrug', 'reo': 'cheer', 'ăn mừng': 'cheer',
           'cúi chào': 'bow', 'gãi đầu': 'scratchHead', 'xem đồng hồ': 'checkWatch', 'giới thiệu': 'introduce', 'gọi': 'callOut', 'thở phào': 'relief',
           'giật mình': 'startle', 'nhìn quanh': 'lookAround', 'vội': 'hurry', 'chê': 'thumbsDown', 'ra hiệu dừng': 'stopSign', 'lắc ngón tay': 'fingerWag',
           'vẫy lại gần': 'beckon', 'bắn tim': 'fingerHeart', 'chữ v': 'vSign', 'ngồi xuống': 'sitDown', 'đứng dậy': 'standUp', 'quỳ': 'kneel',
           'vẫy đuôi': 'wagTail', 'sủa': 'bark', 'ngồi': 'sit', 'nhảy': 'jump', 'xin': 'beg', 'bắt tay': 'givePaw', 'đánh hơi': 'sniff', 'kêu': 'meow',
           'meo': 'meow', 'gừ gừ': 'purr', 'liếm chân': 'lickPaw', 'vươn vai': 'stretch', 'xù lông': 'hiss', 'quẫy đuôi': 'tailSwish', 'vồ': 'pounce',
           'nghiêng đầu': 'tiltHead', 'nằm': 'lieDown', 'ngủ': 'sleep', 'mệt': 'unwell', 'ốm': 'unwell', 'gãi': 'scratchItch', 'gãi ngứa': 'scratchItch',
           'đi khập khiễng': 'limp', 'khập khiễng': 'limp', 'run': 'tremble', 'ăn': 'eat', 'uống nước': 'drink', 'ho': 'cough', 'há miệng': 'openMouth',
           'rũ nước': 'shakeOff', 'hắt hơi': 'sneeze', 'thở hổn hển': 'pant', 'ngáp': 'yawn', 'dụi': 'rub', 'mừng': 'greet', 'rủ chơi': 'play', 'nhai': 'chew',
           'nhảy cóc': 'hop', 'giậm chân': 'thump', 'đứng yên': 'idle', 'chờ': 'idle', 'rọi đèn pin': 'shine', 'bật đèn pin': 'shine',
           'lăn ngửa': 'rollOver', 'lăn': 'rollOver', 'đuổi đuôi': 'chaseTail', 'nhào': 'knead', 'nhào bột': 'knead', 'nhồi': 'knead',
           'gặm cà rốt': 'eatCarrot', 'ăn cà rốt': 'eatCarrot',
           # đợt 35: hồ sơ & phim X-quang (người)
           'đọc bệnh án': 'readChart', 'xem bệnh án': 'readChart', 'đọc hồ sơ': 'readChart', 'xem hồ sơ': 'readChart',
           'chỉ phim': 'showXray', 'chỉ phim x-quang': 'showXray', 'xem phim x-quang': 'showXray', 'chỉ x-quang': 'showXray'}
ACTIONS.update(ACTIONS_DOG)       # đợt 40 A
# ĐỢT 39 B — sáu cử chỉ thường ngày không đạo cụ. "cười" vẫn là TÂM TRẠNG ("tên (cười): lời"); "[cười lớn]" / "[cười ha hả]" trong ngoặc
# vuông là ĐỘNG TÁC cười cả người (`laugh`: ngửa đầu, vai rung, tay ôm bụng) — xem BRACKET_FIRST. "(cười lớn)" trong ngoặc tròn vẫn là nét mặt.
ACTIONS.update({'cười lớn': 'laugh', 'cười ha hả': 'laugh', 'lau nước mắt': 'wipeTears', 'chùi nước mắt': 'wipeTears', 'che mặt': 'facepalm',
                'ôm trán': 'facepalm', 'facepalm': 'facepalm', 'suỵt': 'shush', 'ra hiệu im lặng': 'shush', 'ok': 'okSign', 'ra dấu ok': 'okSign',
                'giơ tay chào': 'salute', 'chào kiểu quân đội': 'salute', 'salute': 'salute'})
# ĐỢT 42 D — cả thân: "[chạy]" chạy tại chỗ, "bé → chó: chạy tới" chạy tới đứng cạnh nó (TARGETED_RUN), "[nhảy lên]" / "[nhảy cẫng]" nhảy
# mừng, "[nhảy múa]" / "[quẩy]" nhảy múa. "[nhảy]" của NGƯỜI là nhảy múa (PERSON_ACTIONS); của THÚ vẫn là `jump` (chó nhảy chồm).
JUMP_ONTO75 = re.compile(r'^nhảy (?:(xuống)(?: (?:sàn|đất))?|(?:lên|tót lên|phóng lên) (bàn|ghế|sofa|quầy|ghế đá|bàn nước|chõng|chõng tre))$')          # đợt 75: thú nhảy lên / xuống đồ đạc
JUMP_WORDS74 = ('gọi lên đùi', 'vỗ đùi gọi', 'cho nhảy lên đùi')          # đợt 74: người ngồi gọi con vật nhảy lên đùi — ['carry', '@pet', {'jump': True}]
ACTIONS.update({'chạy': 'run', 'chạy tại chỗ': 'run', 'nhảy lên': 'jump', 'nhảy cẫng': 'jump', 'nhảy cẫng lên': 'jump', 'nhảy mừng': 'jump',
                'nhảy múa': 'dance', 'quẩy': 'dance', 'nhảy nhót': 'dance', 'múa': 'dance'})
PERSON_ACTIONS = {'nhảy': 'dance'}
# Bước tại chỗ và lo lắng bồn chồn (người). "đi dạo" để dành cho dắt chó (`walkOnLeash`); "lo lắng" vẫn là TÂM TRẠNG.
# `walkForward` / `walkAway` / `speak` không có từ tiếng Việt: hai cái đầu dời / giấu nhân vật (cảnh dùng "enter" / "exit"), `speak` là lời thoại.
ACTIONS.update({'đi đều': 'march', 'diễu hành': 'march', 'đi thong thả': 'stroll', 'tản bộ': 'stroll', 'bước tại chỗ': 'stepInPlace',
                'dậm chân tại chỗ': 'stepInPlace', 'bồn chồn': 'worry', 'lo âu': 'worry', 'xoắn tay lo lắng': 'worry'})
TARGETED_RUN = {'chạy tới': ('run', None), 'chạy lại': ('run', None), 'chạy đến': ('run', None), 'chạy lại gần': ('run', None), 'chạy về phía': ('run', None)}
SING_WORDS85 = {'hát', 'ca', 'hát hò', 'sing'}          # đợt 85: "bé (hát): lời bài hát"
MIC_WORDS85 = {'micro', 'mic', 'cầm micro', 'mi-crô'}     # đợt 85: "bé (hát, micro): …" — cầm micro
BRACKET_FIRST = {'cười lớn'}              # trong "[…]": từ này vừa là tâm trạng vừa là động tác — ưu tiên ĐỘNG TÁC
TARGETED = {'cho thuốc': ('giveTreat', {'kind': 'pill'}), 'uống thuốc': ('giveTreat', {'kind': 'pill'}), 'cho bánh': ('giveTreat', None), 'cho ăn': ('giveTreat', None),
            'vuốt ve': ('stroke', None), 'xoa đầu': ('stroke', None), 'khám': ('examine', None), 'soi đèn': ('examine', None), 'rọi đèn': ('shine', None), 'rọi đèn pin': ('shine', None), 'soi đèn pin': ('shine', None), 'bế': ('carry', None), **{word: ('carry', {'jump': True}) for word in JUMP_WORDS74},
            'chải lông': ('brush', None), 'tiêm': ('inject', None), 'nghe tim': ('listen', None), 'bắt tay': ('handshake', None), 'chỉ vào': ('point', None),
            'chỉ': ('point', None), 'đưa': ('handOver', None), 'trao': ('handOverPet', None), 'dắt': ('leash', None), 'nhìn': ('face', None),
            # đợt 35: băng chân, đeo loa chống liếm — còn lại trên con vật
            'băng chân': ('bandage', None), 'băng bó': ('bandage', None), 'quấn băng': ('bandage', None), 'băng': ('bandage', None),
            'đeo loa': ('putCone', None), 'đeo vòng chống liếm': ('putCone', None), 'đeo vòng cổ chống liếm': ('putCone', None),
            'liếm': ('lick', None), 'liếm tay': ('lick', None), 'liếm mặt': ('lick', None), 'nấp': ('hide', None), 'trốn': ('hide', None), 'nấp sau': ('hide', None)}
TARGETED.update(TARGETED_DOG)      # đợt 40 A
TARGETED.update(TARGETED_RUN)      # đợt 42 D
# ĐỢT 39 A — quầy thu ngân & quầy cà phê: trả tiền (quét mã QR / quẹt thẻ), thối tiền, đóng dấu thẻ, rót nước, lau quầy. Người làm tự có đồ cần cầm
# (điện thoại, thẻ ngân hàng, xấp tiền, thẻ tích điểm, cốc) — xem `needs` bên dưới; người nhận có sẵn món đồ đang cất (tools/scene.py).
TARGETED.update({'thối tiền': ('giveChange', None), 'trả tiền thừa': ('giveChange', None), 'đóng dấu': ('stampCard', None), 'đóng dấu thẻ': ('stampCard', None)})
ACTIONS.update({'trả tiền': 'payByQR', 'quét mã': 'payByQR', 'quét qr': 'payByQR', 'quét mã qr': 'payByQR', 'thanh toán': 'payByQR', 'quẹt thẻ': 'payByCard',
                'đóng dấu': 'stampCard', 'đóng dấu thẻ': 'stampCard', 'rót nước': 'pourDrink', 'pha cà phê': 'pourDrink', 'rót': 'pourDrink', 'lau bàn': 'wipeCounter', 'lau quầy': 'wipeCounter'})
# ĐỢT 35 — phòng khám: cân (bế con vật đặt lên cân — cảnh tự có một cái cân "can" cạnh người cân), đo nhiệt độ, cho uống thuốc
# (một tay giữ đầu, một tay đưa viên thuốc vào mõm). "cho thuốc" vẫn là đưa viên thuốc như bánh thưởng (`giveTreat`).
TARGETED.update({'cân': ('weigh', 'can'), 'cân ký': ('weigh', 'can'), 'đo nhiệt độ': ('takeTemp', None), 'đo nhiệt': ('takeTemp', None), 'cặp nhiệt': ('takeTemp', None),
                 'cho uống thuốc': ('givePill', None), 'bón thuốc': ('givePill', None)})
# ĐỢT 38 A — cắt móng, nhỏ mắt, vệ sinh tai, quét chip (hai tay trên con vật). "quét chip 900 123 456 789": mã chip hiện trên thẻ.
TARGETED.update({'cắt móng': ('clipNails', None), 'cắt móng chân': ('clipNails', None), 'cắt móng tay': ('clipNails', None),
                 'nhỏ mắt': ('eyeDrops', None), 'nhỏ thuốc mắt': ('eyeDrops', None), 'nhỏ thuốc vào mắt': ('eyeDrops', None),
                 'vệ sinh tai': ('cleanEars', None), 'lau tai': ('cleanEars', None), 'làm sạch tai': ('cleanEars', None),
                 'quét chip': ('scanChip', None), 'kiểm tra chip': ('scanChip', None), 'đọc chip': ('scanChip', None)})
CHIP_VERB = re.compile(r'^(quét chip|kiểm tra chip|đọc chip)\s+(?:mã\s+|số\s+)?([0-9][0-9 .-]{2,22}[0-9])$')
# ĐỢT 38 C — HAI NGƯỜI VỚI NHAU (đích là một người): đập tay, ôm, vỗ vai / an ủi, thì thầm / nói nhỏ, đưa túi thuốc (người đưa tự có túi
# thuốc trong tay, người nhận tự có túi đang cất — tools/scene.py). Người kia làm phần của mình cùng lúc.
TARGETED.update({'đập tay': ('highFive', None), 'high five': ('highFive', None), 'ôm': ('hug', None), 'vỗ vai': ('patShoulder', None),
                 'an ủi': ('patShoulder', None), 'thì thầm': ('whisper', None), 'nói nhỏ': ('whisper', None),
                 'đưa túi thuốc': ('handOverBag', None), 'đưa thuốc': ('handOverBag', None)})
# ĐỢT 37 — COMBO: một câu cho cả một chuỗi động tác (bảng chung ở runtime/combos.js, khoá "vi"). Combo không đích viết trong
# ngoặc ("lễ tân: [chào khách]"); combo có đích viết "→" ("bác sĩ → chó: khám tổng quát", "bác sĩ → chó → bé trai: trả thú").
sys.path.insert(0, HERE)
from scene import COMBOS, expand_combos       # noqa: E402
from scenelib.schema import CAT_BREEDS, CAT_BREEDS_52B       # noqa: E402
from scenelib import people120       # noqa: E402  — đợt 120: mã người đã có
from scenelib.actions import BIG_PETS52       # noqa: E402  — đợt 154: chó to không bế ôm được
# ĐỢT 162: việc khám / chữa làm trên BÀN KHÁM (phòng khám: con vật không ghi chỗ thì lên bàn).
TABLE_CARE162 = {'examine', 'inject', 'listen', 'givePill', 'takeTemp', 'shine', 'checkGums', 'cleanEars', 'eyeDrops', 'drawBlood', 'cleanWound', 'bandage',
                 'palpate', 'flexLeg', 'takePulse', 'scanChip', 'removeStitches', 'shaveSpot', 'dentalScale', 'oralSyringe', 'rapidTest', 'useUltrasound',
                 'laserTherapy', 'spotOn', 'putCone'}
# ĐỢT 38 B — phối hợp và chuẩn bị ở phòng khám: giữ con vật cho người khác làm ("cùng lúc: y tá → chó: giữ | bác sĩ → chó: tiêm"),
# rửa tay, đeo / tháo găng tay ("bác sĩ: [rửa tay, đeo găng]").
TARGETED.update({'giữ': ('restrain', None), 'giữ con vật': ('restrain', None), 'giữ chặt': ('restrain', None)})
# ĐỢT 50 C — CHO ĂN và LỒNG VẬN CHUYỂN: "bé → chó: cho ăn" / "đặt bát" / "cho uống nước"; "y tá → mèo: cho vào lồng" (… "rồi xách"), "thả ra khỏi lồng";
# "chủ: [xách lồng]", "[đặt lồng xuống]". Lồng tự thêm vào bối cảnh (`CARRIER_NAME`, cạnh người đầu tiên dùng, phía không có con vật).
TARGETED.update({'đặt bát': ('serveBowl', None), 'đặt bát ăn': ('serveBowl', None), 'cho ăn': ('serveBowl', None), 'đổ hạt': ('serveBowl', None), 'đổ thức ăn': ('serveBowl', None),
                 'cho uống': ('serveBowl', {'food': 'water'}), 'cho uống nước': ('serveBowl', {'food': 'water'}), 'đặt bát nước': ('serveBowl', {'food': 'water'}), 'rót nước': ('serveBowl', {'food': 'water'}),
                 'nhặt bát': ('pickUp', {'item': 'bowl'}), 'dọn bát': ('pickUp', {'item': 'bowl'}),
                 'cho vào lồng': ('putInCarrier', None), 'bỏ vào lồng': ('putInCarrier', None), 'đặt vào lồng': ('putInCarrier', None),
                 'cho vào lồng rồi xách': ('putInCarrier', {'carry': True}), 'bỏ vào lồng rồi xách': ('putInCarrier', {'carry': True}), 'cho vào lồng xách đi': ('putInCarrier', {'carry': True}),
                 'thả ra khỏi lồng': ('takeOutOfCarrier', None), 'cho ra khỏi lồng': ('takeOutOfCarrier', None), 'thả ra': ('takeOutOfCarrier', None), 'mở lồng': ('takeOutOfCarrier', None)})
ACTIONS.update({'thả xuống': 'putDown', 'đặt xuống': 'putDown', 'cho xuống': 'putDown'})      # đợt 74: "bà: [thả xuống]" — đặt con vật đang bế (hay đang nằm trên đùi) xuống
LAPTOP_WORDS76 = ('ngồi lên laptop', 'ngồi lên bàn phím', 'nằm lên bàn phím', 'ngồi lên máy tính', 'chiếm laptop', 'mèo chiếm laptop', 'mèo ngồi lên máy tính', 'mèo phá làm việc')
LAPTOP_DESK76, LAPTOP_PET76 = (-300, -620), (-330, -330)          # lễ tân sau quầy (chỗ gợi ý của bối cảnh) · con mèo trước quầy, dưới cái laptop (x −430)
ACTIONS.update({word: 'sitOnLaptop' for word in LAPTOP_WORDS76[:5]})      # đợt 76: "mèo: [ngồi lên laptop]" (đứng trên mặt hộp có laptop)
ACTIONS.update({'xách lồng': 'pickUpCarrier', 'xách lồng lên': 'pickUpCarrier', 'nhấc lồng': 'pickUpCarrier', 'đặt lồng xuống': 'putDownCarrier', 'đặt lồng': 'putDownCarrier', 'để lồng xuống': 'putDownCarrier'})
CARRIER_NAME = 'long'                                    # tên cái lồng vận chuyển tự thêm vào bối cảnh khi có lượt dùng lồng
ACTIONS.update({'tháo dây': 'unleash', 'tháo dây dắt': 'unleash', 'tháo xích': 'unleash'})          # đợt 49 C — sau "dắt đi dạo" (dây vẫn móc)
ACTIONS.update({'rửa tay': 'washHands', 'đeo găng': 'putOnGloves', 'đeo găng tay': 'putOnGloves', 'tháo găng': 'takeOffGloves', 'tháo găng tay': 'takeOffGloves'})
COMBO_WORDS = {word: name for name, combo in COMBOS.items() for word in combo.get('vi', [])}
SCALE_NAME = 'can'                                       # tên cái cân tự thêm vào bối cảnh khi có lượt "cân"
MARKS = {'!': '!', '?': '?', 'tim': 'heart', 'zzz': 'zzz', 'mồ hôi': 'sweat', 'giận': 'anger', 'nhạc': 'music', 'chóng mặt': 'dizzy'}
ACTIONS.update({'rửa mặt': 'groomFace', 'liếm lông': 'groomFace', 'nằm ổ bánh mì': 'loaf', 'nằm cuộn': 'loaf', 'chớp mắt chậm': 'slowBlink', 'vờn': 'batToy', 'vờn đồ chơi': 'batToy',
                'cong lưng': 'archBack', 'dựng lông': 'archBack', 'chui hộp': 'sitInBox', 'ngồi trong hộp': 'sitInBox', 'nhảy vui': 'binky', 'binky': 'binky',
                'nằm vật ra': 'flop', 'nằm nghiêng': 'flop', 'đứng hai chân': 'periscope', 'ngóng': 'periscope', 'giật mũi': 'noseTwitch', 'hít hít': 'noseTwitch'})      # ĐỢT 40 B — mèo & thỏ
HEAD_KEYS = ('bối cảnh', 'máy', 'khung', 'phụ đề', 'mở đầu', 'kết thúc', 'logo', 'nhạc', 'âm lượng nhạc', 'ánh sáng')
LIGHTS = {'ngày': 'day', 'ban ngày': 'day', 'chiều': 'evening', 'chạng vạng': 'evening', 'tối': 'night', 'đêm': 'night', 'ban đêm': 'night'}
# ĐỢT 40 C — thú ở phòng khám: sợ run trên bàn khám, giãy trong tay người bế, lừ đừ sau thuốc mê, cào cái loa chống liếm.
ACTIONS.update({'run sợ': 'shiverAtVet', 'sợ run': 'shiverAtVet', 'giãy': 'struggle', 'giãy giụa': 'struggle', 'vùng vẫy': 'struggle', 'lừ đừ': 'groggy', 'chưa tỉnh thuốc': 'groggy', 'mơ màng': 'groggy', 'cào loa': 'pawAtCone', 'gỡ loa': 'pawAtCone'})
SWITCHES = {'bật đèn': 'on', 'tắt đèn': 'off'}
TARGETED.update({'tắm': ('bathPet', None), 'tắm cho': ('bathPet', None), 'tắm rửa': ('bathPet', None), 'đánh răng': ('brushTeeth', None), 'đánh răng cho': ('brushTeeth', None),
                 'chải răng': ('brushTeeth', None), 'lau khô': ('towelDry', None), 'lau khô lông': ('towelDry', None), 'lau khô cho': ('towelDry', None)})      # ĐỢT 42 F — tắm (con vật tự vào chậu tắm), đánh răng, lau khô bằng khăn
# ĐỢT 49 B — sấy lông (vòi máy sấy, lông khô bông), tỉa lông bằng kéo (mặc định) hay tông-đơ ("cạo lông", "... bằng tông đơ").
TARGETED.update({'sấy': ('blowDry', None), 'sấy lông': ('blowDry', None), 'sấy khô': ('blowDry', None), 'sấy khô lông': ('blowDry', None), 'sấy cho': ('blowDry', None),
                 'tỉa lông': ('trimFur', None), 'cắt tỉa': ('trimFur', None), 'cắt tỉa lông': ('trimFur', None), 'cắt lông': ('trimFur', None), 'tỉa lông bằng kéo': ('trimFur', None),
                 'cạo lông': ('trimFur', {'tool': 'clipper'}), 'tông đơ': ('trimFur', {'tool': 'clipper'}), 'tỉa lông bằng tông đơ': ('trimFur', {'tool': 'clipper'}),
                 'cắt lông bằng tông đơ': ('trimFur', {'tool': 'clipper'}), 'tỉa lông bằng tông-đơ': ('trimFur', {'tool': 'clipper'})})
# ĐỢT 50 A — phòng khám: sờ nắn bụng / sườn, siêu âm (con vật nằm nghiêng; xe đẩy siêu âm của bối cảnh nếu có), soi kính hiển vi (kính của bối cảnh
# nếu có), con vật tự nằm nghiêng. ("nằm nghiêng" của thỏ vẫn là `flop`.)
TARGETED.update({'sờ bụng': ('palpate', None), 'sờ nắn': ('palpate', None), 'sờ nắn bụng': ('palpate', None), 'nắn bụng': ('palpate', None), 'khám bụng': ('palpate', None),
                 'sờ sườn': ('palpate', {'part': 'flank'}), 'sờ nắn sườn': ('palpate', {'part': 'flank'}), 'khám sườn': ('palpate', {'part': 'flank'}),
                 'siêu âm': ('useUltrasound', None), 'siêu âm bụng': ('useUltrasound', None), 'siêu âm cho': ('useUltrasound', None)})
ACTIONS.update({'soi kính hiển vi': 'lookMicroscope', 'xem kính hiển vi': 'lookMicroscope', 'nhìn kính hiển vi': 'lookMicroscope', 'soi kính': 'lookMicroscope',
                'nằm phơi bụng': 'lieOnSide', 'nằm nghiêng sang bên': 'lieOnSide', 'nằm nghiêng ra': 'lieOnSide'})
# ĐỢT 50 B — CỬA HÀNG THÚ CƯNG: "khách: [lấy túi hạt trên kệ cao]" → ["takeFromShelf", { "item", "level" }] (làm điệu bộ cạnh người — kệ có tên của bối cảnh 3D
# thì viết tay trong scene.json: ["takeFromShelf", "@ke_hang", …]); "thu ngân: [quét mã vạch]" quét món hàng đang cầm; "thu ngân → khách: quét mã" nhận món hàng
# khách đưa rồi quét (khách đưa cùng lúc). "quét mã" một mình vẫn là trả tiền bằng QR (đợt 39 A).
GOODS_50B = {'hàng': 'foodBag', 'túi hạt': 'foodBag', 'hạt': 'foodBag', 'thức ăn': 'foodBag', 'bánh thưởng': 'treatBox', 'hộp bánh thưởng': 'treatBox', 'hộp bánh': 'treatBox',
             'lon pate': 'can', 'pate': 'can', 'lon': 'can'}
SHELF_LEVELS_50B = {'': 'middle', ' giữa': 'middle', ' tầng giữa': 'middle', ' cao': 'high', ' tầng cao': 'high', ' trên cao': 'high', ' dưới': 'low', ' thấp': 'low', ' tầng dưới': 'low'}
ACTIONS.update({f'lấy {goods}{place}{level}': ['takeFromShelf', {'item': item, 'level': height}] for goods, item in GOODS_50B.items() for place in ('', ' kệ', ' trên kệ', ' ở kệ', ' trên giá')
                for level, height in SHELF_LEVELS_50B.items()})
ACTIONS.update({'quét mã vạch': 'scanBarcode', 'quét mã sản phẩm': 'scanBarcode', 'quét mã hàng': 'scanBarcode', 'quét barcode': 'scanBarcode'})
TARGETED.update({'quét mã': ('scanBarcode', None), 'quét mã vạch': ('scanBarcode', None), 'quét mã hàng': ('scanBarcode', None), 'quét mã cho': ('scanBarcode', None), 'quét barcode': ('scanBarcode', None)})
# ĐỢT 54 — QUẦY LỄ TÂN: "lễ tân → khách: cho xem lịch hẹn" (máy tính bảng, ngón trỏ chỉ ngày hẹn), "khách → lễ tân: ký tên", "lễ tân → khách: in hoá đơn",
# "bác sĩ → chủ: cho xem sổ tiêm" (mở sổ, chỉ dòng hẹn tiêm nhắc). Đồ cầm (máy tính bảng, bìa kẹp, tờ hoá đơn, sổ tiêm) công cụ dựng cảnh tự cho — cất sẵn.
SCREENS_54 = {'màn hình': None, 'máy tính bảng': None, 'lịch hẹn': 'calendar', 'lịch hẹn trên máy': 'calendar', 'hồ sơ trên máy': 'record', 'hồ sơ điện tử': 'record',
              'phim x-quang trên máy': 'xray', 'phim trên máy': 'xray', 'phiếu ký tên': 'sign'}
WORDS_54 = {f'{verb} {thing}': ('showScreen', {'screen': screen} if screen else None) for verb in ('cho xem', 'khoe', 'chỉ') for thing, screen in SCREENS_54.items()}
WORDS_54.update({word: ('signForm', None) for word in ('ký tên', 'ký giấy', 'ký xác nhận', 'ký phiếu', 'ký vào phiếu', 'ký giấy đồng ý')})
WORDS_54.update({word: ('printReceipt', None) for word in ('in hoá đơn', 'in hóa đơn', 'in bill', 'in phiếu thu', 'xé hoá đơn', 'xé hóa đơn')})
WORDS_54.update({word: ('vaccineCard', None) for word in ('cho xem sổ tiêm', 'xem sổ tiêm', 'chỉ sổ tiêm', 'dặn lịch tiêm nhắc', 'chỉ lịch tiêm nhắc', 'cho xem lịch tiêm', 'chỉ ngày tái chủng')})
ACTIONS.update({word: [name, options] if options else name for word, (name, options) in WORDS_54.items()})
TARGETED.update(WORDS_54)
# ĐỢT 55 — THỦ THUẬT: "bác sĩ → chó: lấy máu" (kim ở chân trước, máu lên ống), "→ mèo: bơm thuốc" (ống bơm không kim ở khoé miệng), "→ chó: nhỏ gáy"
# (tuýp thuốc ve rận), "→ chó: đeo rọ mõm" / "tháo rọ mõm" (chó, mèo — thỏ không), "bác sĩ → chủ: test nhanh" (khay test: chỉ vạch C; "test nhanh dương tính":
# hai vạch C + T — không có chữ chẩn đoán). Không có "→": test một mình. Ống tiêm, tuýp, rọ, khay test rig tự cho.
WORDS_55 = {word: ('drawBlood', None) for word in ('lấy máu', 'lấy mẫu máu', 'rút máu', 'lấy máu xét nghiệm')}
WORDS_55.update({word: ('oralSyringe', None) for word in ('bơm thuốc', 'bơm thuốc nước', 'cho uống thuốc nước', 'bơm thuốc vào miệng', 'cho uống siro')})
WORDS_55.update({word: ('spotOn', None) for word in ('nhỏ gáy', 'nhỏ thuốc gáy', 'nhỏ ve', 'nhỏ thuốc ve', 'nhỏ thuốc ve rận', 'nhỏ thuốc trị ve')})
WORDS_55.update({word: ('putMuzzle', None) for word in ('đeo rọ mõm', 'đeo rọ', 'đeo rọ mõm cho')})
WORDS_55.update({word: ('removeMuzzle', None) for word in ('tháo rọ mõm', 'tháo rọ', 'gỡ rọ mõm', 'tháo rọ mõm cho')})
for test in ('test nhanh', 'test nhanh bệnh', 'làm test nhanh', 'xét nghiệm nhanh'):
    WORDS_55[test] = ('rapidTest', None)
    for sign, result in (('âm tính', 'neg'), ('dương tính', 'pos')):
        WORDS_55[f'{test} {sign}'] = ('rapidTest', {'result': result})
TARGETED.update(WORDS_55)
# ĐỢT 56 — SPA & PHỤ KIỆN: "→ chó: thắt nơ" / "thắt nơ tím", "→ chó: xịt thơm", "→ chó: đeo khăn cổ đỏ", "→ chó: đeo yếm", "→ mèo: mặc áo vàng". Màu: hồng, đỏ,
# xanh (dương), vàng, xanh lá, tím. Món đồ CÒN LẠI trên con vật; dòng nhân vật: "chó (poodle, đeo nơ)" — có sẵn từ đầu.
COLORS_56 = {'': None, ' hồng': 'pink', ' đỏ': 'red', ' xanh': 'blue', ' xanh dương': 'blue', ' xanh da trời': 'blue', ' vàng': 'yellow', ' xanh lá': 'green', ' tím': 'purple'}
VERBS_56 = {'tieBow': ('thắt nơ', 'cột nơ', 'buộc nơ', 'đeo nơ', 'cài nơ'), 'putOnBandana': ('đeo khăn', 'đeo khăn cổ', 'thắt khăn', 'quàng khăn', 'đeo khăn tam giác'),
            'putOnHarness': ('đeo yếm', 'mặc yếm', 'đeo đai', 'đeo đai ngực', 'đeo dây yếm'), 'dressPet': ('mặc áo', 'mặc đồ', 'mặc quần áo', 'mặc áo cho')}
WORDS_56 = {f'{verb}{word}': (name, {'color': color} if color else None) for name, verbs in VERBS_56.items() for verb in verbs for word, color in COLORS_56.items()}
WORDS_56.update({word: ('sprayPerfume', None) for word in ('xịt thơm', 'xịt nước hoa', 'xịt dưỡng lông', 'xịt thơm cho', 'xịt nước hoa cho')})
TARGETED.update(WORDS_56)
WEAR_WORDS_56 = {'đeo nơ': 'bow', 'nơ': 'bow', 'khăn cổ': 'bandana', 'đeo khăn': 'bandana', 'đeo yếm': 'harness', 'yếm': 'harness', 'mặc áo': 'shirt', 'áo': 'shirt',
                 'đeo rọ mõm': 'muzzle', 'rọ mõm': 'muzzle'}      # tuỳ chọn ở dòng nhân vật: món có sẵn từ đầu (đợt 55: rọ mõm)
ACTIONS.update({word: ['rapidTest', options] if options else 'rapidTest' for word, (name, options) in WORDS_55.items() if name == 'rapidTest'})
# ĐỢT 57 — Ở NHÀ: "chủ → mèo: chơi cần câu" (lông vũ trước mặt, con vật vồ), "chủ: [xúc cát]" (khay cát mèo, người tự vẽ), "chủ: [nhặt phân]" (túi bọc tay);
# thú: "mèo: [nôn]", "[bỏ ăn]" (có "bát" trước mặt như "ăn"), "mèo: [đi vệ sinh]" (khay cát), "chó: [chờ ở cửa]".
TARGETED.update({word: ('playWand', None) for word in ('chơi cần câu', 'vờn cần câu', 'chơi lông vũ', 'nhử cần câu', 'chơi cần câu mèo', 'trêu bằng cần câu')})
ACTIONS.update({word: 'scoopLitter' for word in ('xúc cát', 'xúc cát mèo', 'dọn khay cát', 'dọn cát mèo', 'dọn khay vệ sinh', 'xúc khay cát')})
ACTIONS.update({word: 'pickUpPoop' for word in ('nhặt phân', 'dọn phân', 'hốt phân', 'nhặt phân chó', 'dọn phân chó', 'hốt phân chó')})
ACTIONS.update({word: 'vomit' for word in ('nôn', 'ói', 'nôn ói', 'ói mửa', 'nôn mửa')})
ACTIONS.update({word: 'refuseFood' for word in ('bỏ ăn', 'chán ăn', 'không chịu ăn', 'biếng ăn')})
ACTIONS.update({word: 'useLitter' for word in ('đi vệ sinh', 'đi khay cát', 'đi khay', 'đi vệ sinh khay cát')})
ACTIONS.update({word: 'waitAtDoor' for word in ('chờ ở cửa', 'đợi ở cửa', 'chờ chủ', 'đợi chủ', 'ngồi chờ ở cửa', 'ngồi đợi chủ', 'chờ chủ về', 'đợi chủ về')})
# ĐỢT 66 — MÈO NGHỊCH: "mèo: [gạt ly]", "[bắt chuột]", "[mang quà]", "[giật mình nhảy dựng]" (quả dưa leo), "[cào trụ]" — combo "mèo: [mèo nghịch]".
ACTIONS.update({word: 'knockOff' for word in ('gạt ly', 'gạt ly rơi', 'đẩy ly', 'hất ly', 'gạt đồ rơi', 'đẩy đồ rơi', 'hất đồ')})
ACTIONS.update({word: 'catchMouse' for word in ('bắt chuột', 'vồ chuột', 'bắt chuột đồ chơi')})
ACTIONS.update({word: 'bringGift' for word in ('mang quà', 'mang quà về', 'tha chuột về', 'tặng quà', 'ngậm chuột về')})
ACTIONS.update({word: 'startledJump' for word in ('giật mình nhảy dựng', 'nhảy dựng', 'giật mình vì dưa leo', 'sợ dưa leo', 'thấy dưa leo')})
ACTIONS.update({word: 'scratchPost' for word in ('cào trụ', 'mài móng', 'cào trụ cào', 'cào móng')})
# ĐỢT 67 — MÈO ĐỨNG HAI CHÂN NHƯ NGƯỜI: "mèo: [đứng hai chân]" (thỏ: vẫn là ngóng — `periscope`), "[đi hai chân]", "[chỉ tay]", "[khoanh tay]",
# "[ôm mặt]", "[khua tay]" (nói kèm cử chỉ), "[về bốn chân]" — combo "mèo: [mèo dạy đời]". "khoanh tay" / "ôm mặt" của người vẫn là của người.
ACTIONS.update({word: 'standUpright' for word in ('đứng bằng hai chân', 'đứng như người', 'đứng lên như người', 'đứng thẳng lên')})
ACTIONS.update({word: 'dropToFours' for word in ('về bốn chân', 'xuống bốn chân', 'hạ bốn chân')})
ACTIONS.update({word: 'walkUpright' for word in ('đi hai chân', 'đi bằng hai chân', 'đi như người')})
ACTIONS.update({word: 'pawPoint' for word in ('chỉ tay', 'giơ tay chỉ')})
ACTIONS.update({word: 'pawTalk' for word in ('khua tay', 'múa tay', 'khoa tay múa chân', 'nói như người', 'khua tay nói')})
ACTIONS.update({'ôm mặt': 'facepalm'})
# ĐỢT 162: cách nói tự nhiên còn thiếu — "mèo: [kêu meo]", "chó: [gâu gâu]", "bác sĩ → mèo: cho ăn bánh thưởng" (trước đây: không biết hành động).
ACTIONS.update({'kêu meo': 'meow', 'meo meo': 'meow', 'kêu meo meo': 'meow', 'gâu gâu': 'bark', 'sủa gâu gâu': 'bark', 'kêu gâu gâu': 'bark'})
TARGETED.update({'cho bánh thưởng': ('giveTreat', None), 'cho ăn bánh thưởng': ('giveTreat', None), 'cho ăn bánh': ('giveTreat', None), 'thưởng bánh': ('giveTreat', None)})
CAT_ACTIONS = {'đứng hai chân': 'standUpright'}          # chữ mà MÈO làm khác loài khác ("đứng hai chân" của thỏ là ngóng)
# ĐỢT 58 — LỄ TÂN & PHẦN MỀM: "lễ tân → khách: quét mã check-in" (khách cho xem mã QR trên điện thoại cùng lúc — điện thoại công cụ dựng cảnh tự cho, cất sẵn),
# "khách → lễ tân: cho xem mã QR", "lễ tân: [nghe điện thoại bàn]" (máy reo trên quầy, nhấc ống nghe, nghe), "khách: [lấy số]" (cây lấy số, bấm, xé vé),
# "lễ tân: [dán nhãn]" (nhãn lên túi thuốc — túi công cụ tự cho, cất sẵn; "đưa túi thuốc" sau đó trao cho khách).
TARGETED.update({word: ('scanCustomerQR', None) for word in ('quét mã check-in', 'quét mã checkin', 'quét mã QR', 'quét QR', 'quét mã qr', 'quét qr', 'check-in', 'checkin', 'quét mã QR check-in', 'quét mã đặt lịch')})
TARGETED.update({word: ('showQR', None) for word in ('cho xem mã QR', 'cho xem mã qr', 'đưa mã QR', 'đưa mã qr', 'cho quét mã', 'đưa điện thoại cho quét', 'chìa mã QR')})
ACTIONS.update({word: 'scanCustomerQR' for word in ('quét mã check-in', 'quét mã checkin')})      # một mình: "quét mã qr" / "quét qr" vẫn là trả tiền (payByQR)
ACTIONS.update({word: 'showQR' for word in ('cho xem mã QR', 'cho xem mã qr', 'đưa mã QR', 'đưa mã qr', 'chìa mã QR')})
ACTIONS.update({word: 'answerDeskPhone' for word in ('nghe điện thoại bàn', 'nghe điện thoại', 'nhấc máy', 'nghe máy', 'bắt máy', 'nhấc điện thoại', 'trả lời điện thoại')})
ACTIONS.update({word: 'takeQueueNumber' for word in ('lấy số', 'lấy số thứ tự', 'bấm lấy số', 'lấy vé', 'lấy vé xếp hàng', 'bấm số thứ tự')})
ACTIONS.update({f'lấy số {n}': ['takeQueueNumber', {'number': n}] for n in range(1, 100)})
ACTIONS.update({word: 'labelMedicine' for word in ('dán nhãn', 'dán nhãn thuốc', 'dán nhãn túi thuốc', 'dán nhãn lên túi', 'dán tem thuốc')})
# ĐỢT 59 — TRƯỚC CA MỔ: "bác sĩ → chó: cạo lông chân" (tông đơ nhỏ dọc ống chân trước — "cạo lông" một mình vẫn là tỉa lông bằng tông đơ), "→ chó: sát trùng"
# (bông i-ốt trong kẹp), "→ mèo: thở oxy" (mặt nạ trên mõm), "bác sĩ: [rút thuốc]" (lọ và xi lanh — một mình, không cần con vật).
TARGETED.update({word: ('shaveSpot', None) for word in ('cạo lông chân', 'cạo chân', 'cạo lông ống chân', 'cạo chỗ tiêm', 'cạo lông chỗ tiêm', 'cạo lông chuẩn bị mổ', 'cạo lông trước mổ')})
TARGETED.update({word: ('disinfect', None) for word in ('sát trùng', 'sát khuẩn', 'bôi i-ốt', 'bôi iốt', 'bôi povidine', 'sát trùng chân', 'sát trùng chỗ cạo', 'sát trùng da')})
TARGETED.update({word: ('oxygenMask', None) for word in ('thở oxy', 'cho thở oxy', 'đeo mặt nạ oxy', 'úp mặt nạ oxy', 'chụp mặt nạ oxy', 'thở oxy cho')})
ACTIONS.update({word: 'fillSyringe' for word in ('rút thuốc', 'rút thuốc vào xi lanh', 'rút thuốc vào ống tiêm', 'hút thuốc vào xi lanh', 'lấy thuốc vào xi lanh', 'chuẩn bị ống tiêm')})
# ĐỢT 60 — SAU CA MỔ, PHÒNG HỒI SỨC: "bác sĩ → chó: bắt mạch" (hai ngón trên sườn, tay kia giơ đồng hồ), "→ mèo: xem lợi" (vén môi, lợi hồng — chó, mèo),
# "→ chó: đắp chăn" (chăn xanh trải dọc lưng — còn lại trên con vật).
TARGETED.update({word: ('takePulse', None) for word in ('bắt mạch', 'đếm mạch', 'đo mạch', 'bắt mạch cho', 'đếm nhịp tim')})
TARGETED.update({word: ('checkGums', None) for word in ('xem lợi', 'kiểm tra lợi', 'xem nướu', 'kiểm tra nướu', 'vén môi xem lợi', 'xem màu lợi')})
TARGETED.update({word: ('coverBlanket', None) for word in ('đắp chăn', 'đắp chăn cho', 'đắp mền', 'phủ chăn', 'trùm chăn', 'đắp khăn ấm')})
# ĐỢT 61 — NẰM VIỆN: "bác sĩ → chó: truyền dịch" (cây treo dịch, túi trên móc, dây dán ở chân — còn lại), "→ mèo: cho bú bình" (bình sữa ở miệng, con vật
# lim dim bú), "bác sĩ: [thử sữa]" (giọt sữa trên cổ tay — một mình, không cần con vật).
TARGETED.update({word: ('hangDrip', None) for word in ('truyền dịch', 'treo dịch truyền', 'treo bình truyền', 'cắm dịch truyền', 'truyền nước', 'treo dịch')})
TARGETED.update({word: ('bottleFeed', None) for word in ('cho bú bình', 'cho bú', 'bú bình', 'cho uống sữa bình', 'cho bú sữa')})
ACTIONS.update({word: 'testMilk' for word in ('thử sữa', 'thử sữa trên cổ tay', 'nhỏ sữa thử', 'thử độ ấm sữa', 'thử nhiệt độ sữa')})
# ĐỢT 71 — TÁI KHÁM: "bác sĩ → chó: rửa vết thương" (miếng gạc chấm vết thương đỏ ở sườn — vết bẩn hết), "→ mèo: cắt chỉ" (kéo cắt từng mũi chỉ xanh
# trên vết mổ đã lành), "→ chó: cạo vôi răng" (vén môi, cây cạo cào cao răng vàng — chó, mèo).
TARGETED.update({word: ('cleanWound', None) for word in ('rửa vết thương', 'lau vết thương', 'chấm vết thương', 'rửa vết thương cho', 'làm sạch vết thương', 'thay băng')})
TARGETED.update({word: ('removeStitches', None) for word in ('cắt chỉ', 'cắt chỉ vết mổ', 'tháo chỉ', 'gỡ chỉ', 'cắt chỉ khâu')})
TARGETED.update({word: ('dentalScale', None) for word in ('cạo vôi răng', 'cạo cao răng', 'lấy cao răng', 'lấy vôi răng', 'cạo răng')})
# ĐỢT 73 — VẬT LÝ TRỊ LIỆU: "bác sĩ → chó: gập duỗi chân" (đỡ bàn chân trước, duỗi ra co về), "→ mèo: xoa bóp" (xoa vòng ở gáy, con vật lim dim),
# "→ chó: chiếu laser" (bút laser trên sườn, đốm đỏ phát sáng).
TARGETED.update({word: ('flexLeg', None) for word in ('gập duỗi chân', 'co duỗi chân', 'tập chân', 'tập vận động chân')})
TARGETED.update({word: ('xrayPosition', None) for word in ('đặt tư thế chụp', 'giữ chụp x-quang', 'đặt nằm chụp', 'giữ nằm chụp phim')})      # đợt 77: "bác sĩ → chó: đặt tư thế chụp"
TARGETED.update({word: ('massagePet', None) for word in ('xoa bóp', 'mát xa', 'massage', 'bóp vai', 'xoa vai')})
TARGETED.update({word: ('laserTherapy', None) for word in ('chiếu laser', 'chiếu đèn laser', 'trị liệu laser', 'laser')})
# ĐỢT 68 — ĐỜI SỐNG TRONG NHÀ (người, một mình): "mẹ: [ăn cơm]" (chén cơm, đôi đũa), "[nấu ăn]" (bếp ga mini, chảo, xẻng), "[quét nhà]" (chổi cán dài,
# đống rác), "[quạt]" (quạt nan bên má), "[tưới cây]" (bình tưới, chậu cây), "[phơi đồ]" (dây phơi, rổ áo). Mỗi việc tự vẽ đồ của nó.
ACTIONS.update({word: 'eatWithChopsticks' for word in ('ăn cơm', 'gắp cơm', 'ăn cơm bằng đũa', 'cầm đũa ăn cơm', 'và cơm', 'ăn bát cơm', 'ăn chén cơm')})
ACTIONS.update({word: 'cook' for word in ('nấu ăn', 'xào', 'xào rau', 'nấu cơm', 'đứng bếp', 'xào nấu', 'nấu nướng')})
ACTIONS.update({word: 'sweepFloor' for word in ('quét nhà', 'quét sàn', 'quét dọn', 'quét nhà cửa', 'cầm chổi quét')})
ACTIONS.update({word: 'fanSelf' for word in ('quạt', 'phe phẩy quạt', 'quạt cho mát', 'cầm quạt', 'quạt phành phạch', 'nóng quá quạt')})
ACTIONS.update({word: 'waterPlants' for word in ('tưới cây', 'tưới hoa', 'tưới cây cảnh', 'tưới chậu cây', 'tưới nước cho cây')})
ACTIONS.update({word: 'hangLaundry' for word in ('phơi đồ', 'phơi quần áo', 'phơi áo', 'phơi đồ lên dây', 'treo đồ phơi')})
# ĐỢT 79 — VIỆC Ở SÂN QUÊ (người, một mình): "[múc nước]" (lu nước, gáo dừa — múc rồi uống), "[rải thóc]" (mẹt thóc, gà con chạy tới mổ), "[gánh nước]"
# (đòn gánh, hai thùng nước). Mỗi việc tự vẽ đồ của nó.
ACTIONS.update({word: 'scoopWater' for word in ('múc nước', 'múc nước lu', 'uống nước lu', 'múc gáo nước', 'lấy gáo múc nước', 'uống gáo nước')})
ACTIONS.update({word: 'scatterGrain' for word in ('rải thóc', 'rắc thóc', 'cho gà ăn', 'vãi thóc', 'rải thóc cho gà', 'cho gà con ăn')})
ACTIONS.update({word: 'carryYoke' for word in ('gánh nước', 'gánh', 'quẩy gánh', 'gánh hai thùng nước', 'đòn gánh', 'gánh gồng')})
# ĐỢT 69 — PHẢN ỨNG HÀI: người "[thở dài]", "[hắt xì]" (cùng "[hắt hơi]" — thú hắt hơi kiểu thú), "[dậm chân]", "[ngất xỉu]"; thú (chó, mèo) "[lườm]",
# "[dỗi]" (quay lưng). "giậm chân" của THÚ vẫn là `thump` (thỏ dậm chân) — của NGƯỜI là dậm chân ăn vạ.
PERSON_ACTIONS.update({word: 'sigh' for word in ('thở dài', 'thở dài thườn thượt', 'thở dài ngao ngán', 'thở hắt ra', 'thở dài chán nản')})
PERSON_ACTIONS.update({word: 'stompFeet' for word in ('dậm chân', 'giậm chân', 'dậm chân bình bịch', 'giậm chân giận dỗi', 'giãy nảy')})
PERSON_ACTIONS.update({word: 'faint' for word in ('ngất', 'ngất xỉu', 'xỉu', 'té xỉu', 'ngất lịm', 'xỉu ngang')})
ACTIONS.update({word: 'sneeze' for word in ('hắt xì', 'hắt xì hơi', 'nhảy mũi', 'hắt hơi một cái')})
# ĐỢT 72 — NÉT MẶT HÀI & HO: tâm trạng của người "bé (tự đắc): …", "[sợ]", "[ghê tởm]", "[mê mẩn]" (mắt tim); "[ho]" của người là ho che miệng
# (của thú vẫn là ho kiểu thú). "sợ" của THÚ vẫn là `scared` của thú.
PERSON_MOODS.update({'tự đắc': 'smug', 'đắc ý': 'smug', 'vênh mặt': 'smug', 'vênh váo': 'smug', 'sợ': 'scared', 'sợ hãi': 'scared', 'hoảng sợ': 'scared',
                     'ghê': 'disgusted', 'ghê tởm': 'disgusted', 'kinh tởm': 'disgusted', 'gớm': 'disgusted', 'mê mẩn': 'smitten', 'mê tít': 'smitten',
                     'say mê': 'smitten', 'phải lòng': 'smitten'})
ACTIONS.update({word: 'cough' for word in ('ho khan', 'ho sù sụ', 'ho khù khụ', 'ho mấy tiếng')})
ACTIONS.update({word: 'stare' for word in ('lườm', 'nhìn chằm chằm', 'nhìn trân trân', 'lườm nguýt', 'nhìn đăm đăm')})
ACTIONS.update({word: 'turnAway' for word in ('dỗi', 'quay lưng', 'dỗi quay lưng', 'giận dỗi', 'hờn dỗi', 'ngoảnh mặt đi')})
# ĐỢT 70 — TRÒ CỦA CHÓ: "[giả chết]", "[giữ bánh trên mũi]", "[chạy điên]", "[ăn vụng]"; CHÓ "[đi hai chân]" là đi hai chân sau làm xiếc (mèo: đi như người).
ACTIONS.update({word: 'playDead' for word in ('giả chết', 'giả vờ chết', 'nằm giả chết', 'pằng chết')})
ACTIONS.update({word: 'balanceTreat' for word in ('giữ bánh trên mũi', 'đội bánh trên mũi', 'bánh trên mũi', 'giữ thăng bằng bánh')})
ACTIONS.update({word: 'dashAround' for word in ('chạy điên', 'chạy loạn', 'chạy như điên', 'phóng như điên')})
ACTIONS.update({word: 'stealFood' for word in ('ăn vụng', 'ăn trộm', 'trộm đồ ăn', 'ăn vụng đùi gà', 'ăn trộm đùi gà')})
ACTIONS.update({word: 'walkOnHindLegs' for word in ('đi hai chân sau', 'đi bằng hai chân sau')})
# ĐỢT 87 — TIỆC SINH NHẬT (người): "[thổi nến]" (bánh kem có nến, ước rồi thổi), "[bắn pháo giấy]" (ống pháo giấy, giấy màu bung); dòng nhân vật
# "(đội mũ sinh nhật)" — người hay thú đội mũ sinh nhật suốt cảnh; combo "[tiệc sinh nhật]".
ACTIONS.update({word: 'blowCandles' for word in ('thổi nến', 'thổi nến sinh nhật', 'ước rồi thổi nến', 'thổi nến bánh kem', 'thổi tắt nến')})
ACTIONS.update({word: 'popConfetti' for word in ('bắn pháo giấy', 'giật pháo giấy', 'bắn pháo hoa giấy', 'bắn kim tuyến', 'nổ pháo giấy')})
# ĐỢT 89 — TẾT: "[chúc Tết]" / "[vái]" (chắp tay vái), "bà → bé: lì xì" (trao bao lì xì bằng hai tay — người đưa tự có bao lì xì, người nhận
# đón bằng hai tay); combo "bé → bà: mừng tuổi" (vái chúc Tết, nhận lì xì, vái cảm ơn).
ACTIONS.update({word: 'carryLantern' for word in ('rước đèn', 'cầm đèn ông sao', 'rước đèn ông sao', 'giơ đèn ông sao', 'cầm đèn trung thu', 'rước đèn trung thu', 'đèn ông sao')})      # đợt 93
ACTIONS.update({word: 'eatMooncake' for word in ('ăn bánh trung thu', 'ăn bánh nướng', 'ăn bánh dẻo', 'cắn bánh trung thu', 'ăn bánh trung thu ngon')})      # đợt 93
ACTIONS.update({word: 'bowWish' for word in ('chúc tết', 'chúc tết ông bà', 'vái', 'vái chào', 'chắp tay vái', 'chắp tay chúc tết', 'khoanh tay chúc tết', 'chúc mừng năm mới')})
TARGETED.update({word: ('giveLixi', None) for word in ('lì xì', 'mừng tuổi cho', 'cho lì xì', 'đưa lì xì', 'phát lì xì', 'tặng lì xì')})
# ĐỢT 119 — GẤU BÔNG: "chú → bé: đưa gấu bông" (người đưa cầm con gấu trong tay từ đầu — họ tìm thấy nó, giơ cho xem lúc hỏi; người nhận đỡ bằng
# hai tay rồi ôm giữ). Dòng nhân vật "bé (girl, cầm gấu bông)" — chỉ cầm.
TEDDY_WORDS119 = ('gấu bông', 'con gấu', 'gấu', 'con gấu bông', 'thú bông')
TARGETED.update({f'{verb} {thing}': ('giveTeddy', None) for verb in ('đưa', 'trả', 'tặng', 'cho', 'trả lại') for thing in TEDDY_WORDS119})
HOLD_TEDDY119 = {f'cầm {thing}' for thing in TEDDY_WORDS119} | {f'ôm {thing}' for thing in TEDDY_WORDS119}
HAT_WORDS87 = ('đội mũ sinh nhật', 'mũ sinh nhật', 'mũ tiệc', 'đội mũ tiệc', 'nón sinh nhật')
# ĐỢT 86 — ĐÀN: người "[đàn guitar]" (ôm đàn gẩy theo nhịp), thú (mèo, chó, thỏ) "[đàn piano]" (cây đàn đồ chơi dưới sàn, hai chân trước bấm phím).
# "[đàn]" / "[chơi đàn]" / "[đánh đàn]": người là guitar, thú là piano.
ACTIONS.update({word: 'playGuitar' for word in ('đàn guitar', 'đánh guitar', 'chơi guitar', 'gảy đàn', 'gẩy đàn', 'ôm đàn', 'đàn ghi ta', 'đánh đàn ghi ta')})
ACTIONS.update({word: 'playPiano' for word in ('đàn piano', 'chơi piano', 'đánh đàn piano', 'bấm đàn', 'đàn organ', 'bấm phím đàn')})
MUSIC_WORDS86 = ('đàn', 'chơi đàn', 'đánh đàn', 'chơi nhạc')
ACTIONS.update({word: 'playGuitar' for word in MUSIC_WORDS86})
PET_ACTIONS86 = {word: 'playPiano' for word in MUSIC_WORDS86}          # chữ mà THÚ làm khác người
DOG_ACTIONS = {'đi hai chân': 'walkOnHindLegs', 'đi bằng hai chân': 'walkOnHindLegs', 'đi như người': 'walkOnHindLegs'}          # chữ mà CHÓ làm khác mèo
POWER = {'mất điện': 'off', 'cúp điện': 'off', 'có điện': 'on', 'có điện lại': 'on'}
ACTIONS.update({'ngồi bệt': 'sitOnFloor', 'ngồi xếp bằng': 'sitOnFloor', 'ngồi bệt xuống': 'sitOnFloor', 'nằm xuống': 'lieDown', 'nằm sàn': 'lieDown', 'nằm sofa': ['lieDown', 'sofa'], 'nằm ngủ': ['lieDown', 'floor', {'sleep': True}], 'nhặt': 'pickUp', 'nhặt lên': 'pickUp', 'nhặt đồ chơi': 'pickUp', 'nhặt bóng': 'pickUp'}); TARGETED.update({'nhặt': ('pickUp', None), 'nhặt lên': ('pickUp', None), 'nhặt đồ chơi': ('pickUp', None)})      # ĐỢT 42 E — sát sàn: ngồi bệt, nằm (sàn / sofa), nhặt đồ ("bé → chó: nhặt" — đồ chơi cạnh con chó)
SKIES = {'trời tối dần': 'night', 'trời tối': 'night', 'màn đêm': 'night', 'hoàng hôn': 'evening', 'chiều xuống': 'evening', 'trời sáng': 'day', 'bình minh': 'day'}
# ĐỢT 39 C — NGƯỜI DẪN (chỉ người): "bác sĩ: [giơ bảng: Giảm 20%]" (chữ trên bảng: 1–3 dòng ngắn, ngắt bằng "|"; có dấu phẩy thì đặt trong ngoặc kép —
# [giơ bảng: "Giảm 20%, hôm nay"]), "[to cỡ này]" / "[nhỏ cỡ này]" / "[ra dấu kích thước]", "[selfie]" / "[chụp ảnh tự sướng]" / "[chụp hình]" (tự có điện thoại
# cất sẵn trong tay), "[ngáp]" / "[vươn vai]" (người: ngáp + vươn hai tay qua đầu — thú vẫn ngáp / vươn vai kiểu thú), và "bác sĩ → bé trai: selfie" (chụp CÙNG).
SIGN_WORDS = ('giơ bảng', 'giơ biển', 'giơ tấm bảng')
PRESENTER_WORDS = {'to cỡ này': ['showSize', 'big'], 'to thế này': ['showSize', 'big'], 'nhỏ cỡ này': ['showSize', 'small'], 'bé cỡ này': ['showSize', 'small'],
              'cỡ này': ['showSize', 'medium'], 'ra dấu kích thước': ['showSize', 'medium'], 'ra dấu to cỡ này': ['showSize', 'big'],
              'chụp ảnh tự sướng': ['takeSelfie'], 'chụp ảnh': ['takeSelfie'], 'selfie': ['takeSelfie'], 'chụp hình': ['takeSelfie'], 'tự sướng': ['takeSelfie'],
              'ngáp': ['yawnStretch'], 'vươn vai': ['yawnStretch'], 'ngáp vươn vai': ['yawnStretch']}
# ĐỢT 49 C — DẮT CHÓ ĐI DẠO: "bé → chó: dắt đi dạo" / "dắt chó đi dạo" / "dắt đi" / "dắt cún đi dạo sang trái 250" → ["walkOnLeash", "@chó", 4, ±quãng]
# (mặc định 300 đơn vị khung sang phải). Dây tự móc nếu chưa móc, quai dây tự giao (tools/scene.py). "dắt" một mình vẫn là móc dây (`leash`).
WALK_49C = re.compile(r'^dắt(?: [^\s\d]+)? đi(?: dạo)?(?: (sang trái|sang phải|về bên trái|về bên phải))?(?: (\d+))?$')
TARGETED_PRESENTER = {'selfie': 'takeSelfie', 'chụp ảnh tự sướng': 'takeSelfie', 'chụp hình': 'takeSelfie', 'chụp ảnh': 'takeSelfie', 'tự sướng': 'takeSelfie'}
# ĐỢT 51 — ĐIỆN THOẠI: "[xem điện thoại]" / "[đọc điện thoại]" / "[đọc tin nhắn]" — người cúi đọc máy trước ngực (`readPhone`); "[mở tin nhắn: Người gửi | tin 1
# | tin 2 | nút: Xác nhận | trả lời: Dạ em cảm ơn]" — GÓC NHÌN CẦM ĐIỆN THOẠI suốt lượt: thông báo trên màn hình khoá → chạm mở → khung chat (tools/scene.py
# `"view": { "phone": … }`). Người ấy tự có điện thoại (cất sẵn).
PERSON_ACTIONS.update({'xem điện thoại': ['readPhone', 2], 'đọc điện thoại': ['readPhone', 2], 'đọc tin nhắn': ['readPhone', 2], 'nhìn điện thoại': ['readPhone', 2]})
# ĐỢT 55 — TỪ TIẾNG VIỆT cho các động tác của người trước đây chỉ gọi được bằng tên gốc ("[write]"). Điện thoại: người ấy tự có điện thoại
# ĐANG CẦM (không cất — năm động tác này cần thấy máy, xem `PHONE_SHOWN` bên dưới). `walkForward` / `walkAway` / `speak` / `enter` / `exit` / `ride`
# vẫn không có từ (xem trên: cảnh dùng "vào" / "ra", xe là của bối cảnh).
PERSON_ACTIONS.update({'viết': 'write', 'ghi chép': 'write', 'ghi chú': 'write', 'ghi vào sổ': 'write', 'ghi lại': 'write',
                       'chắp tay': 'wai', 'chắp tay chào': 'wai', 'vái': 'wai', 'ôm đầu': 'headInHands', 'vò đầu': 'headInHands', 'ôm đầu chán nản': 'headInHands',
                       'giải thích': 'explain', 'trình bày': 'explain', 'mời': 'present', 'đưa tay mời': 'present', 'xin mời': 'present', 'giới thiệu sản phẩm': 'present',
                       'gọi điện': 'call', 'gọi điện thoại': 'call', 'nghe điện thoại': 'call', 'nghe máy': 'call',
                       'nhấc máy': 'phoneUp', 'áp máy': 'phoneUp', 'áp điện thoại lên tai': 'phoneUp', 'đặt máy xuống': 'phoneDown', 'cúp máy': 'phoneDown', 'bỏ máy xuống': 'phoneDown',
                       'cho xem điện thoại': 'showPhone', 'khoe điện thoại': 'showPhone', 'giơ điện thoại': 'showPhone', 'cho xem app': 'showPhone',
                       'bấm điện thoại': 'tapPhone', 'lướt điện thoại': 'tapPhone', 'đặt lịch trên điện thoại': 'tapPhone', 'đặt lịch qua app': 'tapPhone',
                       'có thông báo': 'notify', 'nhận thông báo': 'notify', 'điện thoại báo': 'notify',
                       'lấy đồ ra': 'showItem', 'lấy ra': 'showItem', 'cất đồ': 'hideItem', 'cất đi': 'hideItem'})
PHONE_SHOWN = ('call', 'phoneUp', 'showPhone', 'tapPhone', 'notify')
PHONE_POV51 = re.compile(r'^\[\s*(mở tin nhắn|xem tin nhắn|mở điện thoại|góc nhìn điện thoại)\s*:\s*(.+?)\s*\]$', re.IGNORECASE)
SIGN_TEXT = re.compile(r'(' + '|'.join(SIGN_WORDS) + r')\s*:\s*("[^"]*"|[^,\]]*)', re.IGNORECASE)


NARRATOR_IDS = ('lồng tiếng', 'không hiện', 'giọng dẫn')       # đợt 42 A: mã của người dẫn không hiện hình
VOICEOVER_LINE = re.compile(r'^(.+?)\s*\(\s*lồng tiếng\s*\)\s*→\s*(.+?)\s*:\s*(\[.*\])\s*\|\s*(.+)$', re.IGNORECASE)      # "mẹ (lồng tiếng) → mèo: [chui hộp] | lời"
TOGETHER_LINE = re.compile(r'^cùng lúc\s*(?:\(([^)]*)\))?\s*:\s*(.*)$', re.IGNORECASE)
SHOT_SIZES = {'cận': 'close', 'cận cảnh': 'close', 'trung': 'medium', 'trung cảnh': 'medium', 'toàn': 'full', 'toàn cảnh': 'full'}


class ScriptError(Exception):
    pass


def slug(text):
    """Tên nhân vật tiếng Việt → tên biến JavaScript: "bác sĩ" → "bac_si"."""
    plain = unicodedata.normalize('NFD', text.replace('đ', 'd').replace('Đ', 'D'))
    plain = ''.join(ch for ch in plain if unicodedata.category(ch) != 'Mn').lower()
    name = re.sub(r'[^a-z0-9]+', '_', plain).strip('_') or 'nv'
    return ('nv_' + name) if name[0].isdigit() or name in ('set', 'tl', 'talk', 'host', 'frameAt', 'CUTS', 'T0', 'T1') else name


def parse(text, first_line=1):
    """Trả về (tuỳ chọn đầu, danh sách nhân vật, danh sách mục kịch bản). Lỗi: ScriptError có số dòng."""
    head, cast, lines = {}, [], []
    for number, raw in enumerate(text.splitlines(), first_line):
        line = raw.strip()
        if not line or line.startswith('#'): continue
        where = f'dòng {number}'
        # Dòng nhân vật: "tên (mã, …) · tên (mã)" — có ngoặc trước dấu hai chấm đầu tiên, không có "→".
        if '(' in line and (':' not in line or line.index('(') < line.index(':')) and not lines and '→' not in line and re.search(r'\)\s*(·|$)', line):
            for item in re.split(r'\s*·\s*', line):
                m = re.match(r'^(.+?)\s*\(([^)]*)\)$', item.strip())
                if not m: raise ScriptError(f'{where}: nhân vật phải viết "tên (mã)" — "{item}"')
                options = [part.strip() for part in m.group(2).split(',') if part.strip()]
                code = PET_WORDS_52B.get(options[0].lower(), options[0])      # đợt 52 B: tên giống tiếng Việt → mã
                cast.append({'label': m.group(1).strip(), 'id': code, 'options': options[1:], 'where': where})
            continue
        # Dòng đầu: "khoá: giá trị · khoá: giá trị" với khoá đã biết.
        pairs = [part for part in re.split(r'\s*·\s*', line)]
        keys = [part.split(':', 1)[0].strip().lower() for part in pairs if ':' in part]
        if not lines and keys and all(key in HEAD_KEYS for key in keys):
            for part in pairs:
                key, value = part.split(':', 1)
                head[key.strip().lower()] = value.strip()
            continue
        lines.append((where, line))
    return head, cast, lines


def put_down_to_hug167(script):
    """ĐỢT 167: ÔM một người khi một trong hai đang BẾ con vật ("ông → mèo: bế" rồi "bé → ông: ôm") — người bế đặt con vật xuống trước.

    Demo sân nhà quê: bé ôm ông mà ông còn bế con mèo — con mèo kẹp giữa hai người, tay ông ôm mèo không vòng được qua bé (acting_check:
    "arms round each other" hỏng cả 4 mốc)."""
    holding, out = {}, []
    target = lambda step: step[1][1:] if isinstance(step, list) and len(step) > 1 and isinstance(step[1], str) and step[1][:1] == '@' else None
    for entry in script:
        group = entry['together'] if isinstance(entry, dict) and isinstance(entry.get('together'), list) else [entry]
        drop = []
        for turn in group:
            if not isinstance(turn, dict): continue
            for step in turn.get('do') or []:
                if isinstance(step, list) and step and step[0] == 'hug' and target(step):
                    drop += [who for who in (turn['who'], target(step)) if who in holding and who not in drop]
        for who in drop: out.append({'who': who, 'do': ['putDown']}); holding.pop(who)
        out.append(entry)
        for turn in group:
            if not isinstance(turn, dict): continue
            for step in turn.get('do') or []:
                name = step if isinstance(step, str) else step[0] if isinstance(step, list) and step else None
                if name == 'carry' and target(step): holding[turn['who']] = target(step)
                elif name in ('putDown', 'putInCage'): holding.pop(turn['who'], None)
                elif name == 'handOverPet' and target(step) and turn['who'] in holding: holding[target(step)] = holding.pop(turn['who'])
    return out


def stage_sofa(script, characters, boxes, portrait):
    """ĐỢT 44 A — NẰM SOFA ("bé: [nằm sofa]", "ngủ trưa cùng thú"): người có lượt `["lieDown", "sofa", …]` mà chưa ngồi trên hộp nào được đứng
    sẵn ở mép trước sofa (x giữa sofa, z = mặt trước + 12 — như tools/scene.py đòi) từ đầu cảnh; con vật nằm ngủ cùng lượt ấy (`together`)
    nằm trên sàn ngay trước sofa, lệch sang phải."""
    if 'sofa' not in boxes: return
    x0, z0, width, depth = boxes['sofa']
    if portrait: x0, width = -470, 440                   # khung dọc: tools/scene.py thu sofa lại (SET_PRESETS['living-room']['vertical'])
    by_name = {c['name']: c for c in characters}
    sleepers, partners = [], []
    for entry in script:
        group = entry['together'] if isinstance(entry, dict) and 'together' in entry else [entry]
        lies = [t['who'] for t in group if isinstance(t, dict) and any(isinstance(s, list) and s[:2] == ['lieDown', 'sofa'] for s in t.get('do', []))]
        for who in lies:
            c = by_name.get(who)
            if c and 'species' not in c and 'on' not in c and c not in sleepers: sleepers.append(c)
        if lies: partners += [by_name[t['who']] for t in group if isinstance(t, dict) and t.get('who') in by_name and 'species' in by_name[t['who']] and 'on' not in by_name[t['who']]]
    for n, c in enumerate(sleepers):
        c['x'], c['z'] = round(x0 + 40 + 220 * n), round(z0 + 12)          # nửa trái sofa (như cảnh CI home43a): con vật nằm bên phải người
    for n, c in enumerate(dict.fromkeys(id(p) for p in partners)):
        pet = next(p for p in partners if id(p) == c)
        pet['x'], pet['z'] = round(x0 + 360 + 160 * n), round(z0 + 140)
    # Những người / con vật còn lại dưới sàn đứng sang phải sofa — không chắn trước người đang nằm.
    if sleepers:
        rest = [c for c in characters if 'on' not in c and c not in sleepers and all(c is not p for p in partners)]
        for n, c in enumerate(rest): c['x'] = round(x0 + width + 240 + 280 * n)


def build_scene(text, base):
    return build_parsed(*parse(text), base)


def build_parsed(head, cast, lines, base, soft_boxes=False):
    sing_mics85 = set()          # đợt 85: ai hát "(hát, micro)" — cầm micro
    if not cast: raise ScriptError('chưa có dòng nhân vật, ví dụ: bác sĩ (vet) · chó (corgi, trên bàn)')
    preset = PRESETS.get(head.get('bối cảnh', 'phòng khám').lower())
    if not preset: raise ScriptError(f'bối cảnh "{head.get("bối cảnh")}" chưa có — dùng: {", ".join(sorted(set(PRESETS)))}')
    frame = head.get('khung', 'ngang').lower()
    if frame not in ('ngang', 'dọc', 'tiktok'): raise ScriptError(f'khung phải là "ngang", "dọc" hoặc "tiktok" — "{head.get("khung")}"')
    portrait = frame in ('dọc', 'tiktok')
    # ĐỢT 62 — phụ đề: "bật" (mặc định, hộp chữ), "tắt", "tiktok" (chữ to viền đen, vài chữ một cụm, chữ đang nói tô vàng). "khung: tiktok" = dọc + phụ đề tiktok.
    subtitles = head.get('phụ đề', 'tiktok' if frame == 'tiktok' else 'bật').lower()
    if subtitles not in ('bật', 'tắt', 'tiktok'): raise ScriptError(f'phụ đề phải là "bật", "tắt" hoặc "tiktok" — "{head.get("phụ đề")}"')
    camera = head.get('máy', 'tự động').lower()
    if camera not in ('tự động', 'cố định'): raise ScriptError(f'máy phải là "tự động" hoặc "cố định" — "{head.get("máy")}"')

    # NHÂN VẬT và CHỖ ĐỨNG. Ai "trên bàn / ghế / quầy" thì lên hộp ấy; người đầu tiên đứng cạnh hộp có thú trên đó; còn
    # lại dàn sang trái (hay ra hai bên khi không có hộp nào), cùng một độ sâu để tay với tới nhau.
    names, characters, labels = set(), [], {}
    narrators, narrator_labels = [], set()
    boxes = BOXES[preset]
    # ĐỢT 162 — PHÒNG KHÁM: con vật được KHÁM / CHỮA ("bác sĩ → mèo: khám", "tiêm", "nghe tim"…) mà không ghi chỗ ("mèo (cat)") thì lên BÀN KHÁM
    # — trước đây nó ngồi dưới sàn cạnh bàn, bác sĩ quỳ xuống SAU bàn để khám, nửa người khuất sau mặt bàn.
    treated162 = set()
    for _, line in lines:
        m162 = re.match(r'^(.+?)\s*→\s*(.+?)\s*:\s*(.+?)\s*$', line)
        if m162 and TARGETED.get(m162.group(3).lower(), (None,))[0] in TABLE_CARE162: treated162.add(m162.group(2).strip().lower())
    for who in cast:
        name = slug(who['label'])
        while name in names: name += '_2'
        names.add(name); labels[who['label'].lower()] = name
        pet = who['id'] in PET_SPECIES
        if who['id'].lower() in NARRATOR_IDS:            # đợt 42 A: người dẫn không hiện hình — chỉ tên + giọng, không chỗ đứng
            voice = None
            for option in who['options']:
                if option.lower().startswith('giọng '): voice = option.split(' ', 1)[1].strip()
                else: raise ScriptError(f'{who["where"]}: người dẫn không hiện hình chỉ nhận tuỳ chọn "giọng …" — thấy "{option}"')
            narrators.append({'name': name, 'narrator': True, **({'voice': voice} if voice else {})})
            narrator_labels.add(name)
            continue
        # ĐỢT 120: MÃ NGƯỜI SAI ("mẹ (mom)") dừng ngay, chỉ đúng dòng, gợi ý mã gần nhất — trước đây lọt qua, hỏng lúc dựng trang trong trình duyệt.
        if not pet and people120.people_ids() and who['id'] not in people120.people_ids():
            near = people120.suggest(who['id'], PET_SPECIES)
            raise ScriptError(f'{who["where"]}: không có nhân vật mã "{who["id"]}" ({who["label"]})' + (' — có phải ' + ' / '.join(f'"{k}"' for k in near) + '?' if near else '.')
                              + f' Người: {", ".join(people120.people_ids())}. Thú: dog, cat, corgi, calico, rabbit… (xem đầu tools/script.py)')
        entry = {'name': name, ('species' if pet else 'id'): who['id'], 'z': -560}
        for option in who['options']:
            low = option.lower()
            if low.startswith('trên ') or low == 'ngồi':
                word = low[4:].strip() if low.startswith('trên ') else 'ghế'
                choice = next((box for box in ON_WORDS.get(word, ()) if box in boxes), None)
                if not choice and soft_boxes: continue                   # phim nhiều cảnh: cảnh này không có cái bàn ấy — đứng dưới sàn
                if not choice: raise ScriptError(f'{who["where"]}: bối cảnh này không có "{word}" để {who["label"]} lên — có: {", ".join(boxes) or "không có hộp nào"}')
                entry['on'] = choice
                if low == 'ngồi' or (not pet and word in ('ghế', 'sofa', 'ghế đá', 'ghế dài', 'băng ghế', 'chõng', 'chõng tre')): entry['seated'] = True
            elif low == 'đeo loa': entry.setdefault('wears', []).append('cone')
            elif low in ('băng chân', 'băng'): entry.setdefault('wears', []).append('bandage')
            elif low in HAT_WORDS87: entry.setdefault('wears', []).append('partyHat')      # đợt 87: mũ sinh nhật (người hay thú)
            elif low in WEAR_WORDS_56 and pet: entry.setdefault('wears', []).append(WEAR_WORDS_56[low])      # đợt 56: nơ, khăn cổ, yếm, áo (và rọ mõm)
            elif low.startswith('giọng '): entry['voice'] = option.split(' ', 1)[1].strip()
            elif low in ('trong chậu', 'trong chậu tắm') and pet: entry['inTub'] = True          # đợt 42 F
            elif low in HOLD_TEDDY119 and not pet: entry['holds'] = 'teddy'                           # đợt 119: cầm gấu bông
            elif low in BUILD_WORDS_52B and pet: entry['build'] = BUILD_WORDS_52B[low]               # đợt 52 B: dáng tròn (chibi)
            else: raise ScriptError(f'{who["where"]}: không hiểu tuỳ chọn "{option}" của {who["label"]} (trên bàn, ngồi, đeo loa, băng chân, cầm gấu bông, mũ sinh nhật, đeo nơ, khăn cổ, đeo yếm, mặc áo, rọ mõm, dáng tròn, giọng …)')
        if (pet and 'on' not in entry and not who['options'] and preset == 'exam' and 'table' in boxes and who['label'].lower() in treated162
                and who['id'] not in BIG_PETS52 and not any(c.get('on') == 'table' for c in characters)): entry['on'] = 'table'          # đợt 162
        if 'on' in entry:
            x, z, width, depth = boxes[entry['on']]
            entry['x'], entry['z'] = x + width / 2, z - depth / 2
        characters.append(entry)
    anchor = next((boxes[c['on']] for c in characters if c.get('on') and 'species' in c), None)
    floor = [c for c in characters if 'on' not in c]
    if anchor:
        x = anchor[0] - 130                 # cách mép hộp một chút: góc cận con vật trên hộp không dính người; khám / cho thuốc thì tự bước lại
        # Ai có lượt "→ …" (khám, cho thuốc) đứng GẦN hộp nhất: đi tới con vật không phải băng ngang người khác — không thì
        # máy không loại được người đứng giữa ra khỏi góc hai nhân vật (Gemini soát phim đợt 18: bà chủ lẹm nửa người suốt lượt khám).
        doers = {re.split(r'\s*→', line, 1)[0].strip().lower() for _, line in lines if '→' in line}
        name_of = {v: k for k, v in labels.items()}
        floor.sort(key=lambda c: name_of.get(c['name']) not in doers)
        # PHÒNG KHÁM (đợt 55): người thứ hai (chủ) đứng BÊN KIA bàn khám, đối diện bác sĩ qua con vật — như chỗ đứng gợi ý của bối cảnh.
        # Trước đây ai cũng xếp dần sang trái: chủ đứng sau lưng bác sĩ cách 400, góc hai người không được — bác sĩ giơ khay test cho
        # chủ thì máy cắt sang cận chủ đúng lúc vạch C hiện.
        people = [c for c in floor if 'id' in c]
        across = people[1] if preset == 'exam' and len(people) >= 2 else None
        # Con vật trên bàn quay mặt về người làm (đứng bên trái bàn): người ấy làm ngay bên này, không vòng sang phía đầu nó — chỗ chủ đứng.
        if across:
            for c in characters:
                if c.get('on') and 'species' in c and 'faces' not in c: c['faces'] = floor[0]['name']
        for c in floor:
            if c is across: c['x'] = anchor[0] + anchor[2] + 260; continue      # xa hơn bên trái (130): góc cận người làm + con vật không lẹm nửa người chủ
            c['x'] = x
            x -= 400 if 'id' in c else 240        # đủ xa để góc trung cảnh của người bên cạnh không lẹm nửa người này (khung dọc)
    elif preset == 'pharmacy':
        # ĐỢT 44 A — NHÀ THUỐC: người bán (dược sĩ…) đứng SAU quầy, sát mép sau; khách (và thú của họ) đứng TRƯỚC quầy, sát mép trước, lệch
        # sang phải của màn hình hiển thị — không đứng sau quầy và màn hình (trước đây ai cũng ở z −560: khách khuất sau quầy, túi thuốc
        # trao sau màn hình). Hai mặt phẳng chỉ cách nhau ~200 (bề sâu quầy 130): trao túi qua quầy vẫn khớp tay.
        staff = [c for c in floor if str(c.get('id', '')).lower() in COUNTER_STAFF_IDS]
        for n, c in enumerate(staff): c['x'], c['z'] = PHARMACY_STAFF_SPOT[0] - 220 * n, PHARMACY_STAFF_SPOT[1]
        for n, c in enumerate(c for c in floor if c not in staff): c['x'], c['z'] = PHARMACY_GUEST_SPOT[0] + 250 * n, PHARMACY_GUEST_SPOT[1]
    elif preset == 'reception':
        # Trước đây rơi vào nhánh chung (x ±150, z −560): người bên trái đứng lọt trong hộp quầy, máy cắt quầy ở mép khung.
        staff = [c for c in floor if str(c.get('id', '')).lower() in COUNTER_STAFF_IDS]
        for n, c in enumerate(staff): c['x'], c['z'] = RECEPTION_STAFF_X - 260 * n, RECEPTION_Z
        # Không có lễ tân: người đầu đứng ở chỗ lễ tân (đầu quầy). Người kế bắt đầu ở x 120 — cách người đứng trước quầy 500: góc trung của người
        # ấy lấy trọn cái quầy (dài 440) nên rộng hơn góc trung thường; cách 300 / 400 thì người kế lọt nửa người vào mép phải (bác sĩ chào bà).
        guests = [c for c in floor if c not in staff]
        if not staff and guests: guests[0]['x'], guests[0]['z'] = RECEPTION_STAFF_X, RECEPTION_Z; guests = guests[1:]
        x = RECEPTION_GUEST_X
        for c in guests:
            c['x'], c['z'] = x, RECEPTION_Z
            x += 400 if 'id' in c else 240        # như nhánh có hộp: góc trung của người nói không lẹm nửa người bên cạnh
    else:
        step = 300
        # ĐỢT 83: KHUNG DỌC có TV (phòng khách: TV xích về x 330 sau lưng): con vật đứng PHÍA XA TV, người phía gần. Con vật hay được quay cận
        # (lời của nó — đợt 82, động tác, phản ứng); đứng ngay trước TV thì góc cận nào cũng lẹm dở cái TV rộng sau lưng — dời máy chỉ đẩy con
        # vật ra mép. Góc trung của người thì lùi được, lấy trọn TV.
        if portrait and preset == 'living-room' and any('species' in c for c in floor) and any('id' in c for c in floor):
            floor.sort(key=lambda c: 'id' in c)          # sort ổn định: thú trước (bên trái), người sau
        for n, c in enumerate(floor): c['x'] = round((n - (len(floor) - 1) / 2) * step)
    # ĐỢT 74 — NHẢY LÊN ĐÙI ("bà → mèo: gọi lên đùi"): con vật đứng dưới sàn NGAY TRONG MẶT PHẲNG người ngồi gọi nó, cách 500 về phía giữa phòng
    # — nó đi một quãng ngắn tới chân người rồi nhảy lên. Đứng ở z −560 (gần máy hơn 400) thì góc hai nhân vật rộng như góc toàn.
    for _, line in lines:
        left74, _, rest74 = line.partition(':')
        if '→' not in left74 or rest74.strip().lower() not in JUMP_WORDS74: continue
        caller, pet = (labels.get(part.strip().lower()) for part in left74.split('→', 1))
        seat = next((c for c in characters if c['name'] == caller and c.get('seated')), None)
        mate = next((c for c in floor if c['name'] == pet and 'species' in c), None)
        if seat and mate: mate['z'], mate['x'] = seat['z'], seat['x'] + (500 if seat['x'] <= 0 else -500)
    # ĐỢT 76 — MÈO CHIẾM LAPTOP ở quầy lễ tân ("mèo: [ngồi lên laptop]", combo "mèo chiếm laptop"): người đầu tiên đứng SAU quầy, chỗ lễ tân gõ máy
    # (x −300, z −620) — đứng trước quầy (z −380) thì con mèo đi tới cái laptop ở đầu quầy khuất sau lưng họ; con mèo đứng dưới sàn TRƯỚC quầy, ngay
    # dưới cái laptop — nó nhảy lên chỗ ấy rồi chỉ nhích một chút.
    laptop76 = {labels.get(left.strip().lower()) for left, _, rest in (line.partition(':') for _, line in lines)
                if '→' not in left and any(f'[{word}]' in rest.lower() for word in LAPTOP_WORDS76)}
    if preset == 'reception' and laptop76:
        people = [c for c in floor if 'species' not in c]
        if people: people[0]['x'], people[0]['z'] = LAPTOP_DESK76
        for n, c in enumerate(c for c in floor if c['name'] in laptop76 and 'species' in c): c['x'], c['z'] = LAPTOP_PET76[0] + 120 * n, LAPTOP_PET76[1]
    for c in characters: c['x'], c['z'] = round(c['x']), round(c['z'])

    def who_of(label, where):
        key = label.strip().lower()
        if key not in labels: raise ScriptError(f'{where}: "{label.strip()}" không có trong dòng nhân vật ({", ".join(c["label"] for c in cast)})')
        return labels[key]

    def is_pet(name): return any(c['name'] == name and 'species' in c for c in characters)

    def is_dog(name):          # đợt 70: thú không phải mèo, không phải thỏ
        kind = next((str(c.get('species')) for c in characters if c['name'] == name and 'species' in c), '')
        return bool(kind) and not is_cat(name) and 'rabbit' not in kind

    def is_cat(name):          # đợt 67: giống mèo (runtime/rig-thu.js LOAI — tên có "cat", hay một giống mèo)
        kind = next((str(c.get('species')) for c in characters if c['name'] == name and 'species' in c), '')
        return 'cat' in kind or kind in CAT_BREEDS or kind in CAT_BREEDS_52B

    def together_entry(turns, option, where):
        """Các lượt của một nhóm `cùng lúc` → mục `together`. Có "(quay …)" hay có người dẫn không hiện hình: thêm "view" — máy quay vào
        những ai đang DIỄN (không phải người nói): một con thú → cận, một mình (độ choán khung do scene.py chọn theo động tác); thú + người hay nhiều thú → trung."""
        entry = {'together': turns}
        if option is None and not any(turn['who'] in narrator_labels for turn in turns): return entry
        subjects, size = [], None
        for word in [part.strip() for part in (option or '').split(',') if part.strip()]:
            if word.lower() in SHOT_SIZES: size = SHOT_SIZES[word.lower()]
            elif word.lower().startswith('quay '): subjects += [who_of(label, where) for label in re.split(r'\s+và\s+|\s*\+\s*', word[5:].strip()) if label]
            else: raise ScriptError(f'{where}: không hiểu "{word}" trong "cùng lúc (…)" — viết "quay mèo" hay "quay mèo và mẹ", rồi cận / trung / toàn: "cùng lúc (quay mèo, cận): …"')
        if option is not None and not subjects and size is None: raise ScriptError(f'{where}: "cùng lúc (…)" cần "quay <ai>" — ví dụ "cùng lúc (quay mèo): mẹ: Mèo nhà mình… | mèo: [chui hộp]"')
        actors = [turn['who'] for turn in turns if turn['who'] not in narrator_labels]
        subjects = list(dict.fromkeys(subjects or [who for who in actors if not any(t['who'] == who and 'say' in t for t in turns)] or actors))
        if not subjects: raise ScriptError(f'{where}: nhóm này không có ai hiện trên hình để máy quay — thêm một nhân vật diễn')
        if any(who in narrator_labels for who in subjects): raise ScriptError(f'{where}: người dẫn không hiện hình, máy không quay được — "quay …" phải là một người hay con vật trong cảnh')
        size = size or ('close' if len(subjects) == 1 and is_pet(subjects[0]) else 'medium')
        entry['view'] = {'on': subjects, 'size': size, **({'alone': True} if len(subjects) == 1 else {})}
        return entry

    def turn_of(body, where):
        """Một lượt: "tên (tâm trạng): lời" · "tên: [hành động…]" · "tên → tên khác: hành động"."""
        m = re.match(r'^(.+?)\s*→\s*(.+?)\s*:\s*(.+)$', body)
        if m and m.group(3).strip().lower().strip('[]') in COMBO_WORDS:
            if who_of(m.group(1), where) in narrator_labels: raise ScriptError(f'{where}: người dẫn không hiện hình chỉ nói được — "{m.group(1).strip()}: <lời>"')
            who, verb = who_of(m.group(1), where), m.group(3).strip().lower().strip('[]')
            name = COMBO_WORDS[verb]
            targets = [f'@{who_of(part, where)}' for part in re.split(r'\s*→\s*', m.group(2))]
            params = COMBOS[name]['params']
            if len(targets) > len(params) or not params:
                raise ScriptError(f'{where}: "{verb}" cần {len(params)} đích ({", ".join(params) or "không có"}) — ví dụ: "bác sĩ → chó → bé trai: trả thú"')
            if 'scale' in params and len(targets) == params.index('scale'): targets.append(SCALE_NAME)      # tiêm phòng: cân bằng cái cân tự thêm
            return {'who': who, 'do': [[name] + targets]}
        if m:
            who, target, verb = who_of(m.group(1), where), who_of(m.group(2), where), m.group(3).strip().lower().strip('[]')
            if who in narrator_labels or target in narrator_labels: raise ScriptError(f'{where}: người dẫn không hiện hình chỉ nói được — "{m.group(1).strip()}: <lời>"')
            chip = CHIP_VERB.match(verb)
            if chip: return {'who': who, 'do': [['scanChip', f'@{target}', {'id': chip.group(2)}]]}
            if verb in TARGETED_PRESENTER:          # ĐỢT 39 C: "bác sĩ → bé trai: selfie" — chụp ảnh tự sướng CÙNG người / con vật kia
                if is_pet(who): raise ScriptError(f'{where}: "{verb}" là việc của người — thú không cầm điện thoại')
                if target == who: raise ScriptError(f'{where}: "{verb}" cùng một người khác — "bác sĩ → bé trai: {verb}"')
                return {'who': who, 'do': [[TARGETED_PRESENTER[verb], 1.6, {'with': f'@{target}'}]]}
            walk49c = WALK_49C.match(verb)          # ĐỢT 49 C: "bé → chó: dắt đi dạo" (sang trái / phải, quãng tuỳ chọn)
            if walk49c:
                if is_pet(who): raise ScriptError(f'{where}: "{verb}" là việc của người cầm dây — "bé → chó: dắt đi dạo"')
                return {'who': who, 'do': [['walkOnLeash', f'@{target}', 4, (-1 if walk49c.group(1) and 'trái' in walk49c.group(1) else 1) * int(walk49c.group(2) or 300)]]}
            # ĐỢT 164: "cô lễ tân → cún: vẫy tay" / "bé → bà: chào" / "mẹ → bé: gật đầu" — động tác KHÔNG cần đích hướng về một người / con vật:
            # quay về phía họ (`face`) rồi làm. Trước đây lỗi: 'không biết "vẫy tay"'.
            if verb not in TARGETED and target != who:
                pet164 = is_pet(who)
                own164 = (CAT_ACTIONS if pet164 and is_cat(who) else {}) | (DOG_ACTIONS if pet164 and is_dog(who) else {}) | (PET_ACTIONS86 if pet164 else PERSON_ACTIONS)
                act164 = own164.get(verb) or ACTIONS.get(verb)
                if act164: return {'who': who, 'do': [['face', f'@{target}'], act164]}
            if verb not in TARGETED: raise ScriptError(f'{where}: không biết "{verb}" — dùng: {", ".join(TARGETED)}')
            action, extra = TARGETED[verb]
            # ĐỢT 145: "bé → chó: kéo co" — động tác của CON CHÓ (kéo co, dựa chân) mà người đứng trước: đảo lại, con chó làm với người ấy
            # (trước đây lỗi: '"tugOfWar" is a dog's action — "be" is a person').
            if verb in TARGETED_DOG and not is_pet(who) and is_pet(target): who, target = target, who
            # ĐỢT 154: "bé → chó: ôm" — ôm CON VẬT: bế nó lên ôm vào lòng (`carry`); chó to không bế được thì quỳ xuống cạnh nó mà vuốt
            # ve (`stroke` — tools/scene.py tự cho quỳ). Trước đây lỗi: '"hug" needs the other person'.
            if action == 'hug' and is_pet(target) and not is_pet(who):
                species = next((c.get('species') for c in characters if c['name'] == target), '')
                action, extra = ('stroke' if species in BIG_PETS52 else 'carry'), None
            step = [action, f'@{target}'] + ([extra] if extra else [])
            return {'who': who, 'do': [step]}
        m = re.match(r'^(.+?)(?:\s*\(([^)]*)\))?\s*:\s*(.+)$', body)
        if not m: raise ScriptError(f'{where}: không hiểu dòng này — viết "tên: lời", "tên: [hành động]" hay "tên → tên khác: hành động"')
        who, mood_word, rest = who_of(m.group(1), where), (m.group(2) or '').strip().lower(), m.group(3).strip()
        pet, turn = is_pet(who), {'who': who}
        if who in narrator_labels and (mood_word or rest.startswith('[')): raise ScriptError(f'{where}: "{m.group(1).strip()}" là người dẫn không hiện hình — chỉ có lời ("{m.group(1).strip()}: <lời>"), không tâm trạng, không [hành động]')
        # ĐỢT 85: "(hát)" — câu là lời bài HÁT ("bé (hát): Một con vịt…", "Muop (vui, hát): Meo meo…"); "(hát, micro)" — người cầm micro hát.
        parts85 = [p.strip() for p in mood_word.split(',')] if mood_word else []
        sung85, mic85 = any(p in SING_WORDS85 for p in parts85), any(p in MIC_WORDS85 for p in parts85)
        if sung85 or mic85:
            if not sung85: raise ScriptError(f'{where}: "micro" đi cùng "hát" — "{m.group(1).strip()} (hát, micro): lời bài hát"')
            if rest.startswith('['): raise ScriptError(f'{where}: "(hát)" cần lời bài hát — "{m.group(1).strip()} (hát): La la la…", không phải [hành động]')
            if who in narrator_labels: raise ScriptError(f'{where}: người dẫn không hiện hình không hát — chỉ có lời')
            if mic85 and pet: raise ScriptError(f'{where}: {m.group(1).strip()} là thú — không cầm micro')
            turn['sing'] = True
            if mic85: sing_mics85.add(who)
            mood_word = ', '.join(p for p in parts85 if p not in SING_WORDS85 and p not in MIC_WORDS85)
        if mood_word:
            table = PET_MOODS if pet else PERSON_MOODS
            mood = table.get(mood_word) or (mood_word if mood_word in table.values() else None)
            if not mood: raise ScriptError(f'{where}: tâm trạng "{mood_word}" chưa có — dùng: {", ".join(table)}')
            turn['mood'] = mood
        pov51 = PHONE_POV51.match(rest)          # đợt 51: góc nhìn cầm điện thoại
        if pov51:
            if pet: raise ScriptError(f'{where}: {m.group(1).strip()} là thú — không cầm điện thoại')
            if who in narrator_labels: raise ScriptError(f'{where}: người dẫn không hiện hình không cầm điện thoại')
            parts = [part.strip() for part in pov51.group(2).split('|') if part.strip()]
            phone = {'from': parts[0] if parts else ''}
            for part in parts[1:]:
                low = part.lower()
                if low.startswith('trả lời:'): phone['reply'] = part.split(':', 1)[1].strip()
                elif low.startswith('nút:'): phone['chip'] = part.split(':', 1)[1].strip()
                else: phone.setdefault('messages', []).append(part)
            if not phone['from'] or not phone.get('messages'): raise ScriptError(f'{where}: "{pov51.group(1)}" cần người gửi và ít nhất một tin — "[mở tin nhắn: PHÒNG KHÁM THÚ Y MẪU | Nhắc lịch: bé Mít tiêm mũi 2 ngày 15/12]"')
            turn['view'] = {'phone': phone}
            return turn
        if rest.startswith('['):
            if not rest.endswith(']'): raise ScriptError(f'{where}: thiếu "]"')
            # ĐỢT 39 C: chữ trên bảng ("giơ bảng: Giảm 20%") có thể chứa dấu cách và "|" — rút ra trước khi tách theo dấu phẩy.
            signs = []
            inner = SIGN_TEXT.sub(lambda m: (signs.append(m.group(2).strip().strip('"').strip()) or f'giơ bảng#{len(signs) - 1}'), rest[1:-1])
            for word in [part.strip().lower() for part in inner.split(',') if part.strip()]:
                table = PET_MOODS if pet else PERSON_MOODS
                if (word in table or word in table.values()) and not (word in BRACKET_FIRST and not pet):
                    if 'mood' in turn: raise ScriptError(f'{where}: hai tâm trạng trong một lượt')
                    turn['mood'] = table.get(word, word)
                elif word in MARKS: turn['mark'] = MARKS[word]
                elif word in SWITCHES: turn['lamp'] = SWITCHES[word]
                elif word in POWER: turn['power'] = POWER[word]
                elif word in SKIES: turn['sky'] = SKIES[word]
                elif word in COMBO_WORDS and not COMBOS[COMBO_WORDS[word]]['params']: turn.setdefault('do', []).append(COMBO_WORDS[word])
                elif word in COMBO_WORDS: raise ScriptError(f'{where}: "{word}" cần đích — viết "tên → con vật: {word}"')
                elif word.startswith('giơ bảng#') or word in SIGN_WORDS or (not pet and word in PRESENTER_WORDS):         # ĐỢT 39 C
                    if pet: raise ScriptError(f'{where}: {m.group(1).strip()} là thú — "{word}" chỉ dành cho người')
                    if word in SIGN_WORDS or (word.startswith('giơ bảng#') and not signs[int(word.split('#')[1])]):
                        raise ScriptError(f'{where}: "giơ bảng" cần chữ trên bảng — "{m.group(1).strip()}: [giơ bảng: Giảm 20%]" (1–3 dòng ngắn, ngắt bằng |)')
                    turn.setdefault('do', []).append(['holdSign', signs[int(word.split('#')[1])]] if word.startswith('giơ bảng#') else list(PRESENTER_WORDS[word]))
                elif not pet and word in PERSON_ACTIONS: turn.setdefault('do', []).append(PERSON_ACTIONS[word])          # đợt 42 D: người "nhảy" là nhảy múa
                elif pet and is_cat(who) and word in CAT_ACTIONS: turn.setdefault('do', []).append(CAT_ACTIONS[word])          # đợt 67: mèo "đứng hai chân" là đứng như người
                elif pet and word in PET_ACTIONS86: turn.setdefault('do', []).append(PET_ACTIONS86[word])          # đợt 86: thú "đàn" là đàn piano
                elif pet and is_dog(who) and word in DOG_ACTIONS: turn.setdefault('do', []).append(DOG_ACTIONS[word])          # đợt 70: chó "đi hai chân" là đi hai chân sau
                elif pet and (jump75 := JUMP_ONTO75.match(word)):          # đợt 75: "mèo: [nhảy lên bàn]" / "[nhảy lên sofa]" / "[nhảy xuống]"
                    if jump75.group(1) == 'xuống': turn.setdefault('do', []).append('jumpDown'); continue
                    place = jump75.group(2)
                    choice = next((box for box in ON_WORDS.get(place, (place,)) if box in boxes), None)
                    if not choice: raise ScriptError(f'{where}: bối cảnh này không có "{place}" để {m.group(1).strip()} nhảy lên — có: {", ".join(boxes) or "không có hộp nào"}')
                    turn.setdefault('do', []).append(['jumpOnto', choice])
                elif word in ACTIONS or re.match(r'^[a-zA-Z]+$', word): turn.setdefault('do', []).append(ACTIONS.get(word, word))
                else: raise ScriptError(f'{where}: không biết hành động "{word}" — ví dụ: {", ".join(list(ACTIONS)[:14])}…')
        else:
            turn['say'] = rest          # đợt 82: thú cũng nói được — mõm mấp máy theo lời ("mèo: Con đói rồi!", "giọng …" ở dòng nhân vật)
        return turn

    def attach_toast(entry, note):
        """Thẻ thông báo gắn vào lượt của một nhân vật thật (người dẫn không hiện hình không mang thẻ); không có thì giữ lại cho lượt sau."""
        group = entry['together'] if 'together' in entry else [entry]
        turn = next((t for t in group if t['who'] not in narrator_labels), None)
        if turn is None: return False
        turn['toast'] = note
        return True

    script, pending = [], None
    for where, line in lines:
        if line.lower().startswith('thông báo:'):
            # THÔNG BÁO của ứng dụng ("thông báo: Nhắc lịch tái khám | Thứ Bảy 9:00"): thẻ trượt vào khung ở lượt KẾ TIẾP.
            parts = [part.strip() for part in line.split(':', 1)[1].split('|')]
            if not parts[0]: raise ScriptError(f'{where}: "thông báo:" cần một tiêu đề — "thông báo: Nhắc lịch tái khám | Thứ Bảy 9:00"')
            pending = {'title': parts[0], **({'text': parts[1]} if len(parts) > 1 and parts[1] else {})}
            continue
        # ĐỢT 42 A — "mẹ (lồng tiếng) → mèo: [chui hộp] | Mèo nhà mình thích chui hộp lắm." = "cùng lúc (quay mèo): mẹ: Mèo nhà mình… | mèo: [chui hộp]"
        voice_over = VOICEOVER_LINE.match(line)
        together = TOGETHER_LINE.match(line)
        if voice_over:
            speaker, actor, action, words = voice_over.groups()
            script.append(together_entry([turn_of(f'{speaker}: {words}', where), turn_of(f'{actor}: {action}', where)], f'quay {actor}', where))
        elif together:
            parts = [part.strip() for part in together.group(2).split('|') if part.strip()]
            if len(parts) < 2: raise ScriptError(f'{where}: "cùng lúc:" cần ít nhất hai lượt, cách nhau bằng "|"')
            script.append(together_entry([turn_of(part, where) for part in parts], together.group(1), where))
        else:
            script.append(turn_of(line, where))
        if pending and attach_toast(script[-1], pending): pending = None
    if pending and script and not attach_toast(script[-1], pending): raise ScriptError('thông báo: không có nhân vật nào trên hình để gắn thẻ — đặt nó trước lượt của một người hay con vật')
    if not script: raise ScriptError('kịch bản chưa có dòng thoại / hành động nào')
    script = expand_combos(script)              # combo → từng lượt: đồ cầm (ống tiêm, bìa hồ sơ), cái cân… tính như viết tay
    stage_sofa(script, characters, boxes, portrait)
    script = put_down_to_hug167(script)

    # Chỉ giữ nhân vật CÓ MẶT trong kịch bản của cảnh này (phim nhiều cảnh: dàn nhân vật khai một lần cho cả phim).
    used = {name for pair in re.findall(r'"who": "([^"]+)"|"@([^"]+)"', json.dumps(script, ensure_ascii=False)) for name in pair if name}
    characters = [c for c in characters if c['name'] in used] or characters
    if narrators and not characters: raise ScriptError('chỉ có người dẫn không hiện hình — cần ít nhất một nhân vật trên hình')
    # ĐỒ CẦN CẦM cho một động tác: "tiêm" cần ống tiêm, "dắt" cần dây dắt — người viết kịch bản không phải tự khai (đợt 28:
    # "bác sĩ → mèo: tiêm" dừng hẳn với lỗi "not holding a syringe").
    needs = {'inject': 'syringe', 'leash': 'leash', 'readChart': 'clipboard', 'handOverBag': 'bag',
             'takeSelfie': 'phone'}      # đợt 39 C — điện thoại cất sẵn, lấy ra lúc chụp
    needs.update({'readPhone': 'phone'})          # đợt 51
    for c in characters:          # đợt 85: "(hát, micro)" — người ấy cầm micro (đang cầm món khác thì báo)
        if c['name'] in sing_mics85:
            if c.get('holds') and c['holds'] != 'mic': raise ScriptError(f'"{c["name"]}" đã cầm {c["holds"]} — không cầm thêm micro được')
            c['holds'] = 'mic'
    for turn in script:          # đợt 51: góc nhìn cầm điện thoại — người ấy tự có điện thoại cất sẵn
        who = next((c for c in characters if isinstance(turn, dict) and isinstance(turn.get('view'), dict) and 'phone' in turn['view'] and c['name'] == turn.get('who')), None)
        if who and not who.get('holds') and not who.get('species'): who['holds'], who['holdsHidden'] = 'phone', True
    needs.update({'payByQR': 'phone', 'payByCard': 'card', 'giveChange': 'cash', 'stampCard': 'stampcard', 'pourDrink': {'kind': 'cup', 'open': True}})       # đợt 39 A
    needs.update({name: 'phone' for name in PHONE_SHOWN})          # đợt 55 — điện thoại ĐANG CẦM (bỏ "cất" ngay dưới vòng lặp)
    for turn in (t for entry in script for t in (entry.get('together', []) if isinstance(entry, dict) and 'together' in entry else [entry])):
        for step in turn.get('do', []) if isinstance(turn, dict) else []:
            item = needs.get(step[0] if isinstance(step, list) and step else step if isinstance(step, str) else None)
            who = next((c for c in characters if c['name'] == turn.get('who')), None)
            if item and who and not who.get('holds') and not who.get('species'):
                who['holds'] = item if isinstance(item, str) else {'L': item}
                if item in ('syringe', 'clipboard', 'cash', 'stampcard', 'phone'): who['holdsHidden'] = True      # cất sẵn: chỉ lấy ra lúc tiêm / đọc bệnh án / thối tiền / đóng dấu / chụp ảnh (đợt 39 A: cash, stampcard; đợt 39 C: phone)
            elif item and who and not who.get('species') and isinstance(who.get('holds'), str) and who['holds'] != item and 'bag' in (who['holds'], item) and isinstance(item, str):
                # ĐỢT 43 B — túi thuốc + một món cất sẵn (phát thuốc: đọc đơn rồi đưa túi): túi ĐANG CẦM ở tay phải (`handOverBag` cần
                # túi hiện), món kia (bìa hồ sơ…) cất ở tay trái.
                other = item if who['holds'] == 'bag' else who['holds']
                who['holds'] = {'R': 'bag', 'L': other}
                who['holdsHidden'] = ['L']
            elif item and who and isinstance(who.get('holds'), str) and who['holds'] != item and not who.get('species') and who.get('holdsHidden'):
                # Món thứ hai (đợt 37: "tiêm phòng" rồi "khám tổng quát" — ống tiêm VÀ bìa hồ sơ): tay kia. Ống tiêm ở tay phải
                # (tay mặc định, như khi chỉ có nó).
                first = who['holds']
                who['holds'] = {'R': 'syringe', 'L': item if first == 'syringe' else first} if 'syringe' in (first, item) else {'R': first, 'L': item}
    # ĐỢT 55 — gọi điện / khoe / bấm điện thoại / nhận thông báo cần THẤY máy: điện thoại của người ấy không cất (một mình nó — cất cả tay thì bỏ cất).
    for turn in (t for entry in script for t in (entry.get('together', []) if isinstance(entry, dict) and 'together' in entry else [entry])):
        steps = [step[0] if isinstance(step, list) and step else step for step in (turn.get('do', []) if isinstance(turn, dict) else [])]
        who = next((c for c in characters if isinstance(turn, dict) and c['name'] == turn.get('who') and not c.get('species')), None)
        if who and any(name in PHONE_SHOWN for name in steps) and who.get('holds') == 'phone': who.pop('holdsHidden', None)
    # ĐỢT 43 — NGƯỜI NHẬN món đồ (`handOver`) phải có sẵn một món cùng loại cất đi thì mới ĐÓN lấy (`take`, tools/scene.py); không thì
    # món đồ trôi vào khoảng không ("bé → chó → mẹ: nhặt đồ đưa"). Món của người đưa: món vừa nhặt (`pickUp`, mặc định quả bóng) hay món đang cầm.
    picked = {}
    for turn in (t for entry in script for t in (entry.get('together', []) if isinstance(entry, dict) and 'together' in entry else [entry])):
        for step in turn.get('do', []) if isinstance(turn, dict) else []:
            if isinstance(step, list) and step and step[0] == 'pickUp':
                picked[turn.get('who')] = next((a['item'] for a in step[1:] if isinstance(a, dict) and isinstance(a.get('item'), str)), 'toy')
            if not (isinstance(step, list) and len(step) > 1 and step[0] == 'handOver' and isinstance(step[1], str) and step[1].startswith('@')): continue
            giver = next((c for c in characters if c['name'] == turn.get('who')), None)
            taker = next((c for c in characters if c['name'] == step[1][1:]), None)
            kind = picked.get(turn.get('who')) or (giver.get('holds') if giver and isinstance(giver.get('holds'), str) else None)
            if kind and taker and not taker.get('holds') and not taker.get('species'): taker.update(holds=kind, holdsHidden=True)
    # NGƯỜI NHẬN tiền thối / thẻ đóng dấu (đợt 39 A) cũng cần một món cùng loại CẤT SẴN — trước đây chỉ người đưa được cấp, nên "khách: [quét mã]"
    # rồi "thu ngân → khách: thối tiền" dừng với "no free hand to receive the banknotes" (khách chỉ có điện thoại). Món nhận ở tay trái, món kia tay phải.
    for turn in (t for entry in script for t in (entry.get('together', []) if isinstance(entry, dict) and 'together' in entry else [entry])):
        for step in turn.get('do', []) if isinstance(turn, dict) else []:
            if not (isinstance(step, list) and len(step) == 2 and step[0] in ('giveChange', 'stampCard') and isinstance(step[1], str) and step[1].startswith('@')): continue
            kind = needs[step[0]]
            taker = next((c for c in characters if c['name'] == step[1][1:] and not c.get('species')), None)
            if not taker: continue
            got, hidden = taker.get('holds'), taker.get('holdsHidden')
            if not got: taker.update(holds=kind, holdsHidden=True); continue
            if isinstance(got, str):
                if got == kind: taker['holdsHidden'] = True; continue
                taker['holds'] = {'R': got, 'L': kind}
                taker['holdsHidden'] = True if hidden is True else ['L']
            elif isinstance(got, dict) and kind not in [v if isinstance(v, str) else (v or {}).get('kind') for v in got.values()]:
                free = next((side for side in ('L', 'R') if side not in got), None)
                if not free: continue                     # hai tay đã đầy: steps.py báo lỗi như cũ
                got[free] = kind
                taker['holdsHidden'] = True if hidden is True else sorted(set(hidden if isinstance(hidden, list) else []) | {free})
    scene = {'id': slug(os.path.splitext(os.path.basename(base))[0]).replace('_', '-'), 'set': {'preset': preset}, 'characters': characters + [n for n in narrators if n['name'] in used], 'script': script}
    # CÂN (đợt 35): một cái cân trên sàn cạnh người cân đầu tiên, phía không có con vật, cùng độ sâu (con vật được đặt lên nó trong
    # mặt phẳng của người ấy).
    weighs = [(turn['who'], step[1][1:]) for turn in script if isinstance(turn, dict) for step in turn.get('do', []) if isinstance(step, list) and step and step[0] == 'weigh']
    if weighs:
        doer = next(c for c in characters if c['name'] == weighs[0][0])
        pet = next((c for c in characters if c['name'] == weighs[0][1]), None)
        side = -1 if not pet or float(pet.get('x', 0)) >= float(doer.get('x', 0)) else 1
        scene['set'].setdefault('cutouts', []).append({'kind': 'scale', 'name': SCALE_NAME, 'x': round(float(doer.get('x', 0)) + side * 160), 'z': doer.get('z', -560)})
    # ĐỢT 50 C — LỒNG VẬN CHUYỂN: một cái lồng trên sàn cạnh người dùng lồng đầu tiên (phía không có con vật, lùi sau người một chút); các bước lồng
    # chưa gọi tên lồng thì gọi nó — trừ lúc người đang xách lồng (đặt xuống ngay trước mặt). Thả ra mà chưa cho vào: con vật ở trong lồng từ đầu.
    flat50c = [t for entry in script for t in (entry.get('together', []) if isinstance(entry, dict) and 'together' in entry else [entry]) if isinstance(t, dict)]
    for t in flat50c:
        if isinstance(t.get('do'), list): t['do'] = [[step] if step in ('pickUpCarrier', 'putDownCarrier') else step for step in t['do']]
    uses50c = [(t, step) for t in flat50c for step in t.get('do', []) if (step if isinstance(step, str) else step[0] if isinstance(step, list) and step else None) in ('putInCarrier', 'takeOutOfCarrier', 'pickUpCarrier', 'putDownCarrier')]
    if uses50c and not any(item.get('name') == CARRIER_NAME for item in scene['set'].get('cutouts', [])):
        doer = next(c for c in characters if c['name'] == uses50c[0][0]['who'])
        pet = next((c for c in characters if isinstance(uses50c[0][1], list) and len(uses50c[0][1]) > 1 and c['name'] == str(uses50c[0][1][1])[1:]), None)
        side = -1 if not pet or float(pet.get('x', 0)) >= float(doer.get('x', 0)) else 1
        scene['set'].setdefault('cutouts', []).append({'kind': 'carrier', 'name': CARRIER_NAME, 'x': round(float(doer.get('x', 0)) + side * 230), 'z': doer.get('z', -560) - 30})
        holding50c, inside50c = set(), set()
        for t, step in uses50c:
            name, who = step[0], t['who']
            if name == 'putInCarrier':
                step.insert(2, '@' + CARRIER_NAME)
                if isinstance(step[-1], dict) and step[-1].get('carry'): holding50c.add(who)
                else: inside50c.add(step[1][1:])
            elif name == 'pickUpCarrier': step.insert(1, '@' + CARRIER_NAME); holding50c.add(who); inside50c.clear()
            elif name == 'putDownCarrier': holding50c.discard(who)
            elif name == 'takeOutOfCarrier':
                if who in holding50c: holding50c.discard(who)
                else:
                    step.insert(2, '@' + CARRIER_NAME)
                    if step[1][1:] not in inside50c:
                        c = next((c for c in characters if c['name'] == step[1][1:]), None)
                        if c is not None and not c.get('inCarrier'): c['inCarrier'] = CARRIER_NAME; c.pop('x', None); c.pop('z', None)
                inside50c.discard(step[1][1:])
    # ĐỢT 42 F — TẮM: con vật được tắm đứng trong chậu tắm (tools/scene.py tự thêm chậu vừa cỡ nó) từ đầu cảnh.
    bathed = {step[1][1:] for entry in script for turn in (entry.get('together', []) if isinstance(entry, dict) and 'together' in entry else [entry]) if isinstance(turn, dict)
              for step in turn.get('do', []) if isinstance(step, list) and len(step) > 1 and step[0] == 'bathPet' and isinstance(step[1], str)}
    for c in characters:
        if c['name'] in bathed and 'species' in c: c['inTub'] = True
    # CHỈ PHIM X-QUANG (đợt 35): đặt một đèn đọc phim ("xray") cạnh người chỉ — cùng chiều sâu, phía xa con vật / người khác.
    for turn in (t for entry in script for t in (entry.get('together', []) if isinstance(entry, dict) and 'together' in entry else [entry])):
        steps = turn.get('do', []) if isinstance(turn, dict) else []
        for n, step in enumerate(steps):
            if step != 'showXray' and step != ['showXray']: continue
            who = next((c for c in characters if c['name'] == turn.get('who')), None)
            if not who or who.get('species'): continue
            viewer = 'phim-' + slug(who['name'])
            if not any(item.get('name') == viewer for item in scene['set'].get('cutouts', [])):
                # Bên nào trống hơn (xa người / con vật gần nhất hơn), trong phòng (|x| ≤ 800).
                others = [float(c.get('x', 0)) for c in characters if c is not who]
                spots = [x for x in (float(who.get('x', 0)) - 200, float(who.get('x', 0)) + 200) if abs(x) <= 800] or [float(who.get('x', 0)) - 200]
                place = max(spots, key=lambda x: min((abs(x - o) for o in others), default=1e9))
                scene['set'].setdefault('cutouts', []).append({'kind': 'xray', 'name': viewer, 'x': round(place), 'z': who.get('z', -560)})
            steps[n] = ['showXray', viewer]
    if head.get('ánh sáng'):
        # "chiều → tối": cảnh bắt đầu lúc chiều, trời tối dần từ giữa cảnh (6 giây).
        parts = [part.strip().lower() for part in re.split(r'→|->', head['ánh sáng'])]
        moods = [LIGHTS.get(part) for part in parts]
        if len(parts) > 2 or not all(moods): raise ScriptError(f'ánh sáng phải là {", ".join(LIGHTS)}, hay "chiều → tối" — "{head["ánh sáng"]}"')
        scene['set']['light'] = moods[0]
        if len(moods) == 2 and script:
            middle = script[len(script) // 2]
            if isinstance(middle, dict) and 'sky' not in middle: middle['sky'] = {'to': moods[1], 'dur': 6}
    if portrait: scene['width'], scene['height'] = 1080, 1920
    if subtitles != 'bật': scene['captions'] = 'tiktok' if subtitles == 'tiktok' else False
    if camera == 'tự động': scene['camera'] = 'auto'
    for key, card in (('mở đầu', 'intro'), ('kết thúc', 'outro')):
        if head.get(key) and key == 'mở đầu' and head[key].split('|')[0].strip().lower() == 'hook':
            # "mở đầu: hook | Tiêu đề | dòng phụ": chữ lớn bật lên trên cảnh đầu (không phải thẻ tĩnh).
            parts = [part.strip() for part in head[key].split('|')[1:]]
            if not parts or not parts[0]: raise ScriptError('"mở đầu: hook | Tiêu đề | dòng phụ" — thiếu tiêu đề')
            scene['hook'] = {'title': parts[0], **({'text': parts[1]} if len(parts) > 1 and parts[1] else {})}
            continue
        if head.get(key):
            parts = [part.strip() for part in head[key].split('|')]
            scene[card] = {k: v for k, v in zip(('title', 'text', 'cta'), parts) if v}
            if head.get('logo'): scene[card]['logo'] = head['logo']
    if head.get('nhạc'): scene['music'] = head['nhạc']
    return scene


def build_film(text, base):
    """Một kịch bản → danh sách tệp cảnh (+ tuỳ chọn film.json). Có dòng "=== …" thì mỗi dòng ấy mở một cảnh:
    "=== tên · bối cảnh: … · ánh sáng: … · máy: …". Phần trước dòng "===" đầu tiên là phần chung (khung, nhạc, mở đầu,
    kết thúc, logo, dàn nhân vật); mở đầu vào cảnh đầu, kết thúc vào cảnh cuối, nhạc thành nhạc nền của cả phim."""
    raw = text.splitlines()
    marks = [n for n, line in enumerate(raw) if line.strip().startswith('===')]
    if not marks: return [build_scene(text, base)], {}
    head, cast, loose = parse('\n'.join(raw[:marks[0]]))
    if loose: raise ScriptError(f'{loose[0][0]}: dòng kịch bản nằm trước cảnh đầu tiên — đặt nó sau một dòng "=== tên cảnh · bối cảnh: …"')
    scenes = []
    for index, start in enumerate(marks):
        end = marks[index + 1] if index + 1 < len(marks) else len(raw)
        marker = raw[start].strip().lstrip('=').strip()
        local = {}
        for part in re.split(r'\s*·\s*', marker):
            if ':' in part:
                key, value = part.split(':', 1)
                if key.strip().lower() not in HEAD_KEYS: raise ScriptError(f'dòng {start + 1}: không hiểu "{key.strip()}" — dùng: {", ".join(HEAD_KEYS)}')
                local[key.strip().lower()] = value.strip()
        section_head, section_cast, lines = parse('\n'.join(raw[start + 1:end]), start + 2)
        merged = dict({k: v for k, v in head.items() if k not in ('mở đầu', 'kết thúc', 'nhạc', 'âm lượng nhạc')}, **local, **section_head)
        if index == 0 and head.get('mở đầu'): merged['mở đầu'] = head['mở đầu']
        if index == len(marks) - 1 and head.get('kết thúc'): merged['kết thúc'] = head['kết thúc']
        roster = {who['label'].lower(): who for who in cast}
        roster.update({who['label'].lower(): who for who in section_cast})
        name = f'{os.path.splitext(base)[0]}-{index + 1}'
        scenes.append(build_parsed(merged, list(roster.values()), lines, name, soft_boxes=True))
    film = {'transition': 'fade'}
    if head.get('nhạc'): film['music'] = head['nhạc']
    if head.get('âm lượng nhạc'):
        try: film['musicVolume'] = float(head['âm lượng nhạc'])
        except ValueError: raise ScriptError(f'âm lượng nhạc phải là một số (0.2) — "{head["âm lượng nhạc"]}"')
    for scene in scenes: scene.pop('music', None)
    return scenes, film


def main():
    parser = argparse.ArgumentParser(description='Kịch bản chữ thường → scene.json → composition (tools/scene.py).')
    parser.add_argument('script', help='tệp kịch bản .txt')
    parser.add_argument('--no-build', action='store_true', help='chỉ viết .scene.json, không dựng')
    args = parser.parse_args()
    try: text = open(args.script, encoding='utf-8').read()
    except OSError as error: sys.exit(f'script: không đọc được {args.script}: {error}')
    stem = os.path.splitext(args.script)[0]
    try: scenes, film = build_film(text, args.script)
    except ScriptError as error: sys.exit(f'script: {args.script}: {error}')
    files = []
    for number, scene in enumerate(scenes, 1):
        out = stem + (f'-{number}' if len(scenes) > 1 else '') + '.scene.json'
        json.dump(scene, open(out, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
        files.append(out); print(out)
    if len(scenes) > 1:
        # PHIM NHIỀU CẢNH: film.json cho tools/film.py (chuyển cảnh, nhạc nền hạ khi có lời, phụ đề .srt, ảnh bìa).
        film = dict(film, scenes=[os.path.basename(path) for path in files], output=os.path.basename(stem) + '.mp4')
        film_path = stem + '.film.json'
        json.dump(film, open(film_path, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
        print(film_path)
        if args.no_build: return
        sys.exit(subprocess.run([sys.executable, os.path.join(HERE, 'film.py'), film_path]).returncode)
    if args.no_build: return
    done = subprocess.run([sys.executable, os.path.join(HERE, 'scene.py'), files[0], '--force'])
    sys.exit(done.returncode)


if __name__ == '__main__':
    main()
