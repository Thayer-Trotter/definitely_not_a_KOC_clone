from constants import WEAPON_LIST, ARMOR_LIST, SENTRY_TOOLS, SPY_TOOLS

class Equipment():
    def __init__(self):
        self.equipment_list = {
            "weapons": WEAPON_LIST,
            "armor": ARMOR_LIST,
            "sentry_tools": SENTRY_TOOLS,
            "spy_tools": SPY_TOOLS,
        }
        self.total_items = 0