#!/usr/bin/env python3

import matplotlib.pyplot as plt
from matplotlib.widgets import Button, CheckButtons, RangeSlider
from intensite import l_onde, intensite


wavelenght = l_onde
intensity = intensite
stat = []





xmin=wavelenght[0]
xmax=wavelenght[-1]

ymin=intensity[0]
ymax=intensity[1]


tampon=intensity.copy()




    ##### LES FONCTIONS #####
    
    
def trouver_points_y(ymin, ymax):
    for i in range(len(intensity)):
        if intensity[i] is not None and (intensity[i] > ymax or intensity[i] < ymin):
            intensity[i] = None
    return intensity



def trouver_points_x(xmin, xmax):
    indice_g, indice_d = None, None
    verif_g, verif_d = False, False

    for k in range(len(wavelenght)):
        if wavelenght[k] >= xmin:
            indice_g = k
            verif_g=True
            break

    for k in range(len(wavelenght) - 1, -1, -1):
        if wavelenght[k] <= xmax:
            indice_d = k
            verif_d=True
            break
    
    if verif_g == verif_d == True:
        ajuster = True
    print(ajuster)
    
    
    return indice_g, indice_d, ajuster






    ##### LE GRAPHE #####

fig, ax = plt.subplots()


graph, =ax.plot(wavelenght, intensity, label="Courbe")
ax.set_xlim(min(wavelenght)*0.9, max(wavelenght)*1.1)   # p-e changer pour harmoniser 
ax.set_ylim(min(intensity)*0.9, max(intensity)*1.1)     # " "

points, =ax.plot(wavelenght, intensity, 'o', markersize=4, label="Points")
plt.subplots_adjust(bottom=0.3)  


vertical_g = ax.axvline(min(wavelenght), color='black', label="set xg")
vertical_d = ax.axvline(max(wavelenght), color='black', label="set xd")

horizontal_b = ax.axhline(min(intensity), color='black', label="set yb")
horizontal_t = ax.axhline(max(intensity), color='black', label="set yt")



plt.xlabel("Longueur d'onde (nm)")
plt.ylabel("Intensité")
plt.title("Spectre photoluminescence")
plt.grid(True)





    ##### LES BOUTONS & INTERACTIONS #####




# RangeSliders


slider_ax = fig.add_axes((0.20, 0.175, 0.60, 0.03))     #x, y, largeur, hauteur
slider = RangeSlider(slider_ax, "Longueur d'onde (nm)",
                     min(wavelenght), max(wavelenght),
                     valinit=(min(wavelenght), max(wavelenght)))



def update(val):


    vertical_g.set_xdata([val[0], val[0]])
    vertical_d.set_xdata([val[1], val[1]])
    
    fig.canvas.draw_idle()    

    global xmin, xmax
    xmin, xmax = val

slider.on_changed(update)


# y

slider2_ax = fig.add_axes((0.95, 0.3, 0.015, 0.55))
slider2 = RangeSlider(slider2_ax, "Intensité",
                     min(intensity), max(intensity),
                     valinit=(min(intensity), max(intensity)),
                     orientation='vertical')


def update2(val):


    horizontal_b.set_ydata([val[0], val[0]])
    horizontal_t.set_ydata([val[1], val[1]])
    
    fig.canvas.draw_idle()    

    global ymin, ymax
    ymin, ymax = val

slider2.on_changed(update2)





# Bouton ajuster les axes

ax_ajuster = plt.axes([0.05, 0.05, 0.15, 0.075])
bouton_ajuster = Button(ax_ajuster, "Ajuster les axes")


def ajuster_lim(event):
    xmin, xmax = slider.val
    i_g, i_d, verif = trouver_points_x(xmin, xmax) # Nécessaire pour connaître le y max de la zone

    if verif:
        ax.set_xlim(xmin, xmax)
        sliced = [v for v in intensity[i_g:i_d + 1] if v is not None]
        if sliced:
            delta = max(sliced) - min(sliced)
            ax.set_ylim(min(sliced) - delta/10, max(sliced) + delta/10)
            
            slider2.set_val((min(sliced) - delta/10, max(sliced) + delta/10))

    fig.canvas.draw_idle()

bouton_ajuster.on_clicked(ajuster_lim)






# Supprimer 


ax_supprimer = plt.axes([0.20, 0.05, 0.15, 0.075])
bouton_supprimer = Button(ax_supprimer, "Supprimer les points")


def supp(event):

    new_points=trouver_points_y(ymin, ymax)
    points.set_ydata(new_points)
    graph.set_ydata(new_points)
    
    fig.canvas.draw_idle()

bouton_supprimer.on_clicked(supp)





# Bouton On/Off

groupes = {
    "Courbe": [graph],
    "Points": [points],
    "Barres verticales": [vertical_g, vertical_d],
    "Barres horizontales": [horizontal_b, horizontal_t],
}
n = len(groupes)
line_colors = [lignes[0].get_color() for lignes in groupes.values()]

rax = plt.axes([0.4, 0.02, 0.25, 0.14])
check = CheckButtons(
    ax=rax,
    labels=list(groupes.keys()),
    actives=[lignes[0].get_visible() for lignes in groupes.values()],
    label_props={'color': line_colors, 'fontsize': [12]*n, 'fontweight': ['bold']*n},
    frame_props={'edgecolor': line_colors, 's': [200]*n, 'linewidth': 1.5},
    check_props={'facecolor': line_colors, 's': [75]*n, 'linewidth': 1.5},
)


def masquer(label):
    nouvel_etat = not groupes[label][0].get_visible()
    for ln in groupes[label]:
        ln.set_visible(nouvel_etat)
    fig.canvas.draw_idle()

check.on_clicked(masquer)





# Bouton reset

ax_reset = plt.axes([0.7, 0.05, 0.2, 0.075])
bouton_reset = Button(ax_reset, "Reset")

def reset(event):
    
    intensity[:] = tampon
    points.set_ydata(intensity)
    graph.set_ydata(intensity)
    
    ax.set_xlim(min(wavelenght)-10, max(wavelenght)+10)
    ax.set_ylim(min(intensity)-100, max(intensity)+100)

    slider.set_val((min(wavelenght), max(wavelenght)))
    slider2.set_val((min(intensity), max(intensity)))

    fig.canvas.draw_idle()

bouton_reset.on_clicked(reset)






# Survol

annot = ax.annotate("", xy=(0, 0), xytext=(15, 15), textcoords="offset points",
                    bbox=dict(boxstyle="round", fc="white"))
annot.set_visible(False)

def survol(event):
    if event.inaxes == ax and points.get_visible():
        trouve, info = points.contains(event)
        if trouve:
            k = info["ind"][0]
            annot.xy = (wavelenght[k], intensity[k])
            annot.set_text(f"λ = {wavelenght[k]:.1f} nm\n I = {intensity[k]:.0f}")
            annot.set_visible(True)
            fig.canvas.draw_idle()
            return
    if annot.get_visible():
        annot.set_visible(False)
        fig.canvas.draw_idle()

fig.canvas.mpl_connect("motion_notify_event", survol)





# Rectangle selector 
"""
def zoom(eclick, erelease):
    x1, y1 = eclick.xdata, eclick.ydata
    x2, y2 = erelease.xdata, erelease.ydata
    ax.set_xlim(min(x1, x2), max(x1, x2))
    ax.set_ylim(min(y1, y2), max(y1, y2))
    fig.canvas.draw_idle()

selecteur = RectangleSelector(ax, zoom, interactive=True)
"""



plt.show()