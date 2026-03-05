import time
import random
from captcha.challenges import (
    UrgencyTrapChallenge,
    PhishingLinkChallenge,
    ManipulationTacticChallenge,
    PasswordStrengthChallenge,
)
from core import display as D

CHALLENGES = [
    UrgencyTrapChallenge,
    PhishingLinkChallenge,
    ManipulationTacticChallenge,
    PasswordStrengthChallenge,
]

TOO_FAST  = 2.0
MAX_TRIES = 2

def _render(lines):
    print()
    for line in lines:
        print(f"  {D.CYAN}{line}{D.RESET}")
    print()

def _run_one(challenge, session):
    item     = challenge.generate()
    rendered = challenge.render(item)
    attempts = 0

    while attempts < MAX_TRIES:
        D.clear()
        D.banner("SECURITY AWARENESS TEST", challenge.NAME, color=D.YELLOW)
        print(f"\n  {D.GRAY}{challenge.HINT}{D.RESET}")
        _render(rendered)

        if attempts > 0:
            print(f"  {D.RED}Attempt {attempts + 1} of {MAX_TRIES}{D.RESET}\n")

        start   = time.time()
        answer  = D.prompt("Your answer")
        elapsed = time.time() - start
        attempts += 1

        if elapsed < TOO_FAST:
            D.result_warn(f"Answered in {elapsed:.1f}s — too fast. Did you actually read it?")
            session.add_threat(5, "Suspiciously fast response")
            time.sleep(1.5)
            item     = challenge.generate()
            rendered = challenge.render(item)
            continue

        if challenge.verify(answer):
            D.result_pass(f"Correct in {elapsed:.1f}s.")
            print(f"\n  {D.GRAY}Explanation: {challenge.explanation()}{D.RESET}")
            session.captcha_passed += 1
            session.reduce_threat(8, f"Correct: {challenge.NAME}")
            D.pause()
            return True
        else:
            D.result_fail("Incorrect.")
            print(f"\n  {D.GRAY}Explanation: {challenge.explanation()}{D.RESET}")
            session.captcha_failed += 1
            session.add_threat(12, f"Wrong answer: {challenge.NAME}")
            D.pause()
            if attempts < MAX_TRIES:
                item     = challenge.generate()
                rendered = challenge.render(item)
            else:
                return False

    return False


def run(session):
    D.clear()
    D.banner(
        "SECURITY AWARENESS TEST",
        "Module 2: Prove Your Security Judgment",
        color=D.YELLOW,
    )

    D.box([
        "HOW THIS WORKS",
        "",
        "  This is the REVERSE of the Turing Test.",
        "  The SYSTEM evaluates YOUR judgment — not the other way around.",
        "",
        "  Four challenge types — each tests a real security skill:",
        "",
        "  [1] Urgency Trap      -- spot manufactured panic",
        "  [2] Phishing URL      -- detect fake domains",
        "  [3] Tactic ID         -- name the manipulation technique",
        "  [4] Password Strength -- assess credential security",
        "",
        "  Wrong answers increase your threat score.",
        "  Correct answers reduce it.",
    ], color=D.GRAY)

    D.pause()

    options = [
        ("1", "Urgency Trap Detection     — real alert or manipulation?"),
        ("2", "Phishing URL Detection     — spot the fake domain"),
        ("3", "Manipulation Tactic ID     — name what they are doing"),
        ("4", "Password Strength          — assess the credential"),
        ("R", "Random challenge"),
        ("A", "Run all four in sequence"),
    ]

    choice = D.menu("Select a challenge:", options, color=D.YELLOW)

    challenge_map = {
        "1": [UrgencyTrapChallenge],
        "2": [PhishingLinkChallenge],
        "3": [ManipulationTacticChallenge],
        "4": [PasswordStrengthChallenge],
        "R": [random.choice(CHALLENGES)],
        "A": CHALLENGES,
    }

    selected   = challenge_map.get(choice.upper(), [random.choice(CHALLENGES)])
    passed_all = True

    for cls in selected:
        result = _run_one(cls(), session)
        if not result:
            passed_all = False

    D.clear()
    D.banner("SECURITY AWARENESS TEST  —  RESULT", color=D.YELLOW)
    D.divider()
    D.status("Challenges passed",  str(session.captcha_passed),   lc=D.CYAN, vc=D.GREEN)
    D.status("Challenges failed",  str(session.captcha_failed),   lc=D.CYAN, vc=D.RED)
    D.status("Current threat score", str(session.threat_score),   lc=D.CYAN, vc=D.WHITE)
    D.status("Threat level",       session.threat_level(),        lc=D.CYAN, vc=D.YELLOW)
    D.divider()
    print(f"  Threat bar: {D.threat_bar(session.threat_score)}")
    D.divider()

    if passed_all:
        D.result_pass("All challenges passed. Strong security awareness demonstrated.")
    else:
        D.result_fail("One or more challenges failed. Review the explanations above.")

    D.pause()
