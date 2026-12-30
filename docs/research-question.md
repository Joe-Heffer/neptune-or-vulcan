# Proposed question: do ancient star clusters know how fast a galaxy spins?

30 December 2026. A proposal, with a simulated forecast. It does not change [the plan](plan.md) unless accepted. Measured velocities (`Vobs`) were not loaded.

## The question

**Among galaxies with the same visible matter, do those with more globular clusters also rotate differently, in the pattern that hidden mass would make?**

Globular clusters are balls of very old stars. Their number tracks the mass of a galaxy’s dark halo ([Burkert and Forbes 2019](https://arxiv.org/abs/1901.00900)), if halos exist.

* **Vulcan, a changed law:** present visible matter fixes the motion. Once it is accounted for, the clusters add nothing.
* **Neptune, unseen matter:** the halo sets the rotation and leaves its mark on the clusters. The two leftovers are linked.

Neptune was accepted because a telescope found it where the motion of Uranus said it would be. Clusters are a second witness of that kind.

## Why it helps this project

| Weakness in the current plan | What the second witness does |
|---|---|
| Underestimated velocity errors look like hidden information (38% false alarms) | These errors do not affect cluster counts, so they cannot create a link. False alarms were 3% [Sim] |
| *s* depends on an assumed halo recipe | The test learns the average relation from the galaxies and assumes no halo recipe |
| *s* = 0 cannot separate a law from a slaved halo | The test responds to many slaved halos too, but not all (see below) |

The two tests work together:

| Cluster link | *s* | Reading |
|---|---|---|
| None | 0 | A law, or a halo that follows visible matter very simply |
| Present | 0 | A slaved halo |
| Present | Above 0 | A halo with its own history |

## Method

1. Predict rotation from visible matter with a flexible regression. Each galaxy is predicted only from other galaxies. Keep the leftover at every radius.
2. Do the same for the number of clusters.
3. Ask whether the two leftovers are linked, and at which radii. Hidden mass matters most where visible matter is sparse. A wrong stellar mass matters most where stars dominate. Both patterns are fitted together.
4. Take the uncertainty from the scatter between galaxies, so no error budget is needed.

This is a conditional independence test, similar to the [generalised covariance measure](https://arxiv.org/abs/1804.07203), with a radial pattern added.

**Step 3 is essential.** Without it, a law gave false alarms in 64% of mock universes, because a wrong stellar mass shifts both the rotation and the expected number of clusters.

## Forecast [Sim]

Mock galaxies use SPARC visible matter, with 5% distance errors, 0.1 dex stellar mass errors and 0.3 dex of scatter in cluster number. The table shows how often a link was reported. A law should give about 5%.

| Galaxies | Law | Law with outside field | Slaved halo | Halo, *s* = 0.5 | Halo, *s* = 1 |
|---|---|---|---|---|---|
| 40 | 9% | 0% | 57% | 59% | 67% |
| 131 | 2% | 0% | 80% | 83% | 97% |
| 500 | 0% | 0% | 100% | 100% | 100% |

There were 150, 100 and 24 universes per case, so the last row is rough.

The transformer detects *s* = 0.5 in 29% of universes, but against slaved halos, which is a harder comparison. The numbers are not like for like.

### Where it breaks

False alarms in law universes, 131 galaxies:

| Change | False alarms |
|---|---|
| Velocity errors 1.5 times too small | 3% |
| Non-circular motions doubled | 4% |
| Stellar mass errors 0.15 dex | 4% |
| Halo mass also set by size (affects only cluster counts here) | 5% |
| 10% distance errors | 7% |
| Stellar mass errors 0.05 dex | 12% |
| Cluster number proportional to stellar mass | 12% |
| **SPARC catalogue distance errors** | **52%** |
| **Stellar mass error that grows outwards** | **74%** |

With 100 universes per case, these rates are uncertain by about 2 to 5 points. The two 12% cases are slightly above the 10% limit proposed below and need a longer run.

The last case is a worst case, with the outward growth in step with the overall error in every galaxy. It is the main threat, and an exact calculation without noise confirms it.

### The slaved halo result is conditional

* It relies on halo mass rising steeply with stellar mass. If the two are proportional, detection falls from 80% to 26%.
* Some of it is an artefact. With no shared errors the answer should be about 5%, and it was 36% with 131 galaxies. It fell to 21% with 500 galaxies and 12% with 1,500, from few universes.

The artefact appears only when a halo exists, so it does not create false alarms against a law.

## Is it new?

I found no paper that runs this test on rotation curves. Confidence is moderate, because the search was short: web searches and arXiv abstract searches, with no citation search.

| Closest work | What it leaves open |
|---|---|
| [Forbes and Gannon 2024](https://arxiv.org/abs/2401.07388): ultra-diffuse galaxies with more clusters have higher dynamical masses | About one unusual type of galaxy, and does not test a law. [Pfeffer et al. 2024](https://arxiv.org/abs/2403.14873) suggest viewing angle and star formation conditions could explain it |
| [Forbes et al. 2018](https://arxiv.org/abs/1809.07831): cluster mass against halo mass in dwarfs, using gas motions | Does not hold visible matter fixed |
| [Stiskalek and Desmond 2023](https://arxiv.org/abs/2305.19978): does any galaxy property tighten the acceleration relation? | Tests catalogued properties only. The paper does not mention globular clusters |
| [Bílek et al. 2019](https://arxiv.org/abs/1908.04783): the acceleration scale is imprinted on cluster systems | Concerns where clusters sit, not leftovers in rotation |

The ultra-diffuse galaxy result means the answer is not fully blind.

## Data

**The test cannot be run yet.**

* 14 of the 131 SPARC galaxies match by name in the [Harris et al. 2013](https://arxiv.org/abs/1306.2247) cluster catalogue. Ten of those have distances good to 10%.
* 38 of the 131 have distances good to 10%.
* Euclid could supply the counts. [A forecast](https://arxiv.org/abs/2405.14015) expects about 350,000 detectable clusters in galaxies within 100 Mpc. I did not check what has been released.

About 130 galaxies are needed, each with a rotation curve, a good distance and a cluster count.

## Stages and stop rules

1. **Novelty and advice.** Run a citation search and ask a cluster specialist. *Stop if* it has been done.
2. **Fix the main weakness.** Add colour-based limits on how stellar mass errors change with radius. *Stop if* a law still gives over 10% false alarms in any stress test.
3. **Check the assumption.** Use simulations that form clusters, such as [E-MOSAICS](https://arxiv.org/abs/2005.05991), to test whether clusters carry information about the halo at fixed visible matter. Its authors argue that stellar mass is the more basic link. If clusters followed stars alone, detection of *s* = 1 would fall from 97% to 69% [Sim].
4. **Count the galaxies.** Find how many have all three measurements. *Wait if* there are fewer than about 130.
5. **Fix and publish the analysis plan**, then open the velocities.

## What each result would mean

* **A link with the hidden mass pattern:** evidence against any law in which visible matter alone fixes the motion, without assuming a halo recipe. Ruling out undetected gas and outward-growing stellar mass errors comes first.
* **No link, in a sample large enough to see one:** a problem for standard halos, if stage 3 confirms that clusters trace them. It would not prove a law.

## Ideas I tested or set aside

* **Does a galaxy’s motion remember gas it has lost?** This looked best at first, because a law and a halo should then differ sharply. The predicted shift is only 0.03 dex in small galaxies within two half-light radii, and near zero in massive ones. Most of the gas lies outside the stars, where nothing is left to measure.
* **Weak lensing as the second witness.** The logic is the same and it does not rely on clusters. It needs very large samples, and I have not forecast it. It could become a third witness.

## Limits

* The same simulator made the data and shaped the test, so the rates are optimistic.
* Only two kinds of law were tried.
* The two radial patterns use the standard formula for the acceleration relation. A law with a very different shape could blur them.
* Cluster counts are given 0.3 dex of scatter with no other counting errors. Incomplete counts are left out.
* The link between clusters and stellar mass in a law universe is assumed to follow the same average trend as in a halo universe.

## Code

* `scripts/two_witness_forecast.py`: the forecast, stress tests and exact calculation
* `scripts/gas_loss_check.py`: the gas-loss idea
* [Full output](https://github.com/Joe-Heffer/neptune-or-vulcan/blob/main/results/2026-12-30-two-witness.txt)
