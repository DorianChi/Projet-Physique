# Projet Physique-Numérique

Programme qui lit un spectre : longueur d'onde / intensité et retourne l'intensité max, min la moyenne, le nombre de donnée et affiche un graphe interactif pour zoomer sur celui-ci.

## Requirements

- bash
- python3
- sys
- matplotlib.pyplot
- matplotlib.widgets

## Use

sur bash : ./main.sh FichierData

puis le script demande un pas, celui des fenêtres de longueur d'onde dont on va zoomer dessus
plus le nombre donné est petit, plus les fenêtres seront fines et précise.
Cependant, ça n'est que l'usage théorique, que j'ai gardé pour ne pas m'éloigner des consignes données
Mon programme ne les utilises pas car le graphe interactif gère ça différemment et de manière plus flexible et en temps réel.

## Format du fichier d'entrée

Il doit contenir deux colonnes, à gauche les longueurs d'ondes et à droite les intensités, séparé par un espace.
Les décimales doivent être écrite par une virgule ou par un point.

...
342.1  5.2
342.6  4.8
...

Il peut contenir des phrases, commentaire etc... ceci ne sera pas traité et ne provoquera pas d'erreur a priori.

## Structure

- main.sh : demande les paramètres puis execute recherche.py
- intensite.py : traite les données, calcule et renvoie le min, max, moy, nombre de donnée puis affiche un premier graphe brut
- recherche.py execute intensite.py, réutilise les données traitées pour afficher un graphe interactif constitué de :

- 2 tracés, 1 plaçant les points, la deuxième en traçant une courbe en reliant les points
- 2 barres horizontales permettant de centrer le graphe à l'intérieur en appuyant sur le bouton "ajuster les axes"
- 2 barres verticales permettant de supprimer des points indésirable en dessous/dessus en appuyant sur le bouton "supprimer les points"
- un bouton "reset" permettant de revenir aux paramètres par défaut (annule la suppression des points, réajuste les axes par défaut)
- 4 cases à cocher/décocher permettant de supprimer visuellement les barres horizontales/verticales, la courbe des points, les points, permettant une meilleure lisibilité.




