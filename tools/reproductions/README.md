# Checking the published numbers

Run `python3 -m unittest discover -s tests -p test_reproductions.py` from the repository root.
The tests rebuild the numeric tables offline. The optional SciPy checks are separate.

| Directory | Numerical input | Limit |
|---|---|---|
| [agro](agro/results.tsv) | Frame summaries and repeated judgements | Frames and repeated scores are not independent field trials |
| [yeast](yeast/results.tsv) | Numeric image score tables | Matching and weighting affect the contrasts. No rate was measured |
| [aggregate](aggregate/results.tsv) | Published aggregate receipts for plasma and UAP | Conditional arithmetic only. No individual records or raw images |
| [qtdsa](qtdsa/results.tsv) | Public inventory and design targets | No measured time series |

The unit of each row is a check. Several checks can refer to one observation.
`reproduces` means the stated operation matches within displayed precision.
`does_not` means the specified calculation differs. `depends_on_choice` flags
a sensitivity to assumptions. `no_data` means the required inputs are missing.
