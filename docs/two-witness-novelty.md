# Citation search: the two-witness test

30 December 2026. Prior-art check for [the two-witness proposal](two-witness.md).

## Result

I found no paper that takes disc galaxies, measures how far their rotation is from the average at fixed visible mass, and compares their weak lensing. One paper did the same kind of comparison for bulge-dominated galaxies, so **the measurement method itself is not new**.

**The search supports continuing with a narrower claim, with moderate confidence.**

## Closest matches

| Paper | What it shares | What it leaves open |
|---|---|---|
| [van Uitert et al. 2012, 1211.0543](https://arxiv.org/abs/1211.0543) | Removes the lensing trend with stellar mass, then compares high and low velocity dispersion. Finds a weak hint that each holds information the other lacks | Bulge-dominated galaxies. Asks which property traces lensing best, with no mocks of a law or of halos |
| [2010.00693](https://arxiv.org/abs/2010.00693) (2020) | Compares central velocity dispersion with the motion of satellite galaxies, a second witness other than lensing. Finds a tight link for red and blue galaxies | Binned by dispersion, not at fixed visible mass. Dispersion is not disc rotation |
| [Reyes et al. 2011, 1110.4107](https://arxiv.org/abs/1110.4107) | Combines disc rotation and lensing | Averages in stellar mass bins |
| [Brouwer et al. 2021, 2106.11677](https://arxiv.org/abs/2106.11677) | Lensing differs by at least 6σ between galaxy types of equal stellar mass | Splits by type and colour, not motion |
| [Mistele et al. 2024, 2406.09685](https://arxiv.org/abs/2406.09685) | Lensing speeds follow the relation between visible mass and rotation speed | Binned by mass |
| [Charlton et al. 2017, 1707.04924](https://arxiv.org/abs/1707.04924) | Halo mass depends on galaxy size at fixed stellar mass | Size, not motion |
| [2411.07525](https://arxiv.org/abs/2411.07525) (2025) | Halo mass depends on galaxy shape at fixed stellar mass | Massive galaxies, and shape, not motion |

An [unrefereed pilot](https://doi.org/10.5281/zenodo.19154823) on Zenodo compares the lensing of disc galaxies by stellar age and reports 1.6σ. It does not use rotation.

## What this changes

* **The claim is narrower.** It is now the use of disc rotation, the scale against mocks of a law and of halos, and the model of the leak from visible mass errors.
* **Isolation matters.** [2612.18036](https://arxiv.org/abs/2612.18036) (December 2026) finds that choosing isolated galaxies by photometric redshift distorts lensing at large radii. Use spectroscopic redshifts. The forecast leaves this out.
* **Satellite motion is a possible third witness.** It does not depend on galaxy shape measurements.

## Method

I collected papers citing seven seeds, merged duplicates, and got 959 records. The last two seeds were added because a paper making this split would probably cite them.

| Seed | Subject | Records |
|---|---|---|
| 1110.4107 | Disc rotation and lensing | 174 |
| 1211.0543 | Stellar mass or velocity dispersion | 16 |
| 1707.04924 | Halo mass and galaxy size | 24 |
| 2106.11677 | Lensing acceleration relation | 256 |
| 2406.09685 | Lensing rotation curves | 224 |
| 1004.4626 | Links between galaxy motion and halos | 194 |
| 1509.06762 | Halo mass and galaxy colour | 221 |

* **Sources:** OpenAlex, INSPIRE and Semantic Scholar. INSPIRE has no record of 1707.04924
* **Screening:** a keyword filter for lensing or satellite motion together with galaxy motion or scatter left 236 papers. I read those titles and 18 abstracts. I also read the titles of papers on rotation and halo mass that do not mention lensing
* **Papers that do not cite the seeds:** ten arXiv abstract searches, and the four web searches made for the proposal
* **Full text:** keyword searches of 1110.4107, 1211.0543, 2010.00693 and 2612.18036, not full readings
* **Full list:** [results/2026-12-30-two-witness-citing-papers.csv](https://github.com/Joe-Heffer/neptune-or-vulcan/blob/main/results/2026-12-30-two-witness-citing-papers.csv)

To repeat the collection, run `python scripts/citation_search.py citations.json two-witness`. Semantic Scholar limits anonymous requests. It refused one seed at first, and I fetched that one again and merged it.

## Gaps

* The split could be a side result inside a paper whose abstract does not mention it
* 22 records have no abstract and were screened by title only
* Titles removed by the keyword filter were not all read
* Theses are poorly covered
