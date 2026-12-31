from pathlib import Path
from urllib.parse import urlparse

import yaml

from .startgg import main as startgg

# from ssg.clients import startgg


def main():
    THIS_DIR = Path(__file__).resolve().parent  # ./generators
    SSG_DIR = THIS_DIR.parent  # ../ (ssg)
    DATA_DIR = SSG_DIR / "data"
    TOURNAMENTS_YAML_FILE = DATA_DIR / "tournaments.yaml"

    with open(TOURNAMENTS_YAML_FILE, encoding="utf-8") as f:
        tournaments = yaml.safe_load(f)

    for tournament in tournaments["tournaments"]:
        parsedUrl = urlparse(tournament["tournament"])
        host = parsedUrl.hostname
        parts = parsedUrl.path.strip("/").split("/")
        if (
            is_domain(host, "start.gg") and len(parts) >= 2 and parts[0] == "tournament"
        ):  # url must have a domain of 'start.gg', have enough subdirectories, and contain 'tournament'
            slug = parts[1]  # ex: port-priority-dx
            full = parsedUrl.path.strip("/")  # ex: tournament/port-priority-dx/event...
            # print(slug)
            # print(full)
            # call startgg scraper
            startgg(slug, full)

        elif is_domain(host, "parry.gg"):
            print("parrygg")

        else:
            print(f"url may be incorrect: {tournament['tournament']}")


def is_domain(host, domain):
    return host is not None and (host == domain or host.endswith("." + domain))


if __name__ == "__main__":
    main()
