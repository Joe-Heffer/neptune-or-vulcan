"""Forecast: do ancient star clusters know about hidden mass that sets a galaxy's rotation?

Two witnesses per galaxy, both compared with what visible matter predicts:
  rotation   log10(g_obs) at each radius
  clusters   log10 of the number of globular clusters, which tracks halo mass
If visible matter fixes the motion, the two leftovers are unrelated. A halo with its own history
moves both. Kinematic errors cannot create a link, however large, because they touch rotation only.
Errors in distance and stellar mass touch both, and are simulated here.
Measured velocities are never loaded.
Tests, both one-sided, with standard errors taken from the scatter between galaxies:
  simple    product of the cluster residual and the mean outer rotation residual
  profile   as a function of radius, with the pattern made by a stellar mass error fitted alongside
Usage: python two_witness_forecast.py /path/to/RARinterpret/data N_GALAXIES [N_UNIVERSES] [CASE,CASE,...]
       python two_witness_forecast.py /path/to/RARinterpret/data exact
"""
import sys

import numpy as np

import hidden_state_forecast as F

K = 24           # radii per galaxy
PENALTY = 10.0 ** np.arange(-7, 1)
Z95 = 1.645      # 5% one-sided false alarms if the test is well calibrated
BASE = dict(eD=0.05, err=1.0, wig=1.0, ml=0.10, gc=0.30, size=0.0, grad=0.0, stars=False, flat=False, shuffle=False)
CASES = {
    "baseline": {},
    "no shared errors": dict(ml=0.0, eD=0.0),
    "clusters shuffled between galaxies": dict(shuffle=True),
    "catalogue distance errors": dict(eD=None),
    "10% distance errors": dict(eD=0.10),
    "stellar mass errors 0.05 dex": dict(ml=0.05),
    "stellar mass errors 0.15 dex": dict(ml=0.15),
    "stellar mass error grows outwards": dict(grad=0.5),
    "kinematic errors 1.5x too small": dict(err=1.5),
    "non-circular motions doubled": dict(wig=2.0),
    "halo mass also set by size": dict(size=0.5),
    "halo mass proportional to stellar mass": dict(flat=True),
    "clusters follow stars, not the halo": dict(stars=True),
}


def rar(g):
    return g / (1 - np.exp(-np.sqrt(g / F.A0)))


def tables(galaxies):
    """Visible matter of each galaxy, on K radii."""
    out = {}
    pick = [np.linspace(0, len(t["R"]) - 1, K).round().astype(int) for t in galaxies]
    for k in ("R", "eV", "Vg", "Vd", "Vb"):
        out[k] = np.array([t[k][j] for t, j in zip(galaxies, pick)])
    for k in ("D", "eD", "i", "ei", "L", "Reff", "Rd", "MHI"):
        out[k] = np.array([t[k] for t in galaxies])[:, None]
    out["Rd"] = np.maximum(out["Rd"], 0.3)
    return out


def sample(tab, n, rng):
    """Draw n galaxies. Mass and size are jittered so that no two are identical."""
    j = rng.permutation(len(tab["L"])) if n == len(tab["L"]) else rng.integers(len(tab["L"]), size=n)
    v = {k: a[j].copy() for k, a in tab.items()}
    v2, size = 10 ** (0.1 * rng.standard_normal((2, n, 1)))
    for k in ("R", "Reff", "Rd"):
        v[k] *= size
    for k in ("Vg", "Vd", "Vb"):
        v[k] *= np.sqrt(v2)
    for k in ("L", "MHI"):
        v[k] *= v2 * size
    return v


def universe(v, family, s, o, rng):
    """Catalogued log10(g_obs) and log10 cluster count for one mock universe."""
    n = len(v["L"])
    q = lambda: rng.standard_normal((n, 1))
    eD = v["eD"] / v["D"] if o["eD"] is None else o["eD"]
    f = np.maximum(1 + eD * q() * (o["err"] if o["eD"] is None else 1), 0.3)
    tilt = np.sin(np.radians(np.clip(v["i"] + o["err"] * q() * v["ei"], 12, 90))) / np.sin(np.radians(v["i"]))
    ml, extra = o["ml"] * q(), q()                                      # extra: scatter in cluster number
    t = v["R"] / v["Rd"]
    local = ml * np.clip(1 + o["grad"] * (t - 2) / 2, 0, 3)             # stellar mass error at each radius
    gas = np.sign(v["Vg"]) * v["Vg"] ** 2 * 10 ** (0.04 * q())
    gb = np.maximum((gas + 10**local * (0.5 * v["Vd"] ** 2 + 0.7 * v["Vb"] ** 2)) / v["R"], 1e-3 * F.A0)
    stars = np.log10(0.5 * v["L"] * f * f) + ml                         # true stellar mass
    trend = np.log10(v["Reff"] / 3) - 0.35 * (np.log10(v["L"]) - 10)
    relation = (lambda m: F.inv(10.0) + m - 10) if o["flat"] else F.inv
    mean_halo = relation(stars) + o["size"] * trend
    slope = (relation(stars + 0.05) - relation(stars - 0.05)) / 0.1
    dm = s * q() * np.minimum(0.15 * slope, 0.25)
    z = gb / (F.A0 * 10 ** (0.08 * rng.standard_normal()))
    if family == "law+field":                                           # stronger where clusters are abundant
        e = 10 ** (-1.5 + 0.3 * q() + 0.3 * extra)
        A = 0.5 - e * (1 + e / 2) / (1 + e) / z
        g = gb * (A + np.sqrt(A**2 + (1 + e) / z))
    elif family == "law":
        p = rng.uniform(0.7, 2.0)
        g = gb * (1 - np.exp(-(z ** (p / 2)))) ** (-1 / p)
    else:
        rr = v["R"] * f
        g = gb + F.ghalo(rr, mean_halo + dm, 0.11 * s * q())
    y = np.log10(g * tilt**2 * f)
    sigma = 2 / np.log(10) * np.hypot(v["eV"], 1.0) / np.sqrt(10**y * v["R"])
    k, phase = rng.standard_normal((n, 1, 6)), rng.uniform(0, 2 * np.pi, (n, 1, 6))  # smooth wiggles, 1 disc scale long
    y = y + 0.03 * o["wig"] * np.sqrt(2 / 6) * np.cos(k * t[..., None] + phase).sum(-1)
    y = y + o["err"] * sigma * rng.standard_normal(y.shape)
    # Clusters follow the halo. In a law universe they follow true stellar mass in the same average way.
    follow = 0 if o["stars"] or family.startswith("law") else dm
    count = np.log10(rng.poisson(np.minimum(10 ** (mean_halo + follow - np.log10(5e9) + o["gc"] * extra), 1e6)) + 0.5)
    return y, rng.permutation(count) if o["shuffle"] else count


def features(columns, rng, extra=200):
    """Quadratic terms plus random smooth (Fourier) features of standardised columns."""
    c = np.stack([((a - a.mean()) / (a.std() + 1e-9)).ravel() for a in columns], -1)
    d = c.shape[1]
    pairs = [c[:, i] * c[:, j] for i in range(d) for j in range(i, d)]
    w = rng.standard_normal((d, extra)) / 2.0                           # correlation length: 2 standard deviations
    return np.column_stack([np.ones(len(c)), c, *pairs, 3 * np.cos(c @ w + rng.uniform(0, 2 * np.pi, extra))])


def leftover(X, y, folds=5):
    """y minus its prediction by ridge regression, always predicted from other galaxies.

    Rows of y are galaxies, so a galaxy never helps to predict itself. The penalty is the one with
    the smallest prediction error. Underfitting here creates a false link between the witnesses.
    """
    n, k = y.shape
    X = X.reshape(n, k, -1)
    fold = np.arange(n) % folds
    A = [np.tensordot(X[fold == f], X[fold == f], ([0, 1], [0, 1])) for f in range(folds)]
    B = [np.tensordot(X[fold == f], y[fold == f], ([0, 1], [0, 1])) for f in range(folds)]
    out = np.empty((len(PENALTY), n, k))
    for f in range(folds):
        val, vec = np.linalg.eigh(sum(A) - A[f])
        c = vec.T @ (sum(B) - B[f])
        W = vec @ (c[:, None] / (np.maximum(val, 0)[:, None] + PENALTY * n * k))
        out[:, fold == f] = y[fold == f] - np.moveaxis(X[fold == f] @ W, -1, 0)
    return out[np.argmin((out**2).sum((1, 2)))]


def patterns(v, b):
    """Change in log10(g_obs) with radius: from a stellar mass error under a law, and from hidden mass."""
    star = 0.5 * v["Vd"] ** 2 + 0.7 * v["Vb"] ** 2
    gb = np.maximum((np.sign(v["Vg"]) * v["Vg"] ** 2 + star) / v["R"], 1e-3 * F.A0)
    d = 0.01
    ml = np.clip(star / v["R"] / gb, 0, 1) * (np.log10(rar(gb * 10**d)) - np.log10(rar(gb / 10**d))) / (2 * d)
    return np.stack([b * ml, b * (1 - gb / rar(gb))], -1)


def exact(tab, family, s, keep=0.7, n=1500, repeats=12, **options):
    """Hidden-mass response with no noise and no regression, by differencing paired universes."""
    out = []
    o = {**BASE, **options, "err": 0.0, "wig": 0.0, "gc": 0.0}
    for seed in range(repeats):
        v = sample(tab, n, np.random.default_rng(seed))
        y1, c1 = universe(v, family, s, o, np.random.default_rng(99 + seed))
        y0, c0 = universe(v, family, 0.0, {**o, "ml": 0.0, "eD": 0.0}, np.random.default_rng(99 + seed))
        X, a = patterns(v, c1 - c0), y1 - y0
        X, a = X - keep * X.mean(1, keepdims=True), a - keep * a.mean(1, keepdims=True)
        out.append(np.linalg.lstsq(X.reshape(-1, 2), a.ravel(), rcond=None)[0][1])
    return np.mean(out)


def tests(v, y, clusters, rng):
    """z-scores of the simple and profile tests, and the size of the profile response."""
    n = len(clusters)
    gas, star = np.sign(v["Vg"]) * v["Vg"] ** 2, 0.5 * v["Vd"] ** 2 + 0.7 * v["Vb"] ** 2
    gb = np.maximum((gas + star) / v["R"], 1e-3 * F.A0)
    x, wide = np.log10(gb), np.ones((1, K))
    L, Re, HI = (np.log10(v[k]) for k in ("L", "Reff", "MHI"))
    mean_x = x.mean(1, keepdims=True)
    a = leftover(features((x, L * wide, Re * wide, HI * wide, mean_x * wide, np.log10(v["R"] / v["Reff"])), rng),
                 y - np.log10(rar(gb)))
    b = leftover(features((L, Re, HI, mean_x), rng), clusters)
    p = b[:, 0] * a[:, K // 2:].mean(1)
    simple = p.sum() / np.sqrt((p**2).sum())
    X = patterns(v, b)
    # Inclination and distance errors move a whole curve up or down, so give that shift less weight.
    within = a.var(1, ddof=1).mean()
    between = max(a.mean(1).var() - within / K, 1e-9)
    keep = 1 - np.sqrt(within / (within + K * between))
    X = X - keep * X.mean(1, keepdims=True)
    a = a - keep * a.mean(1, keepdims=True)
    H = np.linalg.inv(np.einsum("gka,gkb->ab", X, X))
    beta = H @ np.einsum("gka,gk->a", X, a)
    u = np.einsum("gka,gk->ga", X, a - X @ beta)                        # one score per galaxy
    return simple, beta[1] / np.sqrt((H @ (u.T @ u) @ H)[1, 1] * n / (n - 2)), beta[1]


def rate(tab, n, universes, family, s, seed, **options):
    rng = np.random.default_rng(seed)
    z = []
    for _ in range(universes):
        v = sample(tab, n, rng)
        z.append(tests(v, *universe(v, family, s, {**BASE, **options}, rng), rng))
    z = np.array(z)
    return (*np.mean(z[:, :2] > Z95, 0), np.median(z[:, 2]))


if __name__ == "__main__":
    kinds = [("law", 0.0), ("law+field", 0.0), ("slaved", 0.0), ("halo", 0.5), ("halo", 1.0)]
    if sys.argv[2] == "exact":
        tab = tables(F.load())
        print("Exact hidden-mass response, no noise and no regression")
        print(" " * 40 + "".join(f"{f + (f' s={s}' if f == 'halo' else ''):>12s}" for f, s in kinds))
        for label in ("baseline", "10% distance errors", "stellar mass error grows outwards", "halo mass proportional to stellar mass"):
            print(f"{label:40s}" + "".join(f"{exact(tab, f, s, **CASES[label]):+12.2f}" for f, s in kinds), flush=True)
        sys.exit()
    n = int(sys.argv[2])
    universes = int(sys.argv[3]) if len(sys.argv) > 3 else 200
    tab = tables(F.load())
    print(f"{n} galaxies, {universes} universes. Share with z > {Z95}: simple | profile (median response)")
    print(" " * 40 + "".join(f"{f + (f' s={s}' if f == 'halo' else ''):>24s}" for f, s in kinds))
    only = [int(i) for i in sys.argv[4].split(",")] if len(sys.argv) > 4 else range(len(CASES))
    for i in only:
        label, o = list(CASES.items())[i]
        r = [rate(tab, n, universes, f, s, 100 * i + j, **o) for j, (f, s) in enumerate(kinds)]
        print(f"{label:40s}" + "".join(f"{a:10.2f} | {b:.2f} ({c:+.2f})" for a, b, c in r), flush=True)
