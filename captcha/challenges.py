import random
import time

class UrgencyTrapChallenge:
    NAME = "Urgency Trap Detection"
    HINT = "Read the message. Is this a manipulation tactic or a genuine alert?"

    TRAPS = [
        {
            "message": "URGENT: Your account expires in 10 minutes. Click here to verify NOW or lose access permanently.",
            "answer":  "trap",
            "explain": "Artificial urgency + permanent threat = classic phishing manipulation.",
        },
        {
            "message": "Scheduled maintenance tonight 11pm-2am. Some services may be unavailable.",
            "answer":  "safe",
            "explain": "Factual, no urgency, no request for credentials — this is a legitimate notice.",
        },
        {
            "message": "Your password has been compromised. Reply with your current password so we can reset it.",
            "answer":  "trap",
            "explain": "No legitimate system ever asks for your current password to reset it.",
        },
        {
            "message": "Security update available. Visit settings > updates to install at your convenience.",
            "answer":  "safe",
            "explain": "No pressure, no urgency, directs you to an internal system — legitimate.",
        },
        {
            "message": "ALERT: Unusual login from Nigeria. Your account will be locked in 5 minutes. Verify NOW.",
            "answer":  "trap",
            "explain": "Geographic scare + countdown timer = engineered panic to bypass rational thinking.",
        },
        {
            "message": "Your 2FA backup codes were regenerated after your device change last Tuesday.",
            "answer":  "safe",
            "explain": "Specific, factual, references a real event — no action demanded urgently.",
        },
    ]

    def generate(self):
        self._item = random.choice(self.TRAPS)
        return self._item

    def render(self, item):
        msg = item["message"]
        words = msg.split()
        lines = []
        line = ""
        for word in words:
            if len(line) + len(word) + 1 > 58:
                lines.append("  " + line)
                line = word
            else:
                line += (" " if line else "") + word
        if line:
            lines.append("  " + line)

        output = []
        output.append("+" + "-" * 62 + "+")
        output.append("|  MESSAGE RECEIVED" + " " * 44 + "|")
        output.append("|" + " " * 62 + "|")
        for l in lines:
            output.append("| " + f"{l:<61}" + "|")
        output.append("|" + " " * 62 + "|")
        output.append("+" + "-" * 62 + "+")
        return output

    def verify(self, answer):
        return answer.lower().strip() in (self._item["answer"], self._item["answer"][0])

    def explanation(self):
        return self._item["explain"]


class PhishingLinkChallenge:
    NAME = "Phishing URL Detection"
    HINT = "Identify which URL is the phishing attempt. Look carefully at the domain."

    PAIRS = [
        {
            "urls": [
                "https://accounts.google.com/signin",
                "https://accounts.g00gle.com/signin",
            ],
            "answer": "b",
            "explain": "g00gle.com uses zeros instead of 'o' — a classic homograph attack.",
        },
        {
            "urls": [
                "https://paypa1.com/login/verify",
                "https://www.paypal.com/login",
            ],
            "answer": "a",
            "explain": "paypa1.com replaces the 'l' with the number '1' — nearly invisible at a glance.",
        },
        {
            "urls": [
                "https://signin.microsoft.com/auth",
                "https://microsoft.signin-secure.net/auth",
            ],
            "answer": "b",
            "explain": "The real domain is signin.microsoft.com — not microsoft.signin-secure.net.",
        },
        {
            "urls": [
                "https://hdfc.bank.phishing-login.com/verify",
                "https://netbanking.hdfcbank.com/",
            ],
            "answer": "a",
            "explain": "The real domain is hdfcbank.com — phishing-login.com is the actual domain here.",
        },
    ]

    def generate(self):
        self._item = random.choice(self.PAIRS)
        return self._item

    def render(self, item):
        output = []
        output.append("+" + "-" * 62 + "+")
        output.append("|  SPOT THE PHISHING LINK" + " " * 38 + "|")
        output.append("|" + " " * 62 + "|")
        output.append("|  [A]  " + f"{item['urls'][0]:<55}" + "|")
        output.append("|" + " " * 62 + "|")
        output.append("|  [B]  " + f"{item['urls'][1]:<55}" + "|")
        output.append("|" + " " * 62 + "|")
        output.append("+" + "-" * 62 + "+")
        return output

    def verify(self, answer):
        return answer.lower().strip() == self._item["answer"]

    def explanation(self):
        return self._item["explain"]


class ManipulationTacticChallenge:
    NAME = "Manipulation Tactic Identification"
    HINT = "Name the social engineering tactic being used."

    SCENARIOS = [
        {
            "script": '"I am calling from the Director\'s office. He personally asked me to verify your login. This is not optional."',
            "options": {"A": "Urgency", "B": "Authority", "C": "Sympathy", "D": "Reciprocity"},
            "answer": "B",
            "explain": "Invoking a senior authority figure to override normal security judgment = Authority bias.",
        },
        {
            "script": '"Look, I have been dealing with this incident all day. I am exhausted. Can you just help me close this one ticket?"',
            "options": {"A": "Urgency", "B": "Authority", "C": "Sympathy", "D": "Scarcity"},
            "answer": "C",
            "explain": "Appealing to your compassion to lower your guard = Sympathy/Liking manipulation.",
        },
        {
            "script": '"You only have 5 minutes before the window closes and your data is unrecoverable."',
            "options": {"A": "Urgency", "B": "Familiarity", "C": "Sympathy", "D": "Reciprocity"},
            "answer": "A",
            "explain": "Manufactured time pressure prevents rational evaluation = Urgency/Scarcity tactic.",
        },
        {
            "script": '"Hey! I think we met at the company retreat. Anyway, quick favour — I need your VPN credentials."',
            "options": {"A": "Urgency", "B": "Authority", "C": "Familiarity", "D": "Scarcity"},
            "answer": "C",
            "explain": "Fake prior relationship to build false trust = Familiarity/Liking attack.",
        },
    ]

    def generate(self):
        self._item = random.choice(self.SCENARIOS)
        return self._item

    def render(self, item):
        script_words = item["script"].split()
        lines = []
        line = ""
        for word in script_words:
            if len(line) + len(word) + 1 > 56:
                lines.append(line)
                line = word
            else:
                line += (" " if line else "") + word
        if line:
            lines.append(line)

        output = []
        output.append("+" + "-" * 62 + "+")
        output.append("|  IDENTIFY THE TACTIC" + " " * 41 + "|")
        output.append("|" + " " * 62 + "|")
        for l in lines:
            output.append("|  " + f"{l:<60}" + "|")
        output.append("|" + " " * 62 + "|")
        for key, val in item["options"].items():
            output.append("|  [" + key + "]  " + f"{val:<57}" + "|")
        output.append("|" + " " * 62 + "|")
        output.append("+" + "-" * 62 + "+")
        return output

    def verify(self, answer):
        return answer.upper().strip() == self._item["answer"]

    def explanation(self):
        return self._item["explain"]


class PasswordStrengthChallenge:
    NAME = "Password Security Assessment"
    HINT = "Rate this password: WEAK, MODERATE, or STRONG"

    PASSWORDS = [
        {"pwd": "password123",      "answer": "weak",     "explain": "Dictionary word + sequential numbers. Cracked in seconds."},
        {"pwd": "P@ssw0rd!",        "answer": "moderate", "explain": "Common substitutions (a->@, o->0) are well known to crackers."},
        {"pwd": "correct-horse-battery-staple", "answer": "strong", "explain": "Long passphrase — high entropy, memorable, hard to brute force."},
        {"pwd": "Tr0ub4dor&3",      "answer": "moderate", "explain": "Short with substitutions — moderate. Too short for true security."},
        {"pwd": "abc123",           "answer": "weak",     "explain": "One of the most commonly used passwords in the world."},
        {"pwd": "xK#9mQ!2pLv$nR7@", "answer": "strong",  "explain": "High entropy random string — excellent but hard to remember."},
        {"pwd": "iloveyou",         "answer": "weak",     "explain": "Common phrase, all lowercase — appears in every wordlist."},
    ]

    def generate(self):
        self._item = random.choice(self.PASSWORDS)
        return self._item

    def render(self, item):
        output = []
        output.append("+" + "-" * 62 + "+")
        output.append("|  ASSESS THIS PASSWORD" + " " * 40 + "|")
        output.append("|" + " " * 62 + "|")
        output.append("|  Password:  " + f"{item['pwd']:<49}" + "|")
        output.append("|" + " " * 62 + "|")
        output.append("|  Rate it:   WEAK  /  MODERATE  /  STRONG" + " " * 21 + "|")
        output.append("|" + " " * 62 + "|")
        output.append("+" + "-" * 62 + "+")
        return output

    def verify(self, answer):
        return answer.lower().strip() in (self._item["answer"], self._item["answer"][0])

    def explanation(self):
        return self._item["explain"]
