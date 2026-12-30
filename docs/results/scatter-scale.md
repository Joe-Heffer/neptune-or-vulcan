# What *s* means in dex <span class="nv-badge nv-badge-sim">Sim</span>

Run date: **30 December 2026**. These are error-free mock galaxies on SPARC visible matter. **Measured velocities (`Vobs`) were not opened.** The simulation figures come from a published paper.

Source: [`results/2026-12-30-scatter-scale.txt`](https://github.com/Joe-Heffer/neptune-or-vulcan/blob/main/results/2026-12-30-scatter-scale.txt), made by `scripts/scatter_scale.py`.

## Findings

1. **The slaved mocks scatter too much.** With nothing hidden (*s* = 0), they already scatter by about 0.12 dex around the radial acceleration relation, or 0.15 dex with cored halos. The NIHAO simulations, which contain dark matter and galaxy formation, give 0.079 dex in total ([Dutton et al. 2019](https://arxiv.org/abs/1902.06751)). Only 2% of 200 varied halo recipes fall below that, and none of 200 cored ones.
2. **The *s* to expect may be about 0.5 or less in massive galaxies.** Hidden scatter cannot exceed total scatter, so NIHAO sets a rough ceiling on *s*.

## Scatter for each *s*

| *s* | Total, halo | Hidden, halo | Total, cored | Hidden, cored |
|---|---|---|---|---|
| 0 | 0.119 | 0 | 0.146 | 0 |
| 0.5 | 0.125 | 0.041 | 0.150 | 0.035 |
| 1 | 0.142 | 0.081 | 0.161 | 0.071 |
| 1.5 | 0.166 | 0.122 | 0.177 | 0.105 |

* **Total** is the scatter of log *g*<sub>obs</sub> around its mean relation with *g*<sub>bar</sub>, over all radial points.
* **Hidden** is the part caused by the hidden halo offsets alone.

Total is not zero at *s* = 0 because a slaved halo depends on a galaxy’s whole stellar mass, and the relation uses only the local acceleration. **Published scatter therefore cannot be converted straight into *s*.**

## Ceiling on *s* from NIHAO

The ceiling is the NIHAO total divided by the mock hidden scatter at *s* = 1.

| Galaxies | NIHAO total (dex) | Ceiling, halo | Ceiling, cored |
|---|---|---|---|
| All | 0.079 | 1.0 | 1.1 |
| log *M*<sub>*</sub> above 9.3 | 0.036 | 0.5 | 0.5 |
| log *M*<sub>*</sub> below 9.3 | 0.10 | 1.1 | 1.2 |

77 of the 131 SPARC galaxies are in the massive group. The transformer detects *s* = 0.5 in only 29% of mock universes.

## What this changes

* The 5% false alarm threshold was set on slaved universes that look unlike simulated galaxies. The detection rates need repeating with tighter recipes, and could go up or down.
* The expected *s* should be measured in simulated galaxies before more networks are trained.

## Limits

* NIHAO galaxies have different masses, sizes and radial sampling from SPARC. The comparison is approximate.
* The ceiling assumes that hidden scatter adds to the other scatter and does not cancel it.
* The mocks leave out the response of halos to galaxy formation, which may be why they scatter too much.
* One simulation suite was used. Others may differ.
