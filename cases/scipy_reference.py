"""Records SciPy reference results for the sci checker.

Usage:
  python cases/scipy_reference.py > cases/scipy_cases_new.txt

The checked-in `scipy_cases.txt` starts with the 1,226 SciPy 1.18.1 cases and
then the extra cases this script writes. Extra cases were recorded from the
SciPy that is installed when the script is run.
"""
import numpy as np
from scipy import (
    cluster,
    constants,
    fft,
    integrate,
    interpolate,
    linalg,
    ndimage,
    optimize,
    signal,
    sparse,
    spatial,
    special,
    stats,
)

rng = np.random.default_rng(20261224)
OUT = []


def fmt(v):
    v = float(v)
    return "nan" if v != v else "inf" if v == np.inf else "-inf" if v == -np.inf else repr(v)


def case(op, params, arrays, expected, tol=1e-9):
    arrs = [" ".join(fmt(x) for x in np.asarray(a, dtype=float).ravel()) for a in arrays]
    want = " ".join(fmt(x) for x in np.asarray(expected, dtype=float).ravel())
    OUT.append("\t".join([op, "|".join(str(p) for p in params), ";".join(arrs), want, repr(tol)]))


def main():
    for _ in range(20):
        x = float(rng.uniform(0.4, 8.0))
        p = float(rng.uniform(0.05, 0.95))
        a = float(rng.uniform(0.6, 5.0))
        b = float(rng.uniform(0.6, 5.0))
        case("gammaln", [], [[x]], [special.gammaln(x)], 1e-10)
        case("log1p", [], [[x - 0.5]], [special.log1p(x - 0.5)], 1e-12)
        case("expm1", [], [[x - 4.0]], [special.expm1(x - 4.0)], 1e-12)
        case("ndtr", [], [[x - 4.0]], [special.ndtr(x - 4.0)], 1e-12)
        case("ndtri", [], [[p]], [special.ndtri(p)], 1e-9)
        case("erfcinv", [], [[2.0 * p]], [special.erfcinv(2.0 * p)], 1e-9)
        case("polygamma", [1], [[x]], [special.polygamma(1, x)], 1e-8)
        case("gammaincinv", [], [[a, p]], [special.gammaincinv(a, p)], 1e-7)
        case("betaincinv", [], [[a, b, p]], [special.betaincinv(a, b, p)], 1e-7)
        case("zeta", [], [[x + 1.2]], [special.zeta(x + 1.2)], 1e-7)
        case("dawsn", [], [[x - 4.0]], [special.dawsn(x - 4.0)], 1e-5)
        case("ellipk", [], [[p * 0.9]], [special.ellipk(p * 0.9)], 1e-10)
        case("ellipe", [], [[p * 0.9]], [special.ellipe(p * 0.9)], 1e-10)
        case("y0", [], [[x]], [special.y0(x)], 1e-6)
        case("y1", [], [[x]], [special.y1(x)], 1e-6)
        case("k0", [], [[x]], [special.k0(x)], 1e-6)
        case("k1", [], [[x]], [special.k1(x)], 1e-6)
        case("lambertw", [], [[x]], [float(np.real(special.lambertw(x)))], 1e-10)
        case("poch", [], [[a, 3.0]], [special.poch(a, 3.0)], 1e-8)
        case("factorial2", [], [[7.0]], [special.factorial2(7)], 1e-12)
        case("xlogy", [], [[x, a]], [special.xlogy(x, a)], 1e-12)
    for _ in range(15):
        n = int(rng.integers(6, 24))
        v = rng.normal(0.0, 1.5, n)
        w = rng.normal(0.4, 1.7, n)
        pos = np.abs(v) + 0.2
        df = float(rng.integers(2, 20))
        z = float(rng.uniform(-3.0, 3.0))
        p = float(rng.uniform(0.05, 0.95))
        case("expon_cdf", [], [[abs(z)]], [stats.expon.cdf(abs(z))], 1e-12)
        case("t_pdf", [], [[z, df]], [stats.t.pdf(z, df)], 1e-12)
        case("chi2_pdf", [], [[abs(z) + 0.2, df]], [stats.chi2.pdf(abs(z) + 0.2, df)], 1e-10)
        case("chi2_ppf", [], [[p, df]], [stats.chi2.ppf(p, df)], 1e-6)
        case("sem", [], [v], [stats.sem(v)], 1e-10)
        case("trim_mean", ["0.1"], [v], [stats.trim_mean(v, 0.1)], 1e-10)
        case("ttest_rel", [], [v, w], stats.ttest_rel(v, w), 1e-9)
        case("ks_2samp", [], [v, w], [stats.ks_2samp(v, w).statistic], 1e-12)
        lr = stats.linregress(np.arange(n, dtype=float), v)
        case("linregress", [], [np.arange(n, dtype=float), v], [lr.slope, lr.intercept, lr.rvalue, lr.pvalue, lr.stderr], 1e-8)
        g1 = rng.normal(0.0, 1.0, 8)
        g2 = rng.normal(0.6, 1.0, 8)
        g3 = rng.normal(1.1, 1.0, 8)
        an = stats.f_oneway(g1, g2, g3)
        case("f_oneway", [8, 8, 8], [np.concatenate([g1, g2, g3])], [an.statistic, an.pvalue], 1e-8)
        case("ranksums", [], [v, w], stats.ranksums(v, w), 1e-8)
        case("moment", [2], [v], [stats.moment(v, 2)], 1e-10)
        case("cauchy_cdf", [], [[z]], [stats.cauchy.cdf(z)], 1e-12)
        case("laplace_cdf", [], [[z]], [stats.laplace.cdf(z)], 1e-12)
        case("logistic_cdf", [], [[z]], [stats.logistic.cdf(z)], 1e-12)
        case("poisson_cdf", [3], [[2.5]], [stats.poisson.cdf(3, 2.5)], 1e-10)
    for n in (4, 8, 16, 7):
        case("fftfreq", [n, "0.1"], [], fft.fftfreq(n, 0.1), 1e-12)
        case("rfftfreq", [n, "0.1"], [], fft.rfftfreq(n, 0.1), 1e-12)
        sig = rng.normal(0.0, 1.0, n)
        case("hilbert_abs", [], [sig], np.abs(signal.hilbert(sig)), 1e-8)
        case("detrend", [], [sig], signal.detrend(sig, type="linear"), 1e-9)
        f, pxx = signal.periodogram(sig, fs=8.0)
        case("periodogram", ["8.0"], [sig], list(f) + list(pxx), 1e-8)
        case("lfilter", [], [[1.0], [1.0, -0.5], sig], signal.lfilter([1.0], [1.0, -0.5], sig), 1e-10)
    for _ in range(8):
        y = rng.normal(0.0, 1.0, 9)
        x = np.cumsum(rng.uniform(0.2, 1.0, 9))
        case("simpson_x", [], [y, x], [integrate.simpson(y, x=x)], 1e-9)
        case("cumulative_trapezoid", [], [y, x], integrate.cumulative_trapezoid(y, x=x), 1e-10)
        xs = np.linspace(0.0, 5.0, 6)
        ys = np.sin(xs)
        ak = interpolate.Akima1DInterpolator(xs, ys)
        qs = np.array([0.5, 1.5, 2.5, 4.5])
        case("akima", [], [xs, ys, qs], ak(qs), 1e-9)
        img = rng.normal(0.0, 1.0, (5, 6))
        case("maximum_filter2d", [5, 6, 3], [img.ravel()], ndimage.maximum_filter(img, size=3, mode="nearest").ravel(), 1e-12)
        case("minimum_filter2d", [5, 6, 3], [img.ravel()], ndimage.minimum_filter(img, size=3, mode="nearest").ravel(), 1e-12)
        case("laplace", [5, 6], [img.ravel()], ndimage.laplace(img, mode="nearest").ravel(), 1e-9)
        u = rng.normal(0.0, 1.0, 5)
        v = rng.normal(0.2, 1.1, 5)
        case("canberra", [], [u, v], [spatial.distance.canberra(u, v)], 1e-10)
        case("braycurtis", [], [u, v], [spatial.distance.braycurtis(u, v)], 1e-10)
        case("correlation_dist", [], [u, v], [spatial.distance.correlation(u, v)], 1e-10)
        pts = rng.normal(0.0, 1.0, (6, 3))
        case("pdist_euclidean", [6, 3], [pts.ravel()], spatial.distance.pdist(pts), 1e-10)
        a = rng.normal(0.0, 1.0, (4, 4))
        a = a + a.T + 4.0 * np.eye(4)
        b = rng.normal(0.0, 1.0, 4)
        case("spsolve", [4], [a.ravel(), b], linalg.solve(a, b), 1e-9)
        t = np.triu(rng.normal(0.0, 1.0, (4, 4))) + 3.0 * np.eye(4)
        case("solve_triangular", [4, 0], [t.ravel(), b], linalg.solve_triangular(t, b, lower=False), 1e-10)
        m = rng.normal(0.0, 0.3, (3, 3))
        case("expm", [3], [m.ravel()], linalg.expm(m).ravel(), 1e-8)
        cost = rng.uniform(0.0, 5.0, (4, 4))
        row, col = optimize.linear_sum_assignment(cost)
        case("linear_sum_assignment", [4], [cost.ravel()], col, 0.0)
        obs = rng.normal(0.0, 1.0, (8, 2))
        codes = rng.normal(0.0, 1.0, (3, 2))
        idx, dist = cluster.vq.vq(obs, codes)
        case("vq", [8, 2, 3], [obs.ravel(), codes.ravel()], list(idx) + list(dist), 1e-10)
        link = cluster.hierarchy.linkage(obs[:5], method="single")
        case("linkage_single", [5, 2], [obs[:5].ravel()], link.ravel(), 1e-9)
    case("speed_of_light", [], [[]], [constants.c], 0.0)
    case("pi", [], [[]], [constants.pi], 0.0)
    print("\n".join(OUT))


main()
