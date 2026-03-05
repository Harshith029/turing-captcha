import time

class Session:
    def __init__(self):
        self.start_time        = time.time()
        self.threat_score      = 0
        self.turing_rounds     = 0
        self.turing_correct    = 0
        self.captcha_passed    = 0
        self.captcha_failed    = 0
        self.breaches          = 0
        self.events            = []

    def add_threat(self, points, reason):
        self.threat_score = min(100, self.threat_score + points)
        self.log(f"Threat +{points}: {reason}")

    def reduce_threat(self, points, reason):
        self.threat_score = max(0, self.threat_score - points)
        self.log(f"Threat -{points}: {reason}")

    def log(self, event):
        self.events.append({"time": round(time.time() - self.start_time, 1), "event": event})

    def elapsed(self):
        return round(time.time() - self.start_time, 1)

    def turing_accuracy(self):
        if self.turing_rounds == 0:
            return "N/A"
        return f"{round((self.turing_correct / self.turing_rounds) * 100, 1)}%"

    def captcha_accuracy(self):
        total = self.captcha_passed + self.captcha_failed
        if total == 0:
            return "N/A"
        return f"{round((self.captcha_passed / total) * 100, 1)}%"

    def threat_level(self):
        s = self.threat_score
        if s < 20:  return "LOW"
        if s < 45:  return "MODERATE"
        if s < 70:  return "HIGH"
        if s < 90:  return "CRITICAL"
        return "COMPROMISED"

    def summary(self):
        return {
            "elapsed":          f"{self.elapsed()}s",
            "threat_score":     self.threat_score,
            "threat_level":     self.threat_level(),
            "turing_rounds":    self.turing_rounds,
            "turing_correct":   self.turing_correct,
            "turing_accuracy":  self.turing_accuracy(),
            "captcha_passed":   self.captcha_passed,
            "captcha_failed":   self.captcha_failed,
            "captcha_accuracy": self.captcha_accuracy(),
            "breaches":         self.breaches,
        }
