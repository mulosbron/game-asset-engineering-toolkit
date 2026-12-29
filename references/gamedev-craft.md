# gamedev-craft: 20 Skills from Shipped Games

[gamedev-craft](https://github.com/ndragun92/gamedev-craft) by Nemanja Dragun is a set of 20 plain-text skills for coding agents plus [60 playtest questions](https://github.com/ndragun92/gamedev-craft/blob/main/docs/lessons.md), written after building Lullwood and Kringle. MIT license.

We read all 20 skills and wrote the parts that were missing here into our own guides. Nothing from it is installed or copied. Open the original for more depth on one topic.

## Where each topic lives here

| Original skill | Our guide |
|---|---|
| audit | [game-build-audit](game-build-audit.md) |
| onboarding, level-design | [player-guidance](player-guidance.md) |
| playtesting | [playtest-before-players](playtest-before-players.md), [playtest](playtest.md) |
| loot | [loot-fairness](loot-fairness.md) |
| coop | [coop-rejoin](coop-rejoin.md) |
| controls | [input-ownership](https://github.com/mulosbron/game-experience-engineering-toolkit/blob/main/references/input-ownership.md) |
| encounters, feedback | [combat-fairness](https://github.com/mulosbron/game-experience-engineering-toolkit/blob/main/references/combat-fairness.md) |
| recovery | [pause-save-recovery](https://github.com/mulosbron/game-experience-engineering-toolkit/blob/main/references/pause-save-recovery.md) |
| loading, frame-pacing | [loading-and-adaptive-quality](https://github.com/mulosbron/game-experience-engineering-toolkit/blob/main/references/loading-and-adaptive-quality.md) |
| audio | [audio-immersion](https://github.com/mulosbron/game-experience-engineering-toolkit/blob/main/references/audio-immersion.md) |
| movement | [platformer-forgiveness](https://github.com/mulosbron/game-experience-engineering-toolkit/blob/main/references/platformer-forgiveness.md), [platformer-jump-feel](https://github.com/mulosbron/game-experience-engineering-toolkit/blob/main/references/platformer-jump-feel.md) |
| character-animation | [walk-speed-matching-2d](https://github.com/mulosbron/game-experience-engineering-toolkit/blob/main/references/walk-speed-matching-2d.md), [animation-and-characters](https://github.com/mulosbron/game-experience-engineering-toolkit/blob/main/references/animation-and-characters.md) |
| visual-readability | [vfx-readability](https://github.com/mulosbron/game-experience-engineering-toolkit/blob/main/references/vfx-readability.md) |
| concept, vertical-slice, shipping, director | The short rules below |

## Concept on one page

One sentence for the game. Three rules that every feature must pass. The loop. The first session, minute by minute. The three biggest risks, each with the cheapest test that could prove it wrong. The user decides, and each decision gets a date.

## First playable part

Name the promise as one action and one result. Build the smallest situation that has a choice, a visible result and a retry. Prove it with placeholders, then bring only that part to final quality before adding more. Every feature arrives with a way to jump to it and a test.

## Several agents on one game

- One agent or person is responsible for the whole. Each file, scene or schema has one writer.
- Give each task a goal, allowed files, a test and a point to stop.
- Judge the combined build, not the reports.
- Run heavy GPU jobs one after another.
- Call something a second opinion only if someone else really gave it.
- Publishing, spending and deleting stay with the user.

## Before release

- Every item, skill and number shown to the player has working behavior behind it.
- Each asset has a record of source, license and changes, and the credits are made from those records.
- Test updates with copies of old saves.
- Show real play from the released build, without debug tools, and only promise what is in it.

## Install the original

Only if the user wants the skills themselves. Each is one `SKILL.md` file, so copying the needed folder into the project's skill folder is enough. Its Python installer is optional. Avoid having two skills that answer the same request.
