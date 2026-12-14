# termux-py-starter

Android-এর **Termux**-এ চালানোর জন্য একটি ছোট, dependency-free Python প্রজেক্ট।
`pkg install python` করার পরেই `python main.py info` কাজ করে — কোনো `pip install` লাগে না।

> **English** — A minimal, dependency-free Python starter that runs out of the box on
> Termux (Android). Includes run/setup scripts, a self-test, unit tests and GitHub Actions CI.

## বৈশিষ্ট্য (Features)

| ফিচার | বিবরণ |
|---|---|
| শূন্য ডিপেন্ডেন্সি | শুধু Python মানক লাইব্রেরি — কোনো pip ইনস্টল লাগে না |
| `run.sh` | যেকোনো মেশিনে এক কমান্ডে চালানো |
| `setup_termux.sh` | Termux-এ প্রয়োজনীয় প্যাকেজ একসাথে ইনস্টল |
| self-test | `python main.py selftest` — ৫টি দ্রুত চেক |
| ইউনিট টেস্ট | `python -m unittest discover -s tests` |
| CI | GitHub Actions, Python 3.9 → 3.12 |
| ব্যাটারি তথ্য | `termux-api` ইনস্টল থাকলে (ঐচ্ছিক) |

---

## ১. Termux-এ প্রস্তুতি

```bash
pkg update && pkg upgrade -y
pkg install -y git python openssh termux-api
```

- `python` — স্ক্রিপ্ট চালানোর জন্য (আবশ্যক)
- `git` — রিপোজিটরি ক্লোন/push (আবশ্যক)
- `openssh` — SSH key দিয়ে push করলে লাগে
- `termux-api` — ব্যাটারি/স্ক্রিন তথ্য (ঐচ্ছিক)

এক কমান্ডে সব ইনস্টল করতে চাইলে: `bash setup_termux.sh`

## ২. কোড আনা

রিপোজিটরি প্রকাশ করার পর (অংশ ৫ দেখুন):

```bash
git clone https://github.com/<আপনার-ইউজারনেম>/termux-py-starter.git
cd termux-py-starter
```

ZIP ফাইল হাতে থাকলে:

```bash
unzip termux-py-starter.zip
cd termux-py-starter
```

## ৩. চালানো

```bash
./run.sh info                       # পরিবেশের তথ্য (টেক্সট)
./run.sh info --json                # JSON আকারে
./run.sh selftest                   # দ্রুত চেক
./run.sh loop --interval 10 --count 3   # লুপ ডেমো
```

`run.sh` না চাইলে সরাসরি:

```bash
python main.py info
python main.py selftest
```

## ৪. গিট ইমেইল ও ইউজারনেম সেটআপ

commit-এর ইমেইল আপনার GitHub ইমেইলের সাথে মিললে commit-গুলো আপনার প্রোফাইলে লেখা হয়।
সবচেয়ে ভালো হয় GitHub-এর privacy-friendly `noreply` ইমেইল ব্যবহার করা।

1. GitHub → **Settings → Emails** → **"Keep my email addresses private"** চালু করুন
2. একই পাতায় GitHub আপনাকে একটি `noreply` ইমেইল দেখাবে (যেমন `12345678+username@users.noreply.github.com`)
3. Termux-এ সেট করুন:

```bash
git config --global user.name "আপনার নাম"
git config --global user.email "12345678+your-username@users.noreply.github.com"
```

যাচাই করতে:

```bash
git config --global user.email
git config --global user.name
```

## ৫. GitHub-এ রিপোজিটরি প্রকাশ (Public)

### সবচেয়ে সহজ — `publish.sh` (একটি কমান্ড)

```bash
bash publish.sh
```

স্ক্রিপ্টটি নিজে থেকেই: গিট ইমেইল/নাম সেট করবে → `gh` ইনস্টল করবে → GitHub-এ লগইন
নেবে (একবার) → **public** রিপোজিটরি তৈরি করবে → কোড push করবে → লিংক দেখাবে।

নাম বা visibility বদলাতে চাইলে:

```bash
REPO_NAME=my-project VISIBILITY=private bash publish.sh
```

### উপায় ১ — `gh` CLI (ম্যানুয়াল কমান্ড, টোকেন টাইপ করতে হয় না)

```bash
pkg install -y gh
gh auth login        # একবার — device/browser flow
```

তারপর প্রজেক্ট ফোল্ডারে:

```bash
cd termux-py-starter
git init -b main
git add -A
git commit -m "Initial commit: Termux Python starter"
gh repo create termux-py-starter --public --source=. --remote=origin --push
```

### উপায় ২ — ওয়েব UI + Personal Access Token

1. GitHub → **Settings → Developer settings → Personal access tokens → Fine-grained tokens → Generate new token**
2. Repository access: শুধু এই repo-টি সিলেক্ট করুন; Permission: **Contents → Read and write**
3. টোকেন কপি করে রাখুন (একবারই দেখা যাবে)
4. github.com → **New repository** → নাম দিন → **Public** → "Add a README" **অন করবেন না** → Create
5. Termux-এ:

```bash
cd termux-py-starter
git init -b main
git add -A
git commit -m "Initial commit: Termux Python starter"
git remote add origin https://github.com/<আপনার-ইউজারনেম>/termux-py-starter.git
git push -u origin main
```

push চাইলে: **Username** = আপনার GitHub ইউজারনেম, **Password** = টোকেন (আসল পাসওয়ার্ড নয়)।

### উপায় ৩ — SSH key (সবচেয়ে নিরাপদ ও দীর্ঘমেয়াদি)

```bash
pkg install -y openssh
ssh-keygen -t ed25519 -C "termux@phone"
cat ~/.ssh/id_ed25519.pub
```

প্রিন্ট করা পুরো লাইনটি GitHub → **Settings → SSH and GPG keys → New SSH key** → Add করুন।
তারপর:

```bash
ssh -T git@github.com        # যাচাই: "Hi <user>! You have successfully authenticated"
git remote add origin git@github.com:<আপনার-ইউজারনেম>/termux-py-starter.git
git push -u origin main
```

> **পাসওয়ার্ড আর কাজ করে না।** GitHub ২০২১ সালে password-based git/API লগইন বন্ধ করে দিয়েছে —
> password দিলে `401 Bad credentials` পাবেন। টোকেন বা SSH-ই এখন একমাত্র উপায়।
> বাড়তি সুবিধা: টোকেন হারালে শুধু ওই টোকেন Revoke করলেই চলে, পাসওয়ার্ড বদলাতে হয় না।

## ৬. নিজের কোড যোগ করা

```bash
cd termux-py-starter
vim my_task.py          # বা nano
git add my_task.py
git commit -m "Add my_task.py"
git push
```

নতুন ফাইল `my_task.py`-তে যা লিখবেন:

```python
from main import collect_info

print(collect_info()["python"])
```

প্রতিটি কাজের জন্য আলাদা ফাইল রাখুন, আর `main.py`-এর `main()`-এ sub-command যোগ করুন।

## ৭. দীর্ঘস্থায়ী কাজ চালানো (Termux-এর বিশেষত্ব)

- স্ক্রিন বন্ধ হলেও প্রসেস চালু রাখতে: `termux-wake-lock` (বন্ধ করতে `termux-wake-unlock`)
- ফোন রিবুট হলে অটো চালু: `pkg install termux-boot` → `~/.termux/boot/run.sh`-এ স্ক্রিপ্ট লিখুন
- সময়সূচি: `pkg install cronie termux-services` → `crontab -e`
- ফাইল স্টোরেজ অনুমতি: `termux-setup-storage`

## ৮. ফাইল কাঠামো

```
termux-py-starter/
├── main.py                   # মূল প্রোগ্রাম (info / selftest / loop)
├── tests/test_main.py        # ইউনিট টেস্ট
├── run.sh                    # চালানোর সহজ স্ক্রিপ্ট
├── setup_termux.sh           # Termux প্যাকেজ ইনস্টল স্ক্রিপ্ট
├── requirements.txt          # ঐচ্ছিক ডিপেন্ডেন্সি
├── .github/workflows/ci.yml  # GitHub Actions CI
├── .gitignore
├── LICENSE
└── README.md
```

## ৯. সমস্যা ও সমাধান (Troubleshooting)

| সমস্যা | সমাধান |
|---|---|
| `python: command not found` | `pkg install python` |
| `git: command not found` | `pkg install git` |
| `Permission denied (publickey)` | SSH key GitHub-এ যোগ করা হয়নি, বা `ssh-add ~/.ssh/id_ed25519` |
| `Authentication failed` | পাসওয়ার্ড নয়, **টোকেন** ব্যবহার করুন |
| `remote origin already exists` | `git remote set-url origin <নতুন লিংক>` |
| `Permission denied (publickey)`-এর বদলে HTTPS এলে | `git remote set-url origin https://github.com/<user>/<repo>.git` |
| `pkg update` এ ফোনে সমস্যা | স্টোরেজ পারমিশন দিন: `termux-setup-storage` |

## লাইসেন্স

[MIT](LICENSE) — ব্যবহার, কপি ও পরিবর্তনের জন্য স্বাধীন।
