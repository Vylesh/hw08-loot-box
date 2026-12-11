import random

ITEMS = ["Potion", "Scroll", "Gem"]


def open_box():
    gold = random.randint(20, 100)
    item = random.choice(ITEMS)
    return gold, item


if __name__ == "__main__":
    print(open_box())
