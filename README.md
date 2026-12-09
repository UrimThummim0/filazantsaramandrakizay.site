# Site vitrine

## Utilisation
    pip install -r requirements.txt
    python build.py

Le site est généré dans `docs/`. Ouvrez `docs/index.html` pour le voir en local.

## Modifier le contenu (sans toucher au HTML)
- `data/site.json`  : titre, citation, menu, coordonnées, logo
- `data/livres.json`: un bloc par livre (titre, auteur, categorie, pdf, couverture)
- `pdf/`            : vos fichiers PDF
- `static/images/`  : logo et couvertures (puis mettre le chemin dans les JSON,
                      par ex. "static/images/logo.png")

## Ajouter une page
Créez `templates/pages/nom.html` (copiez `index.html`) : elle devient `docs/nom.html`.

## Mise en ligne (GitHub Pages)
1. Lancez `python build.py`, puis envoyez tout le dépôt sur GitHub (dossier `docs/` compris).
2. Réglages du dépôt > Pages > « Deploy from a branch » > branche `main`, dossier `/docs`.
