"""Matplotlib figures: scenario maps + burned-area curves (real runs)."""
from __future__ import annotations
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.colors import ListedColormap
from .grid import CellState
from .simulation import SimulationResult, run_simulation
from .scenarios import get_scenario

STATE_CMAP = ListedColormap(["#d9e6c3", "#e4572e", "#3b2f2f", "#4a90d9"])

def plot_state(ax, result: SimulationResult, title: str) -> None:
    ax.imshow(result.state, cmap=STATE_CMAP, vmin=0, vmax=3,
              interpolation="nearest")
    ir, ic = result.config.ignition
    ax.plot(ic, ir, marker="*", color="yellow", markersize=11,
            markeredgecolor="black", markeredgewidth=0.6)
    s = result.summary()
    ax.set_title(f"{title}\n{s['area_ha']} ha, ROS {s['rate_of_spread_m_per_min']} m/min",
                 fontsize=10)
    ax.set_xticks([]); ax.set_yticks([])

def preview_figure(path: str, seed: int = 42) -> list[dict]:
    """Four-scenario preview used as assets/preview.png. Returns summaries."""
    names = ["calm", "windy", "dry-windy", "firebreak"]
    results = [run_simulation(get_scenario(n, seed=seed)) for n in names]
    fig = plt.figure(figsize=(11, 7))
    gs = fig.add_gridspec(2, 4, height_ratios=[1.35, 1.0], hspace=0.45)
    for i, (name, res) in enumerate(zip(names, results)):
        plot_state(fig.add_subplot(gs[0, i]), res, name)
    ax = fig.add_subplot(gs[1, :])
    for name, res in zip(names, results):
        minutes = np.arange(1, len(res.area_history_ha) + 1) * res.config.step_minutes
        ax.plot(minutes, res.area_history_ha, marker="o", ms=3, label=name)
    ax.set_xlabel("Elapsed time (minutes)")
    ax.set_ylabel("Burned + burning area (ha)")
    ax.set_title("Burned area over time (same seed, educational model)")
    ax.grid(alpha=0.3); ax.legend(ncol=4, fontsize=9)
    fig.suptitle("Wildfire spread simulator - scenario comparison", fontsize=13)
    fig.savefig(path, dpi=150, bbox_inches="tight")
    plt.close(fig)
    return [r.summary() for r in results]
