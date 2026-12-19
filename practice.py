from items import Weapon, Potion
inventory = inventory()
stick = Weapon("Палиця", 5)
potion = Potion(Зілля загоєння", 25)

inventory.add_item(stick)
inventory.add_item(potion)

print("Усі предмети:)
Inventory.show_items()
print("\nНазви предметів")
print(Inventory.get_item_names())
print("\nПридмети з методом use:")

for item in inventory.get_items_with_use():
    print(item.name)