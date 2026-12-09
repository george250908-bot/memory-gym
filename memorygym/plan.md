# Memory Gym implementation plan

Create a reproducible Python benchmark with synthetic, multi-session personas and 100 prompts; publish candidate-visible cases separately from evaluator-only gold labels; implement a deterministic Python CLI, tests, reference answer fixtures, scorecards, and a static leaderboard. Package all artifacts and a build report as a ZIP.

## Structure

`benchmark/` owns generated cases, profiles, sealed gold key and fixtures; `memory_gym/` owns scoring; `tests/` verifies normalization, coverage and score separation; `site/` contains the static leaderboard and screenshot; root docs explain usage and rationale.

## Design direction

Options: austere lab instrument (<0.10), editorial research journal (<0.10), bright consumer product (<0.10). Selected: **austere lab instrument**. Design movement: industrial test-instrumentation panels, not a generic SaaS dashboard. Core principles: legible hierarchy; dense but calm data; every status tied to a number; honest disclosure of illustrative fixture results. Color philosophy: graphite and muted warm white with restrained amber and organic status colors; avoid purple/blue gradients and glass effects. Layout paradigm: left-aligned instrument readout with horizontal measurement rails and tabular lower section. Signature elements: monospaced specimen IDs; hairline rules; category-coded calibration bars. Interaction: plain anchor links and accessible filter toggles only. Animation: none beyond short progress fill on load, respect reduced motion. Typography: system sans headings + ui-monospace data. Brand essence: a reproducible memory stress bench for agent builders; rigorous, candid, inspectable. Voice: “记忆不是感觉，是可复现的测量。” / “100 prompts · 5 failure surfaces.” Mark: compact MG calibration reticle. Signature color: instrument amber.
