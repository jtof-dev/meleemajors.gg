from pathlib import Path

import yaml

THIS_DIR = Path(__file__).resolve().parent  # ./ssg/
# SITE_DIR = THIS_DIR.parents[1] / "site"  # ../../site/
DATA_DIR = THIS_DIR / "data"
TOURNAMENTS_YAML_FILE = DATA_DIR / "tournaments.yaml"

with open(TOURNAMENTS_YAML_FILE, encoding="utf-8") as f:
    tournaments = yaml.safe_load(f)

for entry in tournaments["tournaments"]:
    print(entry["tournament"])
