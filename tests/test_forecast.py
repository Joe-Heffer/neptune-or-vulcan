"""Checks on the mock physics. Run scripts/get_data.sh first."""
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
import hidden_state_forecast as f  # noqa: E402

GALAXIES = f.load()


def test_sample_size():
    assert len(GALAXIES) == 131
    assert sum(len(t["R"]) for t in GALAXIES) == 3034


def test_measured_velocities_are_not_loaded():
    """The analysis must stay blind until the plan is fixed."""
    assert all("Vobs" not in t for t in GALAXIES)


def test_slaved_halo_ignores_hidden_scatter():
    q = np.zeros(7)
    q[5:] = 2.0  # halo mass and concentration offsets
    for t in GALAXIES[:10]:
        assert np.allclose(f.model(t, "slaved", q), f.model(t, "slaved", np.zeros(7)))
        assert not np.allclose(f.model(t, "halo", q), f.model(t, "halo", np.zeros(7)))


def test_law_is_newtonian_at_high_acceleration():
    t = dict(GALAXIES[0], Vg=GALAXIES[0]["Vg"] * 0, Vb=GALAXIES[0]["Vb"] * 0,
             Vd=np.sqrt(1e4 * f.A0 * GALAXIES[0]["R"] / 0.5))
    assert np.allclose(f.model(t, "law", np.zeros(7)), np.log10(1e4 * f.A0), atol=1e-6)
