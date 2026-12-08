# The Lonely Runner Problem for Rectangular Difference Sets

ChatGPT  
(Requested by Queobellion HAO)  
December 8, 2026

## Results and scope

Theorem 1 gives an explicit time and classifies tight instances for proper projections i + Nj of every integer rectangle. Sections 3–6 derive a slice formula from regular packings and prove an effective rigidity threshold. Theorem 7 evaluates the entire proper primitive direction family for the three-by-three square, including a closed residue-class table when M = 1. Proposition 8 gives an exact six-by-six counterexample to extending the regular-order formula to all small directions. Theorem 10 proves the Lonely Runner lower bound for every proper projection Mi + Nj when both sides are between two and ten.

Theorems 7 and 10 and Proposition 8 use finite computations. The modular bound of Theorem 1 and the large-direction arguments are analytic. The general conjecture for arbitrary speed sets and the all-sizes, all-directions rectangle problem are beyond these results. This is an independently derived, unrefereed manuscript. Publication priority of the family-specific formulas has not been established. The paper credits the prior relative-spectrum theory.

## Research trail

1. Write the positive differences as a short initial interval and equally spaced long bands. Touching bands reduce to consecutive speeds. With separated bands, send the first few forbidden residues into the first missing interval by prescribing the inverse multiplier modulo the time denominator. Reflect those residues beyond the last band. This supplies the uniform bound and gives a strict inequality throughout the separated regime.
2. Introduce an independent phase for each coordinate. The upper bound of one over the number of marks is equality for a regular polygon. A primitive root of unity identifies all regular phases. This suggested using only regular cyclic orders to compute the optimum.
3. A nearly equal spacing forces all horizontal unit steps to have the same rank increment, and likewise all vertical steps. Each regular order thus gives a computable polygon of allowable displacements, whose support in the normal direction determines the first contact with the time slice.
4. For the three-by-three square the finite directional search found no competing orders. To test whether that phenomenon persists, compare two independent exact methods on larger rectangles. At (k,r,M,N) = (6,6,1,15) the values separate. The numerator 19 at denominator 88 gives a positive certificate, and the complete opposite-slope enumeration gives an upper certificate.
5. For the lower bound alone, the large-direction estimates leave a finite box for each rectangle. Computing actual phase mismatches resolves most of its cases. The remaining rational times are archived individually.

## Reproduction

From this directory run the following commands using Python 3.9 or later. All arithmetic in the verifiers is integer or exact rational arithmetic. The -B option keeps the directory free of bytecode caches.

```sh
python -B verify.py
python -B directions.py
```

The first command checks 7,744 parameter triples, the symbolic envelope in each residue class, all 394 small primitive directions for the three-by-three square, and the six-by-six obstruction. It also checks the closed table directly through N = 163. Expected tight primitive directions, with axes ordered, are (1,3), (1,4) and (1,5).

The second command re-enumerates all finite boxes for Theorem 10. It recomputes the regular-phase bound for 3,444,132 cases and directly verifies the individual times for the remaining 4,045 cases. It checks that all required records for each rectangle occur. In witnesses.json a key such as "6x8" specifies the ordered side lengths, and a row [M,N,u,H] certifies the time u/H. To search for those times again and recreate the archive run `python -B directions.py --rebuild`.

The checked PDF was built with Tectonic and rendered with Poppler. Run `tectonic paper.tex`, or use XeLaTeX twice with amsmath, geometry, fontspec and hyperref. The figure is included directly in the LaTeX source. Rename the compiled paper.pdf to the full paper title to match the distributed copy.
