"""How far would rotation shift if a galaxy lost its gas but kept its halo? Visible matter only.

A law follows the matter present now. A halo set up before the loss stays put. The shift is the gap
between the two, averaged over the radii where stars could still be measured.
Usage: python gas_loss_check.py /path/to/RARinterpret/data
"""
import numpy as np

import hidden_state_forecast as F


def rar(g):
    return g / (1 - np.exp(-np.sqrt(g / F.A0)))


def shift(t, reach):
    """Mean shift in log10(g_obs) within `reach` half-light radii, or None if too few radii."""
    i = t["R"] <= reach * t["Reff"]
    if i.sum() < 2:
        return None
    before = F.gbcat(t)[i]
    after = np.maximum((0.5 * t["Vd"] ** 2 + 0.7 * t["Vb"] ** 2)[i] / t["R"][i], 1e-3 * F.A0)
    lost = np.maximum(before - after, 0)
    return np.mean(np.log10((rar(before) - lost) / rar(after)))


if __name__ == "__main__":
    galaxies = F.load()
    print("Median shift in log10(g_obs) after losing all gas (dex)")
    for name, low, high in (("log M* below 9.3", 0, 9.3), ("9.3 to 10.3", 9.3, 10.3), ("above 10.3", 10.3, 99)):
        group = [t for t in galaxies if low < np.log10(0.5 * t["L"]) <= high]
        for reach in (1, 2, 3):
            d = [x for x in (shift(t, reach) for t in group) if x is not None]
            print(f"{name:18s} within {reach} half-light radii: {np.median(d):+.3f}  ({len(d)} galaxies)")
