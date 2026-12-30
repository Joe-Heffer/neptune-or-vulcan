# Novelty search

30 December 2026. Stage 0 of [the plan](plan.md), for issue #1.

## Result

I found no paper that runs the same test. One paper from this month comes close, and several others cover parts of it. The original novelty claim was too broad, so the plan now makes a narrower one.

**Stage 0 passes, with moderate confidence.** The search had gaps, listed below.

## Closest matches

| Paper | What it shares | What it leaves open |
|---|---|---|
| [da Silva 2026, 2612.25635](https://arxiv.org/abs/2612.25635) | Infers one number for hidden galaxy-to-galaxy variation (the scatter in the acceleration scale *a*₀) in 153 SPARC galaxies. Checks it on mocks with zero and with 0.15 dex of added scatter | Assumes a MOND-type law, trying three fixed shapes. No mocks with dark halos, slaved or independent, so the scatter is not on a scale where 1 means standard halos |
| [Desmond 2023, 2303.11314](https://arxiv.org/abs/2303.11314) | Fits the law, its intrinsic scatter and every galaxy’s distance, inclination and stellar mass together. Validated on mocks | Scatter belongs to points, not galaxies. Assumes a family of laws. No halo mocks |
| [Stiskalek and Desmond 2023, 2305.19978](https://arxiv.org/abs/2305.19978) | Uses machine learning, with mocks, to ask whether anything beyond visible matter’s acceleration predicts motion | Tests only catalogued properties. A hidden property that correlates with none of them would be missed |
| [2601.07799](https://arxiv.org/abs/2601.07799) (2026) | Simulation-based inference on SPARC, including the scatter between galaxies and halos | Assumes dark matter throughout. Uses each galaxy’s maximum velocity, not the full curve |
| [Stone and Courteau 2019, 1908.06105](https://arxiv.org/abs/1908.06105) | Subtracts simulated measurement error to get the intrinsic scatter, and compares it with standard dark matter predictions | Uses stars only. Scatter belongs to points. Does not cite the three seed papers |
| [Sosna 2026, 2608.08945](https://arxiv.org/abs/2608.08945) | Asks how much per-galaxy variation the measurement uncertainties could hide | Tests named structural properties, not hidden ones |

Other groups of related work:

* **Is the acceleration scale the same in every galaxy?** [Marra et al. 2020](https://arxiv.org/abs/2002.03946) say no at over 5σ. [Li et al. 2021](https://arxiv.org/abs/2101.11644) show the same method would also make Newton’s constant vary, so the error model is at fault.
* **Law against halo, galaxy by galaxy.** Examples are [2401.10202](https://arxiv.org/abs/2401.10202), [2610.05871](https://arxiv.org/abs/2610.05871) and [2610.33157](https://arxiv.org/abs/2610.33157). These compare fits and do not measure hidden information.
* **Neural networks on rotation curves.** [2412.03547](https://arxiv.org/abs/2412.03547) trains on simulated curves to infer halo parameters, and [2404.05833](https://arxiv.org/abs/2404.05833) models curves one galaxy at a time. I found none that compares galaxies with one another to learn the law.

## What this changes

* **Correlated errors matter most.** da Silva finds that errors shared between neighbouring radii create 0.38 to 0.52 dex of false scatter when ignored. Our mocks include such errors, but at a fixed size (0.03 dex in acceleration over one disc scale length). Stage 1 should vary both the size and the length.
* **The opponent has a template.** The Stage 1 Bayesian fit should include da Silva’s correlated-noise model, with a flexible law and halos added.
* **The analysis is less blind.** da Silva reports 0.19 dex of scatter left in SPARC after allowing for correlated errors, and a trend with surface brightness. The author says rotation-curve systematics could explain it. We now know this, so the analysis plan must be fixed without tuning towards it. No measured velocity was loaded for this search.

## Method

I collected papers citing the three seed papers, merged duplicates, and got 450 records.

| Seed | Records |
|---|---|
| 2303.11314 | 71 |
| 2305.19978 | 36 |
| 1803.00022 | 404 |

* **Sources:** OpenAlex, INSPIRE and Semantic Scholar, through `scripts/citation_search.py`
* **Screening:** I read every title, searched the abstracts of many records for terms such as “mock”, “hidden”, “hierarchical” and “neural”, and read about 40 abstracts
* **Closer reading:** I read most of da Silva 2026, and searched or read parts of the other papers in the table
* **Papers that do not cite the seeds:** six arXiv abstract searches and two web searches
* **Full list:** [results/2026-12-30-citing-papers.csv](../results/2026-12-30-citing-papers.csv)

To repeat the collection, run `python scripts/citation_search.py citations.json`. Semantic Scholar limits anonymous requests and may fail for some seeds. The saved list merges two runs because of this.

## Gaps

* **NASA ADS, Dimensions and Elicit were not used.** The issue named these. ADS needs an API key, which I did not have, and I did not try the other two. A check of the ADS citation lists would close this gap
* 21 records had no abstract in these sources and were judged by title
* One person’s wording may not match another’s. A similar test described in different terms could have been missed
* Many of the 2026 records are self-published on Zenodo and not peer reviewed. I screened these lightly
* da Silva 2026 is an unreviewed preprint by an independent researcher
