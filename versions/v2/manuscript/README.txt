Iterated Beatty maps
Haobo Ma and Wenlin Zhang. CC BY 4.0.

Build with Tectonic 0.17.0 using "tectonic note.tex", or run
"pdflatex note.tex" twice. All references are in the TeX source.

The link in the verification paragraph and metadata.json points to the
Lean declaration IteratedBeattyRangeRefutation.result. It negates the
universal equivalence using the fixed point at depth three. Persistence,
the mixed range criterion and the sharp depth bounds have written proofs.

Run "python3 verify.py" with Python 3.8 or later. Compare standard output
with verify.txt. Each tuple is ordered from outermost to innermost map.
For every word of length 1 through 4 on sqrt(2), sqrt(3), sqrt(5),
sqrt(6), sqrt(7), the program compares the corrected and uncorrected
criteria with forward enumeration through 512. A separate constant
series runs through depth 8 and includes the shorter constant words again.

The forward map for sqrt(d) is isqrt(d*k*k). All these maps are strictly
increasing and never decrease a positive integer, so enumeration from
1 to 512 with truncation after each step is complete for these targets.
For a prefix with product sqrt(D), the quotient floor is isqrt(x*x//D).
All moduli exceed 4/3, so B_i is less than the sum of (3/4)^j over
positive j, namely 3. Thus trying 1, 2, 3 covers every possible correction.
Squared integer comparisons check each strict inequality. Strict increase
allows at most one candidate per step. The uncorrected test succeeds
exactly when this chain exists and all corrections are 1.
