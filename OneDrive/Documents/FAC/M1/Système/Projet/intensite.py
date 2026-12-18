#!/usr/bin/env python3

import sys
import matplotlib.pyplot as plt


fichier = sys.argv[1]


# Exctraction des données

l_onde = []
intensite = []


with open(fichier, 'r') as fichier:

    for ligne in fichier :
        res = ligne.split()
        if len(res) >=2 :
            try:
                w = float(res[0])
                i = float(res[1])
            except ValueError:
                print("Une erreur est survenue")
                continue
                
            l_onde.append(w)
            intensite.append(i) 



if not l_onde or not intensite:
    sys.exit("Erreur. Le fichier ne contient pas de données.")


##### DEFINITION DES FONCTIONS ET VARIABLE DE BASES #####


# Fonctions

def minimum(liste):
    mini = liste[0]  
    for i in range(1,len(liste)):
        if mini > liste[i]:
            mini = liste[i]
    return mini


def maximum(liste):
    maxi = liste[0]
    for i in range(1,len(liste)):
        if maxi < liste[i]:
            maxi = liste[i]
    return maxi


def moy(liste):
    somme = 0
    n =  len(liste)
    for i in range (0,n):
        somme += float(liste[i])
    return somme/n




# Setup des fenêtres


start = l_onde[0]
end = l_onde[-1]

taille_fenetre = float(sys.argv[2])

n = int(( (end-start) // taille_fenetre )) +1    # nombre de fenêtres

taille = len(l_onde)





##### INITIALISATION DU DICTIONNAIRE #####  


dico = {}   # Création du dictionnaire
j=0     #def à l'exterieur pour ne pas etre impacté par la boucle for
fenetre = start
for i in range(n):
    dico[str(fenetre)]=[]    #Création des clés
    # Ajout des éléments
    while fenetre+taille_fenetre >= float(l_onde[j]) and j<taille-1:     #type l_onde[i] = str
        dico[str(fenetre)].append(intensite[j])
        j+=1
    fenetre+=taille_fenetre





    ##### SAUVEGARDE DES DONNEES #####


minI=minimum(intensite)
maxI=maximum(intensite)
moyI=moy(intensite)



    #####   AFFICHAGE #####
    
    
    # Print du nombre de données, min/max et moyenne
    
print(f"Le nombre de donnée est de : {taille}." )

# min
print(f"L'intensité minimale est de : {minI:.3f}.")

#max
print(f"L'intensité maximale est de : {maxI:.3f}.")

#moyenne
print(f"L'intensité moyenne est de : {moyI:.3f}.")





    ##### Plot #####


plt.plot(l_onde, intensite)
plt.xlabel("Longueur d'onde (nm)")
plt.ylabel("Intensité")
plt.title("Spectre photoluminescence")
plt.show()