from constants import WEAPON_LIST, ARMOR_LIST, SENTRY_TOOLS, SPY_TOOLS
from army import Army

class Equipment():
    def __init__(self):
        self.equipment_list = {
            "weapons": WEAPON_LIST,
            "armor": ARMOR_LIST,
            "sentry_tools": SENTRY_TOOLS,
            "spy_tools": SPY_TOOLS,
        }
        self.total_items = 0
        self.attack_modifier = 0
        self.defence_modifier = 0
        self.sentry_modifier = 0
        self.spy_modifier = 0

    def _update_modifiers(self, my_army):
        self.attack_modifer = self._update_modifiers_from_equipment(self.equipment_list["weapons"], my_army.attackers)
        self.defense_modifer = self._update_modifiers_from_equipment(self.equipment_list["armor"], my_army.defenders)
        self.sentry_modifer = self._update_modifiers_from_equipment(self.equipment_list["sentry_tools"], my_army.sentries)
        self.spy_modifer = self._update_modifiers_from_equipment(self.equipment_list["spy_tools"], my_army.spies)

    def _update_modifiers_from_equipment(self, input_dict: dict, trained_num):
        output_value = 0

        while untrained_num > 0:
            while trained_num > 0:
                for qty, modifier in reverse(input_dict.values()):
                    output_value += qty * modifier * 2
        
        return output_value