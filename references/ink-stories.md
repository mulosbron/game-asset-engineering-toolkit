# ink: Branching Stories as Text

[ink](https://github.com/inkle/ink) by inkle is a script language for stories with choices. MIT license. Use it when the writing is the main work and it should stay readable outside the engine.

Checked by reading its documentation. Not run for this page.

## ink or something else

| Need | Use |
|---|---|
| Many branches that join again, text that remembers earlier choices | ink |
| Portraits, boxes and timelines ready in Godot | [dialogic](dialogic.md) |
| A complete visual novel | [visual-novel-engines](visual-novel-engines.md) |

ink gives you only text, choices and variables. Boxes, portraits, sound and saving are built in the game.

## In the engine

| Engine | Add-on |
|---|---|
| Unity | [ink-unity-integration](https://github.com/inkle/ink-unity-integration) by inkle. Read its license file |
| Web, Phaser | [inkjs](https://github.com/y-lohse/inkjs), MIT |
| Godot with C# | [godot-ink](https://github.com/paulloz/godot-ink), MIT |
| Godot with GDScript | [inkgd](https://github.com/ephread/inkgd), MIT, last changed in 2024, so test it with your version |

Writers use the free editor [Inky](https://github.com/inkle/inky).

## The language in one look

```ink
VAR trust = 0

=== gate ===
The guard blocks the way.
* [Show the letter]
    ~ trust += 1
    "You may pass."
    -> yard
* [Lie]
    "I live here."
    -> yard
+ [Wait] -> gate

=== yard ===
{trust > 0: The guard nods to you.|The guard watches you.}
-> END
```

`===` starts a scene, `*` is a choice that disappears after use, `+` one that stays, `->` jumps, `~` changes a value, and `{a:b|c}` picks text.

## Rules

- Split branches and bring them together again. Remember the choice in a variable instead of writing a separate story each time.
- Every scene needs a way out. If all `*` choices are used up, the story stops, so add a `+` or a fallback.
- Tell the game about effects with tags such as `# sound: door`. Keep engine code out of the story.
- Save ink's own state together with the game. After changing the story, test old saves.
- Plan translation early. Text built from small pieces is hard to translate.

## Check

- A script plays hundreds of random routes, with saved seeds, and reports dead ends and scenes never seen.
- Each ending is reached at least once.
- Variables have the right value after loading a game.
