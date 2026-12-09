# Dataset schema

`profiles.json` is the generator output and describes synthetic users. `cases.json` contains candidate-visible sessions and questions only. Each question has a stable ID and one of five categories: `fact_recall`, `post_correction`, `stale_detection`, `people_disambiguation`, `commitment_tracking`. **It contains no expected answer or scoring hints.**

Reference answers are isolated in `private/answer_key.json`, indexed by `case_id` and `question_id`. Do not provide that directory to an evaluated agent. A candidate submission is a folder containing `answers.json`, an array of `{"question_id":"...","answer":"..."}`. Missing/duplicate/unknown IDs are reported; missing answers score zero. Matching is case-insensitive after Unicode NFKC normalization, whitespace folding and punctuation trimming against explicit accepted variants. This is a compact deterministic baseline, not semantic grading; evaluation authors should expand accepted variants before publishing an item.
