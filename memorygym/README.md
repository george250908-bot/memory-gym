# Memory Gym

**An open, deterministic benchmark for long-term memory in personal AI agents.** Memory Gym evaluates whether an assistant remembers durable facts, honors corrections, retires superseded preferences and commitments, keeps similar people distinct, and carries facts across sessions.

## Quick start

```bash
python -m memory_gym.scorer benchmark/samples/good --label "Reference / strong" --out reports/good
python -m memory_gym.scorer benchmark/samples/poor --label "Reference / weak" --out reports/poor
python -m unittest discover -s tests -v
```

Install for the `memory-gym` command with `pip install -e .`. A submission directory contains one `answers.json`, e.g. `[{"question_id":"case-01-fact","answer":"..."}]`. The 100 stable question IDs and candidate-visible conversations are in `benchmark/cases.json`; questions are grouped into five categories. Missing answers score zero. The CLI emits JSON and self-contained HTML scorecards.

## Data separation

Candidates receive `benchmark/cases.json` only (plus protocol/schema). Reference answers are isolated in `benchmark/private/answer_key.json`, excluded from the candidate-facing site. Do not mount that directory in the evaluated agent's context. The archive includes the private evaluator key so the benchmark can be run locally; maintainers should distribute candidate and evaluator bundles separately. Profiles and conversations are entirely synthetic and reproducible using `python build_project.py` (seeded profiles).

## Score interpretation

A deterministic exact-match grader normalizes Unicode NFKC, case, repeated whitespace and edge punctuation, then checks the canonical answer and curated alternatives. It is intentionally auditable rather than model-judged. Report per-category denominators; do not infer broad capability from a single aggregate. This v0.1 instrument has 20 synthetic cases × 5 questions = 100 items (20 per category).

## Repository map

- `benchmark/profiles.json`: generated synthetic profiles.
- `benchmark/cases.json`: public multi-session transcripts and prompts; no gold answers.
- `benchmark/private/answer_key.json`: evaluator-only answer key.
- `benchmark/samples/{good,poor}/answers.json`: constructed score-separation fixtures.
- `memory_gym/scorer.py`: CLI, deterministic grader, JSON and HTML reports.
- `tests/`: scorer checks.
- `site/`: static instrument-style leaderboard and screenshot.

See [DESIGN.md](DESIGN.md) for test construction rationale and known limitations. MIT licensed. Contributions should add synthetic, privacy-safe cases and adversarial answer variants; never add real personal records.
