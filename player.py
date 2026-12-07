from armies import Army
from equipment import Equipment
from upgrades import Upgrades

class Player():
    def __init__(self, name):
        self._unique_ID = "1"
        self.display_name = name
        self.all_equipment = Equipment()
        self.army = Army()
        self.current_gold = 0
        #self.stat_values = Stats()
        self.Upgrades = Upgrades()

        self._turn_income()

    def decrease_gold(self, value: int):
        self.current_gold -= value
    
    def increase_gold(self, value: int):
        self.current_gold += value

    def _turn_income(self):
        self.current_gold += self.army.untrained * 50
        self.current_gold += self.army.workers * 120