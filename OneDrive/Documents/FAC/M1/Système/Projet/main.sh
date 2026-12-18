#!/bin/bash

if [ ! -f "$1" ]; then
    echo "$1 : Fichier introuvable, veuillez donner en argument un fichier valide. Checkez le readme pour en savoir plus."
    exit 1
    
    
fi

read -p "Veuillez indiquer la taille en nm des fenÃªtres de longueurs d'onde que vous souhaitez. Une fenêtre plus petite permettra une plus grande précision (ex:10)" fenetre

if [ "$fenetre" = "None" ]; then
    fenetre=10
fi

python3 recherche.py "$1" "$fenetre"