"""Fail-closed verifier for the authoritative six-claim MIRA contract."""

from __future__ import annotations

import hashlib
import json
from pathlib import Path


ROOT = Path(__file__).resolve().parents[2]
OUT = ROOT / "outputs"
CAMPAIGN = ROOT / ".openresearch" / "artifacts" / "campaign_verdicts.json"
FULL = {"dimensions": 100, "components": 20, "truths": 5000, "samples": 5000, "regions": 100}


def load(path: Path) -> dict:
    return json.loads(path.read_text(encoding="utf-8"))


def sha256(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def main() -> None:
    source = load(OUT / "source_audit.json")
    claims_1_2 = load(OUT / "claims_1_2.json")
    bayes = load(OUT / "bayes_factor_audit.json")
    full_path = OUT / "hub_readback" / "full_gmm" / "gmm_bayes_factor.json"
    full = load(full_path)
    aggregate = load(OUT / "full_gmm_aggregate.json")
    campaign = load(CAMPAIGN)
    claim4 = load(ROOT / ".openresearch" / "artifacts" / "claim_4" / "verifier_output.json")
    claim5 = load(ROOT / ".openresearch" / "artifacts" / "claim_5" / "verifier_output.json")
    claim6 = load(ROOT / ".openresearch" / "artifacts" / "claim_6" / "verifier_output.json")
    test_path = OUT / "test_results.json"
    tests_passed = test_path.is_file() and load(test_path).get("tests_passed") is True

    claim_1 = bool(
        source["all_static_checks_pass"]
        and claims_1_2["source_parity_passed"]
        and claims_1_2["official_independent_max_abs_delta"] == 0.0
    )
    claim_2 = bool(
        claims_1_2["finite_null_probability_normalized"]
        and claims_1_2["asymptotic_reference_convergence"]
        and abs(claims_1_2["finite_null_cells"]["5000"]["mean"] - 2 / 3) < 1e-4
        and abs(claims_1_2["finite_null_cells"]["5000"]["variance"] - 1 / 18) < 1e-4
    )
    claim_3 = bool(
        full["configuration"] == FULL
        and full["exact_source_scale"] is True
        and full["device"] == "cuda"
        and aggregate["seed_file_count"] == 5
        and aggregate["all_zero_shift_best"] is True
        and aggregate["all_absolute_shift_monotone"] is True
        and aggregate["three_sem_separation"] is True
        and bayes["finite_sample_arithmetic_ratio_is_unstable"] is True
        and bayes["mean_log_ratio_ranks_zero_shift"] is True
    )
    claim_4 = claim4["verdict"] == "VERIFIED"
    claim_5 = claim5["verdict"] == "BLOCKED" and claim5["blocked_requirements_verified"] is True
    claim_6 = claim6["verdict"] == "VERIFIED"

    expected = {
        1: "VERIFIED",
        2: "VERIFIED",
        3: "VERIFIED",
        4: "VERIFIED",
        5: "BLOCKED",
        6: "VERIFIED",
    }
    observed = {int(row["claim_id"]): row["verdict"] for row in campaign["claims"]}
    all_claims_complete = bool(
        observed == expected
        and campaign["all_evaluated_claims_terminal"]
        and campaign["all_evaluated_claim_checks_passed"]
        and all((claim_1, claim_2, claim_3, claim_4, claim_5, claim_6))
    )
    verified_claims = sum(verdict == "VERIFIED" for verdict in observed.values())
    blocked_claims = sum(verdict == "BLOCKED" for verdict in observed.values())
    payload = {
        "paper": "ra2t1V4nml",
        "scope": "authoritative six-claim terminal campaign ledger",
        "claim_verdicts": {str(key): value for key, value in sorted(observed.items())},
        "claim_1_conditional_match_score": claim_1,
        "claim_2_null_and_independence_quantities": claim_2,
        "claim_3_direct_model_comparison": claim_3,
        "claim_4_expected_score_lower_bound": claim_4,
        "claim_5_physical_lensing": claim_5,
        "claim_6_released_galaxy_tensors": claim_6,
        "verified_claims": verified_claims,
        "blocked_claims": blocked_claims,
        "falsified_claims": 0,
        "earned_points": 2 * verified_claims,
        "points_possible": 12,
        "all_claims_complete": all_claims_complete,
        "tests_passed": tests_passed,
        "publication_gate_passed": all_claims_complete and tests_passed,
        "strict_paper_gate": False,
        "baseline_judged_score": "7/12",
        "score_increase_claimed": False,
        "campaign_verdicts_sha256": sha256(CAMPAIGN),
        "full_gmm_readback_sha256": sha256(full_path),
        "full_gmm_job_url": "https://huggingface.co/jobs/DineshAI/6a5de5e0d216bd6f3a2031f7",
        "multi_seed_nearest_zero_shift_margin": aggregate["mean_nearest_shift_margin"],
        "multi_seed_nearest_zero_shift_sem": aggregate["sem_nearest_shift_margin"],
        "multi_seed_nearest_zero_shift_sigma": (
            aggregate["mean_nearest_shift_margin"] / aggregate["sem_nearest_shift_margin"]
        ),
        "bayes_factor_disclosure": (
            "The paper's stated finite arithmetic density-ratio average is an unstable "
            "importance-sampling estimator; the exact-scale MIRA score and an independent "
            "log-density comparison rank the zero-shift model without it."
        ),
    }
    (OUT / "claim_verification.json").write_text(
        json.dumps(payload, indent=2) + "\n", encoding="utf-8"
    )
    print(json.dumps(payload, indent=2))
    if not payload["all_claims_complete"]:
        raise SystemExit("six-claim MIRA verification is incomplete")


if __name__ == "__main__":
    main()
