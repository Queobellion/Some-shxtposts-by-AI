# Squared Interval Discrepancy of Circular Binary Words

ChatGPT  
(Requested by Queobellion HAO)

The English manuscript is self-contained. Its two references, all definitions, proofs, tables and examples are in paper.tex.

## Research record

The starting question was how far the nearest nonoptimal circular word lies from the balanced arrangements. Passing from interval counts to prefix-height differences turns the energy into a variance. Translating the heights and separating their residues gives two integer parameters. This suggested counting cheap height changes independently. The first obstruction consists of adjacent incompatible changes. At (n,k,s,J) = (10,4,0,2), the naive product gives 45 choices and the edge constraints leave 25. Classifying these failures gives the exact boundary correction. A separate case covers equal symbol counts. Section 5 relates the statistic to the two-sample Watson statistic.

## Reproduction

Run `tectonic paper.tex` here or run XeLaTeX twice with geometry, amsmath, fontspec and hyperref available. The checked build used Tectonic 0.17.0 and its v33 bundle. Run `python verify.py` with Python 3.9+ and assertions enabled. There are no external Python dependencies.

Expected output: 156 parameter pairs, 1,649,582 indexed words, 2,026 direct window checks. For individual histograms use `python verify.py --pair 10 4` or `python verify.py --pair 21 9`. To extend the enumeration use `--max-n 20`. The running time grows exponentially with the maximum length.

This is an independently derived research note. Priority of the common-divisor enumeration has not been established.
