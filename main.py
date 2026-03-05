import sys
from core import display as D
from core.session import Session
from turing import analyst
from captcha import gate

def show_summary(session):
    D.clear()
    D.banner("FINAL SECURITY REPORT", "Social Engineering Defense Lab", color=D.MAGENTA)
    D.divider()
    s = session.summary()
    D.status("Session duration",     s["elapsed"])
    D.status("Threat score",         f"{s['threat_score']}/100")
    D.status("Threat level",         s["threat_level"],          lc=D.CYAN, vc=D.RED if s["threat_score"] > 60 else D.GREEN)
    D.status("Security breaches",    str(s["breaches"]),         lc=D.CYAN, vc=D.RED if s["breaches"] > 0 else D.GREEN)
    D.divider()
    D.status("Actor rounds",         str(s["turing_rounds"]))
    D.status("Correctly identified", str(s["turing_correct"]))
    D.status("Detection accuracy",   s["turing_accuracy"])
    D.divider()
    D.status("Awareness tests passed", str(s["captcha_passed"]))
    D.status("Awareness tests failed", str(s["captcha_failed"]))
    D.status("Awareness accuracy",     s["captcha_accuracy"])
    D.divider()
    print(f"\n  Threat level:  {D.threat_bar(s['threat_score'])}")
    D.divider()

    if s["threat_score"] < 20:
        D.result_pass("Excellent. You are highly resistant to social engineering.")
    elif s["threat_score"] < 50:
        D.result_warn("Moderate risk. Some manipulation tactics were effective against you.")
    else:
        D.result_fail("High risk. You showed significant vulnerability to social engineering.")

    if session.events:
        print(f"\n  {D.GRAY}Event log:{D.RESET}")
        for e in session.events[-8:]:
            print(f"  {D.GRAY}[{e['time']:>6}s]{D.RESET}  {e['event']}")

def main():
    session = Session()
    D.clear()

    D.glitch("INITIALIZING SOCIAL ENGINEERING DEFENSE LAB")
    D.thinking("Loading threat intelligence", duration=1.8)

    D.banner(
        "SOCIAL ENGINEERING DEFENSE LAB",
        "Individual Assignment  |  Artificial Intelligence",
        color=D.CYAN,
    )

    D.typewrite(
        "  Two modules. One mission: don't get played.",
        delay=0.025,
        color=D.GRAY,
    )
    print()

    D.box([
        "MODULE 1  —  TURING TEST (adversarial)",
        "  Based on: Turing, A.M. (1950). Computing Machinery and Intelligence.",
        "  You are a security analyst. An unknown contact reaches out.",
        "  Is it a real employee or an AI phishing bot?",
        "  Giving away credentials = immediate security breach.",
        "",
        "MODULE 2  —  CAPTCHA (reverse Turing)",
        "  Based on: von Ahn et al. (2003). CAPTCHA: Using Hard AI Problems.",
        "  The system tests YOUR security awareness.",
        "  Spot urgency traps, phishing URLs, manipulation tactics.",
        "  Wrong answers raise your threat score.",
    ], color=D.GRAY)

    while True:
        choice = D.menu(
            "MAIN MENU",
            [
                ("1", "Module 1: Identify the Actor     — you judge human or AI"),
                ("2", "Module 2: Security Awareness     — system judges you"),
                ("3", "View Threat Report"),
                ("Q", "Exit and view final report"),
            ],
            color=D.CYAN,
        )

        if choice == "1":
            analyst.run(session)
        elif choice == "2":
            gate.run(session)
        elif choice == "3":
            show_summary(session)
            D.pause()
        elif choice.upper() == "Q":
            show_summary(session)
            print()
            sys.exit(0)
        else:
            D.result_warn("Invalid choice.")

if __name__ == "__main__":
    main()
