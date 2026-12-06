from constants import SEIGE_WEAPONS, FORTIFICATIONS, SENTRY_TRAINING, SPY_TRAINING

class Upgrades():
    def __init__(self):
        self.siege_upgrade_level = 0
        self.fortification_upgrade_level = 0
        self.sentry_training_level = 0
        self.spy_training_level = 0
        self.army_recruiting_level = 40
        self.current_seige_weapon = SEIGE_WEAPONS[self.siege_upgrade_level]
        self.current_fortification = FORTIFICATIONS[self.fortification_upgrade_level]
        self.current_sentry_training = SENTRY_TRAINING[self.sentry_training_level]
        self.current_spy_training = SPY_TRAINING[self.spy_training_level]

    def upgrade_level(self, targeted_value: str):
        if targeted_value == "siege":
            self.siege_upgrade_level += 1
        elif targeted_value == "fortification":
            self.fortification_upgrade_level += 1
        elif targeted_value == "sentry":
            self.sentry_training_level += 1
        elif targeted_value == "spy":
            self.spy_training_level += 1
        elif targeted_value == "recruit":
            self.army_recruiting_level += 1