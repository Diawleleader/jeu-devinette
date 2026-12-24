# jeu-devinette

Un jeu de devinette en Python : l'ordinateur choisit un nombre secret entre 1 et 10, et le joueur doit le trouver. Le jeu indique si la proposition est trop petite ou trop grande, et annonce le nombre d'essais à la fin.

## Lancer le jeu

```
python jeu.py
```

## Règles

- L'ordinateur choisit un nombre secret entre 1 et 10.
- Le joueur propose des nombres, le jeu répond « Trop petit » ou « Trop grand ».
- Le jeu annonce le nombre d'essais à la fin.

## Choix faits

- Une saisie qui n'est pas un nombre est refusée et ne compte pas comme un essai.
- Un nombre hors de 1 à 10 est refusé et ne compte pas comme un essai.
- `DEBUG = True` dans `jeu.py` affiche le secret, pour les tests.

## Ce que j'ai appris

- Répéter une question avec une boucle `while` jusqu'à ce que le joueur trouve le secret.
- Utiliser `if` suivi de `elif` : avec deux `if` séparés, deux messages s'affichaient en même temps.
- Protéger le programme contre les saisies invalides avec `try` et `except`, et séparer le mode test du vrai jeu avec `DEBUG`.