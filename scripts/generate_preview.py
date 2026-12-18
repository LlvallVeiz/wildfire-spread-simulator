"""Regenerate assets/preview.png from real seeded runs."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
from wildfire.visualize import preview_figure

root = Path(__file__).resolve().parents[1]
summaries = preview_figure(str(root / "assets" / "preview.png"), seed=42)
for s in summaries:
    print(s["scenario"], s["area_ha"], "ha", s["rate_of_spread_m_per_min"], "m/min")
