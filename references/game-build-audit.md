# Game Build Audit: What Works, What Breaks, What Comes First

Use this before a demo or release, or when the user asks "what should I fix next?". It is a **read-only** review unless the user also asks for changes.

> Credit: based on lessons from [gamedev-craft](https://github.com/ndragun92/gamedev-craft) by Nemanja Dragun (MIT), drawn from building and shipping real games. Written here in our own words. Numbers are starting points from those games, not tested by us.

## Set the target

Name the genre, the platform, the main loop and the next milestone. Judge the game against what **it** promises. A small puzzle game does not need the feature list of a big action game. Use its own best moment as the standard for the rest.

## Collect evidence

1. Play from a clean start: first choice, a normal round, a failure and retry, a busy moment, pause, save and return, the end.
2. Use a copy of the saves. Note build, device and settings.
3. Read the code for the risks below.
4. Try to disprove each fault. Another guard or reset may already handle it.

| Read the code for | Ask |
|---|---|
| Reset | Does retry, restart and going to the title reset everything it should, and keep what it should? |
| Clocks | Does each timer stop on pause? Does any speed depend on the frame rate? |
| Saves | Are the same fields written and read? What about an old, damaged or half-written file? |
| Ways out | What happens to each wait, lock and dialog on failure, cancel or a second trigger? |
| Numbers | Reversed comparisons, off by one, wrong units, values nothing reads, text that says something else |
| Input | Does every needed action work on every supported device, once per press? |
| Tests | What do they really check? Which risky paths have none? |

Details: [pause-save-recovery](https://github.com/mulosbron/game-experience-engineering-toolkit/blob/main/references/pause-save-recovery.md), [input-ownership](https://github.com/mulosbron/game-experience-engineering-toolkit/blob/main/references/input-ownership.md), [combat-fairness](https://github.com/mulosbron/game-experience-engineering-toolkit/blob/main/references/combat-fairness.md) and [loading-and-adaptive-quality](https://github.com/mulosbron/game-experience-engineering-toolkit/blob/main/references/loading-and-adaptive-quality.md) in game-experience-engineering-toolkit.

## Label the evidence

| Label | Meaning |
|---|---|
| Observed | It happened in a run, recording or test |
| Traced | Followed in code from trigger to effect, not run |
| Inferred | One step is still assumed |
| Untested | Not checked |

Never invent player reactions or measurements. A picture cannot prove delay or frame rate.

## Rank

| Tier | What the player gets |
|---|---|
| Blocker | Lost progress, crash, lock, or no way to continue. A rare trigger does not lower the tier |
| High | A frequent fault in the main loop that hurts control, understanding or fairness |
| Medium | Friction in a narrower case, with a way around it |
| Polish | Small, changes no decision |

State how sure you are separately. Weak proof does not make a fault smaller. If a step is only inferred, write **suspected blocker** and name the check that settles it.

## Report

1. Verdict, then every blocker in one line each
2. Ranked faults: effect on the player, where, how to repeat it, likely cause, smallest fix, test that proves the fix
3. What works and must be kept, and what was not tested
4. One next task that is ready to start

For a follow-up, repeat the same path and mark each fault fixed, partly fixed, unchanged or not checked.
