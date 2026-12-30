# 2026-12-30 · What *s* means in dex <span class="nv-badge nv-badge-sim">Sim</span>

A review of the plan against the literature asked what *s* to expect if standard dark matter is right.

## What was run

`scripts/scatter_scale.py`: error-free mocks at six values of *s*, 100 draws each, then 200 varied halo recipes for each halo shape.

## What happened

* The aim was to convert published scatter into *s*. **That failed**, because the slaved mocks scatter more at *s* = 0 than the NIHAO simulations do in total.
* The comparison still gives a rough ceiling on *s*, about 0.5 in massive galaxies.
* A first version used coarse bins and gave a pure law 0.066 dex of false scatter. The script now removes a smooth reference curve first, and a test checks that a law gives zero.

## Decisions proposed

* Measure *s* in simulated galaxies ([#11](https://github.com/Joe-Heffer/neptune-or-vulcan/issues/11)) before retraining
* Add a power check as a stop rule
* Make the mock recipes match the tightness of simulated galaxies ([#6](https://github.com/Joe-Heffer/neptune-or-vulcan/issues/6))

See [the results](../results/scatter-scale.md).
