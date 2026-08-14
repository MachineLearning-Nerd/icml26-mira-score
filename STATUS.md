# Repository status

- Repository: `MachineLearning-Nerd/icml26-mira-score`
- Original repository: `MachineLearning-Nerd/icml26-repro-ra2t1V4nml-mira-score`
- Paper: *MIRA: A Score for Conditional Distribution Accuracy and Model Comparison*
- OpenReview: `ra2t1V4nml`
- arXiv: `2605.02014v1`
- Authors: Sammy Sharief, Justine Zeghal, Gabriel Missael Barco, Pablo Lemos, Yashar Hezaveh, Laurence Perreault-Levasseur
- Maintainer: `MachineLearning-Nerd`
- State: `verified_scoped_with_blocked_claim`
- Evidence-release gate: `PASSED`
- Overall status: `VERIFIED_SCOPED_WITH_BLOCKED_CLAIM`
- Strict paper-level gate: `NOT_READY`
- Effective contract: 6 claims / 12 possible points / 5 verified / 1 blocked
- Baseline live-judge score: `7/12`
- External score increase: none claimed
- Published candidate: `DineshAI/ra2t1V4nml@b5802ea9e9965404b48459f6425dcc680a2c7ea0`

## Completed evidence

- C1–C4 and C6 have terminal `VERIFIED` outcomes under their written contracts.
- C5 has a terminal `BLOCKED` outcome after complete recursive release-tree checks and three rejected sampler-feasibility profiles; it is not marked failed.
- Exact source archive/PDF pins, official code commit, plotting commit, claim artifacts, negative controls, and publication receipts are retained.
- The local regression suite reports 15 passing tests.
- No score increase is inferred from the published candidate; only a future live judge can change the external score.
- The final branch set is `main` plus the readable branches listed in [docs/BRANCH_AUDIT.md](docs/BRANCH_AUDIT.md); no final branch uses the `orx/` prefix.

The status is deliberately scoped: a passed evidence-release gate means that every claim has a terminal, reproducible disposition. It does not mean that every claim is independently rerunnable from public raw inputs.
