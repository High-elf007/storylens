# Building a useful training and evaluation set

The five reference works and the earlier 8–9 scores are inspirations only. They are neither independent expert labels nor enough to train a reliable evaluator. No manuscript text is included in this repository.

## 1. Collect a diverse set

Collect short, rights-cleared opening and middle excerpts from many distinct authors and stories; include fantasy, other fiction genres, different styles, complete and early drafts, and a range of editorial strengths. Avoid using only hits or only one background. Record specific permission for private annotation, provider processing, model training, retention and any public sharing; keep those records private. Original or public-domain works are useful, but confirm editions and terms. Decide a consistent excerpt scope (e.g. 1,000–2,000 words) rather than comparing a paragraph with a full book.

A starting pilot could be 30–50 excerpts from 15–20 authors; this is a planning target, not a threshold for reliable training. Recruit human fiction editors or target readers and aim for at least two independent assessments per excerpt before discussing disagreements. More diverse examples and reviewers will be needed to support claims about generalization.

## 2. Define labels before scoring

Use RUBRIC.md version 0.1 for the ten criteria and refine its 1/5/8/10 anchors with the reviewers. Reviewers record score 1–10 or null (insufficient evidence), text evidence and location, reasoning, concrete suggested revision, intended effect, and confidence. Null is not zero. Do not infer a reader-retention label from reviews, genre, counts or AI-generated assessments. Keep raw reviewer judgments as well as any adjudicated final label.

## 3. Split and prevent leakage

Assign authors to train/dev/test **before** choosing examples or improving prompts. Keep all excerpts, revisions, editions and related stories by the same author in one split. Example planning split: 60/20/20 by author, if the sample permits. Reserve the test set until the approach is frozen. Existing famous references may already have appeared in language-model pretraining, and so are not a clean final benchmark. Never publish private texts or identifiers.

## 4. Measure actual usefulness

Evaluate the baseline AI on held-out authors with mean absolute error against independent reviewers (scored items only), per-dimension agreement with a tolerance, missing/abstention rate, exact-quote verification rate, and human ratings for groundedness, usefulness, specificity, and voice preservation. Report inter-rater agreement and genre/scope slices only with counts; samples may be too small for reliable group claims. Compare against simple baselines (e.g. a constant median and an ordinary rubric prompt). Inspect failures and ask editors whether advice would help a writer.

## 5. Train only after baseline and labels are adequate

Use reviewed excerpt-to-feedback examples for supervised fine-tuning only when data volume, rights, independent labels and costs support it. Measure the fine-tuned model against the frozen held-out set and baseline. Fitting the judge to its own unreviewed outputs is not evidence of improvement. Keep the option to use a prompting baseline if fine-tuning does not help. Retention and change-effect estimates require separate reader-outcome data and appropriate tests.

## Local validation

`annotation_template.json` defines blank fields; create a private JSONL with one reviewer/excerpt record per line. Run `python dataset/validate.py /path/to/private/annotations.jsonl`. The validator detects missing values, invalid scores, duplicate reviewer/excerpt pairs, and author/story split leakage. It does not evaluate consent, rights, bias, agreement, adequacy, quality or accuracy. Store source text outside Git and avoid personal identifiers.
