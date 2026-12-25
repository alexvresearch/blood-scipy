# What has been checked

This code is tested, not formally proven.

`blood test sci` runs the unit tests and replays `cases/scipy_cases.txt`.

That file holds 2,430 recorded cases:

- 1,226 answers from SciPy 1.18.1, covering the original 69 operations.
- 814 further answers from SciPy 1.15.3, covering the functions added later.
- 390 further answers from SciPy 1.15.3 for the functions added in this pass.

All 2,430 cases match, within the tolerance written on each line. Linear programs are
checked by feasibility and by the optimal objective, not by a unique vertex. LU cases
check reconstruction of the original matrix.

To rebuild the extra cases:

```sh
python cases/scipy_reference.py > cases/scipy_cases_new.txt
```

Name coverage is 506 of 1,561 public names in the SciPy modules listed by
`cases/coverage.py`. Missing areas still include most of `special`, `stats`
distributions, `signal`, `sparse.linalg`, `interpolate` classes, `optimize`,
`cluster.hierarchy`, and the rest of `linalg`.

Some answers are close rather than identical:

- `y0`, `y1`, `k0`, `k1`, `j0` and `j1` use rational approximations, about 1e-6.
- `dawsn` uses a power series up to 6 and an asymptotic series after that.
- `ks_2samp`, `wilcoxon`, `kruskal` and `jarque_bera` use asymptotic p-values.
- `periodogram` removes the mean first, matching SciPy's default detrend.
- `linkage_single` follows Euclidean single linkage; cluster labels can be ordered
  differently from SciPy when distances tie.
- `linprog` is a two-phase simplex solver for moderate problems. SciPy's default
  HiGHS solver is a different algorithm.
- `binary_opening` uses a square structure, matching the recorded cases. SciPy's
  default binary opening uses a cross.
- `kstest` records the Kolmogorov statistic. The p-value uses `kolmogorov`.
- `variation` uses `ddof=0`, matching NumPy's default coefficient of variation.
