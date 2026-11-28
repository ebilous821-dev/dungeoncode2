from character import create_hero
hero_stats = {
    "hp": 70,
    "attack": 40,
    "defense": 10,
    "level": 2
}
hero = create_hero("Assassin", hero_stats)
print ("dangeon code")
print ("hero maked")
print ("name", hero["name"])
print ("hp:", hero["hp"])
print ("attack:", hero["attack"])
print ("defense:", hero["defense"])
print ("level:", hero["level"])