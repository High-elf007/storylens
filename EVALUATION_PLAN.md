# Evaluating StoryLens

This pilot is designed to find out whether StoryLens helps editors more than a generic AI prompt. It does not evaluate retention.

## Reference set

`reference_data/scene_cards.json` contains 25 AI-drafted, unreviewed scene cards, five selected pages per source. Each has an ID, work, PDF page, observation, technique and tags. They are deliberately descriptive paraphrases, not quotations. The selection is small and non-random; it favors established fantasy/mystery, contains no reader outcomes, and should not be treated as a representative benchmark. `pdf_page` is the 1-based PDF page index, not necessarily the printed page number. Pages can be checked against the exact editions uploaded for this project. A skilled editor should check each note and its tags before treating it as reliable.

## Blind comparison

1. Assemble at least 15–20 permissioned excerpts, from different authors, spanning genres and strengths. Keep authors separate from examples used to adjust the product.
2. For each excerpt, use the same model to produce (A) StoryLens feedback and (B) feedback from a simple prompt: “Evaluate this opening for a serial-fiction audience. Identify strengths and suggest three specific improvements with evidence.” If possible, add (C) the same structured rubric without reference cards. This helps isolate the value of the reference set. Log model, settings, prompt version, and cost for each.
3. Remove names and randomly assign report labels. Have two human editors independently rate each report: evidence accuracy, specificity, usefulness and respect for author intent, each 1–5. Ask which report they would give the writer. Record disagreements and major errors. Avoid sharing story texts without permission.
4. Calculate average scores, paired differences by excerpt, preference counts and disagreement. Report the small sample and limitations; no simulated reviews or retrospective claims. Keep the final test authors untouched during tuning.
5. For a stronger product, test revisions with actual readers using a pre-specified question and randomized assignments. Reader opinions or observational views do not prove a specific edit causes retention changes.

## Local smoke test

`tests/` includes mock-provider tests. They check formatting and evidence validation, not editorial quality. Live provider access and model behavior require a separate test on an authorized network. No study has yet been run.
