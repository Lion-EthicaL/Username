#!/usr/bin/env python3
"""
Username Lookup CLI — Multi-platform username checker for Kali Linux & Termux

Usage:
    python3 cli.py                        # Interactive menu
    python3 cli.py -u <username>          # Quick search all platforms
    python3 cli.py -u <username> -p tik   # Search specific platforms
    python3 cli.py --list                 # List available platforms
"""

import sys
import time
import threading
import argparse
import os
from datetime import datetime

from platforms.tiktok import TikTok
from platforms.facebook import Facebook
from platforms.instagram import Instagram
from platforms.snapchat import Snapchat
from platforms.youtube import YouTube
from platforms.whatsapp import WhatsApp
from platforms.twitter import Twitter
from platforms.kik import Kik

# ─── ANSI colors ──────────────────────────────────────────────────────────────
C = {
    "reset": "\033[0m",
    "bold": "\033[1m",
    "dim": "\033[2m",
    "black": "\033[30m",
    "red": "\033[91m",
    "green": "\033[92m",
    "yellow": "\033[93m",
    "blue": "\033[94m",
    "magenta": "\033[95m",
    "cyan": "\033[96m",
    "white": "\033[97m",
    "bg_green": "\033[42m",
    "bg_red": "\033[101m",
    "bg_yellow": "\033[103m",
    "bg_blue": "\033[104m",
    "bg_magenta": "\033[105m",
    "bg_cyan": "\033[106m",
    "bg_dark": "\033[40m",
}

ALL_CHECKERS = {
    "1": TikTok(),
    "2": Facebook(),
    "3": Instagram(),
    "4": Snapchat(),
    "5": YouTube(),
    "6": WhatsApp(),
    "7": Twitter(),
    "8": Kik(),
}

PLATFORM_MENU = [
    ("1", "TikTok", "31"),
    ("2", "Facebook", "94"),
    ("3", "Instagram", "95"),
    ("4", "Snapchat", "93"),
    ("5", "YouTube", "91"),
    ("6", "WhatsApp", "92"),
    ("7", "Twitter / X", "97"),
    ("8", "Kik", "96"),
]


def print_banner():
    os.system("clear" if os.name == "posix" else "cls")
    print(f"{C['blue']}{C['bold']}")
    print(r"            /\ /\  ___  ___ _ __  ")
    print(r"           / / \ \/ __|/ _ \ '__| ")
    print(r"           \ \_/ /\__ \  __/ | ")
    print(r"            \___/ |___/\___|_| ")
    print(r"                     ____   __  __ __ ___   ____ ")
    print(r"                    | '_ \ / _` | `_ ` _ \ / _  | ")
    print(r"                    | | | | (_| | | | | | |  __/ ")
    print(r"                    |_| |_|\__,_|_| |_| |_|\___| ")
    print(f"{C['reset']}")
    print(f" {C['dim']}┌──────────────────────────────────────────────────────┐{C['reset']}")
    print(f" {C['dim']}│  Multi-Platform 👉 Username   •  Kali / Termux       │{C['reset']}")
    print(f" {C['dim']}│ Github: https://github.com/Lion-EthicaL/username     |{C['reset']}")
    print(f" {C['dim']}|                 {datetime.now().strftime('%Y-%m-%d %H:%M')}                     │{C['reset']}")
    print(f" {C['dim']}└──────────────────────────────────────────────────────┘{C['reset']}")
    print()


def print_menu():
    print(f"  {C['bold']}{C['cyan']}MAIN MENU:{C['reset']}")
    print()
    print(f"    {C['green']}1{C['reset']}  🔍  {C['bold']}Search all platforms{C['reset']}")
    print(f"    {C['yellow']}2{C['reset']}  🎯  {C['bold']}Search specific platforms{C['reset']}")
    print(f"    {C['blue']}3{C['reset']}  📋  {C['bold']}List platforms{C['reset']}")
    print(f"    {C['red']}0{C['reset']}  🚪  {C['bold']}Exit{C['reset']}")
    print()


def print_platform_selection():
    print(f"\n  {C['bold']}{C['yellow']}AVAILABLE PLATFORMS:{C['reset']}\n")
    for key, name, color_code in PLATFORM_MENU:
        color = f"\033[{color_code}m"
        print(f"    {color}●{C['reset']}  [{C['bold']}{key}{C['reset']}]  {name}")
    print(f"\n    {C['dim']}Example: 1,3,5  or 1-8  or  all{C['reset']}")
    print()


def select_platforms():
    print_platform_selection()
    choice = input(f"  {C['cyan']}Select platforms ↵{C['reset']} ").strip()

    if not choice or choice.lower() == "all":
        return list(ALL_CHECKERS.values())

    selected = []
    parts = [p.strip() for p in choice.replace(",", " ").split()]
    for part in parts:
        if "-" in part:
            try:
                start, end = part.split("-")
                for k in range(int(start), int(end) + 1):
                    k_str = str(k)
                    if k_str in ALL_CHECKERS:
                        selected.append(ALL_CHECKERS[k_str])
            except ValueError:
                pass
        else:
            if part in ALL_CHECKERS:
                selected.append(ALL_CHECKERS[part])

    return selected if selected else list(ALL_CHECKERS.values())


def check_platform(checker, username, results, index):
    results[index] = checker.check(username)


def run_search(username, checkers, show_summary_only=False):
    if not username:
        print(f"\n  {C['red']}✗ Username cannot be empty.{C['reset']}")
        return

    total = len(checkers)
    results = [None] * total
    threads = []

    print(f"\n  {C['bold']}Searching for: {C['cyan']}{username}{C['reset']}")
    print(f"  {C['dim']}Platforms: {total}  •  Please wait...{C['reset']}\n")

    for i, checker in enumerate(checkers):
        t = threading.Thread(target=check_platform, args=(checker, username, results, i))
        t.start()
        threads.append(t)

    # Live spinner
    spinner = "|/-\\"
    idx = 0
    while any(t.is_alive() for t in threads):
        sys.stdout.write(f"\r  {C['dim']}Checking... {spinner[idx % 4]}{C['reset']}")
        sys.stdout.flush()
        idx += 1
        time.sleep(0.1)
    sys.stdout.write("\r" + " " * 40 + "\r")

    for t in threads:
        t.join()

    found_count = sum(1 for r in results if r and r.get("found"))
    not_found_count = total - found_count

    print(f"  {'─' * 56}")
    print(f"  {C['bold']}{'PLATFORM':<22}{'STATUS':<12}{'PROFILE URL'}{C['reset']}")
    print(f"  {'─' * 56}")

    for r in results:
        if not r:
            continue
        if r.get("found"):
            status = f"{C['green']}{C['bold']}✓ FOUND{C['reset']}"
            arrow = f"{C['green']}→{C['reset']}"
        elif r.get("error") and ("WhatsApp" in r["error"] or "Timeout" in r["error"] or "Connection" in r["error"]):
            status = f"{C['yellow']}{C['bold']}⚠ {r['error'][:12]}{'':>5}{C['reset']}"
            arrow = f"{C['yellow']}→{C['reset']}"
        else:
            status = f"{C['red']}{C['bold']}✗ NOT FOUND{C['reset']}"
            arrow = f"{C['dim']}→{C['reset']}"

        name = r["platform"]
        url = r["profile_url"]
        print(f"  {name:<22}{status:<30}{arrow} {C['dim']}{url}{C['reset']}")

    print(f"  {'─' * 56}")
    print(f"  {C['bold']}Summary:  {C['green']}{found_count} found{C['reset']}  •  {C['red']}{not_found_count} not found{C['reset']}  •  {C['blue']}{total} total{C['reset']}")
    print()

    if found_count > 0:
        print(f"  {C['dim']}Found profiles for '{username}' on {found_count}/{total} platforms.{C['reset']}")
    print()


def interactive_mode():
    while True:
        print_banner()
        print_menu()
        choice = input(f"  {C['cyan']}Choose an option ↵{C['reset']} ").strip()

        if choice == "1":
            print_banner()
            username = input(f"\n  {C['cyan']}Enter username to search ↵{C['reset']} ").strip()
            run_search(username, list(ALL_CHECKERS.values()))
            input(f"  {C['dim']}Press Enter to continue...{C['reset']}")

        elif choice == "2":
            print_banner()
            checkers = select_platforms()
            username = input(f"\n  {C['cyan']}Enter username to search ↵{C['reset']} ").strip()
            run_search(username, checkers)
            input(f"  {C['dim']}Press Enter to continue...{C['reset']}")

        elif choice == "3":
            print_banner()
            print_platform_selection()
            input(f"\n  {C['dim']}Press Enter to continue...{C['reset']}")

        elif choice == "0":
            print(f"\n  {C['yellow']}Goodbye!{C['reset']}\n")
            sys.exit(0)

        else:
            print(f"\n  {C['red']}Invalid option. Press Enter to try again.{C['reset']}")
            input()


def parse_args():
    parser = argparse.ArgumentParser(
        description="Username Lookup — Multi-platform username checker",
        usage="python3 cli.py [-u USERNAME] [-p PLATFORMS] [--list]",
    )
    parser.add_argument("-u", "--username", help="Username to search")
    parser.add_argument(
        "-p", "--platforms",
        help="Platforms to check (comma-separated: 1,3,5 or 'all')",
        default="all",
    )
    parser.add_argument("--list", action="store_true", help="List available platforms and exit")
    return parser.parse_args()


def resolve_platforms(platform_arg):
    if not platform_arg or platform_arg.lower() == "all":
        return list(ALL_CHECKERS.values())
    selected = []
    parts = [p.strip() for p in platform_arg.replace(",", " ").split()]
    for part in parts:
        if "-" in part:
            try:
                s, e = part.split("-")
                for k in range(int(s), int(e) + 1):
                    if str(k) in ALL_CHECKERS:
                        selected.append(ALL_CHECKERS[str(k)])
            except ValueError:
                pass
        elif part in ALL_CHECKERS:
            selected.append(ALL_CHECKERS[part])
    return selected if selected else list(ALL_CHECKERS.values())


def main():
    args = parse_args()

    if args.list:
        print_banner()
        print_platform_selection()
        return

    if args.username:
        checkers = resolve_platforms(args.platforms)
        run_search(args.username.strip(), checkers)
        return

    interactive_mode()


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print(f"\n\n  {C['yellow']}Interrupted. Goodbye!{C['reset']}\n")
        sys.exit(0)
