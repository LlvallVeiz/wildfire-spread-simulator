import io
import json
import tempfile
import unittest
from contextlib import redirect_stdout
from pathlib import Path
import _path  # noqa
from wildfire.cli import main
from wildfire.scenarios import PRESETS, get_scenario, load_scenario_json

class TestCliScenarios(unittest.TestCase):
    def run_cli(self, argv):
        buf = io.StringIO()
        with redirect_stdout(buf):
            code = main(argv)
        return code, buf.getvalue()
    def test_presets_exist(self):
        for name in ("calm", "windy", "dry-windy", "firebreak"):
            self.assertIn(name, PRESETS)
    def test_unknown_scenario(self):
        with self.assertRaises(KeyError):
            get_scenario("nope")
    def test_seed_override(self):
        self.assertEqual(get_scenario("calm", seed=9).seed, 9)
    def test_cli_list(self):
        code, out = self.run_cli(["list"])
        self.assertEqual(code, 0)
        self.assertIn("dry-windy", out)
    def test_cli_run(self):
        code, out = self.run_cli(["run", "calm"])
        self.assertEqual(code, 0)
        self.assertIn("area=", out)
    def test_cli_run_json(self):
        code, out = self.run_cli(["run", "calm", "--json"])
        data = json.loads(out)
        self.assertEqual(data["scenario"], "calm")
        self.assertGreater(data["area_ha"], 0)
    def test_cli_compare(self):
        code, out = self.run_cli(["compare", "calm", "windy"])
        self.assertEqual(code, 0)
        self.assertIn("windy", out)
    def test_cli_report_writes_files(self):
        with tempfile.TemporaryDirectory() as tmp:
            code, _ = self.run_cli(["report", "--out-dir", tmp, "calm"])
            self.assertEqual(code, 0)
            for f in ("report.md", "report.html", "metrics.json"):
                self.assertTrue((Path(tmp) / f).exists())
    def test_load_scenario_json(self):
        with tempfile.TemporaryDirectory() as tmp:
            p = Path(tmp) / "s.json"
            p.write_text(json.dumps({"name": "custom", "moisture": 0.1}))
            cfg = load_scenario_json(p)
            self.assertEqual(cfg.name, "custom")

if __name__ == "__main__":
    unittest.main()
