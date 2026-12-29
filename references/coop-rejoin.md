# Co-op: Dropping Out, Coming Back and Fair Dodges

Use this for friends playing together with one player as host. For server games and prediction see [colyseus](colyseus.md) and [colyseus-prediction](colyseus-prediction.md).

> Credit: based on lessons from [gamedev-craft](https://github.com/ndragun92/gamedev-craft) by Nemanja Dragun (MIT), drawn from building and shipping real games. Written here in our own words. Numbers are starting points from those games, not tested by us.

## Decide first

- Who owns the truth? A host is fine for friends. Competitive play needs a server that nobody can change.
- What belongs to the player, the party and the session?
- What can the others do while someone is gone?

## Coming back

1. Recognize the player by a secret session key, never by name or controller number.
2. Keep the seat for about 120 s.
3. Close the old connection. Its late messages must be refused, or two clients steer one character.
4. Send one complete state with a version number, then the changes after it.
5. Restore items, health, quests, position and interface **before** accepting input.
6. Give each reward an ID. The same ID delivered twice counts once.

If the host leaves, either hand over to the longest-present guest or end safely and say which progress is kept. Do not promise what the game cannot do.

## Fair on a slow connection

- Number each press, and send the last few again in every message. None is lost and none counts twice.
- When a guest goes silent, continue movement for about a quarter second, but never repeat a press.
- Judge a dodge by what the guest saw. Hold the hit until their input from that moment has arrived, for at most about two thirds of a second.
- Do not let hit stop pause the shared rules.
- Limit the size and number of incoming messages per type.

## Check

- Ten minutes with simulated delay and loss: no press lost or doubled.
- Drop out just before and just after a reward, during a loading screen and after the seat has expired.
- The old browser tab is still sending. Only one character reacts.
- Totals of money and items match on all machines.
- Say clearly whether this ran with simulated players or over a real network.
