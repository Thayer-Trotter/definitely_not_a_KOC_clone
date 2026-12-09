from constants import WEAPON_LIST, ARMOR_LIST, SENTRY_TOOLS, SPY_TOOLS, TRAINED_MODIFIER, UNTRAINED_MODIFIER
from armies import Army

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

    def _update_modifiers(self, my_army, priority_list):
        #Priority_list is user defined list of priorities for using untrained troops
        untrained_troops = my_army.untrained
        
        while untrained_troops > 0:
            for priority in priority_list:
                if priority == "attack":
                    self.attack_modifer = self._update_modifiers_from_equipment(self.equipment_list["weapons"], my_army.attackers, untrained_troops)
                elif priority == "defence":
                    self.defense_modifer = self._update_modifiers_from_equipment(self.equipment_list["armor"], my_army.defenders, untrained_troops)
                elif priority == "sentry":
                    self.sentry_modifer = self._update_modifiers_from_equipment(self.equipment_list["sentry_tools"], my_army.sentries, untrained_troops)
                else:
                    self.spy_modifer = self._update_modifiers_from_equipment(self.equipment_list["spy_tools"], my_army.spies, untrained_troops)

    def _update_modifiers_from_equipment(self, input_dict: dict, trained_num, untrained_num):
        output_value = 0
        delta_diff = 0
        remaining_diff = 0

        while trained_num > 0 and untrained_num > 0:
            for qty, modifier in reverse(input_dict.values()):
                if trained_num > 0:
                    if qty <= trained_num:
                        output_value += qty * modifier * 2
                        trained_num -= qty
                    else:
                        delta_diff = qty - trained_num
                        remaining_diff = qty - delta_diff

                        output_value += delta_diff * modifier * 2
                        output_value += remaining_diff * modifier * 1.2

                        trained_num -= delta_diff
                        untrained_num -= remaining_diff
                else:
                    if qty <= untrained_num:
                        output_value += qty * modifier * 1.2
                        untrained_num -= qty
                    else:
                        delta_diff = qty - untrained_num
                        remaining_diff = qty - delta_diff

                        output_value += delta_diff * modifier * 1.2

        output_value += trained_num * 2
        output_value += untrained_num * 1.2
        
        return output_value