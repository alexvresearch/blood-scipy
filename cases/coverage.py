"""Counts public SciPy names that have a counterpart in sci.

Usage: python cases/coverage.py
Counts names only. Options and extra methods can still be missing.
"""
import inspect
import pathlib
import re

import scipy.cluster
import scipy.constants
import scipy.fft
import scipy.integrate
import scipy.interpolate
import scipy.linalg
import scipy.ndimage
import scipy.optimize
import scipy.signal
import scipy.sparse
import scipy.spatial
import scipy.special
import scipy.stats

ROOT = pathlib.Path(__file__).resolve().parent.parent
MODULES = {
    "special": scipy.special,
    "stats": scipy.stats,
    "optimize": scipy.optimize,
    "integrate": scipy.integrate,
    "interpolate": scipy.interpolate,
    "fft": scipy.fft,
    "signal": scipy.signal,
    "ndimage": scipy.ndimage,
    "spatial": scipy.spatial,
    "spatial.distance": scipy.spatial.distance,
    "sparse": scipy.sparse,
    "sparse.linalg": scipy.sparse.linalg,
    "linalg": scipy.linalg,
    "constants": scipy.constants,
    "cluster": scipy.cluster,
    "cluster.vq": scipy.cluster.vq,
    "cluster.hierarchy": scipy.cluster.hierarchy,
}

ALIAS = {
    "gammaln": "gammaln",
    "loggamma": "lgamma",
    "brenth": "brentq",
    "brentq": "brentq",
    "fmin": "nelder_mead",
    "fmin_bfgs": "bfgs",
    "leastsq": "least_squares",
    "linear_sum_assignment": "linear_sum_assignment",
    "cumulative_trapezoid": "cumulative_trapezoid",
    "cumtrapz": "cumulative_trapezoid",
    "trapz": "trapezoid",
    "simps": "simpson",
    "odeint": "solve_ivp",
    "solve_ivp": "solve_ivp",
    "interp1d": "interp1d",
    "akima1dinterpolator": "akima",
    "pchipinterpolator": "pchip",
    "cubicspline": "cubicspline",
    "regulargridinterpolator": "regulargridinterpolator",
    "kdtree": "kdtree",
    "distance_matrix": "cdist_euclidean",
    "pdist": "pdist_euclidean",
    "squareform": "squareform",
    "csr_matrix": "csrmatrix",
    "csgraph": "csrmatrix",
    "cg": "cg",
    "gmres": "gmres",
    "spsolve": "spsolve",
    "hann": "hann",
    "hamming": "hamming",
    "blackman": "blackman",
    "bartlett": "bartlett",
    "kaiser": "kaiser",
    "find_peaks": "find_peaks",
    "welch": "welch",
    "periodogram": "periodogram",
    "hilbert": "hilbert",
    "lfilter": "lfilter",
    "detrend": "detrend",
    "savgol_filter": "savgol_filter",
    "savgol_coeffs": "savgol_coeffs",
    "convolve": "convolve",
    "correlate": "correlate",
    "fft": "fft",
    "ifft": "ifft",
    "rfft": "rfft",
    "fftfreq": "fftfreq",
    "rfftfreq": "rfftfreq",
    "fftshift": "fftshift",
    "ifftshift": "ifftshift",
    "gaussian_filter": "gaussian_filter2d",
    "gaussian_filter1d": "gaussian_filter1d",
    "uniform_filter": "uniform_filter2d",
    "median_filter": "median_filter2d",
    "maximum_filter": "maximum_filter2d",
    "minimum_filter": "minimum_filter2d",
    "laplace": "laplace",
    "binary_erosion": "binary_erosion",
    "binary_dilation": "binary_dilation",
    "label": "label",
    "sobel": "sobel_x",
    "vq": "vq",
    "kmeans": "kmeans",
    "linkage": "linkage_single",
    "norm": "norm_cdf",
    "t": "t_cdf",
    "chi2": "chi2_cdf",
    "gamma": "gamma",
    "beta": "beta",
    "f": "f_cdf",
    "expon": "expon_cdf",
    "cauchy": "cauchy_cdf",
    "laplace": "laplace_cdf",
    "logistic": "logistic_cdf",
    "poisson": "poisson_pmf",
    "binom": "binom_pmf",
    "pearsonr": "pearsonr",
    "spearmanr": "spearmanr",
    "kendalltau": "kendalltau",
    "ttest_1samp": "ttest_1samp",
    "ttest_ind": "ttest_ind",
    "ttest_rel": "ttest_rel",
    "mannwhitneyu": "mannwhitneyu",
    "ranksums": "ranksums",
    "wilcoxon": "wilcoxon",
    "kruskal": "kruskal",
    "ks_1samp": "ks_1samp",
    "ks_2samp": "ks_2samp",
    "f_oneway": "f_oneway",
    "jarque_bera": "jarque_bera",
    "linregress": "linregress",
    "describe": "describe",
    "sem": "sem",
    "moment": "moment",
    "trim_mean": "trim_mean",
    "iqr": "iqr",
    "skew": "skew",
    "kurtosis": "kurtosis",
    "gmean": "gmean",
    "hmean": "hmean",
    "zscore": "zscore",
    "entropy": "entropy",
    "chisquare": "chisquare",
    "linprog": "linprog",
    "nnls": "nnls",
    "curve_fit": "curve_fit",
    "minimize_scalar": "minimize_scalar",
    "newton": "newton",
    "bisect": "bisect",
    "golden": "golden",
    "root_scalar": "brentq",
    "solve": "linalg_solve",
    "inv": "linalg_inv",
    "det": "linalg_det",
    "qr": "linalg_qr",
    "svd": "linalg_svd",
    "eigh": "linalg_eigh",
    "cholesky": "linalg_cholesky",
    "lstsq": "linalg_lstsq",
    "pinv": "linalg_pinv",
    "solve_triangular": "solve_triangular",
    "expm": "expm",
    "c": "speed_of_light",
    "pi": "pi",
    "golden_ratio": "golden_ratio",
    "g": "standard_gravity",
    "e": "elementary_charge",
    "h": "planck",
    "hbar": "hbar",
    "k": "boltzmann",
    "atm": "atm",
    "psi": "digamma",
    "linkage": "linkage_single",
    "hamming": "hamming",
    "sici": "sici",
    "fresnel": "fresnel",
    "airy": "airy",
    "gibrat": "gibrat_cdf",
    "levy": "levy_cdf",
    "gumbel_l": "gumbel_l_cdf",
    "halfcauchy": "halfcauchy_cdf",
    "powerlaw": "powerlaw_cdf",
    "arcsine": "arcsine_cdf",
    "hilbert": "hilbertmatrix",
    "median": "median_linkage",
    "boxcox": "boxcox",
}


def ours():
    text = "\n".join(p.read_text(encoding="utf-8") for p in ROOT.glob("*.blood") if p.is_file() and "tests" not in p.name and p.name not in {"bench.blood", "sci_check.blood"})
    names = re.findall(r"pub (?:fn|struct|enum|const) (?:\w+\.)?(\w+)", text)
    return {n.lower().replace("_", "") for n in names}


def scipy_names(mod):
    out = []
    for name, obj in inspect.getmembers(mod):
        if name.startswith("_"):
            continue
        if inspect.ismodule(obj):
            continue
        if callable(obj) or isinstance(obj, (int, float)):
            out.append(name)
    return out


def main():
    have = ours()
    print(f"sci public names: {len(have)}")
    total = 0
    matched = 0
    for label, mod in MODULES.items():
        names = scipy_names(mod)
        hit = 0
        for name in names:
            key = ALIAS.get(name, name).lower().replace("_", "")
            if key in have or name.lower().replace("_", "") in have:
                hit += 1
        total += len(names)
        matched += hit
        print(f"{label}: {hit} of {len(names)}")
    print(f"all listed modules: {matched} of {total}")


if __name__ == "__main__":
    main()
