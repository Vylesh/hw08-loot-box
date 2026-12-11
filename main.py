import json
import datetime
import loot_box

SAVE_FILE = "save.json"

try:
    with open(SAVE_FILE, "r") as f:
        hero = json.load(f)
except FileNotFoundError:
    hero = {"gold": 0, "bag": [], "last_opened": ""}

gold, item = loot_box.open_box()
hero["gold"] += gold
hero["bag"].append(item)
hero["last_opened"] = datetime.datetime.now().strftime("%Y-%m-%d %H:%M")

with open(SAVE_FILE, "w") as f:
    json.dump(hero, f, indent=4)

print("Gold found:", gold)
print("Item:", item)
print("Total gold:", hero["gold"])
print("Bag:", hero["bag"])
print("Last opened:", hero["last_opened"])
