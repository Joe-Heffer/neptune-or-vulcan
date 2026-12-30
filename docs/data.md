# Data & Literature

All data tables are kept out of version control (`data/` is gitignored) and fetched locally when needed.

## Galaxy rotation-curve datasets

| Dataset | Galaxies | Mass models | Availability | Role in this project |
| :--- | :---: | :---: | :--- | :--- |
| **[SPARC](https://arxiv.org/abs/1606.09251)** | 175 total<br/>*(131 in mock sample, 3,034 radii)* | Yes | Public (fetched via [RARinterpret](https://github.com/Richard-Sti/RARinterpret)) | Development sample. Quality cuts: `Q <= 2`, `i >= 30°`, `>= 8` radial points. `Vobs` stays unopened until Stage 3. |
| **WALLABY pilot releases** | ~236 kinematic models | — | Public | Potential auxiliary validation sample. |
| **[Apertif](https://www.aanda.org/articles/aa/full_html/2026/10/aa61305-26/aa61305-26.html)** | 568 | No (3–4 points each) | Hosting not yet confirmed | Limited radial sampling; noted for reference (October 2026). |
| **[MIGHTEE-HI/LADUMA](https://arxiv.org/abs/2608.03576)** | 130 | Yes, resolved stellar mass | Partly public, some on request | Possible independent check. Not yet requested. |
| **[BIG-SPARC](https://arxiv.org/abs/2411.13329)** | ~4,000 | Yes | In preparation (no public release found) | Sealed final test sample (Stage 4). |

!!! note "Scope"
    This test covers rotating disc galaxies only. Galaxy clusters and the cosmic microwave background provide separate evidence for dark matter that this analysis does not address, and it says nothing about dark energy.

## Prior literature

Key papers shaping the question, error-budget caveats, and novelty check:

| Reference | Summary | Link |
| :--- | :--- | :--- |
| **arXiv:2303.11314** (2023) | Measures an intrinsic scatter of 0.034 dex in the radial acceleration relation. | [arXiv:2303.11314](https://arxiv.org/abs/2303.11314) |
| **arXiv:1803.00022** (2018) | Reports earlier work in which standard dark matter models overpredict RAR scatter by about 3.5&sigma;. | [arXiv:1803.00022](https://arxiv.org/abs/1803.00022) |
| **arXiv:2305.19978** (2023) | Machine-learning search finding no additional galaxy property that tightens the RAR. | [arXiv:2305.19978](https://arxiv.org/abs/2305.19978) |
| **arXiv:2610.05871** (Oct 2026) | Fits dark matter halos and modified dynamics to all 175 SPARC galaxies; finds neither clearly ahead. | [arXiv:2610.05871](https://arxiv.org/abs/2610.05871) |
| **arXiv:2608.08945** (2026) | Audit showing that adjusting stellar mass galaxy by galaxy can create false structure in the residuals. | [arXiv:2608.08945](https://arxiv.org/abs/2608.08945) |
| **arXiv:1902.06751** (2019) | NIHAO dark matter simulations give 0.079 dex of RAR scatter, rising towards low mass. | [arXiv:1902.06751](https://arxiv.org/abs/1902.06751) |
| **arXiv:2102.13116** (2021) | Mock catalogue in which RAR scatter comes mainly from halo mass and concentration. | [arXiv:2102.13116](https://arxiv.org/abs/2102.13116) |
| **arXiv:2608.03576** (2026) | 0.096 dex of intrinsic RAR scatter in 130 gas-selected galaxies. | [arXiv:2608.03576](https://arxiv.org/abs/2608.03576) |
| **arXiv:2612.25635** (Dec 2026) | Galaxy-to-galaxy scatter in *a*&#8320; with correlated errors, checked on mocks. The closest match. | [arXiv:2612.25635](https://arxiv.org/abs/2612.25635) |
| **arXiv:1412.3767** (2014) | Describes the idea of a hidden degree of freedom per galaxy. | [arXiv:1412.3767](https://arxiv.org/abs/1412.3767) |

**Novelty assessment:** a search of 450 citing papers, an Elicit search and a Consensus search found no example of the full test. The claim is now narrower, and the decision to continue is still open. See [the novelty search](novelty-search.md).
