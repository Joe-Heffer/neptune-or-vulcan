"""Forecast: do a disc's rotation and its outskirts' weak lensing share a hidden cause?

For each mock galaxy, d is its offset in log rotation speed from the average at its
catalogued baryonic mass. The test statistic is the slope b in

    DeltaSigma(R) = mean profile at that catalogued mass x (1 + b d).

Speed errors cannot create a slope, because lensing never sees them. Baryonic mass errors
can, because both offsets use the same catalogued mass. That leak is forecast here.
No galaxy data are read. Usage: python two_witness_forecast.py
"""
import numpy as np

G = 4.30091e-6                       # kpc km^2/s^2/Msun
A0 = 1.2e-10 * 3.0857e19 / 1e6       # km^2/s^2/kpc
LM = np.linspace(9.5, 15, 2000)      # log halo mass grid
EDGES = np.geomspace(30, 200, 6)     # lensing annuli, kpc
RADII = np.sqrt(EDGES[1:] * EDGES[:-1])
DISTANCE = 130.0                     # Mpc, z about 0.03
SHAPE_NOISE = 0.26
SPEED_ERROR = 0.05                   # dex: line width and inclination
MASS_ERROR = 0.10                    # dex: catalogued baryonic mass


def moster(lm):
    m = 10 ** (lm - 11.59)
    return lm + np.log10(2 * 0.0351) - np.log10(m ** -1.376 + m ** 0.608)


def halo_scatter(ls):
    m = np.interp(ls, moster(LM), LM)
    slope = (moster(m + 0.05) - moster(m - 0.05)) / 0.1
    return np.minimum(0.15 / slope, 0.25)


def nfw(lm, dlc):
    """Scale radius and characteristic mass of an NFW halo."""
    c = 10 ** (0.905 - 0.101 * (lm - 12 + np.log10(0.7)) + dlc)
    r200 = (G * 10 ** lm / (100 * 0.07 ** 2)) ** (1 / 3)
    return r200 / c, 10 ** lm / (np.log(1 + c) - c / (1 + c))


def nfw_delta_sigma(R, rs, ms):
    """Wright & Brainerd (2000) excess surface density, Msun/kpc^2."""
    x = R / rs
    x = np.where(np.abs(x - 1) < 1e-4, 1 + 1e-4, x)
    f = np.where(x < 1, np.arccosh(np.maximum(1 / x, 1)) / np.sqrt(np.abs(1 - x * x)),
                 np.arccos(np.minimum(1 / x, 1)) / np.sqrt(np.abs(x * x - 1)))
    sigma = ms / (2 * np.pi * rs ** 2) * (1 - f) / (x * x - 1)
    mean = ms / (np.pi * rs ** 2) * (f + np.log(x / 2)) / (x * x)
    return mean - sigma


def universe(family, s, n, rng, mass_error=MASS_ERROR, speed_error=SPEED_ERROR,
             scales=4):
    """Catalogued mass, log speed at `scales` disc scale lengths, and noise-free lensing."""
    ls = rng.uniform(9.3, 10.8, n)
    stars = 10 ** ls
    gas = 10 ** (0.5 * (ls - 10) + 9.7 + 0.2 * rng.standard_normal(n))
    baryons = stars + gas
    radius = scales * 10 ** (0.45 + 0.3 * (ls - 10) + 0.15 * rng.standard_normal(n))   # kpc
    gb = G * baryons / radius ** 2
    if family == "law":
        g = gb / (1 - np.exp(-np.sqrt(gb / A0)))
        lens = (np.sqrt(G * baryons * A0) / (4 * G))[:, None] / RADII
    else:
        lm = np.interp(ls, moster(LM), LM) + s * halo_scatter(ls) * rng.standard_normal(n)
        rs, ms = nfw(lm, s * 0.11 * rng.standard_normal(n))
        x = radius / rs
        g = gb + G * ms * (np.log(1 + x) - x / (1 + x)) / radius ** 2
        lens = nfw_delta_sigma(RADII, rs[:, None], ms[:, None])
    lens = lens + baryons[:, None] / (np.pi * RADII ** 2)
    mass = np.log10(baryons) + mass_error * rng.standard_normal(n)
    speed = 0.5 * np.log10(g * radius) + speed_error * rng.standard_normal(n)
    return mass, speed, lens


def slope(mass, speed, lens, density):
    """Slope b, its shape-noise error for ONE lens, and the scatter of d."""
    x = mass - mass.mean()
    d = speed - np.polyval(np.polyfit(x, speed, 4), x)
    mean = 10 ** np.stack([np.polyval(np.polyfit(x, np.log10(l), 4), x) for l in lens.T], 1)
    mean *= (lens / mean).mean(0)
    sigma_crit = 1.663e9 / (DISTANCE / 1000) / 0.95                              # Msun/kpc^2
    arcmin = DISTANCE * 1000 * np.pi / 180 / 60
    counts = density * np.pi * (EDGES[1:] ** 2 - EDGES[:-1] ** 2) / arcmin ** 2
    w = (mean / (SHAPE_NOISE * sigma_crit / np.sqrt(counts))) ** 2
    info = (w * d[:, None] ** 2).sum()
    b = (w * d[:, None] * (lens / mean - 1)).sum() / info
    return b, 1 / np.sqrt(info / len(d)), d.std()


if __name__ == "__main__":
    N = 400_000
    run = lambda family, s, density=6, **k: slope(
        *universe(family, s, N, np.random.default_rng(1), **k), density)
    print("Slope b and speed scatter d (dex). Default errors: speed 0.05, mass 0.10 dex")
    base = {}
    for family, s in (("law", 0), ("slaved", 0), ("halo", .5), ("halo", 1)):
        base[family, s] = run(family, s)
        print(f"{family:7s} s={s:<4} b={base[family, s][0]:5.2f}  scatter={base[family, s][2]:.4f}")

    print("\nStress tests with nothing hidden: b, and hidden speed scatter (dex)"
          "\nwrongly inferred by subtracting the assumed errors from the variance")
    for name, k in (("speed errors 1.5x", dict(speed_error=1.5 * SPEED_ERROR)),
                    ("mass errors 1.5x", dict(mass_error=1.5 * MASS_ERROR)),
                    ("mass errors 0", dict(mass_error=0))):
        for family in ("law", "slaved"):
            b, _, sd = run(family, 0, **k)
            extra = sd ** 2 - base[family, 0][2] ** 2
            print(f"{name:18s} {family:7s} b={b:5.2f}  false scatter={np.sqrt(max(extra, 0)):.3f}")
    print(f"for comparison, s=1 adds {np.sqrt(base['halo', 1][2]**2 - base['slaved', 0][2]**2):.3f}"
          f" and s=0.5 adds {np.sqrt(base['halo', .5][2]**2 - base['slaved', 0][2]**2):.3f}")

    print("\nLenses needed for 3 sigma over the slaved slope, shape noise only")
    print("sources/arcmin2   mass error   s=0.5      s=1")
    for density in (6, 25):
        for me in (0.05, 0.10, 0.15):
            null = run("slaved", 0, density, mass_error=me)
            need = []
            for s in (.5, 1):
                b, e, _ = run("halo", s, density, mass_error=me)
                need.append((3 * e / (b - null[0])) ** 2)
            print(f"{density:8d} {me:15.2f} {need[0]:12,.0f} {need[1]:9,.0f}")

    print("\nSpeed measured further in (disc scale lengths), 25 sources/arcmin2, mass error 0.10")
    for scales in (1.5, 2.2, 4):
        null = run("slaved", 0, 25, scales=scales)[0]
        law = run("law", 0, 25, scales=scales)[0]
        b, e, _ = run("halo", 1, 25, scales=scales)
        print(f"{scales:4}  law b={law:5.2f}  slaved b={null:5.2f}  halo s=1 b={b:5.2f}"
              f"  lenses for 3 sigma={(3 * e / (b - null)) ** 2:9,.0f}")
