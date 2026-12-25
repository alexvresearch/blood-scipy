"""Times the same cases as bench.blood with SciPy / NumPy, one thread."""
import os
import time

os.environ.setdefault("OMP_NUM_THREADS", "1")
os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")
os.environ.setdefault("MKL_NUM_THREADS", "1")

import numpy as np
from scipy import fft, integrate, linalg, ndimage, special

def median_us(fn, reps=9):
    times = []
    check = None
    for _ in range(reps):
        t0 = time.perf_counter_ns()
        check = fn()
        times.append(time.perf_counter_ns() - t0)
    times.sort()
    return times[0] / 1000.0, times[len(times) // 2] / 1000.0, float(np.real(check))

xs = 0.4 + 0.001 * np.arange(20000)
print("case\tbest_us\tmedian_us\tcheck")
for name, fn in [
    ("gamma 20000", lambda: float(np.sum(special.gamma(xs)))),
    ("j0 20000", lambda: float(np.sum(special.j0(xs)))),
    ("rfft 4096", lambda: float(np.fft.rfft(np.sin(0.01 * np.arange(4096)))[3].real)),
    ("gaussian_filter1d 100000", lambda: float(ndimage.gaussian_filter1d(np.cos(0.001 * np.arange(100000)), 2.0)[50])),
    ("solve 80x80", lambda: float(linalg.solve(0.01 * np.ones((80, 80)) + 3.99 * np.eye(80), np.ones(80))[0])),
    ("trapezoid 100000", lambda: float(integrate.trapezoid(np.arange(100000) ** 2, np.arange(100000)))),
]:
    best, med, check = median_us(fn)
    print(f"{name}\t{best:.0f}\t{med:.0f}\t{check}")
