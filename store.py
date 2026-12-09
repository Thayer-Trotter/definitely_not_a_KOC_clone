from constants import BASE_UPGRADE_COST, BASE_RECRUITING_COST, MAX_UPGRADE_LEVEL, MAX_RECRUITING_LEVEL
from equipment import Equipment

class Store():
    def __init__(self):
        self.item_list = Equipment()

    def purchase_upgrade(self, purchaser, upgrade_type: str) -> int:
        current_gold = purchaser.current_gold
        upgrade_cost = BASE_UPGRADE_COST
        is_level_maxed = False
        
        if upgrade_type == "seige":
            upgrade_cost *= purchaser.base_upgrades.siege_upgrade_level
            if self.base_upgrades.siege_upgrade_level == MAX_UPGRADE_LEVEL:
                is_level_maxed = True
        elif upgrade_type == "fortification":
            upgrade_cost *= purchaser.base_upgrades.fortification_upgrade_level
            if self.base_upgrades.fortification_upgrade_level == MAX_UPGRADE_LEVEL:
                is_level_maxed = True
        elif upgrade_type == "sentry":
            upgrade_cost *= purchaser.base_upgrades.sentry_training_level
            if self.base_upgrades.sentry_training_level == MAX_UPGRADE_LEVEL:
                is_level_maxed = True
        elif upgrade_type == "spy":
            upgrade_cost *= purchaser.base_upgrades.spy_training_level
            if self.base_upgrades.spy_training_level == MAX_UPGRADE_LEVEL:
                is_level_maxed = True
        elif upgrade_type == "recruit":
            upgrade_cost = BASE_RECRUITING_COST * purchaser.base_upgrades.army_recruiting_level
            if (self.base_upgrades.army_recruiting_level / 40) == MAX_RECRUITING_LEVEL:
                is_level_maxed = True

        if current_gold >= upgrade_cost:
            purchaser.decrease_gold(upgrade_cost)
            purchaser.base_upgrades.upgrade_level(upgrade_type)

    def purchase_item(self, purchaser, item_name: str, qty: int) -> int:
        # Check for item match on the tool lists
        current_gold = purchaser.current_gold
        item_cost = self._get_item_cost(item_name)
    
        if item_cost == -1:
            return -1
        else:
            item_cost *= 10

        if item_cost * qty <= current_gold:
            total_cost = item_cost * qty
            purchaser.decrease_gold(total_cost)
            purchaser.all_equipment = self._update_equipment_list(purchaser.all_equipment, item_name, qty)
            return 0
        elif item_cost * qty > current_gold:
            # returns if there is insufficent gold
            return -2
        else:
            # returns if the item doesn't exist
            return -1

    def _get_item_cost(self, item_name: str) -> int:
        equipment_catalog = self.item_list.equipment_list
        for main_category in equipment_catalog:
            for item in equipment_catalog[main_category]:
                if item == item_name:
                    item_tuple = equipment_catalog[main_category][item]
                    item_qty, item_value = item_tuple
                    return item_value
        return -1

    def _update_equipment_list(self, current_equipment_list, item_name: str, qty: int):
        updated_equipment_list = current_equipment_list.equipment_list

        for main_category in updated_equipment_list:
            for item in updated_equipment_list[main_category]:
                if item == item_name:
                    item_tuple = updated_equipment_list[main_category][item]
                    item_qty, item_value = item_tuple
                    item_qty += qty
                    updated_item_tuple = (item_qty, item_value)
                    updated_equipment_list[main_category][item] = updated_item_tuple
                    return updated_equipment_list