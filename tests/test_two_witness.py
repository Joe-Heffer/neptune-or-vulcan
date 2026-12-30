"""Checks on the two-witness forecast. Run scripts/get_data.sh first."""
import pathlib
import sys

import numpy as np
import pytest

ROOT = pathlib.Path(__file__).parents[1]
DATA = ROOT / "data/RARinterpret/data"
if not DATA.exists():
    pytest.skip("SPARC tables missing: run scripts/get_data.sh", allow_module_level=True)
sys.path.insert(0, str(ROOT / "scripts"))
sys.argv = ["test", str(DATA)]  # the script reads its data path at import
import two_witness_forecast as w  # noqa: E402

TABLE = w.tables(w.F.load())


def test_measured_velocities_are_not_loaded():
    assert "Vobs" not in TABLE


def test_a_galaxy_never_predicts_itself():
    rng = np.random.default_rng(0)
    X, y = rng.standard_normal((60, 3)), rng.standard_normal((60, 1))
    changed = y.copy()
    changed[7] += 0.5
    before, after = w.leftover(X, y), w.leftover(X, changed)
    assert np.isclose(after[7] - before[7], 0.5)


def test_kinematic_errors_do_not_touch_the_clusters():
    v = w.sample(TABLE, 131, np.random.default_rng(1))
    runs = [w.universe(v, "law", 0.0, {**w.BASE, "err": e, "wig": e}, np.random.default_rng(2)) for e in (1.0, 3.0)]
    assert not np.allclose(runs[0][0], runs[1][0])
    assert np.array_equal(runs[0][1], runs[1][1])


def test_exact_response_separates_a_law_from_a_halo():
    law, halo = (w.exact(TABLE, f, s, n=400, repeats=4) for f, s in (("law", 0.0), ("halo", 1.0)))
    assert abs(law) < 0.06
    assert halo > 0.15


def test_known_failure_is_still_a_failure():
    """A stellar mass error that grows outwards mimics hidden mass. Update the docs if this changes."""
    assert w.exact(TABLE, "law", 0.0, n=400, repeats=4, grad=0.5) > 0.15
