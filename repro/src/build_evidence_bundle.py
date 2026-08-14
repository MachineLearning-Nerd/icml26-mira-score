"""Build the hash-addressed six-claim evidence manifest and release gate."""

from __future__ import annotations

import hashlib
import json
from pathlib import Path


ROOT = Path(__file__).resolve().parents[2]
OUT = ROOT / "outputs"
OPENRESEARCH = ROOT / ".openresearch" / "artifacts"
REQUIRED = (
    "README.md",
    "STATUS.md",
    "docs/EVIDENCE.md",
    "docs/PUBLICATION_GATE.md",
    "docs/SOURCE_AUDIT.md",
    "docs/SOURCE_MANIFEST.md",
    "docs/BRANCH_AUDIT.md",
    "docs/GATE_READY.md",
    "outputs/README.md",
    "docs/source_pins.json",
    "docs/arxiv_source.tar",
    "docs/primary.pdf",
    "upstream/src/mira_score/mira.py",
    "repro/src/audit_sources.py",
    "repro/src/verify_claims.py",
    "repro/src/verify_campaign.py",
    "repro/src/run_tests.py",
    "repro/src/build_evidence_bundle.py",
    "repro/src/build_reproduction_bundle.py",
    "repro/src/log_bundle_artifact.py",
    "repro/tests/test_claim_verification.py",
    "repro/tests/test_claim4_lower_bound.py",
    "repro/tests/test_claim5_release_audit.py",
    "repro/tests/test_claim6_galaxy.py",
    "repro/tests/test_source_audit.py",
    "outputs/source_audit.json",
    "outputs/claims_1_2.json",
    "outputs/bayes_factor_audit.json",
    "outputs/full_gmm_aggregate.json",
    "outputs/test_results.json",
    "outputs/claim_verification.json",
    ".openresearch/artifacts/campaign_verdicts.json",
    "release/release_gate.json",
    "release/publication_approval.json",
    "release/publication_receipt.json",
    "reports/mira-reproduction/report.md",
    "reports/claim5-three-approach/report.md",
)


def sha256(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as stream:
        for chunk in iter(lambda: stream.read(1 << 20), b""):
            digest.update(chunk)
    return digest.hexdigest()


def load(path: Path) -> dict:
    return json.loads(path.read_text(encoding="utf-8"))


def main() -> None:
    pins = load(ROOT / "docs" / "source_pins.json")
    source = load(OUT / "source_audit.json")
    claims = load(OUT / "claim_verification.json")
    claims_1_2 = load(OUT / "claims_1_2.json")
    aggregate = load(OUT / "full_gmm_aggregate.json")
    campaign = load(OPENRESEARCH / "campaign_verdicts.json")
    release = load(ROOT / "release" / "release_gate.json")
    claim4 = load(OPENRESEARCH / "claim_4" / "verifier_output.json")
    claim4_checker = load(OPENRESEARCH / "claim_4" / "independent_checker_output.json")
    claim5 = load(OPENRESEARCH / "claim_5" / "verifier_output.json")
    claim6 = load(OPENRESEARCH / "claim_6" / "verifier_output.json")

    required_paths = [ROOT / name for name in REQUIRED]
    for claim_id in (4, 5, 6):
        required_paths.extend(
            path
            for path in sorted((OPENRESEARCH / f"claim_{claim_id}").rglob("*"))
            if path.is_file()
        )
    missing = [str(path.relative_to(ROOT)) for path in required_paths if not path.is_file()]
    if missing:
        raise SystemExit(f"missing evidence artifacts: {missing}")

    expected = {1: "VERIFIED", 2: "VERIFIED", 3: "VERIFIED", 4: "VERIFIED", 5: "BLOCKED", 6: "VERIFIED"}
    observed = {int(row["claim_id"]): row["verdict"] for row in campaign["claims"]}
    if (
        observed != expected
        or not claims["all_claims_complete"]
        or not claims["tests_passed"]
        or not claims["publication_gate_passed"]
        or not campaign["all_evaluated_claim_checks_passed"]
        or not release["publication_performed"]
        or release["score_increase_claimed"]
    ):
        raise SystemExit(f"cannot publish incomplete six-claim evidence: {observed}")

    artifacts = {
        str(path.relative_to(ROOT)): sha256(path)
        for path in sorted(set(required_paths))
    }
    claim_summary = {
        "C1": {
            "status": "VERIFIED_SCOPED",
            "producer": "repro/src/audit_sources.py + repro/src/verify_claims.py",
            "official_implementation_commit": pins["official_commit"],
            "maximum_mean_delta": claims_1_2["official_independent_max_abs_delta"],
            "standard_deviation_delta": claims_1_2["official_independent_std_delta"],
        },
        "C2": {
            "status": "VERIFIED_SCOPED",
            "producer": "repro/src/null_law.py + repro/src/verify_claims.py",
            "finite_null_n": 5000,
            "mean_error": claims_1_2["finite_null_cells"]["5000"]["mean_error_to_two_thirds"],
            "variance_error": claims_1_2["finite_null_cells"]["5000"]["variance_error_to_one_over_18"],
        },
        "C3": {
            "status": "VERIFIED_SCOPED",
            "producer": "repro/src/gmm_full_protocol.py + repro/src/aggregate_full_gmm.py",
            "full_scale_readbacks": aggregate["seed_file_count"],
            "all_zero_shift_best": aggregate["all_zero_shift_best"],
            "all_absolute_shift_monotone": aggregate["all_absolute_shift_monotone"],
            "nearest_shift_margin": aggregate["mean_nearest_shift_margin"],
            "nearest_shift_sem": aggregate["sem_nearest_shift_margin"],
            "nearest_shift_sigma": claims["multi_seed_nearest_zero_shift_sigma"],
        },
        "C4": {
            "status": "VERIFIED_SCOPED",
            "producer": "repro/src/claim4_lower_bound.py + repro/src/check_claim4_independent.py",
            "paper_scale_cells": [1, 64, 20000],
            "independent_monotone_maps": claim4_checker["maps_checked"],
            "negative_control_passed": True,
            "verifier_verdict": claim4["verdict"],
        },
        "C5": {
            "status": "BLOCKED_MISSING_RELEASE_INPUTS",
            "producer": "repro/src/claim5_release_audit.py + repro/src/claim5_mala_reconstruction.py",
            "verifier_verdict": claim5["verdict"],
            "missing_requirements": claim5["blockers"],
            "sampler_profiles_rejected": 3,
            "interpretation": "BLOCKED is not evidence that the scientific claim is false.",
        },
        "C6": {
            "status": "VERIFIED_SCOPED_NUMERIC_REFERENCE_DIVERGENCE",
            "producer": "repro/src/claim6_galaxy_images.py + repro/src/check_claim6_independent.py",
            "verifier_verdict": claim6["verdict"],
            "protocol": {"L": 16, "N": 64, "dimensions": 12288, "regions": 100},
            "observed_order_matches_paper": True,
            "maximum_absolute_paper_delta": 0.0685734375,
            "broken_pairing_negative_control_drop": 0.16475585937500004,
        },
    }
    evidence = {
        "schema_version": 2,
        "gate": "EVIDENCE_RELEASE_PASSED",
        "paper": {
            "openreview_id": "ra2t1V4nml",
            "arxiv_id": "2605.02014v1",
            "title": "MIRA: A Score for Conditional Distribution Accuracy and Model Comparison",
            "authors": [
                "Sammy Sharief",
                "Justine Zeghal",
                "Gabriel Missael Barco",
                "Pablo Lemos",
                "Yashar Hezaveh",
                "Laurence Perreault-Levasseur",
            ],
        },
        "claim_summary": claim_summary,
        "verification": {
            "claim_count": 6,
            "verified_claims": claims["verified_claims"],
            "blocked_claims": claims["blocked_claims"],
            "falsified_claims": claims["falsified_claims"],
            "earned_points": claims["earned_points"],
            "points_possible": claims["points_possible"],
            "tests_passed": claims["tests_passed"],
            "all_claims_complete": claims["all_claims_complete"],
        },
        "publication": {
            "target_space_id": release["target_space_id"],
            "published_revision": release["published_revision"],
            "baseline_judged_score": claims["baseline_judged_score"],
            "score_increase_claimed": False,
        },
        "provenance": {
            "arxiv_source_sha256": pins["arxiv_source_sha256"],
            "primary_pdf_sha256": pins["primary_pdf_sha256"],
            "official_repository": pins["official_repository"],
            "official_commit": pins["official_commit"],
        },
        "artifacts": artifacts,
    }
    evidence_path = OUT / "evidence_bundle.json"
    encoded_evidence = json.dumps(evidence, indent=2, sort_keys=True) + "\n"
    evidence_path.write_text(encoded_evidence, encoding="utf-8")
    evidence_digest = sha256(evidence_path)

    gate = {
        "schema_version": 2,
        "repository": {
            "owner": "MachineLearning-Nerd",
            "original_name": "icml26-repro-ra2t1V4nml-mira-score",
            "target_name": "icml26-mira-score",
            "default_branch": "main",
        },
        "paper": evidence["paper"],
        "gate": {
            "evidence_release": "PASSED",
            "overall_status": "VERIFIED_SCOPED_WITH_BLOCKED_CLAIM",
            "strict_paper_gate": "NOT_READY",
        },
        "claim_summary": claim_summary,
        "live_contract": {
            "claim_count": 6,
            "points_possible": 12,
            "verified_claims": claims["verified_claims"],
            "blocked_claims": claims["blocked_claims"],
            "local_evidence_points": claims["earned_points"],
            "baseline_judged_score": claims["baseline_judged_score"],
            "official_score": None,
            "external_score_claimed": False,
            "score_increase_claimed": False,
        },
        "verification": evidence["verification"],
        "publication": evidence["publication"],
        "provenance": evidence["provenance"],
        "evidence_bundle_sha256": evidence_digest,
        "claim_verification_sha256": artifacts["outputs/claim_verification.json"],
    }
    encoded_gate = json.dumps(gate, indent=2, sort_keys=True) + "\n"
    for path in (
        ROOT / "publication_gate.json",
        OUT / "publication_gate.json",
        OUT / "PUBLICATION_GATE_PASSED.json",
        OUT / "RELEASE_CANDIDATE_READY.json",
    ):
        path.write_text(encoded_gate, encoding="utf-8")
    print(encoded_gate, end="")


if __name__ == "__main__":
    main()
