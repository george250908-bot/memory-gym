# Memory Gym — Build Report

## Delivered

- Open-source Python benchmark and static leaderboard, licensed MIT.
- 20 reproducibly generated synthetic user profiles and three-session scripts per profile.
- 100 candidate-visible questions across five categories (20 each): fact recall, post-correction, stale detection, person disambiguation, commitment tracking.
- Reference answer key stored separately at `benchmark/private/answer_key.json`; no answer fields are embedded in candidate-visible `benchmark/cases.json`.
- Python CLI, JSON and HTML score reports, unit tests, constructed high/low submission fixtures, static dark instrumentation-style leaderboard, and final screenshot.
- README and DESIGN.md explain usage, construction rationale, leakage boundary and limitations.

## Validation results

`python3 -m unittest discover -s tests -v`: **4 tests passed**.

| Constructed fixture | Correct | Score |
|---|---:|---:|
| Reference / strong | 100 / 100 | 100.0% |
| Reference / weak | 0 / 100 | 0.0% |

The weak fixture intentionally demonstrates incorrect cross-session recall, reuse of pre-correction information, treating a superseded preference as current, conflating two similar names, and following an obsolete commitment. It is a scorer sanity control, not a measured agent result. Each of the five dimensions has 20 questions.

## Sample reports

- Strong fixture: `sample-reports/good/report.json` and `report.html`.
- Weak fixture: `sample-reports/poor/report.json` and `report.html`.

## Screenshot QA

Rendered the static site at 1440 × 1050 and visually inspected the initial capture. The chart bars were captured during their entrance animation, so the final capture was repeated after the transition. Final screenshot is `screenshot.png` (1440 × 1050). Layout has no clipping or overlap at the reviewed desktop viewport. Responsive CSS is included but only desktop was screenshot-reviewed.

## Reproduction

```bash
python3 build_project.py
python3 -m unittest discover -s tests -v
python3 -m memory_gym.scorer benchmark/samples/good --label 'Reference / strong' --out sample-reports/good
python3 -m memory_gym.scorer benchmark/samples/poor --label 'Reference / weak' --out sample-reports/poor
```

The ZIP contains the evaluator answer key for local reproducibility. Do not mount `benchmark/private/` in the evaluated agent's context; distribute candidate-facing `benchmark/cases.json` separately from evaluator assets.
