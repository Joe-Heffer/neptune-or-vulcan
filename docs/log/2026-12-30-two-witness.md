# 2026-12-30 · A second witness for hidden mass <span class="nv-badge nv-badge-sim">Sim</span>

A search for a new question that avoids the two main weaknesses of *s*: errors that look like hidden information, and no way to tell a law from a slaved halo.

## What was run

`scripts/gas_loss_check.py` and `scripts/two_witness_forecast.py`. Measured velocities were not loaded.

## What happened

* **Gas loss: set aside.** The predicted shift is about 0.03 dex in small galaxies and near zero in massive ones.
* **Globular clusters, simple version: failed.** I expected the errors in rotation and cluster counts to be independent. They are not, because stellar mass and distance errors affect both. A law gave 64% false alarms.
* **Globular clusters with a radial pattern: promising.** 2% false alarms for a law and 97% detection of *s* = 1, with 131 galaxies.
* **A false lead.** An early version seemed to detect slaved halos in about half of universes. A check with the shared errors turned off showed that much of this came from a poorly fitted average relation. The final version predicts each galaxy from the others, and an exact calculation shows that part of the effect is physical and depends on the halo recipe.

## Decisions proposed

* Consider the [cluster question](../research-question.md) as a companion to *s*
* First tackle stellar mass errors that grow outwards, which give 74% false alarms
