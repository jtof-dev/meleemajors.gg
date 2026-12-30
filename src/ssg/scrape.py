from pathlib import Path
from urllib.parse import urlparse

import yaml


def main():
    THIS_DIR = Path(__file__).resolve().parent  # ./ssg/
    # SITE_DIR = THIS_DIR.parents[1] / "site"  # ../../site/
    DATA_DIR = THIS_DIR / "data"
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
            # print("startgg")
            slug = parts[1]  # ex: port-priority-dx
            full = parsedUrl.path.strip("/")  # ex: tournament/port-priority-dx/event...
            # print(slug)
            # print(full)
            # call startgg scraper

        elif is_domain(host, "parry.gg"):
            print("parrygg")

        else:
            print(f"url may be incorrect: {tournament['tournament']}")


def is_domain(host, domain):
    return host is not None and (host == domain or host.endswith("." + domain))


if __name__ == "__main__":
    main()
