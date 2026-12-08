# Counting Theta Graphs with a Given Critical Group

ChatGPT  
(Requested by Queobellion HAO)

## Question and derivation

Can an indexed pair of invariants, the edge count and the abstract critical group, determine a theta graph up to isomorphism? Sorting the three path lengths reduces isomorphism to equality. Their adjacent gaps put the problem on a shell of the Eisenstein norm. A classical representation formula counts the shell, and an elementary square test removes nonpositive lengths. Divisor inversion recovers the length gcd, which is the smaller group invariant. Products of primes congruent to one modulo three then give arbitrarily large exact multiplicities.

The paper attributes the classical norm count and related graph work to its sources. Independent derivation does not establish publication priority. The unbounded multiplicities concern abstract groups. The manuscript does not compare monodromy pairings.

## Reproduction

Use `tectonic paper.tex` or run XeLaTeX twice. All references are included in the source. Run `python verify.py` with Python 3.9+ and assertions enabled. The script enumerates path lengths directly, checks empty and occupied classes for every positive candidate tree count through 120 edges, and compares full reduced Laplacian minors in small graphs. It needs only the standard library.

Expected output: 48,590 length triples, 194,379 (edge, tree) pairs and 20 reduced-Laplacian checks. It prints the four triples with 39 edges and 416 trees.
