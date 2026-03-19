# Hybrid Digit-Product Iteration

Companion code for the paper *"A Novel Hybrid Digit-Product Iteration Revealing Universal Two-Destiny Convergence Over the Integers"* (March 2026).

## The Operation
```
n₀ = n → n₁ = n² → [if ≤9: square; if >9: digit-product] → repeat
```
**Result:** Every integer converges to **Z={0}** or **C={8,24,64}**.

## Run Verification
```bash
python Digit test.py [LIMIT]  # use 1000000000 for a billion.
```

## Status
✅ Proven for all \|n\| ≤ 10⁹ (zero counterexamples)  
✅ See `Digit_Iteration_Proof.pdf` for full mathematical proof

## Contact
Geabral Ashena Mulugeta • gabrielmulugeta1@gmail.com
