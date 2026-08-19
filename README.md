# Spotify Songs Playlist System

Projet en 2 parties autour d'un jeu de données de chansons Spotify : une exploration
et un modèle de régression avec `pandas`/`scikit-learn` (Partie 1), puis un système
de lecture de playlists en programmation orientée objet, avec héritage, agrégation
et surcharge d'opérateurs (Partie 2).

## Aperçu

**Partie 1 — Analyse de données**

| Répartition des écoutes par année | Matrice de corrélation |
|---|---|
| ![Écoutes par année](part1/plots/1.6.1-output.png) | ![Corrélation](part1/plots/1.7-output.png) |

| Régression : distribution prédite vs entraînement |
|---|
| ![Régression](part1/plots/1.8-output.png) |

**Partie 2 — Système de playlist (POO)**

![Diagramme de classes](assets/part2-class-diagram.png)

## Fonctionnalités

### Partie 1 : traitement de données (`part1/`)

- Chargement et nettoyage d'un jeu de données de chansons Spotify (`pandas`).
- Extraction et conversion de colonnes (dates, valeurs numériques).
- Visualisations avec `matplotlib`, `plotly` et `seaborn` (répartition par année,
  distribution des écoutes).
- Matrice de corrélation entre les métriques de streaming/popularité multi-plateformes
  (Spotify, YouTube, TikTok, Shazam, etc.).
- Entraînement d'un modèle de régression linéaire (`scikit-learn`) pour prédire le
  nombre d'écoutes Spotify.

### Partie 2 : système de playlist orienté objet (`part2/`)

- Classe abstraite `Instrument` (via `abc`) avec 3 classes concrètes héritées :
  `Guitar`, `Piano`, `Drum`.
- Classe `Song` : agrège un `Instrument`, avec getters/setters (`@property`),
  construction depuis un dictionnaire (`from_obj`) et validation des attributs.
- Classe `Playlist` : agrège un dictionnaire de `Song`, avec :
  - construction depuis un fichier CSV ou JSON (`from_csv`, `from_json`) ;
  - opérateurs surchargés `__iter__`, `__add__` (ajouter une chanson), `__sub__`
    (retirer une chanson) ;
  - lecture de toutes les chansons en ordre standard ou aléatoire (`play_all`).

## Installation

```bash
pip install -r requirements.txt
```

## Utilisation

**Partie 1** — ouvrir et exécuter le notebook :

```bash
jupyter notebook part1/notebook/song-analysis.ipynb
```

**Partie 2** — lancer les tests manuels depuis la racine du projet :

```bash
python part2/main.py
```

## Structure du projet

```
spotify-songs-playlist-system/
├── part1/
│   ├── notebook/
│   │   └── song-analysis.ipynb
│   ├── data/
│   │   └── songs.csv
│   └── plots/
│       └── ... (visualisations générées)
├── part2/
│   ├── modules/
│   │   ├── instruments.py
│   │   ├── song.py
│   │   ├── playlist.py
│   │   └── utils.py
│   ├── data/
│   │   ├── songs.csv
│   │   └── songs.json
│   └── main.py
├── assets/
│   └── part2-class-diagram.png
├── requirements.txt
└── README.md
```

## Source des données

Jeu de données des chansons les plus écoutées sur Spotify en 2024.

## Contexte

Projet réalisé à Polytechnique Montréal dans le cadre du cours INF1007 (Programmation
scientifique et orientée objet), portant sur la manipulation de données avec `pandas`,
la visualisation et la régression avec `scikit-learn`, ainsi que la programmation
orientée objet en Python (héritage, agrégation, surcharge d'opérateurs).

## Licence

[MIT](LICENSE)
