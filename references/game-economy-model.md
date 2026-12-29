# Game Economy Model: Sources, Stores and Sinks

Use this when a game has money, materials, energy or crafting, and you need to know whether players will drown in gold, run dry or find an endless loop.

Ideas come from the work of Joris Dormans on game economies, [Mechflow](https://github.com/Yalton/mechflow) by Yalton (MIT), [GEEvo](https://github.com/FlorianRupp/GEEvo-game-economies) by Florian Rupp and Kai Eckert (MIT), and the economy and balance skills of [AlterLab GameForge](https://github.com/AlterLab-IEU/AlterLab_GameForge) (MIT), which are also in NVIDIA's [Skill2Env](https://github.com/NVlabs/Skill2Env) (Apache 2.0). Written in our own words. These tools were not installed. The example below was run.

## Draw it first

| Part | Meaning | Example |
|---|---|---|
| Source | Creates a resource | Quest reward |
| Pool | Holds it | Purse, storage |
| Converter | Turns one into another | 3 ore into 1 bar |
| Trader | Exchanges between owners, nothing is created | Player market |
| Gate | Decides by chance or rule | Drop chance |
| Sink | Destroys it | Repair, travel fee |

Write a rate per hour on every arrow. Then:

- Every currency has a purpose you can say in one sentence. Otherwise merge it.
- Every resource has a sink that players **want** to use. A tax they avoid is not a sink.
- An upgrade that can be sold back is only half a sink.
- Income that grows with wealth, such as interest, is the most dangerous source.
- Look for circles. Multiply the rates around each one: above 1, it makes free money.

## Three players, not one

Model little, normal and heavy play, for example 0.5, 1.5 and 4 hours a day. Hours only change the calendar, so give the players different skill and different buying habits too: cheapest first, at random, best return first, and one who saves. Ask how long each needs to the first upgrade, the middle and the end, and what each does with money left over. For anything random, look at the unlucky 5 percent as well as the middle.

## Small simulation without any tool

Python, no packages. **Replace the formulas with calls to the game's own functions.**

```python
import random, statistics

CFG = {"gold_per_hour": 120, "income_growth": 1.15, "repair_share": 0.20,
       "cost_first": 100, "cost_growth": 1.25, "goal_level": 20}
PLAYERS = {"casual": 0.5, "average": 1.5, "heavy": 4.0}  # hours per day

def run(hours, seed, cfg=CFG, max_days=365):
    rng, gold, level = random.Random(seed), 0.0, 0
    for day in range(1, max_days + 1):
        earned = hours * cfg["gold_per_hour"] * cfg["income_growth"] ** level * rng.uniform(0.7, 1.3)
        gold += earned * (1 - cfg["repair_share"])           # source minus sink
        while level < cfg["goal_level"]:
            cost = cfg["cost_first"] * cfg["cost_growth"] ** level
            if gold < cost:
                break
            gold, level = gold - cost, level + 1
        assert gold >= 0
        if level == cfg["goal_level"]:
            return day
    return max_days + 1                                      # goal not reached

for name, hours in PLAYERS.items():
    days = sorted(run(hours, seed) for seed in range(1000))
    print(name, "5%:", days[50], "median:", statistics.median(days), "95%:", days[950])
```

Result: casual 105 days, average 36, heavy 15. The heavy player is done in two weeks and then has nothing to buy. More content, a later sink or slower growth would be the next question.

The bot spends at once. Add one that saves and one that hunts for the best route, because real players do both.

## Testing the game's own code in Godot

Put prices and formulas into static functions without nodes, for example `class_name Economy extends RefCounted`. The game and this script both call them:

```gdscript
extends SceneTree  # tests/sim.gd

func _init() -> void:
	var rng := RandomNumberGenerator.new()
	rng.seed = 1
	print(Economy.cost(3), " ", rng.randf())
	quit()
```

```powershell
godot --headless --path . --import
godot --headless --path . -s res://tests/sim.gd
```

The first line makes class names known to Godot, and is needed again after adding a new class. Tests that play the real scene also need `--fixed-fps 60`. Without it a headless game runs with other time steps, and tests of speed or waiting time fail although the game is right.

## When a tool helps

| Tool | Use it for | Know first |
|---|---|---|
| [Mechflow](https://github.com/Yalton/mechflow) | Drawing the model as YAML, finding loops and dominant strategies, agent access through MCP | Node 22 and pnpm. Local only, no login, so do not open it to a network |
| [headless-game-balance](https://github.com/nitzangames/headless-game-balance) | Testing the **real** game logic with bots | A skill, needs logic separated from graphics |
| [GEEvo](https://github.com/FlorianRupp/GEEvo-game-economies) | Research: finding weights that reach a target | Last changed in 2024. Does not support loops that strengthen themselves, which most games have |

Good order: draw and explore in Mechflow, then prove it with the game's own code. Install and register anything only after the user agrees.

## If players pay

- The game is good without paying, and money never buys an advantage over other players.
- Show the odds of random purchases and the real price. Set a limit for bad luck.
- Rules for random purchases and for children differ by country. A lawyer decides, not the model.

## After release

Prices and drop rates can be changed without an update, with a log and a way back. Watch gold created and destroyed per day. When a trick creates gold, close it first and then decide with the user what happens to the gold.

## Check

- Every source and sink has a rate, and every circle was multiplied.
- 30, 180 and 365 days were simulated for three players.
- Ten times the normal income does not break prices or number limits.
- Seeds, settings and results are saved so the run can be repeated.
