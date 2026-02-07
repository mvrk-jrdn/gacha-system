import random

# Variables
BASE_S_PLUS_RATE = 0.008
BASE_S_RATE = 0.12

S_PITY_MAX = 5
S_PLUS_PITY_MAX = 50
BANNER_GUARANTEE_MAX = 150

FEATURED_S_CHANCE = 0.75
FEATURED_S_PLUS_CHANCE = 0.5

pulls_since_s = 0
pulls_since_s_plus = 0
pulls_since_banner_s_plus = 0

s_plus_5050_losses = 0

S_PLUS_GOTTEN = 0
S_PLUS_GOTTEN_PITY = 0
S_GOTTEN = 0
S_GOTTEN_PITY = 0

# Characters
S_PLUS_ALL = [
    "Revere",
    "Nikomedes",
    "Mava'rk",
    "Neoma",
    "Azrealon",
    "Daemonshank",
    "The Quartz Knight",
    "Adonis",
    "Metzalcoatl"
]
S_ALL = [
    "Macbeth",
    "Nereus",
    "Acheron",
    "Aruna",
    "Kanashii",
    "Nova",
    "Lycantos",
    "Derkhan",
    "Fear",
    "Malik",
    "Execus",
    "Noka",
    "Aiko",
    "Klip",
    "Hook",
    "Soul Man",
    "Glitch",
    "Ghostie",
    "Esmeray",
    "MJ",
    "Breaker",
    "Syli",
    "2BWritten",
    "NegativeZero",
    "Laphozuli"
]
A_ALL = [
    "Seraphina",
    "Kaida",
    "Damakos",
    "Soren",
    "Iz'ela",
    "Waf'felz",
    "Chrono",
    "Rufayn",
    "Sek'taros",
    "Mynos",
    "Chilya",
    "Vhelmir",
    "Acridith",
    "Zephyr",
    "Felythra",
    "Lustrae",
    "Lyscordic (bum still)",
    "Thalia",
    "Zenith",
    "Lior",
    "Cassian",
    "Araqiel",
    "Seren",
    "Oth'zeri",
    "Xylaros",
    "Ignavorn",
    "Uni",
    "Mire",
    "Ossy",
    "Enyo",
    "Thir",
    "Ghostly",
    "Requiem",
    "Revenant",
    "Ezra",
    "Scout",
    "Luna",
    "Mira",
    "Zippy",
    "Myrren",
    "Soul",
    "Weaver",
    "Twiist",
    "Fizzy",
    "Dawn",
    "Endie",
    "Zydrin Opheli",
    "Emvee Arekay"
]

BANNER_REVERE = ["Revere"]
BANNER_REVERE_S = ["Macbeth", "Nereus", "Acheron"]

BANNER_MAVARK = ["Mava'rk"]
BANNER_MAVARK_S = ["Kanashii", "Derkhan", "Malik"]

BANNER_METZALCOATL = ["Metzalcoatl"]
BANNER_METZALCOATL_S = ["2BWritten", "NegativeZero", "Laphozuli"]

BANNERS = {
    "Revere": {
        "type": "limited",
        "exclusive_s_plus": ["Revere"],
        "featured_s": ["Macbeth", "Nereus", "Acheron"]
    },
    "Mava'rk": {
        "type": "limited",
        "exclusive_s_plus": ["Mava'rk"],
        "featured_s": ["Kanashii", "Derkhan", "Malik"]
    },
    "Metzalcoatl" : {
        "type": "limited",
        "exclusive_s_plus": ["Metzalcoatl"],
        "featured_s": ["2BWritten", "NegativeZero", "Laphozuli"]
    },
    "Permanent": {
        "type": "permanent",
        "exclusive_s_plus": [],
        "featured_s": []
    }
}

# Stats 
total_pulls = 0

rarity_counts = {
    "A": 0,
    "S": 0,
    "S+": 0
}

banner_pull_counts = {
    "Revere": 0,
    "Mava'rk": 0,
    "Metzalcoatl": 0,
    "Permanent": 0
}

s_pity_hits = {
    "natural": 0,
    "forced": 0 
}

s_plus_pity_hits = {
    "natural": 0,
    "forced_50": 0,
    "forced_150": 0
}

s_plus_5050_results = {
    "win": 0,
    "loss": 0
}

character_copies = {
    name: 0
    for name in (S_PLUS_ALL + S_ALL + A_ALL)
}

character_rarity = {}

for name in S_PLUS_ALL:
    character_rarity[name] = "S+"
for name in S_ALL:
    character_rarity[name] = "S"
for name in A_ALL:
    character_rarity[name] = "A"

STANDARD_S_PLUS = [
    s for s in S_PLUS_ALL
    if s not in ["Revere", "Mava'rk", "Metzalcoatl"]
]

def s_plus_chance():
    if pulls_since_s_plus >= S_PLUS_PITY_MAX:
        return 1.0
    return BASE_S_PLUS_RATE

def s_chance():
    if pulls_since_s >= S_PITY_MAX:
        return 1.0
    return BASE_S_RATE

def pull(banner_name):
    global pulls_since_s, pulls_since_s_plus, pulls_since_banner_s_plus
    global s_plus_5050_losses, total_pulls

    banner = BANNERS[banner_name]

    total_pulls += 1
    banner_pull_counts[banner_name] += 1

    pulls_since_s += 1
    pulls_since_s_plus += 1
    pulls_since_banner_s_plus += 1

    # ---- S+ CHECK ----
    if random.random() < s_plus_chance():
        rarity = "S+"

        forced_50 = pulls_since_s_plus >= S_PLUS_PITY_MAX
        forced_150 = pulls_since_banner_s_plus >= BANNER_GUARANTEE_MAX

        if banner["type"] == "limited":
            if forced_150 or s_plus_5050_losses >= 2:
                character = random.choice(banner["exclusive_s_plus"])
                s_plus_pity_hits["forced_150"] += 1
                s_plus_5050_losses = 0
            else:
                if random.random() < FEATURED_S_PLUS_CHANCE:
                    character = random.choice(banner["exclusive_s_plus"])
                    s_plus_5050_results["win"] += 1
                    s_plus_5050_losses = 0
                else:
                    character = random.choice(STANDARD_S_PLUS)
                    s_plus_5050_results["loss"] += 1
                    s_plus_5050_losses += 1
        else:
            character = random.choice(STANDARD_S_PLUS)

        # tracking
        rarity_counts["S+"] += 1
        character_copies[character] += 1

        if forced_50:
            s_plus_pity_hits["forced_50"] += 1
        else:
            s_plus_pity_hits["natural"] += 1

        pulls_since_s = 0
        pulls_since_s_plus = 0
        pulls_since_banner_s_plus = 0

        return rarity, character

    # ---- S CHECK ----
    if random.random() < s_chance():
        rarity = "S"

        if pulls_since_s >= S_PITY_MAX:
            s_pity_hits["forced"] += 1
        else:
            s_pity_hits["natural"] += 1

        if banner["type"] == "limited" and random.random() < FEATURED_S_CHANCE:
            character = random.choice(banner["featured_s"])
        else:
            character = random.choice(S_ALL)

        rarity_counts["S"] += 1
        character_copies[character] += 1

        pulls_since_s = 0
        return rarity, character

    # ---- A TIER ----
    rarity = "A"
    character = random.choice(A_ALL)

    rarity_counts["A"] += 1
    character_copies[character] += 1

    return rarity, character

for _ in range(1000):
    pull("Permanent")

print("Stats")
print(rarity_counts)
print(s_plus_pity_hits)
print(s_plus_5050_results)

print("\nCharacter Copies:")

# S+ Tier
print("\n--- S+ Tier ---")
for character, count in sorted(character_copies.items(), key=lambda x: x[1], reverse=True):
    if character_rarity[character] == "S+" and count > 0:
        print(f"{character}: {count}")

# S Tier
print("\n--- S Tier ---")
for character, count in sorted(character_copies.items(), key=lambda x: x[1], reverse=True):
    if character_rarity[character] == "S" and count > 0:
        print(f"{character}: {count}")

# A Tier
print("\n--- A Tier ---")
for character, count in sorted(character_copies.items(), key=lambda x: x[1], reverse=True):
    if character_rarity[character] == "A" and count > 0:
        print(f"{character}: {count}")