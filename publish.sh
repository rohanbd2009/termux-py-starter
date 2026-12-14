#!/usr/bin/env bash
# এই স্ক্রিপ্টটি GitHub-এ public রিপোজিটরি তৈরি করে এবং কোড push করে।
#
# Termux-এ চালান:
#     bash publish.sh
#
# নাম বা visibility বদলাতে:
#     REPO_NAME=my-project VISIBILITY=private bash publish.sh
set -euo pipefail
cd "$(dirname "$0")"

REPO_NAME="${REPO_NAME:-termux-py-starter}"
VISIBILITY="${VISIBILITY:-public}"

echo "==> রিপোজিটরি: $REPO_NAME ($VISIBILITY)"

# --- ১. গিট ইমেইল ও নাম ---
if ! git config user.email >/dev/null 2>&1; then
  read -r -p "==> GitHub ইমেইল: " EMAIL
  git config user.email "$EMAIL"
fi
if ! git config user.name >/dev/null 2>&1; then
  read -r -p "==> গিট নাম: " NAME
  git config user.name "$NAME"
fi

# --- ২. gh CLI ও লগইন ---
if ! command -v gh >/dev/null 2>&1; then
  if command -v pkg >/dev/null 2>&1; then
    echo "==> gh CLI ইনস্টল হচ্ছে..."
    pkg install -y gh
  else
    echo "gh CLI দরকার। ইনস্টল: https://cli.github.com" >&2
    exit 1
  fi
fi

if ! gh auth status >/dev/null 2>&1; then
  echo "==> GitHub লগইন (একবারই)"
  echo "    ফোনে দেখানো কোডটা ব্রাউজারে github.com/login/device-এ লিখে অথরাইজ করুন।"
  gh auth login --hostname github.com --git-protocol https --web
fi

# --- ৩. commit ---
if [ -n "$(git status --porcelain)" ]; then
  echo "==> কোড commit হচ্ছে..."
  git add -A
  git commit -m "Update termux-py-starter"
else
  echo "==> নতুন কোনো পরিবর্তন নেই"
fi

# --- ৪. রিপোজিটরি তৈরি ও push ---
LOGIN="$(gh api user -q .login)"
if gh repo view "$LOGIN/$REPO_NAME" >/dev/null 2>&1; then
  echo "==> \"$REPO_NAME\" আগে থেকেই আছে — শুধু push করছি"
  git remote remove origin 2>/dev/null || true
  git remote add origin "https://github.com/$LOGIN/$REPO_NAME.git"
  git push -u origin HEAD
else
  echo "==> রিপোজিটরি তৈরি হচ্ছে..."
  gh repo create "$REPO_NAME" --$VISIBILITY --source=. --remote=origin --push
fi

echo
echo "✔ সফল! লিংক: https://github.com/$LOGIN/$REPO_NAME"
echo "  ক্লোন করতে: git clone https://github.com/$LOGIN/$REPO_NAME.git"
