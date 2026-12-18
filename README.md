# Wildfire Spread Simulator

![Scenario comparison: calm, windy, dry-windy and firebreak maps with burned-area curves](assets/preview.png)

A seeded, end-to-end **cellular wildfire spread simulator** in Python that
shows how wind, fuel moisture, terrain slope and firebreaks change a fire's
footprint. Four preset scenarios run on the same 80x80 grid (30 m cells,
10-minute steps, seed 42) so results are directly comparable and fully
reproducible: calm air burns **96.48 ha**, an 8 m/s east wind stretches the
fire to **142.38 ha**, dry fuel plus 10 m/s wind reaches **199.71 ha**, and a
two-cell firebreak east of ignition cuts the windy case by **58.7%** to
**58.77 ha** with zero burned cells beyond the strip.

Built by [Muhammad Rivaldy Pratama](https://github.com/LlvallVeiz) (LlvallVeiz).

> **Honest scope:** this is an educational model inspired by concepts from
> Rothermel (1972) and FARSITE (Finney, 1998). It is not calibrated against
> real fires and is **not** for operational fire prediction or suppression
> decisions.

**Skills:** Python, NumPy, Matplotlib, cellular automata / stochastic
simulation, geospatial-style grid modelling, CLI design, unit testing
(73 tests), data visualisation, technical reporting (Markdown/HTML/JSON).

## Background

Wildland fire behaviour emerges from the interaction of fuel, weather and
topography — the "fire behaviour triangle". Operational tools such as
FARSITE grow fire perimeters with Huygens' principle using validated fuel
models. This project distils the qualitative drivers into a transparent
cellular model you can read in an afternoon: every burning cell attempts to
ignite its 8 neighbours with a probability shaped by fuel load, moisture,
wind alignment and slope.

## How it works

- **States:** unburned, burning (default 3 steps), burned, firebreak.
- **Ignition probability:**
  `p = 0.55 * fuel_factor * exp(-2 * moisture) * wind_factor * slope_factor / distance`,
  clipped to [0, 0.95]. Downwind spread is boosted strongly, upwind spread
  damped mildly; uphill spread is faster; wet fuel is much harder to ignite.
- **Maps:** seeded, smoothed synthetic fuel-load, moisture and elevation
  fields (no external dataset needed).
- **Interventions:** vertical/horizontal firebreak strips and a suppression
  "water drop" that wets fuel and douses burning cells in a disc.
- **Metrics:** burned area (ha), perimeter (m), farthest spread (m), rate of
  spread (m/min), centroid and directional extent, plus a simple risk label.

## Quick start

```bash
pip install -r requirements.txt
PYTHONPATH=src python3 -m wildfire list
PYTHONPATH=src python3 -m wildfire run windy
PYTHONPATH=src python3 -m wildfire compare calm windy dry-windy firebreak
PYTHONPATH=src python3 -m wildfire report --out-dir examples/output
python3 examples/compare_scenarios.py
python3 examples/firebreak_demo.py
```

## Example output (real run, seed 42)

```text
calm       area=  96.48 ha  ROS=2.47 m/min  centroid_col=41.70  risk=moderate
windy      area= 142.38 ha  ROS=3.49 m/min  centroid_col=48.38  risk=high
dry-windy  area= 199.71 ha  ROS=3.87 m/min  centroid_col=46.04  risk=high
firebreak  area=  58.77 ha  ROS=2.47 m/min  centroid_col=39.02  risk=moderate
```

```text
windy area     : 142.38 ha
firebreak area : 58.77 ha
reduction      : 58.7%
burned cells east of firebreak: 0
```

Saved outputs live in `examples/output/` (text, `report.md`, `report.html`,
`metrics.json`). Regenerate the preview with
`python3 scripts/generate_preview.py`.

## Project structure

```text
src/wildfire/   config, fuel, terrain, wind, ignition, grid, firebreak,
                simulation, metrics, scenarios, report, visualize, cli
scenarios/      JSON configs for calm / windy / dry-windy / firebreak
examples/       runnable demos + saved real outputs
tests/          73 unittest tests (determinism, wind shift, moisture and
                firebreak effects, conservation, metrics, CLI, reports)
docs/           RESEARCH.md, DESIGN.md, USER_GUIDE.md
assets/         preview.png generated from real seeded runs
```

## Design decisions

- Seeded RNG everywhere: same config + seed reproduces identical state.
- 8-neighbour spread with a distance penalty keeps calm fronts near-round.
- Asymmetric wind factor (strong downwind boost, mild upwind damping)
  matches qualitative fire behaviour without claiming calibration.
- Perimeter counts boundary edges on a padded grid, including domain edges.

## Limitations

No ember spotting, no diurnal weather change, no Scott & Burgan fuel classes,
no canopy fire, synthetic terrain/fuel, uncalibrated probabilities. Treat
numbers as *relative scenario comparisons*, never as forecasts.

## Tests

```bash
python3 -m unittest discover -s tests -v   # 73 tests
```

## References

See [docs/RESEARCH.md](docs/RESEARCH.md) — Rothermel (1972), Finney (1998)
FARSITE, Sullivan (2009), Scott & Burgan (2005), Albini (1976).

## License

MIT — see [LICENSE](LICENSE).
