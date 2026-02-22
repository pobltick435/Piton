import random
import time


# =================================
# UTILS
# =================================


def slow(t):
    for c in t:
        print(c, end="", flush=True)
        time.sleep(0.01)
    print()


def wait():
    input("Enter...")


# =================================
# PLAYER
# =================================


player = {
    "name": "",
    "class": "",
    "hp": 100,
    "maxhp": 100,
    "dmg": 10,
    "spd": 10,
    "stamina": 10,
    "lvl": 1,
    "exp": 0,
    "gold": 0,
    "crit": 5,
    "dodge": 5,
    "skills": [],
    "skillpoints": 0
}


inventory = []


# =================================
# CLASSES
# =================================


classes = {
    "Barbarian": {"hp": 140, "dmg": 18, "crit": 10},
    "Archer": {"hp": 100, "dmg": 14, "dodge": 15},
    "Mage": {"hp": 90, "dmg": 22},
    "Knight": {"hp": 160, "dmg": 15}
}


# =================================
# ENEMIES
# =================================


enemies = {
    "Rat": {"hp": 40, "dmg": 5},
    "Goblin": {"hp": 70, "dmg": 8},
    "Bat": {"hp": 50, "dmg": 7},
    "Seraph": {"hp": 90, "dmg": 12},


    "RatKing": {"hp": 200, "dmg": 20},
    "DarkGoblin": {"hp": 220, "dmg": 25}
}


# =================================
# ITEMS
# =================================


items = {
    "SmallPotion": {"heal": 30},
    "BigPotion": {"heal": 70},
    "Elixir": {"heal": 120},
    "Bomb": {"dmg": 40},
    "Smoke": {"escape": True},
    "CritRing": {"crit": 5},
    "Boots": {"dodge": 5},
    "Sword": {"dmg": 5},
    "Staff": {"dmg": 8},
    "Amulet": {"hp": 20}
}


# =================================
# SKILL TREE
# =================================


skills = {
    "Power": {"dmg": 5},
    "Vitality": {"hp": 20},
    "Precision": {"crit": 5},
    "Agility": {"dodge": 5},
    "FireMaster": {"fire": True},
    "Berserk": {"berserk": True}
}


# =================================
# ABILITIES
# =================================


def ability():
    if player["class"] == "Barbarian":
        slow("BERSERK MODE!")
        player["dmg"] += 10


    if player["class"] == "Archer":
        slow("MULTI SHOT!")
        return player["dmg"] * 2


    if player["class"] == "Mage":
        slow("FIREBALL!")
        return player["dmg"] * 3


    if player["class"] == "Knight":
        slow("SHIELD WALL!")
        player["dodge"] += 20


    return player["dmg"]


# =================================
# DAMAGE
# =================================


def deal_damage():
    dmg = random.randint(player["dmg"] - 3, player["dmg"] + 3)


    if random.randint(1, 100) <= player["crit"]:
        slow("CRITICAL!")
        dmg *= 2


    return dmg


def enemy_damage(d):
    return random.randint(d - 2, d + 2)


# =================================
# LEVEL SYSTEM
# =================================


def add_exp(x):
    player["exp"] += x
    slow("EXP +" + str(x))


    if player["exp"] >= player["lvl"] * 40:
        player["exp"] = 0
        player["lvl"] += 1
        player["skillpoints"] += 1
        slow("LEVEL UP!")
        player["maxhp"] += 10
        player["hp"] = player["maxhp"]


# =================================
# SKILLS
# =================================


def skill_tree():
    if player["skillpoints"] <= 0:
        slow("Нема очок")
        return


    slow("Skill points: " + str(player["skillpoints"]))
    for s in skills:
        slow(s)


    c = input("> ")


    if c in skills:
        player["skills"].append(c)


        for stat in skills[c]:
            if stat == "hp":
                player["maxhp"] += skills[c][stat]
            if stat == "dmg":
                player["dmg"] += skills[c][stat]
            if stat == "crit":
                player["crit"] += skills[c][stat]
            if stat == "dodge":
                player["dodge"] += skills[c][stat]


        player["skillpoints"] -= 1
        slow("Skill learned")


# =================================
# INVENTORY
# =================================


def use_item():
    if len(inventory) == 0:
        slow("Empty")
        return


    for i in inventory:
        slow(i)


    c = input("> ")


    if c not in inventory:
        return


    if c in items:
        if "heal" in items[c]:
            player["hp"] += items[c]["heal"]
            if player["hp"] > player["maxhp"]:
                player["hp"] = player["maxhp"]


        if "dmg" in items[c]:
            slow("Bomb used")


    inventory.remove(c)


# =================================
# COMBAT
# =================================


def fight(name):
    enemy = enemies[name]
    ehp = enemy["hp"]


    slow("Enemy: " + name)


    while ehp > 0 and player["hp"] > 0:
        slow("HP: " + str(player["hp"]) + "/" + str(player["maxhp"]) + " Enemy: " + str(ehp))
        slow("1 Attack 2 Ability 3 Item")


        c = input("> ")


        if c == "1":
            d = deal_damage()


        elif c == "2":
            d = ability()


        elif c == "3":
            use_item()
            continue


        ehp -= d
        slow("You hit " + str(d))


        if ehp <= 0:
            break


        if random.randint(1,100) <= player["dodge"]:
            slow("Dodged!")
        else:
            ed = enemy_damage(enemy["dmg"])
            player["hp"] -= ed
            slow("Enemy hits " + str(ed))


    if player["hp"] <= 0:
        slow("GAME OVER")
        exit()


    slow("Victory!")
    player["gold"] += random.randint(5,20)
    add_exp(random.randint(10,25))


    if random.randint(1,3)==2:
        inventory.append(random.choice(list(items.keys())))
        slow("Item found")


# =================================
# MAIN
# =================================


slow("TEXT RPG 2.0")


slow("Choose class:")
for c in classes:
    slow(c)


player["class"] = input("> ")


base = classes[player["class"]]


player["maxhp"] = base["hp"]
player["hp"] = base["hp"]
player["dmg"] = base["dmg"]


if "crit" in base:
    player["crit"] += base["crit"]


if "dodge" in base:
    player["dodge"] += base["dodge"]


while True:
    slow("1 Explore")
    slow("2 Inventory")
    slow("3 Skills")
    slow("4 Stats")


    c = input("> ")


    if c == "1":
        fight(random.choice(list(enemies.keys())))


    if c == "2":
        use_item()


    if c == "3":
        skill_tree()


    if c == "4":
        slow(str(player))