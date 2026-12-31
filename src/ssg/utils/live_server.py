from pathlib import Path

from livereload import Server

# from ssg import generate_site, print_gradient
# from ssg.generators import generate_site
# from ssg.utils import print_gradient
from ssg.generators.site_generator import main as generate_site
from ssg.utils.pretty_cli import main as print_gradient

THIS_DIR = Path(__file__).resolve().parent  # ./utils
SSG_DIR = THIS_DIR.parent  # ../ (ssg)
SITE_DIR = THIS_DIR.parents[2] / "site"  # ../../../site/
TEMPLATES_DIR = SSG_DIR / "templates"  # ../templates


def main():

    server = Server()
    print_gradient("liveserver running at https://127.0.0.1:8080!")

    server.watch(str(SITE_DIR / "*.html"))
    server.watch(str(SITE_DIR / "*.js"))
    server.watch(str(SITE_DIR / "*.css"))

    server.watch(str(TEMPLATES_DIR / "template.html"), generate_site)

    server.serve(root=str(SITE_DIR), port=8080)


if __name__ == "__main__":
    main()
