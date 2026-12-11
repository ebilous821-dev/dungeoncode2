from character import Hero, Enemy
 
hero = Hero("Assasin", 80, 35)
hero2 = Hero("Knight", 100, 20)
hero3 = Hero("Potion-maker", 65, 40)

enemy = Enemy("MagicFrog", 60, 10)
 
print("=== DUNGEON CODE ===")
print("Починається бій!")
 
print("\nНаш герой:")
print(hero.name, "| HP:", hero.hp, "| Attack:", hero.attack)
 
print("\nНаш ворог:")
print(enemy.name, "| HP:", enemy.hp, "| Attack:", enemy.attack)
 
while hero.is_alive() and enemy.is_alive():
    print("\n--- Хід героя ---")
    hero.attack_target(enemy)
 
    if enemy.is_alive():
        print("\n--- Хід ворога ---")
        enemy.attack_target(hero)
 
print("\n=== РЕЗУЛЬТАТ БОЮ ===")
 
if hero.is_alive():
    print("Перемога! Герой переміг!")
else:
    print("Поразка! Герой загинув!")