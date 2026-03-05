import os
import time
import sys
import random

RESET   = "\033[0m"
BOLD    = "\033[1m"
DIM     = "\033[2m"
RED     = "\033[91m"
GREEN   = "\033[92m"
YELLOW  = "\033[93m"
CYAN    = "\033[96m"
WHITE   = "\033[97m"
GRAY    = "\033[90m"
BLACK   = "\033[30m"
MAGENTA = "\033[95m"
ORANGE  = "\033[33m"
BG_RED    = "\033[41m"
BG_GREEN  = "\033[42m"
BG_YELLOW = "\033[43m"
BG_CYAN   = "\033[46m"

WIDTH = 66

def clear():
    os.system("cls" if os.name == "nt" else "clear")

def typewrite(text, delay=0.022, color=""):
    for ch in text:
        sys.stdout.write(color + ch + RESET)
        sys.stdout.flush()
        time.sleep(delay)
    print()

def glitch(text, iterations=3):
    chars = "!@#$%^&*<>?/|\\~`"
    for _ in range(iterations):
        corrupted = ""
        for ch in text:
            if random.random() < 0.3:
                corrupted += random.choice(chars)
            else:
                corrupted += ch
        sys.stdout.write(f"\r  {RED}{corrupted}{RESET}")
        sys.stdout.flush()
        time.sleep(0.08)
    sys.stdout.write(f"\r  {WHITE}{text}{RESET}\n")
    sys.stdout.flush()

def banner(title, subtitle="", color=CYAN):
    print()
    print(color + "+" + "=" * WIDTH + "+" + RESET)
    print(color + "|" + RESET + "  " + BOLD + f"{title:<{WIDTH - 2}}" + RESET + color + "|" + RESET)
    if subtitle:
        print(color + "|" + RESET + "  " + GRAY + f"{subtitle:<{WIDTH - 2}}" + RESET + color + "|" + RESET)
    print(color + "+" + "=" * WIDTH + "+" + RESET)

def box(lines, color=GRAY):
    print(color + "+" + "-" * WIDTH + "+" + RESET)
    for line in lines:
        print(color + "| " + RESET + f"{line:<{WIDTH - 1}}" + color + "|" + RESET)
    print(color + "+" + "-" * WIDTH + "+" + RESET)

def alert_box(lines, color=RED):
    print(color + "!" + "=" * WIDTH + "!" + RESET)
    for line in lines:
        print(color + "! " + RESET + BOLD + f"{line:<{WIDTH - 1}}" + RESET + color + "!" + RESET)
    print(color + "!" + "=" * WIDTH + "!" + RESET)

def status(label, value, lc=CYAN, vc=WHITE):
    print(f"  {lc}{label:<24}{RESET} {vc}{value}{RESET}")

def divider(char="-", color=GRAY):
    print(color + char * WIDTH + RESET)

def prompt(msg, color=YELLOW):
    return input(f"\n  {color}[INPUT]{RESET} {msg}: ").strip()

def pause(msg="Press ENTER to continue..."):
    input(f"\n  {GRAY}{msg}{RESET}")

def result_pass(msg):
    print(f"\n  {BOLD}{BG_GREEN}{BLACK}  SECURE  {RESET}  {GREEN}{msg}{RESET}")

def result_fail(msg):
    print(f"\n  {BOLD}{BG_RED}{WHITE}  BREACH  {RESET}  {RED}{msg}{RESET}")

def result_warn(msg):
    print(f"\n  {BOLD}{BG_YELLOW}{BLACK}  WARNING {RESET}  {YELLOW}{msg}{RESET}")

def thinking(label="Analyzing", duration=1.5):
    frames = ["[    ]", "[=   ]", "[==  ]", "[=== ]", "[====]", "[ ===]", "[  ==]", "[   =]"]
    end = time.time() + duration
    i = 0
    while time.time() < end:
        sys.stdout.write(f"\r  {CYAN}{frames[i % len(frames)]}{RESET}  {GRAY}{label}...{RESET}")
        sys.stdout.flush()
        time.sleep(0.12)
        i += 1
    sys.stdout.write("\r" + " " * 60 + "\r")
    sys.stdout.flush()

def threat_bar(score, max_score=100):
    filled = int((score / max_score) * 40)
    empty  = 40 - filled
    if score < 30:
        color = GREEN
    elif score < 60:
        color = YELLOW
    elif score < 80:
        color = ORANGE
    else:
        color = RED
    bar = color + "[" + "#" * filled + "-" * empty + "]" + RESET
    return f"{bar}  {color}{BOLD}{score}/{max_score}{RESET}"

def menu(title, options, color=CYAN):
    print(f"\n  {BOLD}{color}{title}{RESET}")
    divider(color=GRAY)
    for key, label in options:
        print(f"  {YELLOW}[{key}]{RESET}  {label}")
    divider(color=GRAY)
    return prompt("Select", color=YELLOW)
