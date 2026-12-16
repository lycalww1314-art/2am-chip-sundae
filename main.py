import os

ENTRY = """The 90-Second Chip Sundae — for 2 AM, by fridge light

Exactly 3 ingredients:
1. Nutella — 1 heaped spoonful
2. Vanilla ice cream — 2 big scoops
3. Plain potato chips — 1 handful

1. Spoon the Nutella into a mug and microwave 10 seconds, until it turns glossy and pourable.
2. Drop the ice cream straight on top.
3. Crush the chips over it with your hand — big shards, not dust.
4. Eat now, digging to the bottom: warm chocolate, cold cream, then a salty crunch in every spoonful.

One mug, one spoon, no stove. It tastes like dessert and a snack drawer had a secret.
"""

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(ENTRY)
