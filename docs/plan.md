# Neptune or Vulcan: is dark matter there, or is the law wrong?

30 December 2026. A research plan with a simulated feasibility test. The measured galaxy velocities have not been opened.

**Label:** [Sim] result from this project’s simulations.

## Question

In 1846 Uranus was off course because of an unseen planet, Neptune. Mercury was also off course, and the planet proposed to explain it, Vulcan, did not exist. The law of gravity needed changing. Galaxies pose the same choice.

* **Neptune: unseen matter with its own history.** Two galaxies with identical visible matter can have different dark halos.
* **Vulcan: no hidden matter, a different law.** Identical visible matter always gives identical motion.

So the project asks: **after allowing for measurement error, does a galaxy’s motion hold information that its visible matter does not?**

This tests the hunch that dark matter is a symptom of a flaw in current theory, and it can count against the hunch as well as for it.

## What is measured

One number, *s*, the strength of hidden differences between galaxies. *s* = 0 means none. *s* = 1 means the galaxy-to-galaxy scatter in halo mass and concentration assumed for standard dark matter.

| Universe | Hidden differences | Meaning |
|---|---|---|
| Law | *s* = 0 | Motion follows visible matter through a modified law |
| Law with outside field | *s* = 0 | As above, but neighbours’ gravity also matters |
| Slaved halo | *s* = 0 | Dark matter exists, but visible matter fixes it completely |
| Independent halo | *s* about 1 | Dark matter with its own history |

**The test is one-sided.** A clearly positive *s* counts against any law in which visible matter fixes the motion, once errors and outside fields are ruled out. *s* = 0 cannot separate a law from a slaved halo.

*s* depends on the assumed halo recipe, so report the hidden scatter in dex beside it. In the mocks, *s* = 1 is [about 0.07 to 0.08 dex](results/scatter-scale.md).

## Feasibility [Sim]

Mock universes use the visible matter, radii and quoted errors of 131 SPARC galaxies. The law, halo recipe and error sizes vary from universe to universe.

The hard case is an independent halo against a slaved one. With the threshold set to give 5% false alarms on slaved universes:

| Method | Detects *s* = 1 | Detects *s* = 0.5 |
|---|---|---|
| Transformer, galaxies attend to each other | 84% | 29% |
| Same-size network, no attention, averages the galaxies | 17% | 7% |
| Simple statistical fit with a flexible average law | 20% | 10% |

Networks were tested on 400 universes per case, the simple fit on 40.

### What I learned

* **The obvious measure fails.** I first planned to measure how well a galaxy’s inner motion predicts its outer motion. Errors in distance, inclination and stellar mass create that link by themselves: 1.8 bits per galaxy with no halo, against 2.15 with one.
* **The simple fit is misled.** It gives *s* = 1.54 when the answer is 0, because its average law cannot describe a slaved halo.
* **Attention has a clear job.** The network must work out each universe’s law from its galaxies before it can see what is left over. Comparing galaxies with one another does that.
* **Separating a law from any kind of halo was easy in these mocks.** Expect this to be harder with measured galaxies, because my mocks leave out much of galaxy formation.

### Where it breaks

False alarms on slaved universes, when the test universe differs from the training set (5% expected):

| Change | False alarms |
|---|---|
| Halo mass also depends on galaxy size | 19% |
| Non-circular motions doubled | 23% |
| Catalogue errors 1.5 times too small | 38% |

**This is the main weakness.** An underestimated error looks like hidden information. The training universes must be much more varied before any measured velocity is used.

### The slaved mocks are too loose

With nothing hidden, the slaved mocks scatter by 0.12 to 0.15 dex around the radial acceleration relation. The NIHAO simulations give 0.079 dex in total. The same comparison suggests that *s* may be about 0.5 or less in massive galaxies, where the transformer has little power. See [what *s* means in dex](results/scatter-scale.md).

## A possible second test

Wrong error bars are the main weakness above. The [two-witness proposal](two-witness.md) compares rotation with weak lensing, which has separate errors. It is a proposal and does not change the stages below.

## What is already known

* The relation between visible matter and motion is very tight. [A 2023 analysis](https://arxiv.org/abs/2303.11314) finds an intrinsic scatter of 0.034 dex.
* [A 2018 study](https://arxiv.org/abs/1803.00022) reports earlier work in which standard dark matter models overpredict the scatter by about 3.5σ.
* [Another 2023 study](https://arxiv.org/abs/2305.19978) used machine learning and found no other galaxy property that tightens the relation.
* An [October 2026 preprint](https://arxiv.org/abs/2610.05871) fits halos and modified dynamics to all 175 SPARC galaxies and finds neither clearly ahead. Its author [later corrected](https://arxiv.org/abs/2612.25635) some of its other conclusions.
* A [2026 audit](https://arxiv.org/abs/2608.08945) shows that adjusting stellar mass galaxy by galaxy can create false structure in the residuals.
* [NIHAO simulations](https://arxiv.org/abs/1902.06751) with dark matter give 0.079 dex of scatter, larger in small galaxies than in massive ones. A [larger mock catalogue](https://arxiv.org/abs/2102.13116) traces the scatter mainly to halo mass and concentration.
* [A 2014 paper](https://arxiv.org/abs/1412.3767) described the idea of a hidden degree of freedom per galaxy.

* A [December 2026 preprint](https://arxiv.org/abs/2612.25635) is the closest match. It measures the galaxy-to-galaxy scatter of the acceleration scale and checks it on mocks, but it assumes a MOND-type law and has no halo mocks.

* [A 2016 study](https://arxiv.org/abs/1607.01800) gave mock galaxies the visible matter of SPARC and varied their halos. Standard dark matter predicted too much scatter. It had no mocks of a law.

**Not new:** measuring hidden scatter between galaxies, checking it on mock galaxies, comparing it with the scatter expected from standard halos, or using machine learning to look for extra information.

**Possibly new:** the combination of three things.

* The law is unknown and learned from the galaxies themselves
* Mock universes include laws, slaved halos and independent halos
* The result is on a scale where 0 means nothing hidden and 1 means standard halo scatter

I screened 450 citing papers and found no example of this combination. A separate Elicit search found none either. Confidence is moderate, because older papers and different wording are easy to miss. See [the novelty search](novelty-search.md).

These published results mean the SPARC analysis cannot be fully blind.

## Data

* **SPARC:** 175 galaxies, public. Used for development.
* **WALLABY pilot releases:** about 236 kinematic models, public.
* **Apertif:** 568 galaxies with [new rotation curves](https://www.aanda.org/articles/aa/full_html/2026/10/aa61305-26/aa61305-26.html) (October 2026). Most have only 3 or 4 points each, and mass models are not included. I did not confirm where the data is hosted.
* **MIGHTEE-HI and LADUMA:** [130 galaxies](https://arxiv.org/abs/2608.03576) with resolved stellar masses. The paper indicates that some of the data are available only on request.
* **BIG-SPARC:** about 4,000 galaxies with mass models, [in preparation](https://arxiv.org/abs/2411.13329). I found no public release. This is the best sealed final test.

## Computing

Each network trained in under 9 minutes on two ordinary processor cores. No HPC is needed for Stages 0 to 3. One GPU would help later, for thousands of galaxies per universe, more varied universes and repeated training runs.

## Stages

### Stage 0: novelty

* Search citations of arXiv 2303.11314, 2305.19978 and 1803.00022

**Continue if** nobody has published the same test.

**Search result, 30 December 2026:** no match found, and the claim is now narrower. The decision to continue is still open ([#3](https://github.com/Joe-Heffer/neptune-or-vulcan/issues/3)).

### Stage 0.5: is there enough power?

* Measure the hidden scatter in simulated galaxies that contain dark matter, such as [NIHAO](https://arxiv.org/abs/1902.06751), IllustrisTNG or EAGLE. This sets the *s* to expect. It may be below 1, because halos and galaxies grow together
* Tighten the slaved and independent mock recipes until their scatter agrees with those simulations
* Forecast the detection rate at the expected *s*, for SPARC and for 4,000 galaxies

**Continue with SPARC if** the forecast detects the expected *s* in at least 80% of mock universes, with 5% false alarms. If only the larger sample passes, publish the forecast and wait for BIG-SPARC. If neither passes, stop and publish the limit.

### Stage 1: a fair opponent

* Write a full hierarchical Bayesian fit with a flexible halo recipe. This is the opponent that matters, and I have not tested it. Include [correlated errors between radii](https://arxiv.org/abs/2612.25635)
* Broaden the mock universes: more laws, halo shapes, error models and selection effects. Vary the size and length of errors shared between neighbouring radii, which are fixed at present
* Check whether *s* depends on galaxy mass, as [simulated scatter does](https://arxiv.org/abs/1902.06751)

**Continue if** false alarms stay below 10% in every stress test. If the Bayesian fit matches the transformer, use the fit and drop the network. The physics question stays the same.

### Stage 2: cases with known answers

* Simulated planetary systems with a hidden planet (Neptune) or a changed law (Mercury)
* The simulated galaxies from Stage 0.5, now with realistic errors, run through the finished method

**Continue if** the method gets the known cases right and recovers the *s* measured directly in the simulated galaxies.

### Stage 3: SPARC

* Fix and publish the analysis plan, then open the measured velocities

### Stage 4: BIG-SPARC

* Run the unchanged method on the sealed sample when it is released

## What each result would mean

* ***s* near the simulated value:** evidence for matter with its own history, and against the hunch, at least in galaxies.
* ***s* near 0:** visible matter fixes the motion. This fits a modified law, and it also fits dark matter tightly tied to visible matter. It would challenge standard galaxy formation without proving a new law.
* **In between, or unstable:** report an upper limit and which errors must shrink.

The test covers rotating disc galaxies only. Galaxy clusters and the microwave background are separate evidence for dark matter, and this does not address them. It says nothing about dark energy.

## Limits of the forecast

* The same simulator made the training and test universes, so the detection rates are optimistic
* Random halo scatter is treated as unrelated to anything visible
* Selection effects are left out
* One network size and one training run per method. The loss was still falling when training stopped

## Code

* `scripts/hidden_state_forecast.py`: mock physics and error model
* `scripts/hidden_state_recovery.py`: the simple fit
* `scripts/universe_transformer.py`: networks and stress tests
* `scripts/scatter_scale.py`: converts *s* into scatter in dex
* `scripts/simple_fit_comparison.py`: the simple fit on the networks’ test universes
* `scripts/citation_search.py`: collects papers citing the three seed papers

SPARC tables came from the public [RARinterpret](https://github.com/Richard-Sti/RARinterpret) repository.
