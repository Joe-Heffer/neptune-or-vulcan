# Novelty search

30 December 2026. Stage 0 of [the plan](plan.md), for issue #1.

## Result

I found no paper that runs the same test, and an Elicit search agreed. One paper from this month comes close, and several others cover parts of it. The original novelty claim was too broad, so the plan now makes a narrower one.

**The search supports continuing, with moderate confidence.** It had gaps, listed below. The decision is [issue #3](https://github.com/Joe-Heffer/neptune-or-vulcan/issues/3), after [asking Harry Desmond](https://github.com/Joe-Heffer/neptune-or-vulcan/issues/2).

## Closest matches

| Paper | What it shares | What it leaves open |
|---|---|---|
| [da Silva 2026, 2612.25635](https://arxiv.org/abs/2612.25635) | Infers one number for hidden galaxy-to-galaxy variation (the scatter in the acceleration scale *a*₀) in 153 SPARC galaxies. Checks it on mocks with zero and with 0.15 dex of added scatter | Assumes a MOND-type law, trying three fixed shapes. No mocks with dark halos, slaved or independent, so the scatter is not on a scale where 1 means standard halos |
| [Desmond 2023, 2303.11314](https://arxiv.org/abs/2303.11314) | Fits the law, its intrinsic scatter and every galaxy’s distance, inclination and stellar mass together. Validated on mocks | Scatter belongs to points, not galaxies. Assumes a family of laws. No halo mocks |
| [Stiskalek and Desmond 2023, 2305.19978](https://arxiv.org/abs/2305.19978) | Uses machine learning, with mocks, to ask whether anything beyond visible matter’s acceleration predicts motion | Tests only catalogued properties. A hidden property that correlates with none of them would be missed |
| [2601.07799](https://arxiv.org/abs/2601.07799) (2026) | Simulation-based inference on SPARC, including the scatter between galaxies and halos | Assumes dark matter throughout. Uses each galaxy’s maximum velocity, not the full curve |
| [Desmond 2016, 1607.01800](https://arxiv.org/abs/1607.01800) | Gives mock galaxies the same visible matter as SPARC and halos that vary, including a case with no scatter in the link between galaxy and halo mass. Compares the predicted scatter with SPARC | Standard dark matter only, with no mocks of a law. Compares summary statistics and does not infer one number for hidden variation. Does not cite the seed papers, as it is older |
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
* **Full list:** [results/2026-12-30-citing-papers.csv](https://github.com/Joe-Heffer/neptune-or-vulcan/blob/main/results/2026-12-30-citing-papers.csv)

To repeat the collection, run `python scripts/citation_search.py citations.json`. Semantic Scholar limits anonymous requests and may fail for some seeds. The saved list merges two runs because of this.

## Elicit search

An Elicit report on the project’s question, run on 30 December 2026, returned nine distinct papers. It found no study that uses simulation-based inference, neural networks or mocks of both a law and independent halos to separate the two cases.

* **Already in the citation list:** Desmond 2023, Marra et al. 2020, Rodrigues et al. 2018 ([1806.06803](https://arxiv.org/abs/1806.06803)), Ren et al. 2018 ([1808.05695](https://arxiv.org/abs/1808.05695)) and da Silva’s October paper ([2610.05871](https://arxiv.org/abs/2610.05871))
* **Already found another way:** Stone and Courteau 2019
* **New and close:** Desmond 2016, added to the table above
* **New, less close:** Lelli et al. 2016 ([1610.08981](https://arxiv.org/abs/1610.08981)) finds that measurement error drives most of the scatter. Cardone and Del Popolo 2012 ([1209.1524](https://arxiv.org/abs/1209.1524)) find that acceleration scales vary weakly with halo mass, for an assumed halo profile

**Treat the report’s conclusion with caution.** It says the evidence shows that visible matter does not fully determine motion. That goes further than the papers support:

* It relies on da Silva’s October paper and missed the December one, which corrects it. The later paper finds that most of the spread in *a*₀ came from ignoring correlated errors
* It does not include Li et al. 2021, which disputes the method behind the claims that *a*₀ varies
* Desmond 2023 finds that extra measurement uncertainty could reduce the intrinsic scatter to zero

## Consensus search

A second AI search, with Consensus, was run on whether galaxy-to-galaxy scatter in the acceleration relation has been measured at fixed visible mass. I checked the papers below against their abstracts, and in places their full text. **I found none that runs our test.**

| Paper | What it finds | Why it matters here |
|---|---|---|
| [Dutton et al. 2019, 1902.06751](https://arxiv.org/abs/1902.06751) | NIHAO simulations with dark matter give 0.079 dex of scatter, about 0.04 dex in massive galaxies and 0.11 dex in small ones. Observations show a similar trend. The authors say this strongly disfavours MOND | A simulated case with dark matter for Stage 2. Scatter may depend on mass, and one value of *s* would average over that |
| [Paranjape and Sheth 2021, 2102.13116](https://arxiv.org/abs/2102.13116) | About 342,000 mock central galaxies in standard dark matter. The full text attributes the scatter mainly to differences in halo mass and concentration | The same two halo properties that define our *s* |
| [Vărăşteanu et al. 2026, 2608.03576](https://arxiv.org/abs/2608.03576) | 130 galaxies selected by their gas, with stellar mass resolved by radius, give 0.096 dex of intrinsic scatter | A possible independent sample |

Dutton et al. and Vărăşteanu et al. were already in the citation list, and I had not picked them out.

The search also returned work already covered here: Desmond 2023, Stiskalek and Desmond 2023, Li et al. 2018, da Silva’s two papers and [2412.03547](https://arxiv.org/abs/2412.03547).

Other results are less close:

* [Santos and Felizardo 2026](https://doi.org/10.3390/particles9030070) use symbolic regression to recover a relation like the radial acceleration relation from SPARC
* Self-published Zenodo records by [Radcliffe](https://doi.org/10.5281/zenodo.19268221), [Kusaka](https://doi.org/10.5281/zenodo.21596826) and [Pruyn](https://doi.org/10.5281/zenodo.20693031) fit or analyse SPARC. They state no peer review. Radcliffe reports that the size of a point’s deviation from the relation can be predicted from galaxy properties

## Gaps

* **The Elicit search was by question, not by citation.** NASA ADS and Dimensions were not used. ADS needs an API key, which I did not have, and I did not try Dimensions
* The citation search only finds papers newer than the seeds. It missed Desmond 2016, so other older papers may be missing too
* 21 records had no abstract in these sources and were judged by title
* One person’s wording may not match another’s. A similar test described in different terms could have been missed
* Many of the 2026 records are self-published on Zenodo and not peer reviewed. I screened these lightly
* da Silva 2026 is an unreviewed preprint by an independent researcher
