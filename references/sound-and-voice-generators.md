# Small Sounds and Voices: ZzFX and VOICEVOX

Two free generators: [ZzFX](https://github.com/KilledByAPixel/ZzFX) by Frank Force for retro effects in one line of JavaScript, and [VOICEVOX](https://github.com/VOICEVOX/voicevox) by Hiroshiba Kazuyuki for Japanese character voices.

Checked by reading their documentation, code and terms. Not installed or run for this page.

## Which one

| Need | Use |
|---|---|
| Jump, hit, coin or menu sound in a small web game | ZzFX |
| Many seeded variations as WAV files | [opengamekit](opengamekit.md) |
| Recorded sounds and music | [game-assets-mcp](game-assets-mcp.md) |
| Japanese voice lines | VOICEVOX |
| Other languages | Not VOICEVOX. Ask the user which voice service or actor they want |

## ZzFX

MIT license, under 1 KB, no dependencies.

```js
import { ZZFX, zzfx } from 'zzfx';
zzfx(...[,,925,.04,.3,.6,1,.3,,6.27,-184,.09,.17]); // a sample from its page: game over
```

The numbers are, in order: volume, randomness, frequency, attack, sustain, release, shape, shape curve, slide, delta slide, pitch jump, pitch jump time, repeat time, noise, modulation, bit crush, delay, sustain volume, decay, tremolo, filter. Times are in seconds.

- Design by ear in the [sound designer](https://killedbyapixel.github.io/ZzFX), then paste the line. An agent cannot hear, so the user picks.
- Browsers allow sound only after the first click or key.
- Calculate each sound once with the `ZZFXSound` class and replay it. Do not build it again on every hit.
- For Godot or Unity, save WAV files in the designer. Set randomness to 0 there and vary the pitch in the engine.
- Keep all sounds in one file with names such as `jump` and `coin`.

## VOICEVOX

The desktop app or its [engine](https://github.com/VOICEVOX/voicevox_engine) makes speech on the user's computer. The engine listens on `127.0.0.1:50021`:

1. `GET /speakers` lists voices and their style IDs.
2. `POST /audio_query?speaker=<id>&text=<line>` returns reading, pitch and speed as JSON.
3. Correct readings or timing in that JSON.
4. `POST /synthesis?speaker=<id>` with the JSON returns a WAV file.

Make all lines before release and ship the audio files. Keep a table with line ID, text, voice, style ID and file name, so one line can be made again. Have a Japanese speaker listen: names and rare characters are often read wrong. Every line also needs a subtitle.

### License, in three layers

| Layer | Rule |
|---|---|
| Program | Source under LGPL v3 or a separate license. Redistributing the finished app without permission is forbidden, so do not put it inside a game |
| Use | Commercial use allowed. A visible credit to VOICEVOX is **required** |
| Each voice | Has its own terms. Read them before choosing |

Example, the terms for Zundamon and related voices ([page](https://zunko.jp/con_ongen_kiyaku.html), read on 2026-12-29): commercial use with a credit such as `VOICEVOX:ずんだもん`, also on the app's info page. Commercial use without credit costs 400,000 yen plus tax per character. Politics, religion, false information and adult businesses are among the forbidden uses.

A voice license is not a license for the character's picture or name. Save the terms page and the date for each voice used.

## Check

- Sounds stay clear and pleasant when repeated 20 times.
- Every voice in the game appears in the credits exactly as its terms ask.
- The game does not need the VOICEVOX program to run.
