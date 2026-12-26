# How much can two coding-agent runs differ on the same task?

**Prompt Blueprints · Research note · 23 December 2026**

If you ran the same coding agent twice on the same issue, how far apart might the two patches score? A [paper posted on December 21](https://arxiv.org/abs/2612.35119v1) lets us recover that comparison from three runs of each task, even without the individual patches.

For the four configurations in the paper’s highest Overall tier, the mean absolute gap between two of the three recorded attempts ranged from **about 12 to 15½ points on a 100-point scale**. These gaps compare runs of the same configuration on the same task.

## What changed from one attempt to another

Henry R. Ehrenberg and colleagues evaluated 46 configurations of 18 models. Their Senior SWE-bench contains 100 tasks. They excluded five from the reported results because of signs of solution leakage. For the remaining 95, they ran each configuration three times. The Overall score combines behavioural correctness with a quality assessment that the authors call Taste.

The paper’s [Table 3](https://arxiv.org/html/2612.35119v1#S5.T3) prints one selected effort setting for each of 15 models, omitting three lower-scoring models. We used all 15 printed rows. The four below share the top statistical tier, in the order shown by the paper.

| Configuration | Mean absolute gap between two attempts |
| --- | ---: |
| Claude Fable 5 · xhigh | 15.1 points |
| Claude Fable 5.1 · medium | 14.5 points |
| Claude Opus 5 · xhigh | 12.2 points |
| GPT-5.6 Sol · xhigh | 15.5 points |

For Opus 5, for example, the mean of each task’s best score was 41.3. The mean of each task’s worst score was 23.0. Subtracting gives 18.3 points. That compares the two extremes. The mean distance across all three possible pairs is smaller.

## A shortcut that works for three runs

Imagine a task scored 10, 25 and 40. The three distances are 15, 30 and 15. Their mean is 20. Move the middle score from 25 to 35 and the distances become 25, 30 and 5. The mean stays 20.

For three scores in order, the two neighbouring gaps always add up to the full range. Adding the third distance gives twice the range. Dividing by three gives the mean distance between distinct runs. Because averaging preserves the sum, we can apply the same arithmetic to the paper’s mean task maximum and mean task minimum. For Opus 5 that gives 18.3 × 2 ÷ 3, or 12.2 points.

The paper labels these Overall columns `pass@3` and `pass^3`. [Section 5](https://arxiv.org/html/2612.35119v1#S5) defines them as the task-wise maximum and minimum of scores, which can include partial credit. A 12-point gap does not mean that 12% of tasks switched between success and failure.

## What to do with a second result

When two agents are close on your own work, keep the task and settings fixed, run each more than once, and retain all attempts. A team that can score several patches before choosing one faces a different decision from a team that accepts the first patch. The authors’ best-of-three column assumes you know which attempt scored best.

A smaller gap by itself tells you little about quality. An agent failing consistently can have a gap of zero. The published averages also cannot reveal which tasks varied, how often two runs tied, or whether differences between the four gaps are statistically significant. A score reflects both the generated patch and its assessment.

## Reproduce the calculation

[All 15 estimates](senior-swe-gaps.csv) · [Python checker](verify-gaps.py) · [Paper, page 9](https://arxiv.org/pdf/2612.35119v1#page=9) · [Current project leaderboard](https://snorkel.ai/leaderboard/senior-swe-bench/)

Run `python3 verify-gaps.py` in the data directory for offline arithmetic checks. With `--source`, the checker additionally reads the public version-one HTML table at arXiv. The two inputs are rounded to a tenth of a point. Nearest-tenth rounding alone can change the derived result by up to about 0.067 points before final display rounding. The CSV keeps two decimals to aid recalculation.

These estimates describe the recorded triples in the December paper. The live leaderboard can use newer models or a different scoring scheme. The authors ran the benchmark. Prompt Blueprints used AI to help extract the two columns, check the calculation and draft this analysis. We did not run the agents or score the patches ourselves.
