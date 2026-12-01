# A spectral answer to Li and Ganesh's row-bound question for perfectly balanced Latin rectangles

**Authors:** Haobo Ma, Wenlin Zhang

We answer the row-bound question of Li and Ganesh (arXiv:2611.06003v1, Section 10, open problem (5)): a perfectly balanced k-by-n Latin rectangle has k ≥ n/2. The spectrum of the cuts in one row gives a stronger bound with leading coefficient 6/π² in place of 1/2, without the column condition. A separate column argument gives positive lower bounds on imbalance for the three eight-column sizes in their open problem (1).

- PDF: [frozen public file](paper.pdf)
- DOI: [https://doi.org/10.5281/zenodo.24637833](https://doi.org/10.5281/zenodo.24637833)
- Concept DOI: [https://doi.org/10.5281/zenodo.24637832](https://doi.org/10.5281/zenodo.24637832)
- License: CC-BY-4.0
- Version: 2
- Mathesis record: [li-ganesh-perfect-latin-dimension](https://mathesis-omega-research.apps.chrono-ai.fun/papers/li-ganesh-perfect-latin-dimension?version=2)

## How to cite

Haobo Ma, Wenlin Zhang (2026). A spectral answer to Li and Ganesh's row-bound question for perfectly balanced Latin rectangles. Mathesis, version 2. https://doi.org/10.5281/zenodo.24637833

## Statement progress

| Statement | Formalization status | Source | Verification basis |
|---|---|---|---|
| Theorem (s1) | preparing | [Lean source](https://github.com/the-omega-institute/trureturing/blob/074df09ddbbef1843ddb383577bfaa827f753e36/D5/S3/Combinatorics/Latin/PerfectBalanceDimension.lean#L245) | No public receipt |
| Proposition (s2) | preparing | [Lean source](https://github.com/the-omega-institute/trureturing/blob/074df09ddbbef1843ddb383577bfaa827f753e36/D5/S3/Combinatorics/Latin/PerfectBalanceDimension.lean#L245) | No public receipt |

## Prove a result from this paper

For a ready paper-owned target, read its statement, mathematical value and source in `lean/targets.json`, then the exact proposition in `lean/targets/TARGET_ID/Target.lean`. In GitHub's browser editor, edit `lean/proofs/TARGET_ID/Solution.lean` and optional helpers under `lean/proofs/TARGET_ID/Modules/`, then open one target per pull request. Read the **Mathesis paper proof** check on that revision. This route needs no local Rust or Lean build, NyxID API token or shared-request registration. See [CONTRIBUTING.md](CONTRIBUTING.md) for the proof declaration, optional local setup and other contribution routes.

Mathesis aggregates paper targets and existing shared requests in one task pool and leaderboard, preserving original proof evidence and existing credit eligibility. Original paper authors and proof contributors remain separate; `formalization/nodes.json` retains the projected statement evidence and attribution. If this repository has no ready paper-owned target, follow the target's linked action in the Mathesis task pool.
