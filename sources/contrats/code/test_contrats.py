# Tests de contrats.py : les valeurs attendues sont celles du livre.
# À lancer depuis ce dossier : python test_contrats.py
from contrats import *
n = 0
def verifie(nom, obtenu, attendu, tol=.06):
    global n
    a = np.ravel(obtenu).astype(float)
    assert a.shape == (len(attendu),) and np.all(abs(a - attendu) <= tol), (nom, a)
    n += 1
p = [.2, .5, .8]
verifie("presser, trier (ch. 1)", [effort(p, [0, 1, 3], 1, 4), effort(p, [0, 1, 3], 2, 4)], [3.33, 27.8, 6.67, 56.1])
assert effort(p, [0, 3, 4], 1, 4)[1] == np.inf
verifie("dettes de 40 et 60 (ch. 2)", [dette(40), dette(60)], [.6, 32, .4, 36], 1e-9)
verifie("un cinquième (ch. 3)", garantie(.2, 50, 2), [32], 1e-9)
verifie("deux, cinq, dix (ch. 4)", [equipe(k) for k in (2, 5, 10)], [.75, .36, .19], 1e-9)
verifie("se gêner (ch. 5)", sabotage(8, 10, 3), [80, 5, 1.67])
verifie("la fenêtre (ch. 6)", [fenetre(10, .5, .6, 15), fenetre(10, .5, .6, 8)], [20, 12, 1, 20, 12, 0], 1e-9)
verifie("six jours (ch. 7)", secret(4, 6), [9.8], 1e-9)
verifie("cinq ans (ch. 8)", carriere(3, 5), [.76, .51, .31, .14, 0], .005)
verifie("dix jours de chantier (ch. 9)", cache(10, 3, 6), [7])
assert parole(.5, 20, 20) and not parole(.49, 20, 20) and parole(.6, 20, 20, 5) and not parole(.6, 20, 20, 7)
verifie("le moule (ch. 11)", [moule(.5, 10), moule(.5, 10, 4)], [5, 37.5, 7, 45.5], 1e-9)
verifie("un, deux, trois pressoirs (ch. 12)", [apport(100, 150, .8, .5, 15, k) for k in (1, 2, 3)], [20, 9.23, -.47], .01)
print(n, "groupes de valeurs, aucun écart")
