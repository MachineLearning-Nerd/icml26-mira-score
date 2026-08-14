# Claim-by-claim evidence

This ledger is the human-readable companion to [outputs/claim_verification.json](../outputs/claim_verification.json), [.openresearch/artifacts/campaign_verdicts.json](../.openresearch/artifacts/campaign_verdicts.json), and [outputs/full_audit.json](../outputs/full_audit.json) where applicable. It preserves the distinction between verified evidence, divergent numeric references, and blocked reproducibility.

## Contract

- Six claims, twelve possible point-equivalents.
- Five claims are `VERIFIED`; one claim is terminal `BLOCKED`.
- The baseline live-judge score is `7/12`.
- No external score increase is claimed.

## C1 — MIRA conditional-match score

Producers: `repro/src/audit_sources.py`, `repro/src/verify_claims.py`, and the clean-room implementation in `repro/src/gmm_full_protocol.py`.

- The official implementation is pinned at `SammyS15/mira-score@c57487198ac30711783b78ac2af6a76758544483`.
- The source audit confirms the published statistic, calibration, dimensions, sample counts, and model-comparison wording.
- Independent estimator parity has maximum mean delta `0.0` and standard-deviation delta `2.2351741790771484e-8`.
- The paper omits the GMM seed, component means/covariance, and released experiment script. Those choices are explicit in the clean-room protocol and are not claimed as byte-identical author data.

Disposition: `VERIFIED_SCOPED`.

## C2 — correctly specified null

Producer: `repro/src/null_law.py` plus `repro/src/verify_claims.py`.

- Exact finite distributions are enumerated at `N=1, 2, 5, 25, 100, 1000, 5000`.
- Every distribution normalizes to one.
- At `N=5000`, the mean is `0.6666000266560043` with error `6.6640010662e-5` to `2/3`.
- At `N=5000`, the variance is `0.0555444444462208` with error `1.1111109335e-5` to `1/18`.
- Four equation cells are independently checked.

Disposition: `VERIFIED_SCOPED`.

## C3 — direct model comparison

Producers: `repro/src/gmm_full_protocol.py`, `repro/src/aggregate_full_gmm.py`, and `repro/src/bayes_factor_audit.py`.

- Five retained full-scale readbacks use 100 dimensions, 20 components, `L=N=5000`, and 100 regions.
- Every seed ranks the zero-shift model first and preserves the absolute-shift ordering.
- Mean nearest-shift margin: `0.0021722198`.
- Standard error: `0.0002615566`; separation: `8.30497` standard errors.
- The finite arithmetic density-ratio average is an unstable importance-sampling negative control; an independent log-density comparison still ranks zero shift first.

Disposition: `VERIFIED_SCOPED`.

## C4 — expected MIRA score lower bound

Producers: `repro/src/claim4_lower_bound.py`, `repro/src/check_claim4_independent.py`, and `repro/src/verify_claim4.py`.

- The exact identity is checked at `N=1`, `N=64`, and `N=20000`.
- The contract explicitly assumes a continuous radial CDF and nested metric-ball regions, producing a nondecreasing `T`.
- An independent standard-library checker exhausts 6,435 nondecreasing maps on an eight-point rational grid.
- The decreasing-map control `T(u)=1-u` falls below `1/2` at all three paper-scale values and is rejected as out of contract.
- The lower inequality is verified; the stronger equality characterization is not promoted as a separate claim.

Disposition: `VERIFIED_SCOPED`.

## C5 — 13-D physical-lensing ranking

Producers: `repro/src/claim5_release_audit.py`, `repro/src/claim5_mala_reconstruction.py`, and the retained three-approach report.

The paper-scale protocol is `L=100`, `N=20000`, 13 dimensions, 100 regions, four EPL/SIE × one/three-Sérsic models, 100 MALA walkers, 200 burn-in steps, and 200 sampling steps. The complete recursive audits find six essential missing requirements:

1. 100 exact 13-D truth parameter vectors;
2. four `100×20000×13` posterior sets;
3. MALA source, step size, initialization, and tuning;
4. executable caustics/EPL/SIE/Sérsic forward-model construction;
5. all fixed forward-model parameters; and
6. software versions and random seeds.

Three materially different CPU profiles were attempted at feasibility scale: preconditioned HMC, affine-invariant ensemble sampling, and adaptive multiscale importance sampling. Each failed its predeclared convergence or effective-sample-size gate. Their favorable rankings are intentionally not promoted.

Disposition: `BLOCKED_MISSING_RELEASE_INPUTS`. This is a reproducibility boundary, not a falsification.

## C6 — released galaxy tensors

Producers: `repro/src/claim6_galaxy_images.py` and `repro/src/check_claim6_independent.py`.

- Exact author tensors are pinned to `SammyS15/MIRA_Paper_Plots@3bc229222cbcf72bd470267175d9a6dff6689ce0`.
- Protocol: `L=16`, `N=64`, `64×64×3=12288` dimensions, 100 regions, `norm=False`.
- Observed order equals the paper order.
- Paired bootstrap intervals exclude zero for every misspecified model.
- Maximum absolute difference from the paper’s plotted values: `0.0685734375`; numeric reference alignment is therefore `DIVERGENT`, not exact parity.
- Rolling the truth-to-observation pairing lowers the true-model score from `0.6830859375` to `0.518330078125`; the negative control passes.

Disposition: `VERIFIED_SCOPED_NUMERIC_REFERENCE_DIVERGENCE`.

## Publication evidence

The release candidate was explicitly approved and published to `DineshAI/ra2t1V4nml`; the receipt records revision `b5802ea9e9965404b48459f6425dcc680a2c7ea0`. The repository records the publication as provenance only and makes no score-increase claim.
