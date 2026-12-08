HOLD_SECONDS = 30      # how long a vital must stay bad before alerting
COOLDOWN_SECONDS = 60  # minimum gap before the same alert can repeat

# (level, test, reason). Placeholder thresholds for an educational simulator.
RULES = [
    ("warning", lambda v: v["map"] < 70, "MAP below 70 for 30s"),
    ("critical", lambda v: v["map"] < 65, "MAP below 65 for 30s"),
]


class Evaluator:
    def __init__(self):
        self.since = {}       # level -> sim time the vital first went bad
        self.last_fired = {}  # level -> sim time of the last alert
        self.count = 0

    def check(self, vitals, t):
        alerts = []
        for level, is_bad, reason in RULES:
            if is_bad(vitals):
                self.since.setdefault(level, t)
                held = t - self.since[level] >= HOLD_SECONDS
                cooled = t - self.last_fired.get(level, -1e9) >= COOLDOWN_SECONDS
                if held and cooled:
                    self.last_fired[level] = t
                    self.count += 1
                    alerts.append({"id": f"alt_{self.count}", "level": level, "reason": reason})
            else:
                self.since.pop(level, None)  # recovered, so reset the timer
        return alerts