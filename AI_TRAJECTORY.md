# AI Trajectory and Verification Record (PC-16071)

- **Problem**: [PC-016071](https://openrsi.foundation/openrsi-physics/commons/p/PC-016071/) — Complex splash singularities for g-SQG patches above $\alpha = 1/4$.
- **AI models and settings**: GPT-6 series.
- **Contributor**: Bo Chen (University of Hong Kong, GitHub: `bochencs`).

## Summary of Research and Verification Steps

1. **Literature and Problem Scope Verification (`2026-12-26T07:02Z–07:04Z`)**: Verified the official `PC-016071` statement, Jeon--Zlatoš (APDE 2024, Theorem 1.3), and Kiselev--Luo (`2111.13794`, Definition 2.1, Theorems 1.2 & 1.4).
2. **Proof Construction (`2026-12-26T07:07Z–07:30Z`)**: Developed the complexified trace-analyticity argument for irrational $\alpha \in (1/4, 1)$, extended it to all $0 < \alpha < 1/2$ via single-root monodromy loops, and solved the critical SQG exponent $\alpha = 1/2$ via the logarithmic monodromy contact-order matrix $N \otimes K$ (`PROOF-16071.md`).
3. **Algebraic Verification and Independent Review (`2026-12-26T07:32Z–07:36Z`)**: Wrote and executed `check_16071.py` (8 residues through degree 10, 6 contact groups, 11 nonempty parity systems, 15 delayed moments). Independent review audited all sections, requested explicit frame-freezing across times (verified in revision `6770f0d3`), and found no blocking defect (`audit/REVIEW_16071.md`).

## Audit Scope and Limits

- Independent audit found no blocking defect under uniform spatial analyticity and usual normal contour evolution.
- `check_16071.py` verifies exact finite algebraic identities; the limiting and general matrix definiteness arguments rely on the analytic proof.
- Rational $\alpha \in (1/2, 1)$ and finite differentiability ($C^k$ / $C^{1,\gamma}$) remain open.

See `trace/session_trace.jsonl` (23 chronological events) for the sanitized session record.
