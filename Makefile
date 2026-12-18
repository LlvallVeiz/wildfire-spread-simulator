test:
	python3 -m unittest discover -s tests -v

preview:
	python3 scripts/generate_preview.py

compare:
	PYTHONPATH=src python3 -m wildfire compare
