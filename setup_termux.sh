#!/usr/bin/env bash
# Termux-এ প্রয়োজনীয় প্যাকেজ ইনস্টল করে।
#
#   bash setup_termux.sh
set -euo pipefail

if ! command -v pkg >/dev/null 2>&1; then
  echo "এই স্ক্রিপ্টটি Termux (Android) টার্মিনালে চালাতে হবে।" >&2
  echo "বিকল্প: pkg install git python openssh termux-api" >&2
  exit 1
fi

echo "==> প্যাকেজ তালিকা আপডেট হচ্ছে..."
pkg update -y
pkg upgrade -y

echo "==> মূল প্যাকেজ ইনস্টল হচ্ছে..."
pkg install -y git python openssh termux-api

echo "==> এখন চালান:"
echo "    ./run.sh info"
echo "    ./run.sh selftest"
