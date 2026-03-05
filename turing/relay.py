import random
from turing.actors import LegitimateEmployee, PhishingBot

class Relay:
    def __init__(self):
        actors = [LegitimateEmployee(), PhishingBot()]
        random.shuffle(actors)
        self._actor = actors[0]

    def opening(self):
        intros = {
            "human": [
                "Hi, this is Alex from IT support. Got a flag on your account — mind if I ask a few questions?",
                "Hey there, Sam from the helpdesk. We've had a report linked to your credentials.",
                "Hello, this is Jordan — infrastructure team. Just following up on an alert.",
            ],
            "ai": [
                "URGENT: Security team here. Your account has been flagged for suspicious activity.",
                "Hello. This is an automated escalation from IT security. Immediate action required.",
                "Hi — I'm reaching out because we've detected anomalous login patterns on your account.",
            ],
        }
        pool = intros[self._actor.IDENTITY]
        return random.choice(pool)

    def send(self, message):
        return self._actor.respond(message)

    def reveal(self):
        return self._actor.IDENTITY

    def name(self):
        return self._actor.NAME
