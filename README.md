# PC-16071: Exclusion of Complex Splashes by Analytic Contour Regularity for SQG and Generalized SQG

This repository provides a partial result (exclusion criterion for complex splash singularities under uniform spatial analyticity), independent review, and exact algebraic verification script for OpenPhysics Commons problem [PC-016071](https://openrsi.foundation/openrsi-physics/commons/p/PC-016071/).

## Main Result

Consider planar generalized SQG patches $\partial_t \theta + u \cdot \nabla \theta = 0$ with $u = \nabla^\perp (-\Delta)^{-1+\alpha} \theta$, $\beta = 2\alpha$, where $\theta$ is a finite weighted sum of indicators of bounded patches with nonzero real strengths of arbitrary signs and initially disjoint smooth simple closed boundaries (`modules/PROOF-16071.md`, Theorem).

**Theorem.** Let $T < \infty$ and suppose either:
- $0 < \alpha \le 1/2$ (including the SQG exponent $\alpha = 1/2$), or
- $1/2 < \alpha < 1$ with $\alpha$ irrational.

If the constant-speed contour parametrizations $X_\ell(s,t)$ satisfy uniform spatial analyticity $\|\partial_s^k X_\ell(\cdot, t)\|_\infty \le C k! R^{-k}$ ($k \ge 1$, $0 \le t < T$) for some $C, R > 0$ (with no restriction on the number of nearby arcs or folds, on contact orders, on univalence of complex extensions, or on time derivatives), then distinct contours remain a positive distance apart and all arc-chord ratios stay bounded on $[0, T)$. In particular, **no complex splash occurs**.

## Scope and Open Parts

- Rational exponents $\alpha \in (1/2, 1)$ remain open in this proof.
- Whether finite differentiability ($C^k$ or $C^{1,\gamma}$) suffices above $\alpha = 1/4$ remains open here.

## Repository Contents

- `paper.pdf` / `paper/main.pdf` / `paper/main.tex`: Unified manuscript uniting `PROOF-16071.md` and `REVIEW_16071.md`.
- `modules/PROOF-16071.md`: Full proof (complexified stream-function trace analyticity via two-constants inequality, distinctness of limiting analytic germs, fractional-power/logarithmic expansion, monodromy elimination for irrational $\beta$ and $\beta < 1$, and contact-order positivity matrix $N \otimes K$ for SQG $\beta = 1$).
- `audit/REVIEW_16071.md`: Independent review of all sections (including verification of the frame-freezing clarification across times).
- `scripts/check_16071.py`: Exact algebraic verification of 8 logarithmic residues through degree 10, a 6-group contact example, 11 nonempty parity systems, and 15 delayed moments.
- `trace/session_trace.jsonl` & `AI_TRAJECTORY.md`: Sanitized derivation, script execution, and independent audit trajectory.
- `CITATION.cff` & `SHA256SUMS`: Citation metadata and SHA-256 checksums.

## Reproduction

```bash
python3 -B scripts/check_16071.py
```

## License

Text and data are licensed under CC BY 4.0; code is licensed under Apache-2.0.
