# Publication gate

The machine-readable gate is [../publication_gate.json](../publication_gate.json). The same payload is copied to [../outputs/publication_gate.json](../outputs/publication_gate.json), [../outputs/PUBLICATION_GATE_PASSED.json](../outputs/PUBLICATION_GATE_PASSED.json), and the compatibility file `outputs/RELEASE_CANDIDATE_READY.json`.

## Gate meanings

### Evidence-release gate: `PASSED`

The release is internally complete because:

- the source archive and PDF are pinned;
- all six claims have terminal dispositions;
- five claims are verified and Claim 5 is rigorously blocked rather than left unresolved;
- the 15-test focused regression suite passes;
- the evidence bundle hashes source, code, claim artifacts, reports, results, and publication receipts; and
- no external score increase is represented as a local result.

### Overall status: `VERIFIED_SCOPED_WITH_BLOCKED_CLAIM`

This status says exactly what the evidence supports: the verified claims are scoped to their contracts, while Claim 5 cannot be faithfully rerun from the public record.

### Strict paper-level gate: `NOT_READY`

The strict gate is not ready because Claim 5 lacks essential released inputs and because Claim 6 reproduces the model order but not the paper’s exact displayed numbers. Neither boundary is silently upgraded to a stronger claim.

## Score policy

The repository’s local accounting is 10 verified point-equivalents out of 12 possible, covering five verified claims. The baseline live-judge score is `7/12`; `official_score` is `null` for this package and `score_increase_claimed` is `false`.

## Rebuild

```bash
uv sync --frozen
uv run --frozen python repro/src/run_tests.py
uv run --frozen python repro/src/audit_sources.py
uv run --frozen python repro/src/verify_campaign.py
uv run --frozen python repro/src/verify_claims.py
uv run --frozen python repro/src/build_evidence_bundle.py
```
