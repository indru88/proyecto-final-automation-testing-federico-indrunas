import csv
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def read_csv(filename):
    with (ROOT / "data" / filename).open(encoding="utf-8", newline="") as source:
        return list(csv.DictReader(source))


def read_json(filename):
    with (ROOT / "data" / filename).open(encoding="utf-8") as source:
        return json.load(source)
