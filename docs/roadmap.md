# Roadmap & Issues

Progress is organized into gated stages, tracked live in [GitHub Issues](https://github.com/Joe-Heffer/neptune-or-vulcan/issues) (overview: [#17](https://github.com/Joe-Heffer/neptune-or-vulcan/issues/17)).

!!! warning "Blinding Protocol"
    **Do not load measured galaxy velocities (`Vobs`) until Stage 3.** This rule is enforced in code inside `scripts/hidden_state_forecast.py` (which skips the `Vobs` column when parsing `MassModels_Lelli2016c.txt`) and verified automatically by `tests/test_forecast.py::test_measured_velocities_are_not_loaded`.

    Because published papers already report the tightness of the radial acceleration relation, the eventual SPARC analysis cannot be *fully* blind—which is why BIG-SPARC is reserved as the sealed final test.

---

## Stage 0 — Novelty

**Continue if** nobody has published the same blind test of hidden per-galaxy information with an unknown law, calibrated on universes where the answer is known.

| Issue | Task | Type |
| :---: | :--- | :--- |
| [#1](https://github.com/Joe-Heffer/neptune-or-vulcan/issues/1) | Search citations for an existing version of this test (`2303.11314`, `2305.19978`, `1803.00022`) | Research |
| [#2](https://github.com/Joe-Heffer/neptune-or-vulcan/issues/2) | Ask Harry Desmond whether this has been done | Research |
| [#3](https://github.com/Joe-Heffer/neptune-or-vulcan/issues/3) | Decision: is the test new enough to continue? | Decision |

## Stage 0.5: Is there enough power?

**Continue with SPARC if** the forecast detects the expected $s$ in at least **80%** of mock universes, with 5% false alarms. A [first comparison](results/scatter-scale.md) suggests that the expected $s$ may be about 0.5 or less in massive galaxies.

| Issue | Task | Type |
| :---: | :--- | :--- |
| [#11](https://github.com/Joe-Heffer/neptune-or-vulcan/issues/11) | Measure *s* in simulated galaxies that contain dark matter (e.g. NIHAO, IllustrisTNG, EAGLE) | Research |

## Stage 1 — A fair opponent

**Continue if** false alarms stay **below 10%** in every held-back stress test. If the hierarchical Bayesian fit matches the transformer, use the fit and drop the network—the physics question stays the same.

| Issue | Task | Type |
| :---: | :--- | :--- |
| [#4](https://github.com/Joe-Heffer/neptune-or-vulcan/issues/4) | Tidy the feasibility scripts into a tested package | Code |
| [#5](https://github.com/Joe-Heffer/neptune-or-vulcan/issues/5) | Write a full hierarchical Bayesian fit | Code |
| [#6](https://github.com/Joe-Heffer/neptune-or-vulcan/issues/6) | Broaden the mock universes | Code |
| [#7](https://github.com/Joe-Heffer/neptune-or-vulcan/issues/7) | Build a held-back stress-test suite | Code |
| [#8](https://github.com/Joe-Heffer/neptune-or-vulcan/issues/8) | Retrain and measure run-to-run variation | Code |
| [#9](https://github.com/Joe-Heffer/neptune-or-vulcan/issues/9) | Decision: transformer or Bayesian fit? | Decision |

## Stage 2 — Cases with known answers

**Continue if** the method gets the known cases right and recovers the $s$ measured directly in the simulated galaxies.

| Issue | Task | Type |
| :---: | :--- | :--- |
| [#10](https://github.com/Joe-Heffer/neptune-or-vulcan/issues/10) | Test on planetary systems: Neptune or Mercury | Code |
| [#12](https://github.com/Joe-Heffer/neptune-or-vulcan/issues/12) | Decision: can the method recover known answers? | Decision |

## Stage 3 — SPARC <span class="nv-badge nv-badge-blind">Blind</span>

Lock and publish the analysis plan before inspecting a single measured rotation velocity.

| Issue | Task | Type |
| :---: | :--- | :--- |
| [#13](https://github.com/Joe-Heffer/neptune-or-vulcan/issues/13) | Fix and publish the analysis plan | Blinding |
| [#14](https://github.com/Joe-Heffer/neptune-or-vulcan/issues/14) | Open the SPARC velocities and measure *s* | Blinding |

## Stage 4 — BIG-SPARC

Run the unchanged method on the sealed ~4,000-galaxy sample once it is publicly released.

| Issue | Task | Type |
| :---: | :--- | :--- |
| [#15](https://github.com/Joe-Heffer/neptune-or-vulcan/issues/15) | Watch for the BIG-SPARC release | Research |
| [#16](https://github.com/Joe-Heffer/neptune-or-vulcan/issues/16) | Run the unchanged method on BIG-SPARC | Blinding |

---

## Tracking

* [#17 — Project overview and stages](https://github.com/Joe-Heffer/neptune-or-vulcan/issues/17)
