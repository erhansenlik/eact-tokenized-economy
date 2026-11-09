# Model Selection — Step 1 of Data Collection

**Author:** Erhan Şenlik, Hacettepe University, Chemical Engineering Department

*2026-09-23. Implements `data_spec.md` §2.1.*

## Source

- **Leaderboard:** Arena (formerly LMArena) Text Arena, Overall ranking. Scores are Bradley–Terry estimates from pairwise human votes, reported with confidence intervals. <https://arena.ai/leaderboard/text>
- **Leaderboard date:** 2026-09-13, as stated on the page (8,146,274 votes; 402 models).
- **Retrieved:** 2026-09-23.
- **Copies in `resources/snapshots/`:**
  - `arena_text_leaderboard_2026-09-13.html`: the raw page.
  - `arena_text_leaderboard_2026-09-13.csv`: all 402 rows parsed from that page. Rows 1 and 100 were checked against the rendered browser view.

**Deviation from spec.** The spec called for a snapshot dated 2026-09-23. The latest published leaderboard is dated 2026-09-13.

## Rule applied

For each developer, the single highest-ranked model is taken. Then:

- The first five developers **not** headquartered in China are selected.
- The first five developers headquartered in China are selected.

## Result

| Group | Arena rank | Developer | Model (Arena name) | Arena listed price, USD per 1M tokens (in / out) |
|---|---|---|---|---|
| Non-Chinese | 1 | Anthropic | claude-fable-5-high | 10 / 50 |
| Non-Chinese | 4 | Meta | muse-spark-1.2 (xHigh) | 1.25 / 4.25 |
| Non-Chinese | 9 | Google | gemini-3.8-flash-high | 0.75 / 3.75 |
| Non-Chinese | 18 | OpenAI | gpt-5.6-sol-xhigh | 4 / 20 |
| Non-Chinese | 30 | SpaceXAI | grok-4.20-beta1 | **N/A** |
| Chinese | 17 | Moonshot | kimi-k3-max | **N/A** |
| Chinese | 19 | Z.ai | glm-5.3-max | 1.40 / 4.40 |
| Chinese | 22 | Alibaba | qwen3.8-max | 1.69 / 5.07 |
| Chinese | 43 | Baidu | ernie-5.1 | 0.56 / 2.54 |
| Chinese | 44 | Xiaomi | mimo-v2.5-pro | 0.43 / 0.87 |

Next in line if substitutes are needed:

- **Non-Chinese:** Thinky (inkling, rank 85), Mistral (mistral-medium-3.5, rank 106).
- **Chinese:** DeepSeek (deepseek-v4-pro-high-20260813, rank 50), Tencent (hy3, rank 60).

## Issues found

1. **Two selected models have no listed price on Arena:** grok-4.20-beta1 and kimi-k3-max. They may be beta or not offered through an API. A token price is required for the energy-implied price.
2. **Rankings are not statistically separable.** Rank spreads overlap widely (e.g., rank 1 has spread 1–7, rank 30 has spread 18–47), so the ordering within the set is not statistically sharp.
3. **Prices are Arena's listing, not the provider's.** Provider pricing pages are still to be copied (step 2), and the Arena prices will be checked against them.
4. **Classification is manual.** Chinese / non-Chinese is assigned by developer headquarters; the list of Chinese developers used is in the notebook entry.

## Author decision (2026-09-23): substitution rule for models without a listed price

When a developer's top model has no listed price, the highest-ranked model **of the same developer** that has a listed price is used instead. This keeps the developer mix unchanged.

| Replaced model | Replaced by | Arena rank | Price (in / out) |
|---|---|---|---|
| grok-4.20-beta1 | grok-4.20-beta-0309-reasoning (SpaceXAI) | 39 | 1.25 / 2.50 |
| kimi-k3-max | kimi-k2.6 (Moonshot) | 52 | 0.95 / 4 |

**Final set (10 models):**

- **Non-Chinese:** claude-fable-5-high, muse-spark-1.2 (xHigh), gemini-3.8-flash-high, gpt-5.6-sol-xhigh, grok-4.20-beta-0309-reasoning
- **Chinese:** kimi-k2.6, glm-5.3-max, qwen3.8-max, ernie-5.1, mimo-v2.5-pro
