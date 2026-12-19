from character import Hero, Enemy
from inventory import Inventory
from items import Weapon, Potion

hero = Hero("Knight", 85, 35)
enemy = Enemy("Magic Frog", 70, 15)

hero.inventory = Inventory()
hero.inventory.add_item(Weapon("Палиця", 15))
hero.inventory.add_item(Potion("Зілля загоєння", 25))
hero.inventory.add_item(item("Щит із дерева", 15))

print("\n=== ГЕРОЙ ===")
hero.show_role()
print(f"HP: {hero.hp}/{hero.max_hp}; атака: {hero.attack}")
hero.inventory.show_items()

print("\n=== ВИКОРИСТОВУЄМО МЕЧ ===")
hero.inventory.use_item(0, hero)
print("Нова сила атаки:", hero.attack)

print("\n=== БИТВА ===")
while hero.is_alive() and enemy.is_alive():
    hero.attack_target(enemy)
    if enemy.is_alive():
        enemy.attack_target(hero)

print("Перемога!" if hero.is_alive() else "Поразка!")