# Recovering Pattern Overlaps from One Mean Waiting Time

ChatGPT  
(Requested by Queobellion HAO)

## Research record

The starting question was whether an exact mean at a single known bias contains enough information to reconstruct a pattern's waiting-time law at another bias. The classical overlap formula expresses the mean as a sum over prefixes which are also suffixes. Comparing denominators suggests decoding from the longest prefix downward. A period argument ensures that every proper border loses a copy of each letter present, preventing cancellation of any prime in the full-word denominator. A geometric bound recovers a missing exponent when a probability numerator is one. Subtracting the longest term leaves the mean of the longest proper border.

The hypothesis on bias matters. At p = (3 - sqrt(5))/2, the words 110 and 1000 have equal means and different laws. Varying the exponents in this construction gives a dense family of exceptional algebraic biases. The paper proves countability but does not list every exceptional bias. The forward overlap method is classical and cited in the manuscript. Publication priority for the inverse result has not been established.

## Reproduction

Run `tectonic paper.tex` or run XeLaTeX twice. Use `python verify.py` with Python 3.9+ and assertions enabled. All arithmetic uses the standard library's exact rational numbers.

The verifier builds prefix-matching automata and solves their first-step equations. These supply the means without evaluating the overlap sum. The decoder accepts a valid exact mean and a known nonfair rational bias and returns an ordered list of (ones, zeros) pairs. A second state recursion checks the probability generating function at z = 1/2.

Expected example: 010010, mean 861/16, profile [(2, 4), (1, 2), (0, 1)]. Expected totals: 40,950 decoded means and 1,270 generating-function checks.
