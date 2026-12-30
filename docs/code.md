# Code & Reproducibility

Every feasibility number can be reproduced on two CPU cores with no HPC cluster. Each network trains in under 9 minutes.

## Environment setup

```bash
python -m venv .venv && . .venv/bin/activate
pip install -r requirements.txt
scripts/get_data.sh
pytest
```

Core dependencies in `requirements.txt`: `numpy`, `scipy`, `jax`, `optax`, and `pytest`.

## Running the feasibility pipeline

```bash
cd scripts
DATA=../data/RARinterpret/data

# 1. Toy forecast: inner-to-outer mutual information & Fisher uncertainties
python hidden_state_forecast.py $DATA

# 2. Simple REML recovery baseline (4 parallel mock sets per case)
python hidden_state_recovery.py $DATA 4

# 3. Universe-level neural networks (attention vs. pooling ablation)
python universe_transformer.py $DATA attention 900 6000
python universe_transformer.py $DATA pooling   900 6000

# 4. Run the simple REML fit on the exact same mock universes as step 3
python simple_fit_comparison.py $DATA 40

# 5. What s means in dex
python scatter_scale.py $DATA
```

Outputs saved to `results/` are plain text logs; binary arrays (`*.npy`, `*.npz`, `*.pkl`) and downloaded data (`data/`) are ignored by Git.

## Module reference

| File | Lines | Purpose |
| :--- | :---: | :--- |
| `scripts/get_data.sh` | 6 | Clones `Richard-Sti/RARinterpret` (shallow) into `data/RARinterpret`. |
| `scripts/hidden_state_forecast.py` | 104 | Loads SPARC visible-matter tables (skipping `Vobs`), defines `law`, `slaved`, `halo`, and `cored` physics, error Jacobians, inner-to-outer bit counts, and Fisher matrix. |
| `scripts/hidden_state_recovery.py` | 55 | Flexible spline + polynomial mean fit with REML variance-component estimation and ~30% log-prior on nuisance error amplitudes. |
| `scripts/universe_transformer.py` | 89 | JAX/Optax universe-level simulator and training loop comparing 4-head cross-galaxy `attention` against same-size `pooling`, plus distribution-shift stress tests. |
| `scripts/scatter_scale.py` | 90 | Converts *s* into scatter in dex, using error-free mocks. |
| `scripts/simple_fit_comparison.py` | 25 | Draws JAX mock universes matching `universe_transformer.py` and evaluates `hidden_state_recovery.py` across 40 universes per case. |
| `tests/test_forecast.py` | 52 | Verifies sample size (`131` galaxies, `3,034` points), blinding (`"Vobs" not in t`), slaved-halo invariance, and Newtonian limit of `law`. |

## Automated blinding check

`tests/test_forecast.py` skips cleanly if `data/RARinterpret/data` has not been fetched yet. Once SPARC tables are present, `pytest` asserts:

1. Exact mock sample size: **131 galaxies**, **3,034 radial points**.
2. **Blinding invariant:** `"Vobs" not in t` for every loaded galaxy dictionary.
3. `slaved` ignores halo mass and concentration offsets (`q[5:]`), while `halo` responds to them.
4. `law` approaches the Newtonian limit at high acceleration ($10^4 a_0$).
5. `scatter_scale.py` gives zero scatter for a law, and hidden scatter that grows with $s$.
