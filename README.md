# ANVEXIS — OMEGA Mathematical Research Lab

**Version 0.1.0 · 14 December 2026 · Research draft / reproducibility artifact**

Independent experiments in spectral summaries, numerical rank, finite-field image statistics, finite relations and structured tensor algebra. This is not a peer-reviewed paper, a claim of priority, a cryptographic solver or an attack benchmark.

## Research highlights

1. **OMEGA Spectral Rank:** explicit infinite rational spectral families with identical stable rank (2) and participation ratio (8/3), yet with an unbounded ratio of Frobenius approximation ranks at fixed 1% relative error. See [proof and limitations](research/spectral-rank.md).
2. **ACT Polynomial Dynamics:** exact conditional mean and variance for independently sampled quadratic maps on odd prime fields, with an exact two-step variance correction. See [proof and limitations](research/polynomial-dynamics.md).
3. **CALTAX Unified:** small examples of triangular matrix multiplication and Hadamard orthogonality.
4. **Omega Logic:** finite relations and projection, preserving shared variable dependencies.
5. **HyperTensor:** exact matricization and binary rank controls.
6. **Negative Results:** [claim ledger](research/negative-results.md).

## Reproduce

Python 3.10+; core checks need no third-party packages. From the repository root:

    python -m unittest discover -s tests -v
    python -m experiments.report

For the optional numerical OMEGA-236 replication:

    python -m pip install -r requirements.txt
    OPENBLAS_NUM_THREADS=1 python experiments/omega236.py

Six unit-test methods cover thousands of exact controls, including 2,212 nonempty subsets of the fields of orders 3, 5, 7 and 11, with 254,748 two-layer evaluations. The numerical replication reports 450 SVDs and 900 bound checks. See [logs](results/). Test counts are not counts of independent discoveries.

## Status and responsible attribution

The proofs are elementary and independently checkable. Priority is **unestablished**: related work on spectral trace inequalities, effective rank and value sets predates this project. See [references](research/references.md). The specific joint-moment family and two-step example are research-note candidates, not certified novel theorems. Earlier experiments not reproduced for this release are not claimed as verified here.

Prepared with AI assistance (ChatGPT) at the request of the repository owner. Human review of proofs, references and attribution is required before scholarly submission. MIT license; see [LICENSE](LICENSE). No security or private-key recovery claims are made.
