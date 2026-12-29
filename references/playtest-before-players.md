# Test the Game Before People Test It

Two cheap checks that find problems before a real [playtest](playtest.md), and tools that make testing faster. Neither check replaces a person: in the author's own project both said nobody would get stuck, and then the owner got stuck in many places.

> Credit: based on lessons from [gamedev-craft](https://github.com/ndragun92/gamedev-craft) by Nemanja Dragun (MIT), drawn from building and shipping real games. Written here in our own words. Numbers are starting points from those games, not tested by us.

## Imprecise hands

A script that never misses proves only that a way exists. Give it human errors:

1. Script each required way through a challenge.
2. Replay it with many seeds. Move each press, release and turn by up to 50, 100 and 150 ms, early or late.
3. Record success at the first try and within three tries, and where it fails.
4. If it fails too often, widen the ledge or the landing before changing the character's movement.

A starting goal for required parts at 100 ms: about 70% at the first try and nearly always within three. Optional parts may be harder. The rules must run without drawing and give the same result for the same seed.

## Simulated newcomer

1. Take a few pictures in play order. File names must not reveal the answer.
2. Show them to an agent that knows nothing about the project.
3. Ask: what do you see, what would you do next, how sure are you, why did the last thing happen?
4. Change one thing and ask a **fresh** agent.

Do not answer for it, since you know the design. Use the answers to find misleading cues, not to estimate how many players succeed. Write "simulated" beside every result.

## Tools for testers

- Jump to any part with a **real** state, best made by a seeded bot that played up to there.
- Pause, slow motion, single step, and drawings of collision and danger areas.
- The first tool that changes the game turns saving off and says so. Such runs never reach a leaderboard.
- Tools exist only in development builds. Check that the release ignores debug flags.
- A report the tester can read and copy: time per part, deaths, hints shown. No names, chat, keys or file paths.

## Check

- Repeat the fault from a clean start and from the jump tool. If they differ, some history is missing.
- Reset twice, and the second time behaves like the first.
