# Game AI: Adversarial Search (Minimax, Expectimax, Alpha-Beta, Eval)

Turn-based opponents should come from an explicit game model plus a search algorithm, not from hand-written if/else chains. Pick the sub-skill for the stage you are in:

1. **Formalize** the game (`game-formalizer`): `s_start`, `Actions(s)`, `Succ(s,a)`, `IsEnd(s)`, `Utility(s)`, `Player(s)`; add a `nature` player for dice/coins.
2. **Solve** (`adversarial-search-solver`): fixed policies -> Policy Evaluation; random opponent -> Expectimax; adversarial -> Minimax; adversarial + chance -> Expectiminimax. Verify `V(pi_exptmax(7), pi_7) >= V(pi_max, pi_7)` style inequalities.
3. **Speed up** (`alpha-beta-optimizer`): Alpha-Beta keeps the exact Minimax value; good move ordering moves cost from `O(b^{2d})` toward `O(b^{d})`.
4. **Cut depth** (`evaluation-function-designer`): depth-limited search with `Eval(s) = w . phi(s)` when the full tree is intractable.

## Quick start

```powershell
python scripts/gameai_cli_tool.py --help
python scripts/gameai_06_run_all_demos.py
python -m unittest discover -s tests -v
```

`scripts/gameai_game_engine.py` (abstract `Game` + Buckets/CoinBuckets/Halving/Tree games), `scripts/gameai_solvers.py`, `scripts/gameai_eval_framework.py`, `scripts/gameai_complexity_calculator.py`, `tools/game-ai-adversarial-search-tool_schemas.json` (LLM tool-calling schemas), `skillset_manifest.json` (catalog).

## Engine integration

- Godot / Unity / web: port `Game` to your state struct, keep search on a pure data copy of the board (never on live nodes), and run deep searches over several frames or on a thread.
- Real-time or emergent AI (steering, behavior trees, utility AI) belongs to `limboai`, `yuka`, `boids-flocking` or `awesome-gamedev/ai-behavior-trees-utility-ai` instead.

---

## Integrated Skillset (sub-skills, scripts & tools)


| Sub-skill | Use it for |
|---|---|
| [`adversarial-search-solver`](game-ai-adversarial-search-adversarial-search-solver.md) | Selects and runs Policy Evaluation, Expectimax, Minimax, or Expectiminimax on formalized game trees, and analyzes agent-vs-opponent policy interactions using Minimax bound theorems. |
| [`alpha-beta-optimizer`](game-ai-adversarial-search-alpha-beta-optimizer.md) | Accelerates exact Minimax search using Alpha-Beta pruning and Eval(s)-guided move ordering without changing the optimal Minimax value. |
| [`evaluation-function-designer`](game-ai-adversarial-search-evaluation-function-designer.md) | Designs depth-limited search cutoffs and domain-specific linear evaluation functions Eval(s) = w · phi(s) when full game tree search O(b^{2d}) is intractable. |
| [`game-formalizer`](game-ai-adversarial-search-game-formalizer.md) | Formalizes turn-taking, fully observable, two-player zero-sum games (and optional chance/nature extensions) into executable state-based game models. |

## Module Files

Related references: [game-ai-adversarial-search-adversarial-search-solver](game-ai-adversarial-search-adversarial-search-solver.md), [game-ai-adversarial-search-alpha-beta-optimizer](game-ai-adversarial-search-alpha-beta-optimizer.md), [game-ai-adversarial-search-evaluation-function-designer](game-ai-adversarial-search-evaluation-function-designer.md), [game-ai-adversarial-search-game-formalizer](game-ai-adversarial-search-game-formalizer.md).

Scripts: `scripts/gameai_01_play_halving_game.py`, `scripts/gameai_02_buckets_policy_matrix.py`, `scripts/gameai_03_expectiminimax_coin_buckets.py`, `scripts/gameai_04_alpha_beta_tracer.py`, `scripts/gameai_05_depth_limited_eval_demo.py`, `scripts/gameai_06_run_all_demos.py`, `scripts/gameai_cli_tool.py`, `scripts/gameai_complexity_calculator.py`, `scripts/gameai_eval_framework.py`, `scripts/gameai_game_engine.py`, `scripts/gameai_solvers.py`, `scripts/test_gameai.py`.

Templates and data: `tools/game-ai-adversarial-search-skillset_manifest.json`, `tools/game-ai-adversarial-search-tool_schemas.json`.
