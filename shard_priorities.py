# Priority ratings (0-5) per shard, transcribed from the shard priority spreadsheet.
# Order: highest, archer, mage, berserk, healer, tank
CLASSES = ["archer", "mage", "berserk", "healer", "tank"]

SHARD_PRIORITIES = {
    "Grove": (1, 0, 1, 0, 0, 1), "Mist": (1, 0, 1, 0, 0, 0), "Flash": (1, 1, 1, 1, 0, 0),
    "Chill": (5, 5, 5, 5, 4, 4), "Tank Zombie": (3, 1, 3, 0, 0, 1), "Zealot": (0, 0, 0, 0, 0, 0),
    "Golden Ghoul": (1, 1, 1, 1, 1, 1),
    "Bramble": (1, 0, 1, 0, 0, 1), "Tide": (1, 0, 1, 0, 0, 0), "Quake": (1, 1, 0, 1, 0, 0),
    "Cuboa": (4, 4, 4, 4, 3, 3), "Rain Slime": (1, 1, 1, 1, 1, 1),
    "Obsidian Defender": (5, 5, 5, 5, 4, 4), "Zombie Soldier": (5, 5, 5, 5, 5, 5),
    "Sycophant": (4, 2, 4, 2, 2, 2), "Soul of the Alpha": (4, 4, 4, 3, 3, 3),
    "Zealot Bruiser": (5, 5, 5, 5, 0, 0), "Sprawl": (5, 4, 5, 4, 3, 3),
    "Sylvan": (1, 0, 1, 0, 0, 1), "Cascade": (1, 0, 1, 0, 0, 0), "Bolt": (1, 1, 0, 1, 0, 0),
    "Hideongeon": (4, 4, 4, 4, 4, 4), "Wetwing": (5, 5, 4, 4, 3, 3),
    "Revenant": (1, 1, 1, 1, 1, 1), "Skeletor": (5, 5, 0, 5, 4, 4),
    "Hideonring": (1, 1, 1, 1, 1, 1), "Wither Spectre": (1, 0, 1, 1, 0, 0),
    "Wither": (1, 1, 1, 1, 1, 1), "Kada Knight": (4, 2, 4, 1, 1, 4),
    "Terra": (1, 0, 1, 0, 0, 1), "Cryo": (1, 0, 1, 0, 0, 0), "Aero": (1, 1, 0, 1, 0, 0),
    "Alligator": (2, 0, 2, 0, 0, 1), "Prince": (5, 5, 5, 5, 5, 5),
    "Komodo Dragon": (1, 1, 1, 1, 1, 1), "Mimic": (5, 5, 5, 5, 4, 4),
    "Shellwise": (5, 5, 5, 5, 5, 0), "Barbarian Duke X": (0, 0, 0, 0, 0, 0),
    "Caiman": (5, 5, 5, 5, 4, 4), "XYZ": (2, 1, 2, 1, 1, 1),
    "Tenebris": (1, 0, 0, 0, 0, 1), "Blizzard": (1, 0, 1, 0, 0, 0), "Tempest": (1, 1, 0, 1, 0, 0),
    "Tiamat": (5, 5, 5, 5, 4, 4), "End Stone Protector": (5, 1, 5, 1, 1, 2),
    "Spike": (1, 1, 1, 1, 1, 1), "Kraken": (4, 1, 1, 3, 1, 4), "Taurus": (5, 0, 5, 0, 0, 0),
    "Daemon": (3, 3, 3, 3, 3, 3), "Shinyfish": (3, 0, 3, 0, 0, 2),
    "Hideonbox": (4, 4, 2, 4, 0, 0), "Inferno Demonlord": (5, 5, 0, 5, 0, 0),
    "Power Dragon": (5, 5, 5, 3, 4, 4), "Jormung": (4, 4, 4, 4, 2, 2),
    "Etherdrake": (4, 4, 4, 4, 2, 2), "Molthorn": (4, 3, 4, 3, 1, 1),
    "Starborn": (2, 1, 2, 1, 0, 1), "Thorn": (5, 5, 5, 5, 3, 3), "Scarf": (5, 5, 5, 5, 5, 5),
    "Apex Dragon": (1, 1, 1, 1, 1, 1),
    # Torrhus Canyon
    "Strongarm": (1, 1, 1, 1, 1, 1), "Haggard": (1, 1, 1, 1, 1, 1),
    "Brineling": (3, 2, 3, 1, 1, 3), "Blue Jay": (1, 0, 1, 0, 0, 1),
    "Polaris": (3, 2, 3, 2, 1, 1), "Bluebird": (5, 5, 5, 5, 5, 5),
    "Duplico": (5, 5, 5, 5, 3, 3), "Driftling": (2, 1, 2, 2, 2, 2),
    "Thunder": (1, 1, 1, 1, 1, 1), "Murkbat": (5, 5, 5, 5, 5, 5), "Bonzo": (5, 5, 5, 5, 5, 5),
    # Player Ministers
    "Folf": (5, 5, 5, 5, 5, 5),
}


def priority_for(name, class_name):
    """Priority 0-5 for a shard, or None if it isn't in the table."""
    ratings = SHARD_PRIORITIES.get(name)
    if ratings is None:
        return None
    return ratings[0] if class_name == "highest" else ratings[1 + CLASSES.index(class_name)]


# Shards with slayer attributes. They have no priority ratings, so cost alone ranks them.
SLAYER_SHARDS = (
    "Hideonring", "Molthorn", "Wild Hog", "Howling Spirit", "Sprawl", "Black Widow", "Voracious Spider",
    "Flaming Spider", "Inferno Demonlord", "Bezal", "Wither Spectre", "Tortoise", "Primordial", "Soul of the Alpha",
    "Thorn", "Terra", "Cuboa", "Tiamat", "Starborn", "Alligator", "Caiman", "Wyvern", "Power Dragon", "Zealot",
    "Zealot Bruiser", "Mist", "Sylvan", "Cryo", "Shinyfish", "Matcho", "Flare", "Sycophant", "Kada Knight", "Flash",
    "Bolt", "Cinderbat", "XYZ", "Rain Slime", "Grove", "Spike", "Daemon", "Shellwise", "Obsidian Defender",
    "Haggard", "Chill", "Paragon", "Wolverine", "Quake", "Tenebris", "Blizzard", "Tempest", "Chuckwalla",
    "Driftling", "Shyworm", "Cascade", "Hideonbox", "Drowned", "Tank Zombie", "Zombie Soldier", "Etherdrake",
    "End Stone Protector", "Jormung", "Taurus", "Ghost", "Apex Dragon", "Kraken", "Tide", "Aero",
    "Barbarian Duke X", "Bramble",
)


# Shards with Kuudra attributes, from the Kuudra attribute sheet. Unrated like slayer, so cost alone ranks them.
KUUDRA_SHARDS = (
    "Grove", "Mist", "Flash", "Tank Zombie", "Bezal", "Brineling", "Blue Jay", "Bramble", "Tide", "Quake",
    "Rain Slime", "Obsidian Defender", "Zombie Soldier", "Sycophant", "Soul of the Alpha", "Bluebird", "Duplico",
    "Sylvan", "Cascade", "Bolt", "Hideondra", "Lava Leech", "Skeletor", "Kada Knight", "Matcho", "Terra", "Cryo",
    "Aero", "Alligator", "Abyssal Miner", "Flare", "Murderwing", "Komodo Dragon", "Shellwise", "Barbarian Duke X",
    "Caiman", "Ghost", "XYZ", "Inferno Demonlord", "Thorn", "Tenebris", "Blizzard", "Tempest", "Tiamat",
    "End Stone Protector", "Spike", "Kraken", "Taurus", "Daemon", "Shinyfish", "Ananke", "Hideonbox",
    "Power Dragon", "Jormung", "Etherdrake", "Molthorn", "Starborn",
)

# Classes that have no priority ratings and are ranked by cost only
UNRATED_SHARDS = {"slayer": SLAYER_SHARDS, "kuudra": KUUDRA_SHARDS}


# Level 10 effect of each shard, from the same spreadsheet and the slayer attribute list
SHARD_EFFECTS = {
    "Grove": "+20 Health", "Mist": "+10 Intelligence", "Flash": "+10 Strength",
    "Chill": "+30% Damage to Skeletal mobs", "Tank Zombie": "+40 Defense against Undead mobs",
    "Zealot": "+40 Defense against Ender mobs", "Golden Ghoul": "+10 Coin per kill",
    "Bramble": "+20 Health", "Tide": "+10 Intelligence", "Quake": "+10 Strength",
    "Cuboa": "\"Box\" Attributes are +20% stronger", "Rain Slime": "Regain +5 Mana every time you hit a mob",
    "Obsidian Defender": "+10 Speed", "Zombie Soldier": "+30% Damage to Undead Mobs",
    "Sycophant": "Heal for +1% of max HP every time you kill a mob",
    "Soul of the Alpha": "+1% DMG/Grandma Wolf Combo (max 50)",
    "Zealot Bruiser": "+30% Damage to Ender mobs", "Sprawl": "+30% Damage to Animal mobs",
    "Sylvan": "+20 Health", "Cascade": "+10 Intelligence", "Bolt": "+10 Strength",
    "Hideongeon": "+10 Quality of boss rewards in The Catacombs",
    "Wetwing": "+30% Damage to Humanoid mobs", "Revenant": "+10% Undead Essence",
    "Skeletor": "+25% Ranged weapons damage", "Hideonring": "+10 Accessory Bag Slot",
    "Wither Spectre": "Decrease mana cost by 10% when not hit for 5 sec", "Wither": "+10% Wither Essence",
    "Kada Knight": "+25% damage and defense when HP is below 20%",
    "Terra": "+20 Health", "Cryo": "+10 Intelligence", "Aero": "+10 Strength",
    "Alligator": "\"Resistance\" Attributes are +20% stronger", "Prince": "Killing a Prince adds 1 Score",
    "Komodo Dragon": "\"Essence\" Attributes are +10% stronger",
    "Mimic": "Dungeon Blessings are +10% stronger on you", "Shellwise": "No knockback",
    "Barbarian Duke X": "+25% Melee Damage", "Caiman": "\"Ruler\" Attributes are +20% stronger",
    "XYZ": "+10% Mana Regeneration", "Tenebris": "+20 Health", "Blizzard": "+10 Intelligence",
    "Tempest": "+10 Strength", "Tiamat": "\"Echo\" Attributes are +50% stronger",
    "End Stone Protector": "+2% Defense", "Spike": "When hit, your next hit deals +20% Damage",
    "Kraken": "+10 Vitality", "Taurus": "+1% Intelligence", "Daemon": "Your RNG Meter fills +10% faster",
    "Shinyfish": "+12.5 Health Regen", "Hideonbox": "+10 Tuning Points",
    "Inferno Demonlord": "+10 Bonus Attack Speed", "Power Dragon": "+30% Damage against bosses and mini-bosses",
    "Jormung": "+1% Strength", "Etherdrake": "+1% Crit Damage",
    "Molthorn": "\"Unlimited\" Attributes are +50% stronger",
    "Starborn": "\"Elemental\" Attributes are +20% stronger", "Thorn": "+15% Damage when at full health",
    "Scarf": "+20% Dungeon Class Experience", "Apex Dragon": "+10 combat Wisdom",
    "Strongarm": "+40 Defense against Frozen mobs", "Haggard": "+40 Defense against Skeletal mobs",
    "Brineling": "+40 Defense against Arcane mobs", "Blue Jay": "+40 Defense against Airborne mobs",
    "Polaris": "+30% Damage against Frozen mobs", "Bluebird": "+30% Damage against Airborne mobs",
    "Duplico": "+30% Damage against Arcane mobs", "Driftling": "+30% Damage against Subterranean mobs",
    "Thunder": "Thunder, Storm and Hurricane bottles fill +10% faster",
    "Murkbat": "Killing a Bat adds 1 score", "Bonzo": "+10% Catacombs XP",
    "Folf": "+50 Speed cap while in dungeons",
    # Slayer only
    "Wild Hog": "+5 Magic Find against Animal mobs", "Howling Spirit": "+40 Defense against Animal mobs",
    "Black Widow": "+5 Magic Find against Arthropod mobs",
    "Voracious Spider": "+40 Defense against Arthropod mobs",
    "Flaming Spider": "+30% Damage against Arthropod mobs", "Bezal": "+40 Defense against Infernal mobs",
    "Tortoise": "+10 True Defense on David's Cloak",
    "Primordial": "+5% chance to cocoon Slayer Bosses and Minibosses",
    "Wyvern": "\"Wisdom\" Attributes are +20% stronger", "Matcho": "+300% fire damage duration",
    "Flare": "+30% Damage against Infernal mobs", "Cinderbat": "+5 Magic Find",
    "Paragon": "+5% discount on starting Slayer Quests", "Wolverine": "Slayer Quests start 10% complete",
    "Chuckwalla": "+5 Magic Find on Subterranean mobs", "Shyworm": "+40 Defense against Subterranean mobs",
    "Drowned": "+5 Magic Find against Undead mobs", "Ghost": "+10 True Defense",
    # Kuudra only
    "Hideondra": "+50% chance for an extra Kuudra Teeth in Paid Reward Chest",
    "Lava Leech": "+10% Crimson Essence", "Abyssal Miner": "Reduces Pickaxe Ability cooldown by 10%",
    "Murderwing": "+5 blocks before taking fall damage", "Ananke": "+20% chance for Ananke Feathers",
}
