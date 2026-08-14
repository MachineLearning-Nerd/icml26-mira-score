# MIRA: A Score for Conditional Distribution Accuracy and Model Comparison

Clean-room, source-pinned ICML 2026 reproduction and six-claim audit for OpenReview `ra2t1V4nml` / arXiv `2605.02014v1`.

The package records positive, divergent, and blocked outcomes separately. Claims 1–4 and 6 have terminal `VERIFIED` evidence under their declared contracts. Claim 5 is terminal `BLOCKED` because the physical-lensing inputs and protocol details needed for a faithful rerun are not released. `BLOCKED` is not evidence that the scientific claim is false.

## At a glance

- Paper: *MIRA: A Score for Conditional Distribution Accuracy and Model Comparison*
- Authors: Sammy Sharief, Justine Zeghal, Gabriel Missael Barco, Pablo Lemos, Yashar Hezaveh, and Laurence Perreault-Levasseur
- Repository: `MachineLearning-Nerd/icml26-mira-score`
- Evidence-release gate: `PASSED`
- Overall status: `VERIFIED_SCOPED_WITH_BLOCKED_CLAIM`
- Strict paper-level gate: `NOT_READY`
- Local contract: 6 claims / 12 possible points / 5 verified / 1 blocked
- Baseline live-judge score: `7/12`
- External score increase: none claimed
- Official implementation: [`SammyS15/mira-score@c57487198ac30711783b78ac2af6a76758544483`](https://github.com/SammyS15/mira-score/tree/c57487198ac30711783b78ac2af6a76758544483)

The terminal Hugging Face candidate is recorded for provenance at `DineshAI/ra2t1V4nml@b5802ea9e9965404b48459f6425dcc680a2c7ea0`. This GitHub repository does not claim a new live score.

## Claim ledger

| Claim | What is tested | Disposition | Main producer |
| --- | --- | --- | --- |
| C1. MIRA estimates conditional-distribution match probability | Official statistic parity, source anchors, and released estimator behavior | `VERIFIED_SCOPED` | `audit_sources.py`, `verify_claims_1_2.py`, `gmm_full_protocol.py` |
| C2. Correctly specified null reference quantities | Exact finite-null distribution, normalization, and convergence to `2/3` and `1/18` | `VERIFIED_SCOPED` | `null_law.py`, `verify_claims_1_2.py` |
| C3. Direct Bayesian model comparison | Five retained source-scale GMM readbacks, zero-shift ranking, monotone shift control, and log-density control | `VERIFIED_SCOPED` | `gmm_full_protocol.py`, `aggregate_full_gmm.py`, `bayes_factor_audit.py` |
| C4. Expected MIRA score is at least `1/2` | Exact proof identity, paper-scale finite cells, exhaustive monotone-map checker, and decreasing-map negative control | `VERIFIED_SCOPED` | `claim4_lower_bound.py`, `check_claim4_independent.py` |
| C5. 13-D physical-lensing ranking | Complete release-tree audit, missing-input checker, and three sampler feasibility campaigns | `BLOCKED_MISSING_RELEASE_INPUTS` | `claim5_release_audit.py`, `claim5_mala_reconstruction.py` |
| C6. Released galaxy-tensor ranking | Exact author tensors, full order, paired uncertainty, normalization sibling, and broken-pairing control | `VERIFIED_SCOPED_NUMERIC_REFERENCE_DIVERGENCE` | `claim6_galaxy_images.py`, `check_claim6_independent.py` |

## How each claim is produced

1. **C1 — MIRA statistic.** The audit pins the paper source and the official implementation. It checks the released estimator’s `(counts + 1)/(N + 2)` and complementary probability terms, calibration, and clean-room parity. The independent statistic has mean delta `0.0` and standard-deviation delta `2.2351741790771484e-8` against the official implementation. The source omits the GMM construction details; those details are made explicit in the clean-room protocol rather than presented as author-experiment parity.

2. **C2 — null law.** `null_law.py` enumerates the exact finite distribution for several `N` values and checks normalization. At `N=5,000`, the mean error to `2/3` is `6.6640e-5` and the variance error to `1/18` is `1.1111e-5`. The four equation cells are checked independently, and `test_null_law.py` exercises the formulas.

3. **C3 — model comparison.** Five retained full-scale Hugging Face readbacks use the disclosed clean-room GMM protocol: 100 dimensions, 20 components, `L=N=5,000`, and 100 regions. Every seed ranks the zero-shift model first and preserves the absolute-shift order. The mean nearest-shift margin is `0.00217222`, the standard error is `0.00026156`, and the separation is `8.30` standard errors. The arithmetic density-ratio average is retained as an unstable negative control; an independent log-density comparison ranks the zero-shift model.

4. **C4 — lower bound.** The verifier applies the paper identity under its actual assumptions: a continuous radial CDF and nested metric-ball regions, giving a nondecreasing map `T`. It checks exact rational cases at `N=1`, `64`, and `20,000`; an independent checker exhausts 6,435 nondecreasing maps on an eight-point rational grid; and the out-of-contract `T(u)=1-u` control falls below `1/2`. This verifies the lower inequality, not the paper’s stronger informal equality characterization.

5. **C5 — physical lensing.** The paper-scale contract is `L=100`, `N=20,000`, 13 dimensions, 100 regions, four EPL/SIE × one/three-Sérsic models, 100 MALA walkers, 200 burn-in steps, and 200 sampling steps. Complete recursive audits of both pinned author repositories find no exact truth vectors, four posterior sets, MALA source/tuning, executable caustics forward model, fixed nuisance parameters, or software versions/seeds. Three independent CPU sampler profiles (preconditioned HMC, affine ensemble, and adaptive importance sampling) fail their predeclared convergence/ESS gates. Those rejected profiles are not promoted as evidence. The terminal disposition is `BLOCKED`, not `FALSIFIED`.

6. **C6 — released galaxy tensors.** Exact tensors from `SammyS15/MIRA_Paper_Plots@3bc229222cbcf72bd470267175d9a6dff6689ce0` are checked at `L=16`, `N=64`, and `64×64×3=12,288` dimensions. The observed order matches the paper’s order, and paired bootstrap intervals exclude zero for every misspecified model. The largest numerical difference from the paper’s plotted values is `0.0685734`, so numeric equality is marked `DIVERGENT`; the order claim remains verified. A one-fiducial pairing shift lowers the true-model score from `0.6830859` to `0.5183301`, confirming a sensitive negative control.

`repro/src/verify_campaign.py` produces the authoritative six-claim campaign verdict. `repro/src/verify_claims.py` records the claim-level summary and local point-equivalent accounting. `repro/src/build_evidence_bundle.py` creates the hash-addressed release gate, and `repro/src/build_reproduction_bundle.py` creates the portable archive.

## Scope and limitations

- Claims 1–4 and 6 are finite, protocol-defined, source-pinned audits; they are not a blanket proof of every informal statement in the paper.
- Claim 5 is blocked by missing upstream data and protocol artifacts. The paper’s hard-coded aggregate scores are preserved as observations, not treated as regenerable evidence.
- Claim 6 reproduces the complete model order but not the exact displayed numbers because the paper omits the MIRA seed and center configuration.
- The prior three-claim output is historical and superseded by `.openresearch/artifacts/campaign_verdicts.json` and `publication_gate.json`.

## Reproduce the terminal audit

The full campaign command is intentionally explicit and can be expensive:

```bash
uv sync --frozen
uv run --frozen python repro/src/run_campaign.py
```

For the already retained terminal evidence and gate checks:

```bash
uv run --frozen python repro/src/run_tests.py
uv run --frozen python repro/src/audit_sources.py
uv run --frozen python repro/src/verify_campaign.py
uv run --frozen python repro/src/verify_claims.py
uv run --frozen python repro/src/build_evidence_bundle.py
uv run --frozen python repro/src/build_reproduction_bundle.py
```

The gate is available at [publication_gate.json](publication_gate.json) and [outputs/publication_gate.json](outputs/publication_gate.json). The portable archive is [outputs/reproduction_bundle.zip](outputs/reproduction_bundle.zip).

## Branch map

`main` is the canonical release surface. The readable branch names corresponding to the historical experiment lineage are documented in [docs/BRANCH_AUDIT.md](docs/BRANCH_AUDIT.md). No final branch should retain an `orx/` prefix.

## Provenance

- arXiv source archive SHA-256: `93f93308136b7078018639dd75ab58d977994817e2cda7946c96477a3240a184`
- Primary PDF SHA-256: `430adb66f9a8c8b4b9db5f868e5bf65aab423d1d05e26873f71718b443b03419`
- Official score implementation commit: `c57487198ac30711783b78ac2af6a76758544483`
- Official plotting repository commit: `3bc229222cbcf72bd470267175d9a6dff6689ce0`
- Machine-readable source pins: [docs/source_pins.json](docs/source_pins.json)
- Authoritative campaign verdict: [.openresearch/artifacts/campaign_verdicts.json](.openresearch/artifacts/campaign_verdicts.json)

## Citation

```bibtex
@misc{sharief2026mira,
  title         = {MIRA: A Score for Conditional Distribution Accuracy and Model Comparison},
  author        = {Sammy Sharief and Justine Zeghal and Gabriel Missael Barco and Pablo Lemos and Yashar Hezaveh and Laurence Perreault-Levasseur},
  year          = {2026},
  eprint        = {2605.02014},
  archivePrefix = {arXiv},
  primaryClass  = {stat.ML},
  url           = {https://arxiv.org/abs/2605.02014}
}
```

Please cite the paper when discussing MIRA itself. Cite this repository separately when referring to the reproduction audit, evidence boundaries, or claim dispositions.

## Thank you

Thank you to Sammy Sharief, Justine Zeghal, Gabriel Missael Barco, Pablo Lemos, Yashar Hezaveh, and Laurence Perreault-Levasseur for making the MIRA paper and implementation available. The clear statistic definition, released tensors, and explicit applications made it possible to audit both what can be reproduced and what the public record does not yet support. This independent companion is maintained by [MachineLearning-Nerd](https://github.com/MachineLearning-Nerd).
