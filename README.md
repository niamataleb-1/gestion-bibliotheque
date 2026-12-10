# Gestion de bibliothèque

Projet fil rouge du module d'ingénierie logicielle.

Application Python permettant de gérer un catalogue de livres.

## Prérequis
Python 3.9 ou supérieur.

## Auteurs
Niaama Taleb
Jihad ZAHAF

## Fonctionnalités
- Ajout et recherche de livres
- Recherche par titre, auteur et ISBN
- Suppression d'un livre par ISBN
- Sauvegarde et chargement du catalogue au format JSON

## Contribuer

Consultez [CONTRIBUTING.md](CONTRIBUTING.md) avant d'ouvrir une pull request.

## Installation (d?veloppement)

Cr?er l'environnement virtuel :

    python -m venv .venv

Activer l'environnement :

    .venv\Scripts\activate

Installer les d?pendances :

    python -m pip install -r requirements-dev.txt

## Tests

Ex?cuter tous les tests :

    python -m pytest

V?rifier la couverture (minimum 80 %) :

    python -m pytest --cov=bibliotheque --cov-fail-under=80
