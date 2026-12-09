from armies import Army
from equipment import Equipment
from upgrades import Upgrades
from store import Store

class Player():
    def __init__(self, name):
        self._unique_ID = "1"
        self.display_name = name
        self.all_equipment = Equipment()
        self.army = Army()
        self.current_gold = 0
        self.base_upgrades = Upgrades()
        self.attack_power = 0
        self.defense_power = 0
        self.sentry_power = 0
        self.spy_power = 0
        self.player_store = Store()

        self._turn_income()

    def decrease_gold(self, value: int):
        self.current_gold -= value
    
    def increase_gold(self, value: int):
        self.current_gold += value

    def _turn_income(self):
        self.current_gold += self.army.untrained * 50
        self.current_gold += self.army.workers * 120
        self.current_gold += self.army.attackers * 25
        self.current_gold += self.army.defenders * 25
        self.current_gold += self.army.sentries * 10
        self.current_gold += self.army.spies * 10

    def _load_character(self, name):


    def _save_character(self, name):