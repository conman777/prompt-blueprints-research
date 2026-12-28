# Gemini early reporting tracker

Checked December 28, 2026 against the [Google Cloud release table](https://docs.cloud.google.com/gemini/platform/models/model-versions). The original [December 23 evidence](gemini-evidence.csv) includes the source of each report. Dates use UTC calendar days. These five selected stories cannot estimate the accuracy of the entire archive.

|First reported here|Observed string|Evidence at review|Days to exact Cloud release|
|---|---|---|---:|
|[2026-10-23](https://promptblueprints.tech/leaks/gemini-4-carbon-spotted-in-model-list-beside-gemini-4-flash/)|`gemini-4-carbon-preview`|Name only|—|
|[2026-10-23](https://promptblueprints.tech/leaks/gemini-4-carbon-spotted-in-model-list-beside-gemini-4-flash/)|`gemini-4-flash-preview`|No matching row|—|
|[2026-11-11](https://promptblueprints.tech/leaks/gemini-4-hydrogen-flash-model-ids-seen-in-posted-code/)|`gemini-4-hydrogen`|Exact|1|
|[2026-11-11](https://promptblueprints.tech/leaks/gemini-4-hydrogen-flash-model-ids-seen-in-posted-code/)|`gemini-4-helix`|No matching row|—|
|[2026-11-16](https://promptblueprints.tech/leaks/gemini-4-neon-leak/)|`gemini-4-neon`|Exact|2|
|[2026-11-16](https://promptblueprints.tech/leaks/gemini-4-neon-leak/)|`NEON`|Outside ID comparison|—|
|[2026-11-21](https://promptblueprints.tech/leaks/gemini-4-cobalt-leak/)|`models/gemini-cobalt-thinking-preview-001`|No matching row|—|
|[2026-11-23](https://promptblueprints.tech/leaks/gemini-helium-tier/)|`TIER_HELIUM`|Outside ID comparison|—|

Only Hydrogen and Neon matched exactly. Carbon lost its preview suffix. The two tier strings are interface clues. A shared name does not establish what the interface controlled. A missing row leaves a claim unresolved. No outcome changed between the December 26 and December 28 checks.

[Release register](release-register.csv) · [Method and original sources](gemini-study.md) · [December research brief](2026-12.md) · [How long new listings last](listing-lifespans.md)
