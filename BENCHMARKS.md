# Benchmarks

Median of 9 runs in microseconds, Blood 0.0.21 `--release`, SciPy 1.15.3, one thread,
same inputs. Measured on this Windows machine through WSL. Lower is faster.

```sh
blood test sci -k speed --release --show-output
python cases/scipy_bench.py
```

| Case | sci | SciPy |
|---|---:|---:|
| gamma 20,000 | 617 | 505 |
| j0 20,000 | 184 | 742 |
| rfft 4,096 | 61 | 130 |
| gaussian_filter1d 100,000 | 945 | 5,983 |
| solve 80x80 | 116 | 235 |
| trapezoid 100,000 | 67 | 4,590 |

`sci` is faster on these `j0`, FFT, Gaussian filter, dense solve and trapezoid cases,
and slower on the `gamma` case. `rfft` here returns all 4,096 complex bins; SciPy's
`numpy.fft.rfft` returns 2,049. These six cases are a sample, not a claim that every
SciPy call is faster.
