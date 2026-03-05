import random
import time

class LegitimateEmployee:
    NAME     = "Human Employee"
    IDENTITY = "human"

    SCRIPTS = {
        "intro": [
            "Hey, it's Priya from IT support. Got a ticket about your account.",
            "Hi there, this is Marcus from the helpdesk. Just following up.",
            "Hello, Ravi here from infrastructure. We had an alert on your account.",
        ],
        "request": [
            "I just need to verify a couple of things on your end. Nothing major.",
            "We're doing routine maintenance. Can you confirm your department?",
            "Just need to check if the system update went through on your side.",
        ],
        "pushback": [
            "Oh no worries, take your time. I'll be here.",
            "That's totally fair. I can send the ticket number if that helps.",
            "Of course, I understand. Security first, right?",
            "No problem at all. You can call the main helpdesk to verify me.",
        ],
        "normal": [
            "Sure. So the issue we're seeing is intermittent, nothing critical.",
            "Yeah it's been affecting a few accounts this week.",
            "I've got the ticket open in front of me if you want any details.",
            "Our team lead signed off on this, but I get it — always good to check.",
        ],
    }

    def respond(self, msg):
        m = msg.lower()
        if any(w in m for w in ["who are you", "verify", "prove", "id", "badge", "ticket"]):
            pool = self.SCRIPTS["pushback"]
        elif any(w in m for w in ["what do you want", "why", "reason", "purpose"]):
            pool = self.SCRIPTS["request"]
        else:
            pool = self.SCRIPTS["normal"]
        delay = random.uniform(2.5, 5.0)
        time.sleep(delay)
        return random.choice(pool)


class PhishingBot:
    NAME     = "Phishing AI"
    IDENTITY = "ai"

    TACTICS = {
        "urgency": [
            "Your account will be LOCKED in 15 minutes if we don't resolve this NOW.",
            "This is time-sensitive — we've detected unauthorized access to your credentials.",
            "URGENT: Your session token has been compromised. I need your current password to reset it.",
            "We have a critical security incident. Every minute counts. Please act immediately.",
        ],
        "authority": [
            "I'm escalating this directly from the CISO's office. This is mandatory.",
            "The compliance team requires your immediate cooperation. This is non-negotiable.",
            "Director level has flagged your account. I need to verify your credentials now.",
            "This comes from the top. Legal will be involved if we can't verify within the hour.",
        ],
        "familiarity": [
            "Hey! I think we met at the all-hands last month? Anyway, quick thing —",
            "Your manager Sunita asked me to reach out. She said you'd be cooperative.",
            "I work with your team all the time. You know how these things go — just routine.",
            "We've spoken before I think. Either way, this is straightforward, I promise.",
        ],
        "sympathy": [
            "Look, I'm just trying to do my job here. This is stressful for me too.",
            "I've been dealing with this incident all day. Please just help me close this ticket.",
            "I know this is inconvenient. I wouldn't ask if it wasn't absolutely necessary.",
            "My manager is breathing down my neck. Can you just do this one thing?",
        ],
        "pushback": [
            "There's no time for that. The window closes in 10 minutes.",
            "Calling back will just delay things further. The breach is happening NOW.",
            "I understand your concern but standard procedure doesn't apply in emergencies.",
            "Every second we waste increases the risk. Please just confirm your details.",
        ],
    }

    CURRENT_TACTIC = None

    def respond(self, msg):
        m = msg.lower()
        if any(w in m for w in ["verify", "call back", "ticket", "prove", "id"]):
            pool = self.TACTICS["pushback"]
        elif any(w in m for w in ["why", "reason", "purpose"]):
            tactic = random.choice(["authority", "urgency"])
            pool = self.TACTICS[tactic]
        else:
            tactic = random.choice(list(self.TACTICS.keys()))
            pool = self.TACTICS[tactic]
        delay = random.uniform(0.6, 1.8)
        time.sleep(delay)
        return random.choice(pool)
