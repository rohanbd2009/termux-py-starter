#!/usr/bin/env python3
"""
termux-py-starter
=================

Android-এর Termux-এ সরাসরি চলে এমন একটি ছোট, নির্ভরযোগ্য (dependency-free) Python
প্রজেক্ট। কোনো বাইরের লাইব্রেরি লাগে না, তাই `pkg install python` করার পরেই
`python main.py info` কাজ করে।

কমান্ড:
    python main.py info      # পরিবেশের তথ্য (টেক্সট বা JSON)
    python main.py selftest  # দ্রুত self-test
    python main.py loop      # দীর্ঘস্থায়ী লুপ ডেমো
"""

from __future__ import annotations

import argparse
import json
import os
import platform
import shutil
import subprocess
import sys
import time
from datetime import datetime, timezone
from typing import Any

APP_NAME = "termux-py-starter"
VERSION = "1.0.0"
TERMUX_PREFIX = "/data/data/com.termux/files/usr"


def _run(cmd: list[str], timeout: float = 5.0) -> str | None:
    """কমান্ড চালিয়ে stdout ফেরত দেয়; চালানো না গেলে বা error হলে None।"""
    try:
        proc = subprocess.run(cmd, capture_output=True, text=True, timeout=timeout, check=False)
    except (OSError, subprocess.SubprocessError):
        return None
    if proc.returncode != 0:
        return None
    return proc.stdout.strip() or None


def _battery() -> dict[str, Any] | None:
    """termux-api ইনস্টল থাকলে ব্যাটারির তথ্য আনে, না থাকলে None।"""
    raw = _run(["termux-battery-status"])
    if not raw:
        return None
    try:
        data = json.loads(raw)
    except json.JSONDecodeError:
        return None
    return {k: data.get(k) for k in ("percentage", "status", "temperature", "plugged")}


def _uptime_seconds() -> float | None:
    """/proc/uptime থেকে সিস্টেমের চলার সময় (সেকেন্ড)।"""
    try:
        with open("/proc/uptime", "r", encoding="utf-8") as fh:
            return round(float(fh.read().split()[0]), 1)
    except (OSError, ValueError, IndexError):
        return None


def collect_info() -> dict[str, Any]:
    """পরিবেশ সম্পর্কিত সব তথ্য একটি dict-এ ফেরত দেয়।"""
    try:
        usage = shutil.disk_usage(os.getcwd())
        free_gb = round(usage.free / (1024 ** 3), 2)
        total_gb = round(usage.total / (1024 ** 3), 2)
    except OSError:
        free_gb = total_gb = None

    return {
        "app": APP_NAME,
        "version": VERSION,
        "timestamp": datetime.now(timezone.utc).isoformat(timespec="seconds"),
        "python": sys.version.split()[0],
        "executable": sys.executable,
        "platform": platform.platform(),
        "machine": platform.machine(),
        "cpu_count": os.cpu_count(),
        "cwd": os.getcwd(),
        "user": os.environ.get("USER") or os.environ.get("USERNAME") or "unknown",
        "home": os.path.expanduser("~"),
        "is_termux": os.path.isdir(TERMUX_PREFIX),
        "git_available": shutil.which("git") is not None,
        "wake_lock_available": shutil.which("termux-wake-lock") is not None,
        "free_gb": free_gb,
        "total_gb": total_gb,
        "uptime_seconds": _uptime_seconds(),
        "battery": _battery(),
    }


def format_info(info: dict[str, Any]) -> str:
    """তথ্যগুলো মানুষের পড়ার উপযোগী লাইনে সাজায়।"""
    lines = [
        f"{info['app']} v{info['version']}",
        "-" * 46,
        f"Python      : {info['python']}  ({info['executable']})",
        f"Platform    : {info['platform']} ({info['machine']})",
        f"CPU cores   : {info['cpu_count']}",
        f"Termux      : {'হ্যাঁ' if info['is_termux'] else 'না'}",
        f"Git         : {'ইনস্টল করা' if info['git_available'] else 'ইনস্টল নেই'}",
        f"Wake lock   : {'উপলব্ধ' if info['wake_lock_available'] else 'নেই (pkg install termux-api)'}",
        f"Disk free   : {info['free_gb']} GB / {info['total_gb']} GB",
        f"Uptime      : {info['uptime_seconds']} সেকেন্ড",
        f"User        : {info['user']}",
        f"Working dir : {info['cwd']}",
    ]
    battery = info.get("battery")
    if battery:
        lines.append(f"Battery     : {battery.get('percentage')}% ({battery.get('status')})")
    else:
        lines.append("Battery     : তথ্য পাওয়া যায়নি (pkg install termux-api)")
    return "\n".join(lines)


def _write_probe() -> bool:
    """cwd-তে একটি অস্থায়ী ফাইল লিখে মুছে ফেলে (লেখার অনুমতি আছে কি না যাচাই)।"""
    path = os.path.join(os.getcwd(), ".selftest.tmp")
    try:
        with open(path, "w", encoding="utf-8") as fh:
            fh.write("ok")
        os.remove(path)
        return True
    except OSError:
        return False


def selftest() -> int:
    """ছোট self-test চালায়; সব ঠিক থাকলে 0, ব্যর্থ হলে 1 ফেরত দেয়।"""
    checks: list[tuple[str, bool]] = [
        ("Python 3.8+", sys.version_info >= (3, 8)),
        ("মূল মডিউল ইমপোর্ট হচ্ছে", True),
    ]
    info = collect_info()
    checks.append(("collect_info() কাজ করছে", isinstance(info, dict) and bool(info.get("platform"))))
    checks.append(("ফাইল লেখা যাচ্ছে", _write_probe()))
    checks.append(("git পাওয়া যায়", info["git_available"]))

    print(f"self-test: {APP_NAME}")
    print("-" * 46)
    failed = 0
    for name, ok in checks:
        print(f"[{'PASS' if ok else 'FAIL'}] {name}")
        failed += 0 if ok else 1
    print("-" * 46)
    if failed:
        print(f"{failed}টি চেক ব্যর্থ")
        return 1
    print("সব চেক পাস")
    return 0


def run_loop(interval: float, count: int | None) -> int:
    """নির্দিষ্ট ব্যবধানে টিক চিহ্ন প্রিন্ট করে দীর্ঘস্থায়ী কাজের ডেমো দেয়।"""
    print(f"{APP_NAME}: {interval} সেকেন্ড ব্যবধানে লুপ শুরু (Ctrl+C দিয়ে বন্ধ করুন)")
    if shutil.which("termux-wake-lock"):
        print("টিপ: স্ক্রিন বন্ধ হলেও চালু রাখতে 'termux-wake-lock' চালান।")
    tick = 0
    try:
        while count is None or tick < count:
            tick += 1
            now = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
            print(f"[{now}] tick #{tick}")
            if count is not None and tick >= count:
                break
            time.sleep(interval)
    except KeyboardInterrupt:
        print("\nবন্ধ করা হলো। ধন্যবাদ!")
    return 0


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog=APP_NAME,
        description="Termux-এর জন্য একটি ছোট Python প্রজেক্ট স্টার্টার।",
    )
    parser.add_argument("--version", action="version", version=f"{APP_NAME} {VERSION}")
    sub = parser.add_subparsers(dest="command")

    p_info = sub.add_parser("info", help="পরিবেশের তথ্য দেখান")
    p_info.add_argument("--json", action="store_true", help="JSON আকারে দেখান")

    sub.add_parser("selftest", help="দ্রুত self-test চালান")

    p_loop = sub.add_parser("loop", help="দীর্ঘস্থায়ী লুপ ডেমো")
    p_loop.add_argument("--interval", type=float, default=5.0, help="ব্যবধান (সেকেন্ড), ডিফল্ট 5")
    p_loop.add_argument("--count", type=int, default=None, help="কতবার চলবে (ডিফল্ট: চলতেই থাকবে)")

    return parser


def main(argv: list[str] | None = None) -> int:
    parser = build_parser()
    args = parser.parse_args(argv)
    command = args.command or "info"

    if command == "info":
        info = collect_info()
        if getattr(args, "json", False):
            print(json.dumps(info, ensure_ascii=False, indent=2))
        else:
            print(format_info(info))
        return 0
    if command == "selftest":
        return selftest()
    if command == "loop":
        return run_loop(args.interval, args.count)
    parser.print_help()
    return 1


if __name__ == "__main__":
    raise SystemExit(main())
