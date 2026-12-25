# sci

SciPy-style scientific math for Blood: special functions, optimization, integration,
interpolation, FFT and signal processing, statistics, sparse solvers, spatial queries,
linear algebra helpers, constants and clustering.

Depends on `arr`.

This is an unofficial port. It covers a working subset of SciPy, not the whole library.
`cases/coverage.py` counts public SciPy names that have a counterpart here: 506 of 1,561
in the modules it inspects. Options and extra methods can still be missing.

```sh
blood check sci
blood test sci
python cases/coverage.py
python cases/scipy_bench.py
blood test sci -k speed --release --show-output
```

Recorded answers live in `cases/scipy_cases.txt`. See `CORRECTNESS.md` and `BENCHMARKS.md`.
