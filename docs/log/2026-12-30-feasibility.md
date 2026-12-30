# 2026-12-30 · Feasibility Test <span class="nv-badge nv-badge-sim">Sim</span>

First end-to-end feasibility check using simulated universes built on 131 SPARC galaxies (`Q <= 2`, `i >= 30°`, `>= 8` radial points). Measured velocities (`Vobs`) remain unopened.

## What was run

* Trained two matched JAX networks (`H = 64`, 3 blocks, 6,000 steps, batch size 32 universes):
  * `attention`: 4-head cross-galaxy self-attention (`495 s`, final loss `-1.891`).
  * `pooling`: same-size pointwise gated MLP without galaxy mixing (`356 s`, final loss `-1.529`).
* Evaluated both on 400 mock universes per case and 300 per stress test.
* Evaluated the simple REML fit (`hidden_state_recovery.py`) on 40 matching mock universes per case.

Full raw log: [`results/2026-12-30-feasibility.txt`](https://github.com/Joe-Heffer/neptune-or-vulcan/blob/main/results/2026-12-30-feasibility.txt).

## Key observations

1. **Detection power on slaved halos (5% false alarms):**
   * Attention: **84%** at $s = 1$, **29%** at $s = 0.5$.
   * Simple REML fit: **20%** at $s = 1$, **10%** at $s = 0.5$.
   * Pooling (no attention): **17%** at $s = 1$, **7%** at $s = 0.5$.
2. **Simple fit bias:** REML returned $s = 1.54$ (`1.26–1.96`) on slaved halos where the truth is $0$, because its average mean relation cannot represent a slaved halo.
3. **Stress-test vulnerability:** Out-of-distribution shifts inflated attention false alarms on slaved universes from 5% to **19%** (halo mass tied to galaxy size), **23%** (non-circular motions doubled), and **38%** (catalogue errors 1.5× too small).

## Limits noted

* Training and test universes came from the same simulator, making in-distribution detection rates optimistic.
* Random halo scatter was treated as independent of visible properties, and selection effects were omitted.
* Single network size and single random seed per method; training loss was still falling at step 6,000.

## Next steps

* Complete **Stage 0** citation search (`#1`–`#3`) to check novelty before investing in Stage 1.
* Build the full hierarchical Bayesian fit (`#5`) and broaden the simulator until stress-test false alarms stay below 10% (`#6`, `#7`).
