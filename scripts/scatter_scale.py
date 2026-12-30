"""What does s mean in dex? Scatter in the radial acceleration relation of error-free mocks.

For each s, hidden halo offsets are drawn for every galaxy. Two numbers are reported:
  total    scatter of log10(g_obs) about the mean relation with g_bar, as published studies quote
  hidden   scatter caused by the hidden offsets alone (same galaxies, s against s = 0)
The total is not zero at s = 0: a slaved halo depends on more than local g_bar.
Measured velocities are never loaded.
Usage: python scatter_scale.py /path/to/RARinterpret/data [draws]
"""
import sys

import numpy as np

import hidden_state_forecast as F

S_GRID = (0.0, 0.25, 0.5, 0.75, 1.0, 1.5)
SPLIT = 9.3  # log10 stellar mass; the split used by Dutton et al. 2019, section 4.2


def residual(x, y, bins=12):
    """y minus its mean relation with x.

    A smooth reference curve is removed first. Without it, coarse bins turn the slope of the
    relation into false scatter. Means in equal-count bins, joined by lines, remove the rest.
    """
    y = y - (x - np.log10(1 - np.exp(-np.sqrt(10**x / F.A0))))
    groups = np.array_split(np.argsort(x), bins)
    return y - np.interp(x, [x[i].mean() for i in groups], [y[i].mean() for i in groups])


def acceleration(galaxies, family, s, offsets):
    """Error-free log10(g_obs) at every radius, for hidden offsets in units of s = 1."""
    out = []
    for t, (dm, dc) in zip(galaxies, offsets):
        q = np.zeros(7)
        q[5], q[6] = s * dm, s * dc
        out.append(F.model(t, family, q))
    return np.concatenate(out)


def scatter(galaxies, family, s, draws=100, seed=0):
    """Median over draws of total and hidden scatter, for (all, high-mass, low-mass) galaxies."""
    rng = np.random.default_rng(seed)
    x = np.log10(np.concatenate([F.gbcat(t) for t in galaxies]))
    mass = np.concatenate([np.full(len(t["R"]), np.log10(0.5 * t["L"])) for t in galaxies])
    cuts = (mass > -np.inf, mass > SPLIT, mass <= SPLIT)
    base = acceleration(galaxies, family, 0.0, np.zeros((len(galaxies), 2)))
    total, hidden = [], []
    for _ in range(draws):
        y = acceleration(galaxies, family, s, rng.standard_normal((len(galaxies), 2)))
        r = residual(x, y)
        total.append([r[c].std() for c in cuts])
        hidden.append([np.sqrt(np.mean((y - base)[c] ** 2)) for c in cuts])
    return np.median(total, 0), np.median(hidden, 0)


def vary_recipe(rng):
    """Change the average halo recipe, by the amounts used in universe_transformer.py."""
    slope, mass, conc, conc_slope = rng.standard_normal(4)
    original = F.inv, F.ghalo
    F.inv = lambda ls: original[0](ls + 0.08 * slope * (ls - 10)) + 0.15 * mass
    F.ghalo = lambda R, lm, dlc, core=None: original[1](
        R, lm, dlc + 0.1 * conc + 0.03 * conc_slope * (lm - 12.155), core)
    return original


if __name__ == "__main__":
    galaxies = F.load()
    draws = int(sys.argv[2]) if len(sys.argv) > 2 else 100
    low = sum(np.log10(0.5 * t["L"]) <= SPLIT for t in galaxies)
    print(f"{len(galaxies)} galaxies, {low} at or below log10 M* = {SPLIT}; {draws} draws. Scatter in dex.")
    print("family    s  | total: all   high   low | hidden: all   high   low")
    for family in ("halo", "cored"):
        for s in S_GRID:
            a, b = scatter(galaxies, family, s, draws)
            print(f"{family:6s} {s:4.2f}  |      {a[0]:.3f}  {a[1]:.3f}  {a[2]:.3f} |       {b[0]:.3f}  {b[1]:.3f}  {b[2]:.3f}")
    rng = np.random.default_rng(1)
    for family in ("halo", "cored"):
        rows = []
        for k in range(200):
            original = vary_recipe(rng)
            try:
                rows.append([scatter(galaxies, family, 0.0, 1)[0][0], scatter(galaxies, family, 1.0, 1, k)[1][0]])
            finally:
                F.inv, F.ghalo = original
        a, b = np.array(rows).T
        print(f"200 {family} recipes, 5-50-95%: total at s=0 " + " ".join(f"{v:.3f}" for v in np.quantile(a, (0.05, 0.5, 0.95)))
              + " | hidden at s=1 " + " ".join(f"{v:.3f}" for v in np.quantile(b, (0.05, 0.5, 0.95)))
              + f" | total at s=0 below 0.079 in {np.mean(a < 0.079):.1%}")
    print("NIHAO simulations (Dutton et al. 2019): total 0.079 all, 0.036 high mass, 0.10 low mass")
