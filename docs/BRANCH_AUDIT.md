# Branch audit

Final repository: `MachineLearning-Nerd/icml26-mira-score`.

`main` is the canonical release surface. The historical `orx/*` refs are renamed by purpose so the experiment lineage remains inspectable without an opaque automation prefix.

| Historical branch | Final branch | Purpose |
| --- | --- | --- |
| `orx/frozen-judged-baseline-7-12` | `baseline/judged-7-12` | Freeze the starting judged baseline and environment |
| `orx/float32-parity-tolerance` | `audit/float32-parity-tolerance` | Record the explicit float32 ULP parity bound |
| `orx/claim-4-analytic-lower-bound-certificate` | `audit/claim-4-lower-bound` | Exact Proposition 3.5 certificate |
| `orx/claim-5-exact-release-completeness-audit` | `audit/claim-5-release-completeness` | Audit missing physical-lensing release inputs |
| `orx/claim-6-exact-released-galaxy-tensors` | `audit/claim-6-exact-galaxy-tensors` | Evaluate exact released tensors with normalization sibling |
| `orx/claim-6-released-default-without-normalization` | `audit/claim-6-released-default` | Evaluate exact tensors with the released API default |
| `orx/claim-5-caustics-mala-feasibility-profile` | `audit/claim-5-caustics-mala-feasibility` | Profile physical-model feasibility |
| `orx/claim-5-mala-small-step-tuning` | `experiment/claim-5-mala-step-tuning` | Tune the MALA feasibility profile |
| `orx/claim-5-preconditioned-mala-convergence` | `experiment/claim-5-preconditioned-mala` | Preconditioned MALA convergence attempt |
| `orx/claim-5-preconditioned-hmc-posterior` | `experiment/claim-5-preconditioned-hmc` | Preconditioned HMC posterior attempt |
| `orx/claim-5-full-hessian-mala-convergence` | `experiment/claim-5-full-hessian-mala` | Full-Hessian MALA convergence attempt |
| `orx/claim-5-stationary-scale-mala-initialization` | `experiment/claim-5-mala-initialization` | Stationary-scale MALA initialization |
| `orx/claim-5-exact-per-posterior-scale` | `experiment/claim-5-per-posterior-scale` | Exact per-posterior scale attempt |
| `orx/claim-5-extended-burn-in-convergence` | `experiment/claim-5-extended-burn-in` | Extended burn-in convergence attempt |
| `orx/claim-5-affine-ensemble-posterior` | `experiment/claim-5-affine-ensemble` | Affine-invariant ensemble attempt |
| `orx/claim-5-adaptive-importance-posterior` | `experiment/claim-5-adaptive-importance` | Adaptive importance-sampling attempt |
| `orx/claim-5-long-affine-convergence` | `experiment/claim-5-long-affine` | Longer affine convergence attempt |
| `orx/cumulative-release-candidate-and-report` | `release/cumulative-candidate` | Cumulative six-claim release candidate |
| `orx/final-editorial-release-metadata` | `release/final-editorial-metadata` | Final release metadata polish |
| `orx/publish-cumulative-10-of-12-candidate` | `release/published-candidate` | Published cumulative candidate receipt |

The final branch set is `main` plus the 20 mapped lineage branches above. After publication, verify that no `origin/orx/*` refs remain, `main` is the default branch, every final branch has a readable purpose, and all reachable commit identities are `MachineLearning-Nerd`.
