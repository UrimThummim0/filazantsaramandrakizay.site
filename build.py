"""Génère le site statique dans docs/ à partir des données et des modèles.

Usage :  python build.py
"""
import json
import shutil
from pathlib import Path

from jinja2 import Environment, FileSystemLoader, select_autoescape

RACINE = Path(__file__).parent
SORTIE = RACINE / "docs"


def lire_json(chemin):
    return json.loads((RACINE / chemin).read_text(encoding="utf-8"))


def main():
    site = lire_json("data/site.json")
    livres = lire_json("data/livres.json")

    env = Environment(
        loader=FileSystemLoader(RACINE / "templates"),
        autoescape=select_autoescape(["html"]),
    )

    if SORTIE.exists():
        shutil.rmtree(SORTIE)
    SORTIE.mkdir()

    # Fichiers copiés tels quels
    shutil.copytree(RACINE / "static", SORTIE / "static")
    if (RACINE / "pdf").exists():
        shutil.copytree(RACINE / "pdf", SORTIE / "pdf")
    (SORTIE / ".nojekyll").touch()  # GitHub Pages ne retraite pas les fichiers

    # Une page HTML par modèle de templates/pages/
    for modele in sorted((RACINE / "templates" / "pages").glob("*.html")):
        html = env.get_template(f"pages/{modele.name}").render(
            site=site, livres=livres, page=modele.stem
        )
        (SORTIE / modele.name).write_text(html, encoding="utf-8")
        print(f"  {modele.name}")

    print(f"Site généré dans {SORTIE}")


if __name__ == "__main__":
    main()
