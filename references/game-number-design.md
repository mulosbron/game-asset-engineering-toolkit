# Game Number Design: From Player Feeling to Formulas

Use this to set up or repair a game's numbers: levels, damage, armor, prices and rewards. For the flow of money and materials see [game-economy-model](game-economy-model.md), for win rates and sample sizes [iterative-balance-tuning](iterative-balance-tuning.md), for drops [loot-fairness](loot-fairness.md).

The approach of anchors, shared logic and seeded tests follows [headless-game-balance](https://github.com/nitzangames/headless-game-balance) by nitzangames (MIT) and a public post on number design. Written in our own words. The numbers in the examples were calculated, not taken from a shipped game.

## Start with the feeling, then the anchors

Write what the player should experience, in time or in hits:

- A normal enemy falls after 3 hits, an elite after 10.
- The first upgrade comes after 5 minutes, the last after 20 hours.
- A fresh item is clearly better for about an hour.

These are **anchors**. Fix a few and calculate the rest. Do not invent 50 separate numbers.

## Choose a curve by its effect

| Curve | Effect | Good for | Danger |
|---|---|---|---|
| Linear `a + b*n` | Each step adds the same, so it feels smaller later | Health, small bonuses | Late levels feel empty |
| Power `a * n^p` | Grows, but gently | Experience, crafting cost | |
| Exponential `a * g^n` | Each step is the same percentage | Idle games, upgrade cost | Explodes. Income must follow |
| Diminishing `K / (K + x)` | Each point helps a little less | Armor, haste, luck | Needs a clear explanation |
| Steps | New rules from a certain level | Chapters, bosses | A jump players notice |

**Calculate from two anchors.** Cost 100 at level 1 and 5,000 at level 20 gives `g = (5000 / 100)^(1/19) = 1.2286`. All 20 levels together then cost about 26,400.

**Armor.** With `damage taken = 100 / (100 + armor)`, armor 100 halves damage and armor 300 leaves a quarter. Each point adds the same amount of effective health, so armor never becomes useless or perfect. Subtracting armor from damage makes weak, fast weapons worthless.

**Compare growth rates.** If cost grows 25 percent per level and income 15 percent, each level takes 1.25 / 1.15 = 1.087 times as long as the one before. After 19 levels that is almost five times as long. That may be right, but it must be a decision.

## Keep numbers out of the code

- One file for parameters, with name, unit and purpose. One module for formulas.
- The game and the tests call **the same functions**. A second copy only tests itself. For Godot, [game-economy-model](game-economy-model.md) shows how to call them without graphics.
- Special stages override single values by name, and each override says why.
- Round only for display.
- Every change raises a balance version, saved with test results.

## Test without graphics

1. Ask one question that can be answered with yes or no: "Does an average player win 30 to 45 percent of runs?"
2. Write simple players with names: random, greedy, careful, skilled. A bot is a **model**, not a real person.
3. Run old and new values on the **same seeds**.
4. Change one group of values.
5. Look at the runs that changed, not only at the average.

Save per run: balance version, player type, seed, result, last stage and reason of failure. The same version and seed must repeat the same run. If not, stop tuning and find the hidden randomness.

## Tests to keep

- Limits: level 0, highest level, no gold, very high armor. No negative or infinite value.
- Costs and power never go down when they should rise.
- No item is best in every situation, and none is never chosen.
- No loop creates more than it uses, such as craft, sell, buy back.
- Anchors stay within the agreed range, for example "third hit kills" and "20 levels in 30 to 40 days".

Run a short set at each change and a long one before a release.

## Traps

- Balancing for the average hides the unlucky tenth of players.
- Changing the numbers and the bot in the same round proves nothing.
- "Balanced in simulation" does not mean fun. Finish with people, see [playtest-before-players](playtest-before-players.md).
