from equipment import Equipment
from player import Player
from upgrades import Upgrades

class Store():
    def __init__(self):
        self.Upgrades = Upgrades()
        self.item_list = Equipment()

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