# Player Guidance: Teaching, Goals and Noticing Stuck Players

Use this when players do not know what to do, miss a mechanic or quit at one spot.

> Credit: based on lessons from [gamedev-craft](https://github.com/ndragun92/gamedev-craft) by Nemanja Dragun (MIT), drawn from building and shipping real games. Written here in our own words. Numbers are starting points from those games, not tested by us.

## Find the real cause

| The player... | Fix |
|---|---|
| Never noticed the option | A clearer cue in the world |
| Noticed it but understood it wrong | A safe first try with a visible result |
| Knows it but cannot do it | Easier timing or space, not more text |
| Did it right and the game refused | Repair input or collision. A tutorial would hide the fault |

## Teach by playing

1. One new thing in a safe place, with a result the player can see.
2. The same thing again without help.
3. Then together with something already learned.

Show one hint at a time after about 1 s of calm, never during danger or dialogue. Skip it when the player has already done the action. Take key pictures from the current controls, and write what the button does now: "Give the key to the guard". Remember what was learned per player, not per save.

## Notice a stuck player

Count on the clock that stops during pause:

| Sign | Start with |
|---|---|
| Deaths in one section | 3, then 3 more |
| No progress outside fights | 120 s |
| Same failed attempt | 5 jumps in one spot within 40 s |
| Standing still outside fights | 9 s |

Keep the repeated-attempt sign. A player can give up without dying or standing still. Do not count reading, exploring or waiting on purpose.

Help in steps: a small cue, then a short demonstration by the real game rules, then plain instructions. In a puzzle whose answer is the move, wait until the player asks or fails several times.

## Goals and ways

- In a game with set goals, keep one short line with the next step, and let the player hide it.
- A key shows the goal marker at any time. Show it by itself after about 12 s without getting closer.
- One landmark per area. Test whether it can still be seen after the camera turns.
- What looks solid is solid. What looks reachable is reachable.
- At a jump or fork wider than the screen, move the camera so both ends can be seen.
- Where an ability should be needed, try every other move to get past. Decide whether a bypass is a fault or a nice shortcut, and check that it cannot trap the player.
- Passages need room for the body plus a margin. Check the narrowest point on the map, not by eye.

If the game is about finding your own way, leave markers out on purpose and offer help on request.

## Check

- Someone who solves the task while a hint is waiting never sees that hint.
- The goal line is right in every state, also while waiting.
- The player uses the lesson later, in another place, without a reminder.
