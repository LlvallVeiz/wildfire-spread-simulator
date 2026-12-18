# User guide

## Install

```bash
pip install -r requirements.txt
```

No install step is needed to run from the repo: set `PYTHONPATH=src`.

## CLI

```bash
PYTHONPATH=src python3 -m wildfire list
PYTHONPATH=src python3 -m wildfire run windy
PYTHONPATH=src python3 -m wildfire run --config scenarios/dry-windy.json --json
PYTHONPATH=src python3 -m wildfire compare calm windy dry-windy firebreak
PYTHONPATH=src python3 -m wildfire report --out-dir examples/output
```

## Custom scenario

Copy a file from `scenarios/`, edit moisture / wind / firebreak fields, and
pass it with `--config`. Unknown keys are rejected so typos fail loudly.

## Tests

```bash
python3 -m unittest discover -s tests -v
```
