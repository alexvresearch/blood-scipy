# Benchmarks

Median of 9 runs in microseconds, Blood 0.0.21 `--release`, SciPy 1.15.3, one thread,
same inputs. Measured on this Windows machine through WSL. Lower is faster.
The table is the median of three paired runs.

```sh
blood test sci -k speed --release --show-output
python cases/scipy_bench.py
```

| Case | sci | SciPy |
|---|---:|---:|
| gamma 20,000 | 180 | 218 |
| j0 20,000 | 166 | 403 |
| rfft 4,096 | 62 | 59 |
| gaussian_filter1d 100,000 | 772 | 2,981 |
| solve 80x80 | 107 | 124 |
| trapezoid 100,000 | 65 | 2,276 |

`sci` is faster on these `gamma`, `j0`, Gaussian filter, dense solve and trapezoid cases.
The `rfft` case is close to SciPy and was slower on one of the three paired runs.
`rfft` here returns all 4,096 complex bins; SciPy's `numpy.fft.rfft` returns 2,049.
These six cases are a sample, not a claim that every SciPy call is faster.
