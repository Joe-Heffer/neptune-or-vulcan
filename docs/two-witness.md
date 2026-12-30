# Proposal: the two-witness test <span class="nv-badge nv-badge-sim">Sim</span>

30 December 2026. A proposed research question with a first forecast. No galaxy measurements were loaded.

## Question

**When a disc galaxy spins faster than its visible matter predicts, is there also extra gravity far outside the disc?**

The current test looks for hidden differences in one measurement, the rotation curve. Underestimated errors look the same as hidden differences: catalogue errors 1.5 times too small raise false alarms from 5% to 38%.

This proposal uses two measurements with separate errors:

* **Witness 1, rotation:** how far a galaxy’s speed is from the average for its visible mass
* **Witness 2, weak lensing:** the bending of light from background galaxies, 30 to 200 kpc from the centre

A halo with its own history shifts both. An error in speed or inclination shifts only the first.

## Method

1. Take disc galaxies with a rotation speed and a visible mass. For each, find *d*, its offset in log speed from the average at that mass.
2. Stack the lensing signal around them, weighted by *d*, and fit one slope *b*:

    Δ*Σ*(*R*) = average profile at that mass × (1 + *b d*)

3. Compare *b* with the value expected when nothing is hidden. This is not zero, because an error in visible mass shifts both offsets. It must be modelled.
4. Convert the excess slope into *s*, using mocks of the same law, slaved and independent universes.

| Universe | Expected *b* [Sim] |
|---|---|
| Law, *s* = 0 | 0.83 |
| Slaved halo, *s* = 0 | 1.90 |
| Independent halo, *s* = 0.5 | 2.36 |
| Independent halo, *s* = 1 | 3.34 |

These assume errors of 0.05 dex in speed and 0.10 dex in visible mass, with speed measured at 4 disc scale lengths.

## What the forecast shows

**Underestimated speed errors no longer create a false detection.** With speed errors 1.5 times too large and nothing hidden, a variance measurement reports 0.056 dex of false scatter in speed. Halos with *s* = 1 add only 0.037. The slope moves the other way, from 1.90 to 1.04 for slaved halos, so the error hides a signal and does not invent one.

**Visible mass errors remain the main risk.** If they are 1.5 times too large, the slaved slope rises to 2.63, above the value for *s* = 0.5. With no mass error it is 0.47. It is not zero because gas fraction and disc size also vary at fixed mass.

**The sample must be large.** Galaxies needed to separate *s* = 1 from a slaved halo at 3σ:

| Speed measured at | 6 background galaxies per arcmin² | 25 per arcmin² |
|---|---|---|
| 4 disc scale lengths | 101,000 | 24,000 |
| 2.2 | not run | 39,000 |
| 1.5 | not run | 77,000 |

For *s* = 0.5 at 4 scale lengths and 25 per arcmin², the number is 328,000. **This test does not solve the low power at small *s*.**

## Data

* **DESI Tully-Fisher:** [10,262 galaxies are public](https://arxiv.org/abs/2512.03227), with speeds at 0.4 *R*<sub>26</sub>. About 53,000 are [projected for the full survey](https://arxiv.org/abs/2302.13760). I estimate that radius at 1.5 to 2.2 scale lengths, so DESI alone would be marginal even with deep imaging over the whole sample.
* **Radio line widths:** these reach further out, so each galaxy is worth more. ALFALFA, FAST and WALLABY are the candidates. Sample sizes and overlap with lensing surveys need checking.
* **Lensing:** 6 per arcmin² stands for current wide surveys and 25 for Euclid or Rubin. These are round numbers, not survey specifications.

A first measurement with public data would give an upper limit, not a detection of *s* = 1.

## Is it new?

I found no paper that splits discs by rotation speed at fixed visible mass and compares their lensing. This rests on four web searches and six abstracts, so confidence is low to moderate.

| Paper | What it did | What it leaves open |
|---|---|---|
| [Reyes et al. 2011](https://arxiv.org/abs/1110.4107) | Combined disc speeds and lensing in bins of stellar mass | Average galaxies only, no offset from the average |
| [van Uitert et al. 2012](https://arxiv.org/abs/1211.0543) | Compared stellar mass and velocity dispersion as tracers of lensing | Bulge-dominated galaxies, no test of a law |
| [Charlton et al. 2017](https://arxiv.org/abs/1707.04924) | Larger galaxies have heavier halos at fixed stellar mass | Uses size, not motion |
| [Brouwer et al. 2021](https://arxiv.org/abs/2106.11677) | Early and late types of equal stellar mass differ in lensing by at least 6σ | Uses type and colour, which also track visible mass errors |
| [Mistele et al. 2024](https://arxiv.org/abs/2406.09685) | Lensing speeds follow the relation between visible mass and rotation speed for both types | Binned by mass, not by speed at fixed mass |

## What each result would mean

* **Slope above every *s* = 0 model:** hidden differences reach from the disc to the outskirts. This counts against any law in which visible matter fixes the motion.
* **Slope at the *s* = 0 value:** an upper limit on *s*. It fits a law or a slaved halo, as in the current test.
* **Slope below it:** the speed errors are larger than assumed, or disc speed says little about the outer halo.

A null result needs large samples to be useful. The two-witness test is still one-sided.

## Next steps

1. **Prior art:** search citations of the five papers above. Stop if the split has been done.
2. **Mass errors:** find out whether the leak can be controlled. Try gas-rich galaxies, where stellar mass errors matter less, and hold gas fraction and size fixed. Stop if a plausible mass error can imitate *s* = 1.
3. **Simulations:** measure *b* in IllustrisTNG or EAGLE. Halos there respond to their galaxies, which may weaken the link between disc and outskirts.
4. **Overlap:** count galaxies with both speeds and lensing. Continue only if the forecast reaches 3σ for the *b* found in step 3.
5. **Plan:** fix the analysis before joining any speed catalogue to a lensing catalogue.

## Limits of the forecast

* Shape noise is the only lensing error. Large-scale structure, neighbouring halos, satellites, calibration and errors in the distance to background galaxies are left out
* All galaxies sit at 130 Mpc, with stellar masses spread evenly in log between 10<sup>9.3</sup> and 10<sup>10.8</sup>
* The law has no outside field, which neighbours would add to both witnesses
* Halo mass and concentration scatter independently, and halos do not respond to their galaxies
* The law universe assumes that light bends as it would for the equivalent dark matter

## Code

`python scripts/two_witness_forecast.py` needs only NumPy. Output is in [`results/2026-12-30-two-witness.txt`](https://github.com/Joe-Heffer/neptune-or-vulcan/blob/main/results/2026-12-30-two-witness.txt).
