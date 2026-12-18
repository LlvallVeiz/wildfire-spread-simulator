# Design

## Layout

- `src/wildfire/config.py` — `ScenarioConfig` dataclass + validation.
- `fuel.py` / `terrain.py` — seeded synthetic fuel, moisture, elevation.
- `wind.py` — compass direction, asymmetric downwind factor.
- `ignition.py` — the probability model in one auditable function.
- `grid.py` — `CellState`, neighbour offsets, counts.
- `firebreak.py` — firebreak strips + suppression (water drop).
- `simulation.py` — the step loop; returns state + area/burning history.
- `metrics.py` — area (ha), perimeter (m), centroid, max spread, ROS.
- `scenarios.py` — named presets + JSON loading.
- `report.py` — Markdown/HTML/JSON reports and a simple risk label.
- `visualize.py` — scenario maps + area curves (`assets/preview.png`).
- `cli.py` — `list`, `run`, `compare`, `report` subcommands.

## Decisions

- **Seeded everything.** Same config + seed reproduces byte-identical state,
  which makes tests and the preview figure verifiable.
- **8-neighbour spread with distance penalty** keeps fronts roughly round in
  calm air instead of diamond-shaped.
- **Asymmetric wind factor**: strong downwind boost, mild upwind damping.
  A symmetric factor made windy fires burn *less* area than calm ones in a
  fixed time window, which misleads; the asymmetry matches the qualitative
  behaviour described in the literature without claiming calibration.
- **Burn duration** (default 3 steps) gives each cell several ignition
  attempts, avoiding the fire dying out stochastically at moderate moisture.
- **Perimeter** counts boundary edges between burned/burning and other cells
  on a padded grid, so domain-edge fires report their outer boundary too.

## Limitations

No spotting (ember jumps), no diurnal weather, no fuel-type classes, no
canopy fire, no real terrain/weather data, uncalibrated probabilities.
