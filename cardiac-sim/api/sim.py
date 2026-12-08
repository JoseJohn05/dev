import random


class Engine:
    """Healthy patient, plus an access-site bleed that starts at BLEED_ONSET."""

    BLEED_ONSET = 10.0      # simulation seconds (short for testing; 60 later)
    LOSS_ML_PER_S = 3.0     # placeholder bleed rate
    TOLERABLE_LOSS_ML = 1500.0  # placeholder: loss at which the effect is full

    def __init__(self):
        self.t = 0.0
        self.lost_ml = 0.0
        self.base = {"hr": 72, "map": 88, "spo2": 98}

    def tick(self, dt=0.5):
        self.t += dt
        if self.t >= self.BLEED_ONSET:
            self.lost_ml += self.LOSS_ML_PER_S * dt

        frac = min(self.lost_ml / self.TOLERABLE_LOSS_ML, 1.0)  # 0 = none, 1 = severe
        noise = random.gauss
        return {
            "hr": round(self.base["hr"] * (1 + 0.8 * frac) + noise(0, 0.8), 1),
            "map": round(self.base["map"] * (1 - 0.45 * frac) + noise(0, 0.6), 1),
            "spo2": round(self.base["spo2"] - 3 * frac + noise(0, 0.2), 1),
        }