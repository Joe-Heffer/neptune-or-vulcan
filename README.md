# Neptune or Vulcan?

Uranus strayed because of an unseen planet, Neptune. Mercury strayed because the law of gravity needed changing, and the planet proposed to explain it, Vulcan, did not exist. Which kind of problem is dark matter?

This project asks whether a galaxy’s motion holds information that its visible matter does not, after allowing for measurement error. The answer is one number, *s*:

* *s* = 0: visible matter fixes the motion
* *s* = 1: galaxies differ as much as standard dark matter halos are assumed to

A clearly positive *s* would count against a universal law. *s* = 0 would not prove one, because dark matter tied tightly to visible matter gives the same answer.

See [the plan](docs/plan.md) for the method, stages and stop rules. Work is tracked in the issues.

## Status

Feasibility stage, using simulated galaxies only. **The analysis is blind: do not load the measured velocities (`Vobs`) until the analysis plan is fixed.**

With 5% false alarms, a small transformer detected *s* = 1 in 84% of mock universes. The same-size network without attention managed 17% and a simple fit 20%. False alarms rose to between 19% and 38% when the test universes differed from the training ones. [Full output](results/2026-12-30-feasibility.txt).

The mocks need work. With nothing hidden, their slaved halos scatter more than galaxies in the NIHAO simulations. The next step is to [find the *s* to expect](docs/results/scatter-scale.md) before training anything else.

## Run it

```bash
python -m venv .venv && . .venv/bin/activate
pip install -r requirements.txt
scripts/get_data.sh
pytest
cd scripts
DATA=../data/RARinterpret/data
python hidden_state_forecast.py $DATA
python hidden_state_recovery.py $DATA 4
python universe_transformer.py $DATA attention 900 6000   # or: pooling
python simple_fit_comparison.py $DATA 40
python scatter_scale.py $DATA
python two_witness_forecast.py $DATA 131 100
```

Each network trains in under 9 minutes on two CPU cores. No HPC is needed for the early stages.

## Data

The galaxy tables are from [SPARC](https://arxiv.org/abs/1606.09251), fetched from the public [RARinterpret](https://github.com/Richard-Sti/RARinterpret) repository. They are not stored here.

## Documentation

The project documentation site is built with MkDocs Material and deployed to [joe-heffer.github.io/neptune-or-vulcan](https://joe-heffer.github.io/neptune-or-vulcan/). To preview locally:

```bash
pip install -r docs/requirements.txt
mkdocs serve
```

