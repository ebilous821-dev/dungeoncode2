from character import create_hero
hero_stats = {
    "hp": 70,
    "attack": 40,
    "defense": 10,
    "level": 2
}

hero2_stats = {
    "hp": 60,
    "attack": 30,
    "defense": 15,
    "level": 3
}

hero = create_hero("Assassin", hero_stats)
print ("dangeon code")
print ("hero maked")
print ("name", hero["name"])
print ("hp:", hero["hp"])
print ("attack:", hero["attack"])
print ("defense:", hero["defense"])
print ("level:", hero["level"])

print (" ")
hero = create_hero("Knight", hero2_stats)
print ("hero maked")
print ("name", hero["name"])
print ("hp:", hero["hp"])
print ("attack:", hero["attack"])
print ("defense:", hero["defense"])
print ("level:", hero["level"])