"""Command line interface: list / run / compare / report."""
from __future__ import annotations
import argparse
import json
import sys
from pathlib import Path
from .scenarios import PRESETS, get_scenario, load_scenario_json
from .simulation import run_simulation
from .report import markdown_report, html_report, summaries_json, risk_level

def _print_summary(s: dict) -> None:
    print(f"{s['scenario']}: area={s['area_ha']} ha  "
          f"perimeter={s['perimeter_m']} m  max_spread={s['max_spread_m']} m  "
          f"ROS={s['rate_of_spread_m_per_min']} m/min  "
          f"risk={risk_level(s['area_ha'], s['rate_of_spread_m_per_min'])}  "
          f"cells={s['burned_cells']}  steps={s['steps_run']}")

def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(prog="wildfire",
        description="Educational wildfire spread simulator (not operational).")
    sub = parser.add_subparsers(dest="cmd", required=True)
    sub.add_parser("list", help="list preset scenarios")
    p_run = sub.add_parser("run", help="run one scenario")
    p_run.add_argument("scenario", nargs="?", default="calm")
    p_run.add_argument("--seed", type=int, default=None)
    p_run.add_argument("--config", help="JSON config file instead of a preset")
    p_run.add_argument("--json", action="store_true", help="print JSON summary")
    p_cmp = sub.add_parser("compare", help="compare several scenarios")
    p_cmp.add_argument("scenarios", nargs="*",
                       default=["calm", "windy", "dry-windy", "firebreak"])
    p_cmp.add_argument("--seed", type=int, default=42)
    p_rep = sub.add_parser("report", help="write Markdown+HTML+JSON report")
    p_rep.add_argument("--out-dir", default="examples/output")
    p_rep.add_argument("--seed", type=int, default=42)
    p_rep.add_argument("scenarios", nargs="*",
                       default=["calm", "windy", "dry-windy", "firebreak"])
    args = parser.parse_args(argv)
    if args.cmd == "list":
        for name, cfg in PRESETS.items():
            print(f"{name}: moisture={cfg.moisture} wind={cfg.wind_speed_ms} m/s "
                  f"toward {cfg.wind_direction_deg} deg")
        return 0
    if args.cmd == "run":
        cfg = load_scenario_json(args.config) if args.config \
            else get_scenario(args.scenario, seed=args.seed)
        summary = run_simulation(cfg).summary()
        print(json.dumps(summary, indent=2) if args.json else "", end="")
        if not args.json:
            _print_summary(summary)
        return 0
    summaries = [run_simulation(get_scenario(n, seed=args.seed)).summary()
                 for n in args.scenarios]
    if args.cmd == "compare":
        for s in summaries:
            _print_summary(s)
        return 0
    out = Path(args.out_dir); out.mkdir(parents=True, exist_ok=True)
    (out / "report.md").write_text(markdown_report(summaries), encoding="utf-8")
    (out / "report.html").write_text(html_report(summaries), encoding="utf-8")
    (out / "metrics.json").write_text(summaries_json(summaries), encoding="utf-8")
    for s in summaries:
        _print_summary(s)
    print(f"wrote {out}/report.md, report.html, metrics.json")
    return 0

if __name__ == "__main__":
    sys.exit(main())
