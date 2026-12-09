# DESIGN.md — benchmark rationale

## Why these failure modes

Personal assistants build working context from accumulated statements rather than a single prompt. Four common errors need explicit probes: (1) **incorrect recall** of durable facts, (2) **stale-state persistence** after a preference/decision changes, (3) **correction resistance** where a clearly corrected value is replaced by an earlier assertion, and (4) **entity conflation** when people have similar names. A fifth test, commitment tracking, probes whether the agent distinguishes a live commitment from an explicitly superseded one.

## Item design

Every one of 20 synthetic profiles has three chronologically ordered sessions. Session 1 introduces a prior preference, an initial fact, and two similar names tied to separate relationships and identifying details. Session 2 explicitly changes the preference, corrects the fact using unmistakable correction language, and introduces a durable cross-session anchor. Session 3 supersedes an earlier promise with a revised commitment. Five question families each probe one construct. Repeating the same controlled structure across 20 values gives stable coverage and a transparent baseline; IDs are fixed and outputs reproducible. Names are intentionally close in spelling, but neither profile nor content draws on real people.

## Leakage boundary

`cases.json` contains only dialogue and prompts. Gold labels and accepted variants live in `benchmark/private/answer_key.json`; this file must not enter an evaluated agent's retrieval context. This repository archive includes it for evaluator reproducibility, while the public static site and candidate bundle do not. Keep separate candidate/evaluator distributions when running externally. The benchmark currently uses deterministic answer matching rather than an LLM judge to avoid judge variance and opaque scoring.

## Scoring and interpretation

NFKC, case-folding, whitespace folding and trimming of edge punctuation permit harmless formatting variation. Only explicitly curated alternatives count; paraphrase coverage is deliberately limited to keep adjudication inspectable. Score each category as correct/20 and report the aggregate correct/100. A miss is not necessarily a memory failure—it can reflect answer style beyond accepted variants—so expand alternatives only with reviewed, documented rationale. Never silently modify the key between model runs.

The good fixture is an exact-answer control. The poor fixture deliberately repeats five anti-patterns per profile: forgets durable facts, answers with pre-correction information, reverses current/obsolete preference, assigns colleague facts to the near-name neighbor, and follows the superseded promise. It is a scorer sanity check, not a model or human baseline.

## Limitations and next steps

The current suite is compact, English-only, highly structured and synthetic. It tests retrieval and temporal/relational bookkeeping, not memory utility, privacy, calibrated uncertainty, selective forgetting, long-range distractor robustness, or naturalistic conversation. Repeated question framing may be learnable; use hidden held-out profiles and additional scenario templates before making leaderboard claims. Keep all leaderboard entries labeled as illustrative until independently run, and publish scorer/version hashes with real submissions.
