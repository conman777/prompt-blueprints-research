# Two of six reported Gemini model IDs matched Google’s release list

**Prompt Blueprints · Research note · Checked 23 December 2026**

When Google launched [Gemini Helium on December 18](https://blog.google/innovation-and-ai/models-and-research/gemini-models/introducing-gemini-helium/), it was tempting to call the November leak confirmed. There’s a problem with that reading. The November photograph showed `TIER_HELIUM`. The model in [Google Cloud’s release table](https://docs.cloud.google.com/gemini/platform/models/model-versions) is `gemini-helium`. A model with a familiar name tells us very little about the price or entitlement of a subscription.

We went back through five Prompt Blueprints reports published from October 23 to November 23. We separated six model identifiers from two interface labels and checked the identifiers against Google Cloud’s published list on December 23. **Hydrogen and Neon matched exactly. Carbon appeared without the reported preview suffix. The three remaining strings had no matching row.**

## Two snapshots, two different answers

A [list published in October](https://promptblueprints.tech/leaks/gemini-4-carbon-spotted-in-model-list-beside-gemini-4-flash/) showed two adjacent strings. One ended in `carbon-preview`, the other in `flash-preview`. [Google announced Carbon](https://blog.google/innovation-and-ai/models-and-research/gemini-models/introducing-gemini-4-carbon/) five calendar days after our report. Its Cloud release date came 13 days after that. Somebody writing about when Google named the model and a developer checking when the Cloud version shipped would need two different dates.

The neighbouring Flash string had no exact match in the table. Nor did Helix, which appeared alongside [Hydrogen in a November photograph](https://promptblueprints.tech/leaks/gemini-4-hydrogen-flash-model-ids-seen-in-posted-code/). Both examples show the risk of treating an entire screenshot as verified because one name later appears in an announcement.

| String covered | Report | Related announcement | Cloud release and listed ID |
| --- | --- | --- | --- |
| `gemini-4-carbon-preview` | [Oct 23](https://promptblueprints.tech/leaks/gemini-4-carbon-spotted-in-model-list-beside-gemini-4-flash/) | [Oct 28](https://blog.google/innovation-and-ai/models-and-research/gemini-models/introducing-gemini-4-carbon/) | Nov 10 · `gemini-4-carbon` |
| `gemini-4-flash-preview` | [Oct 23](https://promptblueprints.tech/leaks/gemini-4-carbon-spotted-in-model-list-beside-gemini-4-flash/) | Unresolved in this check | No matching row |
| `gemini-4-hydrogen` | [Nov 11](https://promptblueprints.tech/leaks/gemini-4-hydrogen-flash-model-ids-seen-in-posted-code/) | [Nov 12](https://blog.google/innovation-and-ai/models-and-research/gemini-models/introducing-gemini-4-Hydrogen/) | Nov 12 · `gemini-4-hydrogen` |
| `gemini-4-helix` | [Nov 11](https://promptblueprints.tech/leaks/gemini-4-hydrogen-flash-model-ids-seen-in-posted-code/) | Unresolved in this check | No matching row |
| `gemini-4-neon` | [Nov 16](https://promptblueprints.tech/leaks/gemini-4-neon-leak/) | [Nov 18](https://blog.google/innovation-and-ai/models-and-research/gemini-models/introducing-gemini-4-neon/) | Nov 18 · `gemini-4-neon` |
| `models/gemini-cobalt-thinking-preview-001` | [Nov 21](https://promptblueprints.tech/leaks/gemini-4-cobalt-leak/) | Unresolved in this check | No matching row |

## What would settle the subscription question?

The November 16 Neon report included a string for a model and a separate `NEON` tier. The November 23 [Helium story](https://promptblueprints.tech/leaks/gemini-helium-tier/) described an interface label without a model ID. The two tier labels stay outside the six-ID comparison. Google’s announcements establish the model names. To verify an entitlement we would look for a [plan description](https://gemini.google/subscriptions/), checkout terms or a support document explaining exactly which accounts qualify.

## How to check the result

This is a retrospective case series of five selected stories, all from 2026. We chose the bare model IDs at issue in each story, including the adjacent Flash and Helix candidates. We excluded already available models cited as background and repeated variants describing reasoning settings. We removed the leading API path `models/` before comparing identifiers. We kept version numbers and suffixes intact. The comparison uses the model-ID column in [Google Cloud’s lifecycle tables](https://docs.cloud.google.com/gemini/platform/models/model-versions) as read on December 23. Other products can expose different IDs and a preview might have existed without appearing in this snapshot.

The two exact matches establish string equality. They cannot authenticate a screenshot, demonstrate priority over other publications, or estimate how reliable leaks are in general. Our publication dates refer to the dated reporting pages. Some articles have since been updated. We did not have immutable first-publication copies for every claim.

The [eight evidence rows](gemini-evidence.csv) link to the five stories, the source posts those stories cite and the relevant Google announcements. Dates use calendar days. The estimated source-post times use [X’s ID format](https://docs.x.com/fundamentals/x-ids) and its [published timestamp calculation](https://github.com/twitter-archive/snowflake/blob/snowflake-2010/src/main/scala/com/twitter/service/snowflake/IdWorker.scala). They date the cited objects only. They do not establish when somebody first observed a change. The same story time repeats when a story covers several strings.
