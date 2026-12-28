# How long does a new AI model listing last?

**Prompt Blueprints · Research note · December 28, 2026**

A model name appears in a provider's catalogue, someone takes a screenshot, and a story follows. How often is that entry gone two weeks later? We checked the public Git history of [models.dev](https://github.com/anomalyco/models.dev), the open catalogue that OpenCode also uses.

From November 1 through December 13, 2026 UTC, 142 providers that already had entries gained 2,182 new ones. **Within 14 days, 89 of those entries (4.1%) had been deleted.** That excludes moves within a provider and whole providers being dropped. Half of the 89 lasted about four and a half days or less. Twenty-one lasted under 24 hours.

## A deleted entry is not always a departed model

| What happened within 14 days | Entries |
| --- | ---: |
| Linked model still listed by that provider under another ID | 21 |
| No other entry for the linked model remained at that provider | 36 |
| Entry named no linked model, so we cannot tell | 32 |
| **Entry deletions** | **89** |
| *Excluded: same file name kept elsewhere at that provider* | *34* |
| *Excluded: whole provider removed* | *17* |

So the model itself may have left the provider's list in at most 68 cases, or 3.1% of new entries. Twenty-two of the 89 entries were listed again by the morning of December 28. For 30 of the 89, the same commit also added entries at that provider, so some may be replacements under a new name.

Deletions were concentrated. Five providers (Kilo, Hugging Face, NanoGPT, Eden AI and OpenRouter) account for 61 of the 89. At 123 of the 142 providers we found none. The overall rate should not be applied to any single provider.

## Four short listings

| Entry | Added (UTC) | Deleted after | Listed again (UTC) |
| --- | --- | ---: | --- |
| OpenCode Go · HungerG Free | [Nov 23, 16:15](https://github.com/anomalyco/models.dev/commit/0f7007f85fd96ab6c9c5f871853ab38cf3bee968) | [19 min 32 s](https://github.com/anomalyco/models.dev/commit/88e181f9f6dc47e5c7a2a4b1081044c9a2f6d349) | Nov 24, 02:50 |
| OpenCode · Frantic Ferret Free | [Nov 8, 18:53](https://github.com/anomalyco/models.dev/commit/1b49dfba3a997da0b837154fb07b4154c452967d) | [2 h 6 min](https://github.com/anomalyco/models.dev/commit/336fa18e94727ddcff4777ca1b811e02f55fc5c5) | No |
| OpenCode Go · DeepSeek V4.1 Flash Fast | [Dec 12, 03:00](https://github.com/anomalyco/models.dev/commit/fb49b6429f3f1fbf2dd4945c589d73752f1f310c) | [7 h 16 min](https://github.com/anomalyco/models.dev/commit/24f254f0bef0f9ebb2f92de71f1c1aa3ce7af63a) | Dec 15, 22:08 |
| Ofox · Gemini 4 Neon | [Nov 19, 21:12](https://github.com/anomalyco/models.dev/commit/40142b40f0f26f8905a3dd5d993ac74ffe6bdfa5) | [10 days 19 h](https://github.com/anomalyco/models.dev/commit/99b576d075f658f82b3e6a6574b436453abf2d9b) | No |

"No" means not by the pinned December 28 revision. We reported [HungerG on November 24](https://promptblueprints.tech/ai-releases/hungerg-stealth-model-opencode-go/), after the entry was restored. The Ofox deletion says nothing about Neon elsewhere: the catalogue's Google entry for the model was never deleted.

## What this means for anyone tracking listings

Save the revision, not only the screenshot. A single check each day at a random time would be expected to miss about 12 or 13 of the 21 entries that lasted under a day. The change log keeps both the addition and the deletion.

Treat a disappearance as a question. An entry can go because an ID was renamed, a listing was tidied up or an offer ended. The history often gives no reason.

## Limits

- A commit time records when the catalogue changed. It does not show when a model could first be used or when it stopped working. Many entries are synced from provider lists on a schedule.
- The count covers all new entries, including old models newly added to a provider. It does not measure how often leaks prove true.
- We left out 1,177 entries that arrived with a new provider. We also left out 625 added by a commit that deleted other entries at the same provider, because some of those are renames or swaps. Keeping them, apart from plain file moves, gives a similar 118 of 2,618, or 4.5%. The `--repo` option prints both exclusions.
- The linked model is the `base_model` field. Another entry for the same model without that field would be missed, so the group of 36 could include some models that stayed.
- This is one catalogue over six weeks. Its maintainers restructured several providers in that time.

## Reproduce it

[All 140 deletions, with commits](listing-removals.csv) · [Totals for 142 providers](listing-providers.csv) · [Python checker](verify-listings.py)

`python3 verify-listings.py` checks the saved rows offline. To rebuild every row, make a full clone of models.dev and run `python3 verify-listings.py --repo PATH`. The analysis is pinned to [revision add103a7](https://github.com/anomalyco/models.dev/tree/add103a703a0ac0d921062cef5c9cbed6a90e6e5). An entry counts as new only if its path had never appeared in the full history. The 14-day window is complete for every entry.

The catalogue belongs to the models.dev contributors and is published under the MIT licence. Prompt Blueprints used AI to write the checker, classify the deletions and draft this note.
