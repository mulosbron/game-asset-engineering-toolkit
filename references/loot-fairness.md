# Loot Fairness: Drops, Dry Streaks and Upgrades

Use this when players get nothing for a long time, drown in duplicates or never wear what they find. For the window see [loot-window](loot-window.md), for general balance [iterative-balance-tuning](iterative-balance-tuning.md).

> Credit: based on lessons from [gamedev-craft](https://github.com/ndragun92/gamedev-craft) by Nemanja Dragun (MIT), drawn from building and shipping real games. Written here in our own words. Numbers are starting points from those games, not tested by us.

## Averages hide bad luck

With a 5% chance, half of all players wait up to 14 kills, but 1 in 20 waits 58 or more. In our run of 20,000 seeds the unluckiest needed 169. A guarantee fixes the long tail and leaves the typical player alone:

```python
import random

def drops_until_rare(rng, chance, pity):
    misses = 0
    while True:
        if rng.random() < chance or misses + 1 >= pity:
            return misses + 1
        misses += 1

runs = sorted(drops_until_rare(random.Random(s), 0.05, 40) for s in range(20000))
print("median", runs[10000], "95%", runs[19000], "longest", runs[-1])  # 14, 40, 40
```

Test the game's **real** reward function in the same way. A copy of the formula can be right while the game is wrong.

## Starting rules

| Rule | Start with |
|---|---|
| First drop | Early, and clearly better than the starting item |
| Drop timing | Each kill fills a budget. Drop when it passes a random limit between 0.65 and 1.35 |
| Guarantee | One counter per tier and per player, saved with the player |
| Nothing worn for several drops | Next one is useful and fits the weakest slot |
| Healing items | About 8%, less when many are carried, guaranteed after about 16 dry kills |
| Party | Each player rolls alone, so company never costs loot |

Count four things: time to the first useful item, longest dry streak, share of duplicates, number of real upgrades. Compare a short session, a specialist and a nearly complete collection.

## Traps

- The odds shown to the player must match the real draw and the items that player can still get. If real money is involved, ask for legal advice for each country.
- An empty pool, a weight of zero, or a full bag must still give a defined result.
- Reloading must not roll again or pay twice.
- Tiers need different shapes, light heights and sounds, not only colors. Do not reuse the danger or goal color.

## Check

- Hundreds of seeded runs per player type stay inside the planned range.
- Solo and party players get about the same number of useful items.
- Players recognize the best tier with sound off and in grayscale.
