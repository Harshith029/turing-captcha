**Individual Assignment — Artificial Intelligence**

A terminal-based implementation of the Turing Test and CAPTCHA concepts,
applied to the domain of cybersecurity and social engineering defense.

---

## Student Details

**Name:** [Pali Krishna Harshith]
**Roll Number:** [SE24UCSE001]
**Course:** Artificial Intelligence
**Assignment:** Individual Project — Turing Test & CAPTCHA Design

---

## Concept

### What is Social Engineering?
Social engineering is the psychological manipulation of people into performing
actions or divulging confidential information. It is the most common attack
vector in real-world cybersecurity breaches — more effective than hacking
because it targets humans, not systems.

### The Turing Test — Applied to Security
Alan Turing (1950) proposed that a machine could be considered intelligent
if a human judge could not distinguish it from a human in conversation.

This project applies that concept adversarially:
- You are a security analyst
- An unknown entity contacts you — either a real employee or an AI phishing bot
- Your job is to determine which one it is
- If the AI fools you, it has passed its Turing Test

### CAPTCHA — The Reverse Turing Test
von Ahn et al. (2003) proposed CAPTCHA as the reverse:
the system judges the user instead of the user judging the system.

Here, the system tests your security awareness:
- Spot manufactured urgency in messages
- Detect phishing domains from real ones
- Identify which manipulation tactic is being used
- Assess password strength

Wrong answers raise your personal threat score.

---

## Architecture

```
+------------------------------------------------------------------+
|                    MODULE 1: TURING TEST                         |
|                    (you judge the actor)                         |
|                                                                  |
|   YOU (Security Analyst)                                         |
|         |                                                        |
|         |  conversation                                          |
|         v                                                        |
|   RELAY / ANONYMIZER                                             |
|         |                                                        |
|         |  randomly routes to one of:                           |
|         |                                                        |
|   LegitimateEmployee          PhishingBot                        |
|   - informal language         - urgency tactics                  |
|   - offers to verify          - authority claims                 |
|   - no credential request     - pressure, no verification       |
|         |                                                        |
|   YOU submit verdict: Human / AI / Unsure                        |
|         |                                                        |
|   SCORER updates:                                                |
|   - detection accuracy                                           |
|   - threat score                                                 |
|   - breach counter (if credentials disclosed)                    |
+------------------------------------------------------------------+

+------------------------------------------------------------------+
|                    MODULE 2: CAPTCHA                             |
|                    (system judges you)                           |
|                                                                  |
|   CHALLENGE GENERATOR picks one of four types:                   |
|   UrgencyTrap / PhishingLink / TacticID / PasswordStrength       |
|         |                                                        |
|   Challenge rendered to terminal                                 |
|         |                                                        |
|   YOU submit answer                                              |
|         |                                                        |
|   VERIFIER checks:                                               |
|   - correctness                                                  |
|   - timing (< 2s = flagged, did not read it)                     |
|         |                                                        |
|   THREAT SCORE updated:                                          |
|   - correct answer  → threat score decreases                     |
|   - wrong answer    → threat score increases                     |
+------------------------------------------------------------------+
```

### Project Structure

```
social-engineering-lab/
|
+-- main.py                    Entry point and main menu
|
+-- core/
|   +-- display.py             Terminal output, colors, animations
|   +-- session.py             Threat score, accuracy tracking
|
+-- turing/
|   +-- actors.py              LegitimateEmployee and PhishingBot classes
|   +-- relay.py               Anonymizer — randomly assigns actor
|   +-- analyst.py             Turing Test game loop
|
+-- captcha/
|   +-- challenges.py          Four challenge types
|   +-- gate.py                CAPTCHA game loop
```

---

## CAPTCHA Challenge Types

| Challenge             | What It Tests                          | Security Skill               |
|-----------------------|----------------------------------------|------------------------------|
| Urgency Trap          | Is this message genuine or engineered? | Panic resistance             |
| Phishing URL          | Which domain is fake?                  | Visual domain inspection     |
| Manipulation Tactic   | Name the psychological technique used  | Social engineering knowledge |
| Password Strength     | Is this credential secure?             | Security hygiene awareness   |

---

## Threat Score System

Every action in the lab affects your personal threat score (0 to 100).

| Action                          | Threat Change |
|---------------------------------|---------------|
| Correctly identify phishing bot | -10           |
| Fail to identify phishing bot   | +20           |
| Disclose credentials            | +35 + breach  |
| Pass a CAPTCHA challenge        | -8            |
| Fail a CAPTCHA challenge        | +12           |
| Answer too quickly (< 2s)       | +5            |
| Spot a red flag                 | -5            |

| Score    | Level       |
|----------|-------------|
| 0-19     | LOW         |
| 20-44    | MODERATE    |
| 45-69    | HIGH        |
| 70-89    | CRITICAL    |
| 90-100   | COMPROMISED |

---

## Setup and Running

### Step 1 — Clone the repository

```bash
git clone https://github.com/Harshith029/turing-captcha.git
```

### Step 2 — Navigate into the project folder

```bash
cd social-engineering-lab
```

### Step 3 — Check Python is installed

```bash
python --version
```

You need Python 3.8 or higher. If not installed, download from https://www.python.org/downloads/
and make sure to check "Add Python to PATH" during installation.

### Step 4 — No dependencies needed

This project uses only the Python standard library.
No pip install required.

### Step 5 — Run the program

```bash
python main.py
```

On some systems you may need:
```bash
python3 main.py
```

### Step 6 — Navigate the menu

```
MAIN MENU
  [1]  Module 1: Identify the Actor     -- you judge human or AI
  [2]  Module 2: Security Awareness     -- system judges you
  [3]  View Threat Report
  [Q]  Exit and view final report
```

In Module 1, type your responses naturally.
After 4+ exchanges, enter H (Human), A (AI), or U (Unsure).
Never type your password — it triggers an automatic breach.

In Module 2, read each challenge carefully before answering.
Answering in under 2 seconds gets flagged as not reading the prompt.

---

## How to Extend This Project

```
Add a new CAPTCHA challenge type:
    1. Add a class to captcha/challenges.py
    2. Implement: generate(), render(), verify(), explanation()
    3. Add it to CHALLENGES list in captcha/gate.py

Add a smarter phishing bot:
    1. Add a new class to turing/actors.py
    2. Implement: respond(message)
    3. Pass it to Relay() in turing/relay.py

Connect to a real LLM (e.g. GPT, Claude API):
    1. Replace PhishingBot.respond() with an API call
    2. The rest of the system remains unchanged
```

---

## References

- Turing, A. M. (1950). Computing Machinery and Intelligence. *Mind*, 59(236), 433-460.
- von Ahn, L., Blum, M., Hopper, N., & Langford, J. (2003). CAPTCHA: Using Hard AI Problems for Security. *EUROCRYPT 2003*.
- Cialdini, R. B. (1984). *Influence: The Psychology of Persuasion*. Harper Business.
- Hadnagy, C. (2010). *Social Engineering: The Art of Human Hacking*. Wiley.
- Russell, S. & Norvig, P. *Artificial Intelligence: A Modern Approach*. Chapter 2: Intelligent Agents.
