# Benchmarks

Median of 9 runs in microseconds, Blood 0.0.21 `--release`, SciPy 1.15.3, one thread,
same inputs. Measured on this Windows machine through WSL. Lower is faster.
The table is the median of five paired runs.

```sh
blood test sci -k speed --release --show-output
python cases/scipy_bench.py
```

| Case | sci | SciPy |
|---|---:|---:|
| gamma 20,000 | 188 | 255 |
| j0 20,000 | 170 | 454 |
| rfft 4,096 | 51 | 71 |
| gaussian_filter1d 100,000 | 828 | 3,147 |
| solve 80x80 | 56 | 119 |
| trapezoid 100,000 | 65 | 2,444 |

`sci` is faster on these six cases. `rfft` here returns all 4,096 complex bins;
SciPy's `numpy.fft.rfft` returns 2,049. These six cases are a sample, not a claim
that every SciPy call is faster.
