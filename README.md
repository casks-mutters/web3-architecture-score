# web3-architecture-score

A compact evaluation tool for comparing different Web3 architectural paradigms.  
It models characteristics inspired by **Aztec (zk privacy)**, **Zama (FHE compute)**, and **soundness-focused research teams**.

This repository contains exactly two files:
- `app.py`
- `README.md`


## Purpose

This tool provides a simple way to estimate how different privacy-oriented and soundness-oriented Web3 systems behave under load.  
It computes a unified **architecture score** based on:

- privacy strength  
- soundness assurance  
- throughput sensitivity  
- cryptography overhead  

The model is purely illustrative for research, testing, and design exploration.


## Models

Three conceptual models are included:

**aztec**  
Zero-knowledge privacy model with encrypted state and selective disclosure.

**zama**  
Fully homomorphic encryption model supporting encrypted compute with heavier ciphertexts.

**soundness**  
Formal verification-first design discipline with extremely strong correctness guarantees.


## Installation

Requires Python 3.8 or newer.

Steps:

1. Create a new GitHub repository.
2. Add `app.py` and `README.md` to the root folder.
3. Install required libraries:



## What the tool computes

- **privacyStrength**  
  Based on anonymity score and architectural overhead.

- **assuranceStrength**  
  Based on soundness and cryptographic complexity.

- **throughputPenalty**  
  Decreases as transaction volume grows.

- **finalScore**  
  Weighted aggregate of the above components.


## Notes

- This is not a real-world economic or security model.
- The numbers are symbolic and meant for conceptual exploration.
- The script is intentionally simple so it can be forked and extended.
- Useful for early-stage protocol design, modeling workshops, and architecture comparisons.

