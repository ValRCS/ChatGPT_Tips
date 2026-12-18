# Usage benchmark v0.1

2026-12-18 · ChatGPT Plus vs OpenRouter · no measured results yet.

Goal: quantify allowance percentage points, API USD, latency and quality for matched tasks. This is a black-box comparison, not a measure of internal inference FLOPs or an assertion that UI and API inference are identical.

## Quick start (Windows PowerShell or Bash)

From a clone of ChatGPT_Tips:

```sh
cd benchmarks/usage
uv sync --locked
uv run python -m unittest discover -s tests -v
uv run python fixtures.py
uv run python bench.py plan
uv run python bench.py prepare --task B02 --seed 1 --model sol-medium
uv run python bench.py api --task B02 --seed 1 --model sol-medium
```

All commands above are offline except uv environment setup, which may fetch Python if missing. The last command builds a request without transmitting it. Python 3.11+; zero runtime dependencies, including a pure-Python deterministic PNG generator. The committed sample set contains seed 1 for every task; generation creates seeds 1–3 by default.

Open the printed prepared directory. Copy prompt.txt into a fresh ChatGPT conversation and attach image.png if present. Never attach truth.json. Save answer verbatim to answer.txt.

```sh
uv run python score.py prepared/RUN_ID/truth.json prepared/RUN_ID/answer.txt
```

See [protocol](protocol.md) for precise batch measurement, [model verification](models.md) for current evidence and [result formats](schemas/README.md).

## OpenRouter (only after approving actual spend)

Read-only model metadata check (no inference):
```sh
uv run python bench.py discover --model sol-medium
```

Set OPENROUTER_API_KEY via your environment or a local ignored .env file (uv run --env-file .env). Never put secrets into a command argument or public repository. Set a small credit limit on a dedicated API key.

The following **one** request may bill real credits. This is an example, not part of offline verification.
```sh
uv run --env-file .env python bench.py api --task B02 --seed 1 --model sol-medium --execute
```

The runner records the actual request, model metadata, API response, token/cost fields, latency and objective score. It does NOT retry or loop. Default output ceiling 8192 tokens includes reasoning; lower with --max-tokens, but use the same ceiling across a paired experiment. The ceiling is not a monetary guarantee. No confirmed API match for ChatGPT Instant, so it remains UI-only. Run each matched cell individually. The runner omits response-cache opt-in headers.

## Tasks

| ID | Input | Automated metric | Human evaluation |
|---|---|---|---|
| B01 | Short CS concept question | Fact labels | Explanation |
| B02 | 1024×1024 grid, 9 objects | Object F1 + count | Optional |
| B03 | 1920×1080 grid, 28 objects | Object F1 + count and relations | Optional |
| B04 | Long clean report | Fact accuracy | Summary faithfulness |
| B05 | Long report, 12 planted issues | Section/category F1 | Evidence/explanation |
| B06 | Compact independent Python defect examples | Section/category F1 | Explanations |
| B07 | Five-worker optimization | Exact assignment/cost | Optional |

B03 deliberately substitutes a reproducible synthetic spatial image for natural photos; natural-image annotation is a later extension. B06 is a compact pilot, not the proposed full 200-line program. B01 and B04 use structured fact fields alongside prose to make scoring reproducible. B04/B05 contain repetitive controlled neutral text, not a realistic scientific report. Input token counts depend on provider tokenizer and image preprocessing; actual counts are recorded, not assumed. Different seeds are matched across models; seed-equivalence has not been empirically validated.

```sh
uv run python report.py
```

Outputs JSON grouped by platform/config/task/cache; no results means an empty array, not zero usage. Raw runs and keys must remain local (ignored by Git). No paid inference or ChatGPT benchmark requests were executed in implementing this version.
