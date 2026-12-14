#!/usr/bin/env bash
# প্রজেক্টটি চালানোর সহজ স্ক্রিপ্ট — Termux ও Linux দুটোতেই চলে।
#
#   ./run.sh info
#   ./run.sh info --json
#   ./run.sh selftest
#   ./run.sh loop --interval 10 --count 3
set -euo pipefail

cd "$(dirname "$0")"

PY=""
if [ -x ".venv/bin/python" ]; then
  PY=".venv/bin/python"
elif command -v python >/dev/null 2>&1; then
  PY="python"
elif command -v python3 >/dev/null 2>&1; then
  PY="python3"
else
  echo "Python পাওয়া যায়নি। Termux-এ চালান: pkg install python" >&2
  exit 1
fi

# requirements.txt-এ সত্যিকারের নির্ভরতা থাকলেই pip চালানো হবে।
if [ -f requirements.txt ] && grep -qvE '^[[:space:]]*(#|$)' requirements.txt; then
  echo "==> নির্ভরতা ইনস্টল হচ্ছে..."
  "$PY" -m pip install -r requirements.txt
fi

exec "$PY" main.py "$@"
