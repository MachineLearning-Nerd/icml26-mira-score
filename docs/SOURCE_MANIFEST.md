# Source and artifact manifest

| Path | Purpose |
| --- | --- |
| `docs/arxiv_source.tar` | Pinned arXiv source archive |
| `docs/primary.pdf` | Pinned paper PDF |
| `docs/source_pins.json` | Source and author-repository pins |
| `upstream/src/mira_score/mira.py` | Pinned official estimator source |
| `.openresearch/artifacts/campaign_verdicts.json` | Authoritative six-claim terminal verdicts |
| `.openresearch/artifacts/claim_4/` | Lower-bound contract, proof evidence, checker, and controls |
| `.openresearch/artifacts/claim_5/` | Missing-input release audit and sampler boundary |
| `.openresearch/artifacts/claim_6/` | Exact tensors, scores, bootstrap, and pairing control |
| `repro/src/audit_sources.py` | Static source/protocol audit |
| `repro/src/verify_campaign.py` | Six-claim campaign aggregator |
| `repro/src/verify_claims.py` | Fail-closed local claim ledger |
| `repro/src/build_evidence_bundle.py` | Evidence hash and publication-gate builder |
| `repro/src/build_reproduction_bundle.py` | Portable archive builder |
| `outputs/claim_verification.json` | Current six-claim verification summary |
| `outputs/evidence_bundle.json` | Hash-addressed release evidence |
| `release/release_gate.json` | Publication candidate integrity and receipt state |
| `publication_gate.json` | Root release gate |

The evidence bundle records hashes for the source, executable code, claim artifacts, reports, result JSON, and publication receipt. Gate files are written after the bundle so the bundle hash is not circular.
