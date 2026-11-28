import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

def read_json(file_path):
    with open(ROOT / file_path, encoding="utf-8") as file:
        return json.load(file)

#Supporting re-usable functioanlity