# Prompt Blueprints research data

**Updated December 28, 2026** · [December research brief](2026-12.md)

- [Early reporting tracker](tracker.md) tracks the outcome of eight Gemini clues, including unresolved names.
- [Release register](release-register.csv) separates four Google announcement dates from their Cloud release dates. Each record links to the original reporting and both primary sources.
- [Listing lifespans](listing-lifespans.md) measures how often new entries in an open model catalogue were deleted within 14 days. Run `python3 verify-listings.py` to check the 140 deletions offline.
- [Coding-agent repeatability](same-task-two-runs.md) estimates how far apart two attempts scored. Run `python3 verify-gaps.py` to check all 15 rows offline.

## Original December 23 collection

Two small audits with row-level evidence, source links and an offline arithmetic check. Each result is scoped to the article sample and date shown. This collection was prepared with AI assistance. No screenshots, private analytics, user records or third-party article bodies are included.

## Which Gemini names reached the release table?

[Read the comparison](gemini-study.md) · [Download the observations](gemini-evidence.csv) · [Review the selected Cloud rows](cloud-check.json)

Five public reports contain six model-like identifiers and two interface labels. Two of the six identifiers matched a published Google Cloud model ID exactly. Google announced Carbon five calendar days after our article, while the Cloud release date is 18 days after the article. The fixed comparison preserves the adjacent Flash and Helix entries, which had no exact match.

Each CSV row represents one named string. The publication timestamp belongs to the linked story and repeats when it covers multiple strings. Announcement and release dates in a tier row refer to a model with a related name. They say nothing about the tier’s meaning. Empty dates indicate no documented match in this check.

- **Exact** means an ID occurs in the first column of the [Cloud release table](https://docs.cloud.google.com/gemini/platform/models/model-versions), allowing only removal of the API path prefix `models/`.
- **Name only** means the name was used but the reported ID and published ID differ.
- **No matching row** leaves the claim open. The comparison cannot rule out an internal test, a later release or a preview outside this table.
- **Outside ID comparison** identifies a tier string, excluded from the model-ID denominator.

## What did the studies count?

[Read the notes](what-the-studies-counted.md) · [Download the four measurements](report-evidence.csv)

Rows record event, numerator, denominator, measured unit and source. Gestalt’s direct comparisons against human designs form a subset of its votes. The memory study measures entries, with and without a detected explicit request. Percentages are rounded to one decimal place.

## Reproduction and attribution

Open `index.html` locally to read both notes. Keep its two CSV files beside it. With Python 3.9 or newer, run `python3 verify.py` from this directory to recheck the derived values against the saved observations. No network connection or third-party package is required. This check tests consistency and arithmetic. To check source claims, follow the original post, dated article, announcement, model table and paper references.

When citing the comparison, identify the December 23 snapshot, the relevant row and its source. Credit Google and the underlying researchers for their published results. The scope and calculations belong to this analysis. The included citation metadata describes the dataset. No new reuse licence is granted for any third-party material.
