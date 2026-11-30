import itertools
import time
import requests
from shard_priorities import SHARD_PRIORITIES, SHARD_EFFECTS, UNRATED_SHARDS, priority_for

NEU_URL = "https://raw.githubusercontent.com/NotEnoughUpdates/NotEnoughUpdates-REPO/master/constants/attribute_shards.json"
CACHE_SECONDS = 6 * 3600
_neu_cache = {"time": 0, "data": None}


class ShardError(Exception):
    pass


def username_to_uuid(username):
    response = requests.get(f"https://api.mojang.com/users/profiles/minecraft/{username}", timeout=10)
    if response.status_code != 200:
        raise ShardError(f"Could not find Minecraft user `{username}`.")
    data = response.json()
    return data["id"], data["name"]


def load_shard_info():
    """Shard metadata (rarity, attribute id, max stacks) from the NEU repo, cached."""
    if _neu_cache["data"] and time.time() - _neu_cache["time"] < CACHE_SECONDS:
        return _neu_cache["data"]
    raw = requests.get(NEU_URL, timeout=10).json()
    levelling = raw["attribute_levelling"]
    info = {}
    for shard in raw["attributes"]:
        attribute = shard["internalName"].removeprefix("ATTRIBUTE_SHARD_").split(";")[0].lower()
        info[shard["displayName"]] = {
            "attribute": attribute,
            "type": shard["bazaarName"].removeprefix("SHARD_"),
            "rarity": shard["rarity"],
            "bazaar": shard["bazaarName"],
            "max": sum(levelling[shard["rarity"]]),
            "thresholds": list(itertools.accumulate(levelling[shard["rarity"]])),
        }
    _neu_cache.update(time=time.time(), data=info)
    return info


def fetch_prices():
    """Instant-buy price per bazaar product."""
    products = requests.get("https://api.hypixel.net/v2/skyblock/bazaar", timeout=10).json()["products"]
    return {pid: product["quick_status"]["buyPrice"] for pid, product in products.items()}


def fetch_member(uuid, api_key):
    response = requests.get(f"https://api.hypixel.net/v2/skyblock/profiles?uuid={uuid}",
                            headers={"API-Key": api_key}, timeout=10).json()
    if not response.get("success"):
        raise ShardError(f"Hypixel API error: {response.get('cause', 'unknown')}")
    for profile in response.get("profiles") or []:
        if profile.get("selected"):
            return profile["members"][uuid]
    raise ShardError("That player has no selected SkyBlock profile.")


def shard_recommendations(username, class_name, api_key):
    """Returns (display_name, recommendations, unmatched) sorted by priority, then cheapest cost to max (shards not on the bazaar last).
    "slayer" and "kuudra" shards are unrated (priority None), so they're sorted by cost only."""
    uuid, display_name = username_to_uuid(username)
    member = fetch_member(uuid, api_key)
    stacks = (member.get("attributes") or {}).get("stacks", {})
    owned = {s["type"]: s["amount_owned"] for s in (member.get("shards") or {}).get("owned", [])}
    info = load_shard_info()
    prices = fetch_prices()

    if class_name in UNRATED_SHARDS:
        wanted = dict.fromkeys(UNRATED_SHARDS[class_name])
    else:
        wanted = {name: priority_for(name, class_name) for name in SHARD_PRIORITIES}

    recommendations = []
    for name, priority in wanted.items():
        shard = info.get(name)
        if shard is None or priority == 0:
            continue
        have = stacks.get(shard["attribute"], 0)
        in_box = owned.get(shard["type"], 0)
        total = have + in_box
        needed = shard["max"] - total
        if needed <= 0:
            continue
        next_threshold = next(t for t in shard["thresholds"] if t > total)
        to_next = next_threshold - total
        price = prices.get(shard["bazaar"])
        recommendations.append({"name": name, "effect": SHARD_EFFECTS.get(name, ""), "priority": priority, "have": have, "in_box": in_box,
                                "max": shard["max"], "needed": needed, "to_next": to_next, "price": price,
                                "next_cost": price * to_next if price else None,
                                "max_cost": price * needed if price else None})
    recommendations.sort(key=lambda r: (-(r["priority"] or 0), r["max_cost"] is None, r["max_cost"] or 0))
    unmatched = [name for name in wanted if name not in info]
    return display_name, recommendations, unmatched
