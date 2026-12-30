# Method

This project reduces the Neptune-versus-Vulcan question to one calibrated number, $s$: the strength of hidden, per-galaxy variation that cannot be predicted from visible matter or measurement error.

* $s = 0$: visible matter fixes the motion (a modified law, or dark matter completely slaved to visible matter).
* $s = 1$: galaxies differ as much as standard $\Lambda$CDM dark matter halos are assumed to.

## Four mock universe families

The simulator in `scripts/hidden_state_forecast.py` and `scripts/universe_transformer.py` builds mock universes on the real radii, visible-matter profiles, and quoted errors of 131 SPARC galaxies (3,034 data points). Measured velocities (`Vobs`) are never loaded.

| Universe family | Key in code | True $s$ | Physical meaning |
| :--- | :--- | :---: | :--- |
| Modified law | `law` | $0$ | Radial acceleration follows a fixed function of visible acceleration $g_{\mathrm{bar}}$. |
| Law with external field | `law+field` | $0$ | As above, plus an external-field effect parameter drawn per galaxy. |
| Slaved halo | `slaved` | $0$ | Dark matter exists, but halo mass and concentration are fixed entirely by stellar mass. |
| Independent halo | `halo` (and `cored`) | $s \approx 1$ | NFW (or cored) halo whose mass and concentration scatter independently at fixed stellar mass. |

In the feasibility transformer, `universe_transformer.py` varies the law shape, acceleration scale $a_0$, stellar mass-to-light ratio offset, halo-to-stellar-mass relation, concentration–mass relation, core radius, and error amplitudes *from universe to universe*. A network therefore cannot memorize one fixed law—it has to infer each universe's law directly from its 131 galaxies before estimating what residual structure remains.

## The residual covariance model

For a single galaxy's catalogued $\log_{10}(g_{\mathrm{obs}})$ residuals given its visible matter, the linearized model in `hidden_state_forecast.py` decomposes the covariance into nuisance error modes plus a halo-scatter component scaled by $\lambda = s^2$:

$$
\Sigma = \Sigma_{\text{noise}} + \Sigma_{\text{inc}} + \Sigma_{D} + \Sigma_{M/L} + \Sigma_{\text{gas}} + \Sigma_{\text{wiggles}} + \lambda \, \Sigma_{\text{halo}}
$$

* $\Sigma_{\text{noise}}$: velocity uncertainty propagated in quadrature with a $1\,\mathrm{km\,s^{-1}}$ floor.
* $\Sigma_{\text{inc}}$ and $\Sigma_{D}$: correlated shifts from inclination ($i \pm \sigma_i$) and distance ($D \pm \sigma_D$).
* $\Sigma_{M/L}$ and $\Sigma_{\text{gas}}$: disc mass-to-light, bulge mass-to-light, and HI gas scaling uncertainties.
* $\Sigma_{\text{wiggles}}$: local non-circular motions (bars, warps, streaming) modeled as a Gaussian kernel of $0.03\text{ dex}$ amplitude over one disc scale length $R_d$.
* $\Sigma_{\text{halo}}$: rank-2 outer-product covariance from independent perturbations to halo mass ($\Delta \log M_h$) and concentration ($\Delta \log c$).

In the forecast script, the Fisher information matrix tracks how precisely $\lambda$ can be recovered when the nuisance error amplitudes are known exactly, known to $\sim 30\%$, or completely free.

## Why simpler measures fail

Two natural baselines fail for distinct, instructive reasons:

### 1. Inner-to-outer prediction is swamped by nuisance errors

A tempting first measure is the mutual information $I(\text{inner}; \text{outer} \mid \text{visible})$ between the inner and outer halves of a galaxy's rotation curve. However, galaxy-wide errors in distance, inclination, and stellar mass-to-light induce that exact correlation even when no halo exists:

* **No halo:** $\sim 1.8$ bits per galaxy from measurement errors alone.
* **With halo:** $\sim 2.15$ bits per galaxy total.

*(Numbers as summarized in [the research plan](plan.md#what-i-learned).)*

### 2. The simple REML fit is misled by model mismatch

The baseline in `scripts/hidden_state_recovery.py` fits a flexible spline-and-polynomial mean relation in visible quantities (`g_bar`, `L`, `R_eff`, `R / R_d`, `M_HI`) and maximizes the restricted likelihood over the covariance amplitudes with a $\sim 30\%$ log-prior on error sizes.

When tested on the same varied mock universes (`results/2026-12-30-feasibility.txt`), its average law cannot capture the shape of a slaved halo. It absorbs the systematic mismatch into the halo-scatter term and reports:

* `law` ($s = 0$): median $0.05$ (`0.03–0.22`)
* `slaved` ($s = 0$): median **$1.54$** (`1.26–1.96`)
* `halo s=1`: median $1.91$ (`1.65–2.26`)

Once calibrated to 5% false alarms on slaved universes, the simple fit detects $s = 1$ in only **20%** of mock universes.

## How the universe transformer works

Instead of fitting one fixed mean law, `scripts/universe_transformer.py` treats **one entire mock universe** (131 galaxies) as a single training example. Each galaxy is summarized into `NB = 8` radial bins (subsampled up to `K = 24` points) of residual acceleration relative to a reference RAR curve, binned uncertainty, and static properties (`g_bar`, `R/R_d`, luminosity, `R_eff`, `M_HI`, `R_d`, fractional distance and inclination error sensitivity, and bulge fraction).

```mermaid
flowchart LR
    subgraph Input["One Mock Universe (131 galaxies)"]
        G["Per-galaxy tokens<br/>8 radial residual bins + 8 error bins<br/>+ static visible & error features"]
    end

    G --> E["2-layer MLP Encoder<br/>D0 -> 128 -> H=64"]

    subgraph Blocks["3x Pre-LN Residual Blocks (same budget)"]
        A["Attention mode<br/>4-head cross-galaxy self-attention"]
        P["Pooling mode (ablation)<br/>Pointwise gated MLP, no galaxy mixing"]
    end

    E --> A
    E --> P
    A --> Pool["Universe Readout<br/>Concat mean + std across 131 galaxies"]
    P --> Pool
    Pool --> Head["Head: predicted s and log-scale uncertainty"]
```

Both models share the same width (`H = 64`), depth (3 blocks), batch size (`B = 32` universes/step), optimizer (AdamW with cosine schedule and gradient clipping), and training budget (6,000 steps). They are trained with a heteroscedastic Gaussian negative log-likelihood on $s$.

**Why attention has a clear job:** in `attention` mode, each galaxy attends to the other 130 galaxies in its universe, inferring that universe's shared law and nuisance error calibration before summarizing what per-galaxy scatter remains. In `pooling` mode, galaxies cannot compare notes until the final mean/std readout—and detection power against slaved halos collapses from **84%** to **17%**.
