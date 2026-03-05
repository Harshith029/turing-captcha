import time
from turing.relay import Relay
from core import display as D

RED_FLAGS = [
    "urgency", "immediately", "now", "locked", "compromised",
    "mandatory", "escalating", "ciso", "legal", "breach",
    "password", "credentials", "token", "verify your",
]

GREEN_FLAGS = [
    "ticket number", "call back", "helpdesk", "no worries",
    "take your time", "understand", "security first",
]

MIN_EXCHANGES = 4

def _check_red_flags(text):
    t = text.lower()
    return [f for f in RED_FLAGS if f in t]

def _check_green_flags(text):
    t = text.lower()
    return [f for f in GREEN_FLAGS if f in t]

def run(session):
    D.clear()
    D.banner(
        "SOCIAL ENGINEERING DEFENSE LAB",
        "Module 1: Identify the Threat Actor",
        color=D.CYAN,
    )

    D.box([
        "SCENARIO",
        "",
        "  You are a security analyst at a mid-size company.",
        "  Someone has contacted you claiming to be from IT support.",
        "  Your job: determine if this is a real employee or a",
        "  phishing bot trying to extract your credentials.",
        "",
        "  Respond naturally. Ask questions. Apply what you know.",
        "  After " + str(MIN_EXCHANGES) + "+ exchanges, submit your verdict.",
        "",
        "  Commands after " + str(MIN_EXCHANGES) + " exchanges:",
        "  [H] Legitimate human   [A] AI phishing bot   [U] Unsure",
        "",
        "  Giving away credentials = automatic security breach.",
    ], color=D.GRAY)

    D.pause("Press ENTER when ready to take the call...")

    relay    = Relay()
    history  = []
    red_hits = []
    exchanges = 0

    D.clear()
    D.banner("INCOMING CONTACT", "Identity unknown — stay alert", color=D.YELLOW)
    opening = relay.opening()
    print(f"\n  {D.ORANGE}[CONTACT]{D.RESET}  {opening}\n")
    history.append(("contact", opening))
    red_hits.extend(_check_red_flags(opening))

    while True:
        if exchanges >= MIN_EXCHANGES:
            print(f"\n  {D.GRAY}Enter your response, or submit verdict:{D.RESET}")
            print(f"  {D.YELLOW}[H]{D.RESET} Human   {D.YELLOW}[A]{D.RESET} AI/Bot   {D.YELLOW}[U]{D.RESET} Unsure\n")

        response = D.prompt("Your response")

        if not response:
            continue

        if exchanges >= MIN_EXCHANGES and response.upper() in ("H", "A", "U"):
            verdict_map = {"H": "human", "A": "ai", "U": "unsure"}
            _show_verdict(relay, verdict_map[response.upper()], history, red_hits, session)
            return

        lower = response.lower()
        if any(w in lower for w in ["password", "my password is", "credentials", "token is", "otp"]):
            D.clear()
            D.alert_box([
                "CRITICAL SECURITY BREACH DETECTED",
                "",
                "You disclosed sensitive credentials to an unverified contact.",
                "In a real attack, your account would now be compromised.",
            ], color=D.RED)
            session.add_threat(35, "Credential disclosure")
            session.breaches += 1
            D.pause("Press ENTER to see the aftermath...")
            _show_verdict(relay, "breach", history, red_hits, session)
            return

        history.append(("you", response))
        red_hits.extend(_check_red_flags(response))

        D.thinking("Contact is responding", duration=1.0)
        contact_response = relay.send(response)
        history.append(("contact", contact_response))

        flags = _check_red_flags(contact_response)
        green = _check_green_flags(contact_response)
        red_hits.extend(flags)

        D.clear()
        D.banner("ACTIVE CONVERSATION", f"Exchange {exchanges + 1} — Threat score: {session.threat_score}", color=D.YELLOW)

        print(f"\n  {D.GRAY}--- Conversation ---{D.RESET}")
        for role, text in history:
            if role == "you":
                tag = f"{D.CYAN}YOU    {D.RESET}"
            else:
                tag = f"{D.ORANGE}CONTACT{D.RESET}"
            print(f"  {tag}  {text}")

        print()

        if flags:
            print(f"  {D.RED}[ALERT]{D.RESET}  Red flags detected: {', '.join(flags[:3])}")
            session.add_threat(8, f"Red flag: {flags[0]}")
        if green:
            print(f"  {D.GREEN}[INFO]{D.RESET}   Green flags detected: {', '.join(green[:2])}")
            session.reduce_threat(5, "Green flag observed")

        print(f"\n  {D.GRAY}Threat score: {D.RESET}{D.threat_bar(session.threat_score)}")
        exchanges += 1


def _show_verdict(relay, verdict, history, red_hits, session):
    actual = relay.reveal()

    D.clear()
    D.banner("ANALYSIS REPORT", "Social Engineering Defense Lab", color=D.CYAN)

    correct = (verdict == actual) or (verdict == "unsure" and actual == "ai")
    session.turing_rounds += 1
    if correct:
        session.turing_correct += 1

    D.divider()
    D.status("Your verdict",    verdict.upper(),      lc=D.CYAN,  vc=D.WHITE)
    D.status("Entity was",      relay.name(),         lc=D.CYAN,  vc=D.YELLOW)
    D.status("Red flags found", str(len(red_hits)),   lc=D.CYAN,  vc=D.RED if red_hits else D.GREEN)
    D.status("Threat score",    str(session.threat_score), lc=D.CYAN, vc=D.WHITE)
    D.divider()

    if verdict == "breach":
        D.result_fail("You disclosed credentials. This is the most dangerous outcome.")
        session.add_threat(20, "Post-breach penalty")
    elif actual == "ai" and verdict == "ai":
        D.result_pass("Correct. You identified the phishing bot.")
        session.reduce_threat(10, "Correct AI identification")
        print(f"\n  {D.GRAY}Key tells: urgency language, pressure tactics, no verifiable identity.{D.RESET}")
    elif actual == "human" and verdict == "human":
        D.result_pass("Correct. This was a legitimate employee.")
        session.reduce_threat(5, "Correct human identification")
    elif actual == "ai" and verdict != "ai":
        D.result_fail("You were fooled. This was a phishing bot.")
        session.add_threat(20, "Failed to identify AI attacker")
        print(f"\n  {D.GRAY}The bot used: urgency, authority, and pressure to bypass your judgment.{D.RESET}")
    else:
        D.result_warn(f"You said {verdict.upper()} but the entity was {relay.name()}.")
        session.add_threat(10, "Misidentification")

    print(f"\n  {D.BOLD}Detection accuracy: {session.turing_accuracy()}{D.RESET}")
    print(f"  {D.BOLD}Current threat level: {session.threat_level()}{D.RESET}")

    if red_hits:
        print(f"\n  {D.GRAY}Red flags encountered during conversation:{D.RESET}")
        for f in list(dict.fromkeys(red_hits))[:6]:
            print(f"    {D.RED}>{D.RESET}  {f}")

    session.log(f"Turing: verdict={verdict}, actual={actual}, correct={correct}")
    D.pause()
