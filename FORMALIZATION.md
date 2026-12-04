# Lean formalization status

This distribution contains selected, locally checked components. Lean and Mathlib are both pinned to **4.19.0**. The [kernel log](lean/kernel-check.txt) identifies the toolchain and prints the dependency axioms for the declarations checked by each file.

| Source | Verified scope | Mathematical steps outside that scope |
| --- | --- | --- |
| [BandArithmetic.lean](lean/BandArithmetic.lean), [SmallDerivative.lean](lean/SmallDerivative.lean), [Structural.lean](lean/Structural.lean) | Arithmetic gap inequalities, a small-derivative rational function lemma, reversed products and quotients, error and derivative-numerator identities, factor-count inversion. | The complete continuous bound, linear root deficit, and half-diagonal extension proofs. |
| [SimpleRootParity.lean](lean/SimpleRootParity.lean), [StageTen.lean](lean/StageTen.lean) | Finite involution and fixed-point parity, modular evaluation components, sparse elimination and associated inequalities. | The number-field lift of Frobenius at bad primes, affine exclusion as a complete theorem. |
| [CurveAlgebra.lean](lean/CurveAlgebra.lean), [StageEleven.lean](lean/StageEleven.lean) | Inversion identity, impossibility of a positive halving cycle, algebraic norm numerator, mod-eight arithmetic, the two projection discriminants, and related algebra. | Discriminant perturbation proof, local splitting-field descent, multihomogeneous Bézout and the arithmetic application of the chain count. |
| [StageTwelve.lean](lean/StageTwelve.lean) | Parity of the order-two representative in a cyclic quotient of order divisible by four and a two-bit parity identity. | The projective group classification, Fermat case as a number-field theorem, Chebotarev, and the no-witness equivalence. |

The ordinary Lean dependencies in the recorded output include propext, Classical.choice and Quot.sound. The selected sources have no sorry, admit, native_decide, or newly declared axioms. The manuscript proofs stand independently of these components. Reproduce in the pinned Mathlib environment using [REPRODUCIBILITY.md](REPRODUCIBILITY.md). No platform proof or acceptance is claimed.
