# A spectral answer to Li and Ganesh's row-bound question for perfectly balanced Latin rectangles

Build `note.tex` with `tectonic note.tex` (Tectonic 0.17.0), or run `pdflatex note.tex` twice. The bibliography is embedded in the source.

Theorem 1 proves the spectral row bound for arrays of permutations. Proposition 2 proves the missing-column bound and three finite-size imbalance inequalities for Latin rectangles. The Lean declaration `PerfectBalanceDimension.result` proves `I = 0` implies `n ≤ 2k` for positive Latin rectangles; the note links its pinned statement.

Run `python3 verify.py` for finite integer checks of the cut Gram inverse, cut energy, degree defects, and eight-column inequalities.

The note is licensed under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/).
