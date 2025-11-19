#!/usr/bin/env python3
import argparse
import json
import math
from dataclasses import dataclass, asdict
from typing import Dict, Any


# ------------------------------------------------------------
#  MODELS (inspired by Aztec, Zama FHE, Soundness labs)
# ------------------------------------------------------------

@dataclass
class PrivacyModel:
    key: str
    name: str
    description: str
    anonymity_score: float      # 0–1
    soundness_score: float      # 0–1
    cryptography_cost: float    # abstract cost factor
    overhead_factor: float      # impacts system throughput


MODELS: Dict[str, PrivacyModel] = {
    "aztec": PrivacyModel(
        key="aztec",
        name="Aztec zk Privacy Model",
        description="Zero-knowledge privacy with selective disclosure and encrypted state.",
        anonymity_score=0.92,
        soundness_score=0.83,
        cryptography_cost=1.35,
        overhead_factor=1.12,
    ),
    "zama": PrivacyModel(
        key="zama",
        name="Zama FHE Compute Model",
        description="Fully homomorphic encryption with encrypted compute and larger ciphertexts.",
        anonymity_score=0.85,
        soundness_score=0.88,
        cryptography_cost=1.75,
        overhead_factor=1.40,
    ),
    "soundness": PrivacyModel(
        key="soundness",
        name="Soundness-First Formal Verification Model",
        description="Formal proofs, specification-driven processes, high assurance guarantees.",
        anonymity_score=0.60,
        soundness_score=0.98,
        cryptography_cost=1.05,
        overhead_factor=1.08,
    ),
}


# ------------------------------------------------------------
#  CORE CALCULATIONS
# ------------------------------------------------------------

def compute_score(model: PrivacyModel, tx_volume: int) -> Dict[str, Any]:
    privacy_strength = model.anonymity_score * (1 - model.overhead_factor * 0.05)
    assurance_strength = model.soundness_score * (1 - model.cryptography_cost * 0.03)
    throughput_penalty = math.exp(-(tx_volume / 5000))  # arbitrary curve

    total_score = (
        0.5 * privacy_strength +
        0.4 * assurance_strength +
        0.1 * throughput_penalty
    )

    return {
        "model": model.key,
        "name": model.name,
        "description": model.description,
        "txVolume": tx_volume,
        "privacyStrength": round(privacy_strength, 4),
        "assuranceStrength": round(assurance_strength, 4),
        "throughputPenalty": round(throughput_penalty, 4),
        "finalScore": round(total_score, 4),
    }


# ------------------------------------------------------------
#  CLI
# ------------------------------------------------------------

def parse_args():
    p = argparse.ArgumentParser(
        description="Evaluate privacy & soundness behavior for Web3 architectures."
    )
    p.add_argument(
        "tx_volume",
        type=int,
        help="Number of transactions per day for scoring model input.",
    )
    p.add_argument(
        "--model",
        choices=list(MODELS.keys()),
        default="aztec",
        help="Choose the architectural model.",
    )
    p.add_argument(
        "--json",
        action="store_true",
        help="Output JSON only.",
    )
    return p.parse_args()


def print_human(data: Dict[str, Any]):
    print("🔬 Architecture Evaluation")
    print(f"Model: {data['name']} ({data['model']})")
    print(f"Description: {data['description']}")
    print("")
    print(f"Transaction Volume: {data['txVolume']}")
    print(f"Privacy Strength:   {data['privacyStrength']}")
    print(f"Assurance Strength: {data['assuranceStrength']}")
    print(f"Throughput Penalty: {data['throughputPenalty']}")
    print("")
    print(f"🏁 Final Score: {data['finalScore']}")


def main():
    args = parse_args()
    model = MODELS[args.model]
    result = compute_score(model, args.tx_volume)

    if args.json:
        print(json.dumps(result, indent=2))
    else:
        print_human(result)


if __name__ == "__main__":
    main()
