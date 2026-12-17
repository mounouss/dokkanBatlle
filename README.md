# DS Tracker – Dokkan Battle

Suivi de compte : cartes possédées, événements terminés, Dragon Stones collectées / restantes.

```
index.html      page unique (navigation par #/events, #/cartes)
css/style.css   styles et transitions
js/db.js        base de données (IndexedDB) + export/import JSON
js/app.js       interface et calculs
data/cards.json catalogue des cartes (id, nom, titre, rareté, type)
data/events.json catalogue des événements (catégorie, id, nom, DS)
```

Lancer en local : `python -m http.server` puis http://localhost:8000
Publier : pousser le dossier sur GitHub (GitHub Pages, branche main).

Compléter le catalogue : ajouter des lignes dans data/*.json, ou utiliser les boutons « + Ajouter » du site.
Les images sont lues dans assets/ (cards/, art/, ui/, events/). Aucune requête vers un autre site.

## Charger toutes les cartes LR / UR / SSR
`python tools/import_cards.py` lit la liste publique de dokkanstats (page par page, avec pause) et remplace data/cards.json.
Clique sur ⤢ dans une carte pour voir son grand artwork.

## Images 100 % locales
1. `python tools/import_cards.py` (liste des cartes)
2. `python tools/download_assets.py` (copie les images dans assets/ ; `--art` pour les grands artworks)
Ensuite le dossier est autonome : tu peux le publier tel quel. Une image absente est remplacée par le nom de la carte.
