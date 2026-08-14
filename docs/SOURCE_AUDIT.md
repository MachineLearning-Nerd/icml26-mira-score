# Source audit

## Pinned source and author code

| Artifact | Pin | Role |
| --- | --- | --- |
| `docs/arxiv_source.tar` | `93f93308136b7078018639dd75ab58d977994817e2cda7946c96477a3240a184` | arXiv `2605.02014v1` source archive |
| `docs/primary.pdf` | `430adb66f9a8c8b4b9db5f868e5bf65aab423d1d05e26873f71718b443b03419` | primary paper PDF |
| official score repository | `SammyS15/mira-score@c57487198ac30711783b78ac2af6a76758544483` | released MIRA implementation |
| plotting repository | `SammyS15/MIRA_Paper_Plots@3bc229222cbcf72bd470267175d9a6dff6689ce0` | released galaxy tensors and plotting artifacts |

The machine-readable pins are in [source_pins.json](source_pins.json). The official source is used for parity where available; the independent audit does not claim ownership of it.

## Static source checks

`repro/src/audit_sources.py` checks the official statistic and calibration, the Beta null law and reference values, the full-GMM dimensions/counts, and the paper’s Bayesian model-comparison statement. It also records the four GMM construction details omitted by the paper: seed, component means, component covariance, and released experiment script.

## Claim 5 release audit

The pinned author trees are recursively enumerated and hashed. The audit finds the aggregate TARP artifact but no raw physical-lensing truths, posterior tensors, executable forward model, MALA source/tuning, fixed nuisance parameters, versions, or seeds. The aggregate scores are retained as paper observations and are not treated as regenerable evidence.

## Claim 6 numeric boundary

The released tensors are exact and the model order is recovered. The displayed scores are not numerically reproduced because the paper does not publish the MIRA seed or center configuration; the maximum observed-paper delta is retained in the claim ledger.
