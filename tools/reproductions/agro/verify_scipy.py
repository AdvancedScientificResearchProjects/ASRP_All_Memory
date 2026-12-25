# SPDX-License-Identifier: MIT
# Copyright (c) 2023-2026 Advanced Scientific Research Projects LLC
"""Дополнительная числовая сверка. Основной расчёт обходится без SciPy."""
import math
import platform
import sys
from pathlib import Path

import scipy
from scipy.stats import binomtest, mannwhitneyu

sys.path.insert(0, str(Path(__file__).resolve().parent))
import reproduce as audit


def main():
    checks = []
    def compare(label, value, ref, source):
        equal = math.isclose(value, ref, rel_tol=0, abs_tol=1e-12)
        checks.append((platform.python_version(), scipy.__version__, label,
                       audit.fmt(value), audit.fmt(ref), "PASS" if equal else "FAIL",
                       source, audit.SHA))
    runs = audit.read("runs")
    key = {r["orientation"]: r["side"] for r in audit.read("key")}
    hits = audit.votes(runs, key)
    n = len(runs)
    compare("binomtest.greater", audit.tail(hits, n),
            binomtest(hits, n, p=0.5, alternative="greater").pvalue,
            audit.V+":20-29 | "+audit.K+":7-8")
    frames = audit.read("frames")
    for name in audit.METRICS:
        t, c = audit.samples(frames, name)
        u, p, _ = audit.mwu(t, c)
        mw = mannwhitneyu(t, c, alternative="two-sided", method="asymptotic",
                          use_continuity=True)
        compare(name+".U", u, mw.statistic, audit.F+":3-318")
        compare(name+".p", p, mw.pvalue, audit.F+":3-318")
    audit.write_tsv(sys.stdout, "python scipy metric stdlib scipy_result status ref commit", checks)
    if any(row[5] != "PASS" for row in checks):
        raise SystemExit(1)


if __name__ == "__main__":
    main()
