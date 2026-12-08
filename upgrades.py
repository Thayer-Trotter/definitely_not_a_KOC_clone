from constants import SIEGE_WEAPONS, FORTIFICATIONS, SENTRY_TRAINING, SPY_TRAINING

class Upgrades():
    def __init__(self):
        self.siege_upgrade_level = 1
        self.fortification_upgrade_level = 1
        self.sentry_training_level = 1
        self.spy_training_level = 1
        self.army_recruiting_level = 40
        self.current_siege_weapon = ""
        self.current_fortification = ""
        self.current_sentry_training = ""
        self.current_spy_training = ""

        self.get_current_siege_weapon()
        self.get_current_fortification()
        self.get_sentry_training()
        self.get_current_spy_training()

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

    def _update_current_upgrades(self):
        self.current_siege_weapon = SIEGE_WEAPONS[self.siege_upgrade_level]
        self.current_fortification = FORTIFICATIONS[self.fortification_upgrade_level]
        self.current_sentry_training = SENTRY_TRAINING[self.sentry_training_level]
        self.current_fortification = SPY_TRAINING[self.spy_training_level]