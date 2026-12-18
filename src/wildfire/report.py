"""Markdown / HTML risk reports from simulation summaries."""
from __future__ import annotations
import html
import json

DISCLAIMER = ("Educational simplified model inspired by Rothermel/FARSITE "
              "concepts. Not calibrated; not for operational fire prediction.")

def risk_level(area_ha: float, ros_m_per_min: float) -> str:
    score = area_ha + 4.0 * ros_m_per_min
    if score < 40:
        return "low"
    if score < 120:
        return "moderate"
    if score < 260:
        return "high"
    return "extreme"

def markdown_report(summaries: list[dict]) -> str:
    lines = ["# Wildfire spread simulation report", "",
             f"> {DISCLAIMER}", "",
             "| Scenario | Area (ha) | Perimeter (m) | Max spread (m) | "
             "ROS (m/min) | Risk |",
             "|---|---:|---:|---:|---:|---|"]
    for s in summaries:
        lines.append(
            f"| {s['scenario']} | {s['area_ha']} | {s['perimeter_m']} | "
            f"{s['max_spread_m']} | {s['rate_of_spread_m_per_min']} | "
            f"{risk_level(s['area_ha'], s['rate_of_spread_m_per_min'])} |")
    lines += ["", "## Notes", "",
              "- Area counts burning + burned cells at the final step.",
              "- ROS = farthest burned cell from ignition / elapsed time.",
              "- Same seed + same config reproduces the same result.", ""]
    return "\n".join(lines)

def html_report(summaries: list[dict]) -> str:
    rows = "".join(
        "<tr>" + "".join(f"<td>{html.escape(str(s[k]))}</td>" for k in
        ("scenario", "area_ha", "perimeter_m", "max_spread_m",
         "rate_of_spread_m_per_min"))
        + f"<td>{risk_level(s['area_ha'], s['rate_of_spread_m_per_min'])}</td></tr>"
        for s in summaries)
    return ("<!DOCTYPE html>\n<html lang=\"en\"><head><meta charset=\"utf-8\">"
            "<title>Wildfire spread simulation report</title></head><body>"
            "<h1>Wildfire spread simulation report</h1>"
            f"<p><em>{html.escape(DISCLAIMER)}</em></p>"
            "<table border=\"1\" cellspacing=\"0\" cellpadding=\"6\"><thead><tr>"
            "<th>Scenario</th><th>Area (ha)</th><th>Perimeter (m)</th>"
            "<th>Max spread (m)</th><th>ROS (m/min)</th><th>Risk</th></tr>"
            f"</thead><tbody>{rows}</tbody></table></body></html>\n")

def summaries_json(summaries: list[dict]) -> str:
    return json.dumps(summaries, indent=2) + "\n"
