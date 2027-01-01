#!/bin/sh
# REVIEW every action of one character BEFORE using it in a scene — each action runs through
# sequence(), exactly as tools/scene.py runs it, and is captured at several moments.
#   tools/actions.sh <id> [file.png] [--turned] [--only "label,label"] [--cols 6] [--zoom 2]
#   tools/actions.sh vet                       → actions-vet.png (facing front)
#   tools/actions.sh granny --turned           → actions-granny-turned.png (three-quarter stance)
#   tools/actions.sh vet --only "clap,wai"     → just those rows
#   tools/actions.sh dog                       → a pet's actions
#   tools/actions.sh ragdoll --build round     → a pet's actions in the round (chibi) build (đợt 52 B)
#   tools/actions.sh vet --only rest          → just the rest row (rest, close-ups, turns); configs/<id>.json applied unless --no-config
#   tools/actions.sh vet --pet persian         → a person's pet rows with that breed (same kind: cat rows only change to a cat)
# Rows come from tools/action-catalog.json (demo steps, held items, a pet within reach). A row whose
# action throws shows the error in red and the run exits 1.
set -e
cd "$(dirname "$0")/.."
ID="${1:?usage: tools/actions.sh <id> [file.png] [--turned] [--only labels] [--cols n] [--zoom n]}"; shift
OUT=""; STANCE="front"; ONLY=""; COLS=6; ZOOM=1; BUILD=""; PET=""; CONFIG=1
while [ $# -gt 0 ]; do
  case "$1" in
    --turned) STANCE="turned" ;;
    --only) shift; ONLY="$1" ;;
    --cols) shift; COLS="$1" ;;
    --zoom) shift; ZOOM="$1" ;;
    --build) shift; BUILD="$1" ;;
    --pet) shift; PET="$1" ;;
    --no-config) CONFIG=0 ;;
    *) OUT="$1" ;;
  esac
  shift
done
[ -n "$OUT" ] || { if [ "$STANCE" = turned ]; then OUT="actions-$ID-turned.png"; else OUT="actions-$ID.png"; fi; }
case "$OUT" in /*) ;; *) OUT="$(pwd)/$OUT" ;; esac
CHROME_BIN="$(sh tools/chrome.sh)"
# Cổng: một cổng TRỐNG do hệ điều hành cấp (hai lượt chạy song song không đụng nhau). PORT=… để chỉ định.
PORT="${PORT:-$(python3 -c "import socket; s = socket.socket(); s.bind(('127.0.0.1', 0)); print(s.getsockname()[1])")}"
python3 tools/serve.py "$PORT" >/dev/null 2>&1 &
SRV=$!
# Dọn dẹp khi thoát mà GIỮ NGUYÊN mã thoát: `wait` trả về mã của tiến trình nền vừa bị dừng (143), với `set -e` nó thành mã thoát
# của cả script — PASS mà vẫn bị coi là hỏng. Vì thế mỗi lệnh dọn dẹp đều có `|| true`, rồi thoát bằng mã đã giữ lại.
cleanup() { status=$?; kill $SRV 2>/dev/null || true; wait $SRV 2>/dev/null || true; exit $status; }
trap cleanup EXIT
i=0; until curl -s -o /dev/null "http://127.0.0.1:$PORT/tools/actions.html" || [ $i -ge 30 ]; do i=$((i+1)); python3 -c "import time; time.sleep(0.2)"; done
ENC_ONLY="$(python3 -c "import sys, urllib.parse; print(urllib.parse.quote(sys.argv[1]))" "$ONLY")"
URL="http://127.0.0.1:$PORT/tools/actions.html?eager=1&nv=$ID&stance=$STANCE&cols=$COLS&zoom=$ZOOM&only=$ENC_ONLY&build=$BUILD&pet=$PET&config=$CONFIG"
rm -f "$OUT"
set +e
CHROME_BIN="$CHROME_BIN" python3 tools/chrome_run.py "$URL" --wait DONE,ERROR --timeout 1200 --fail-on-error \
  --size-js "(document.body.scrollWidth) + ',' + (document.body.scrollHeight)" --screenshot "$OUT" --dump "$OUT.html" >/dev/null
RESULT=$?
set -e
if [ $RESULT -ne 0 ] || [ ! -f "$OUT" ]; then echo "actions: the review sheet of \"$ID\" did not render — run: sh tools/check.sh" >&2; exit 1; fi
if grep -q "<title>ERROR</title>" "$OUT.html" 2>/dev/null; then
  python3 -c "import re, sys, html; m = re.search(r'<pre id=\"failures\"[^>]*>(.*?)</pre>', open(sys.argv[1]).read(), re.S); print(html.unescape(m.group(1)) if m else '')" "$OUT.html" >&2
  rm -f "$OUT.html"; echo "$OUT"; echo "actions: some actions FAILED — see the red cells" >&2; exit 1; fi
rm -f "$OUT.html"
echo "$OUT"
