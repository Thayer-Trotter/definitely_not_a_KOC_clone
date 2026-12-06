from player import Player
from store import Store

def main():
    new_player = Player("Zembia")
    my_store = Store()
    print(new_player.current_gold)
    print(new_player.all_equipment.equipment_list["weapons"]["sword"])
    result = my_store.purchase_item(new_player, "sword", 20)
    print(new_player.all_equipment["weapons"]["sword"])
    print(new_player.current_gold)

if __name__ == "__main__":
    main()
