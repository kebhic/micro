# Tests de info.py : les valeurs attendues sont celles du livre.
# À lancer depuis ce dossier : python test_info.py
from info import *
n = 0
def verifie(nom, obtenu, attendu, tol=1e-6):
    global n
    a = np.ravel(obtenu).astype(float)
    assert a.shape == (len(attendu),) and np.all(abs(a - attendu) <= tol), (nom, a)
    n += 1
verifie("bulletin juste 8 fois sur 10 (ch. 1)", source_vaut([[100, 0], [40, 40]], [.5, .5], [[.8, .2], [.2, .8]]), [10])
verifie("bulletins timide et inquiet (ch. 1)", [source_vaut([[100, 0], [40, 40]], [.5, .5], [[.6, .4], [0, 1]]), source_vaut([[100, 0], [40, 40]], [.5, .5], [[1, 0], [.4, .6]])], [8, 12])
verifie("prix de 0 à 100 (ch. 2)", reserve(lambda p: np.clip(p / 100, 0, 1), 2), [20])
verifie("prix de 25 à 75 (ch. 2)", reserve(lambda p: np.clip((p - 25) / 50, 0, 1), 2), [39.142135624], 0.001)
verifie("laboratoire (ch. 3)", persuader([.5], [1], .3), [0.6, 0, 0.5, 0.6])
verifie("deux seuils (ch. 3)", persuader([.4, .8], [1, 3], .5)[0], [1.875])
verifie("trois qualités (ch. 4)", vider([20, 50, 90], [40, 80, 110]), [40, 60])
verifie("le silence se défait (ch. 5)", silence(range(101)), [0])
verifie("montrer coûte (ch. 5)", silence((np.arange(1e5) + .5) / 1000, cout=10), [10], 0.01)
verifie("preuve une fois sur deux (ch. 5)", silence((np.arange(1e5) + .5) / 1000, preuve=.5), [41.421356237], 0.01)
verifie("tri (ch. 6)", trier(1/4, 1/2, 100, 72), [96.648, 38.057, 0.18626, 8.915, 0.184], 0.002)
verifie("obligation (ch. 7)", obliger([120, -90], [100, -60]), [0.333333333, 0.666666667, 5, 6.666666667, 5])
verifie("contrat de soin (ch. 8)", soin(.5, .25, .5, 100, 72), [90.5139, 56.4584, 34.0555, 8.5139, 1], 0.002)
verifie("au-delà du seuil (ch. 8)", soin(1, .25, .5, 100, 72)[4], [0])
verifie("deux projets (ch. 9)", preter([130, 150], [.9, .5], [.8, .2]), [130, 106.6, 1])
verifie("trois projets de même moyenne (ch. 9)", preter([120, 150, 240], [1, .8, .5], [1/3] * 3), [240, 120, 0.333333333])
verifie("atelier (ch. 10)", chomage(60, 40, 10, .5, .05, .05), [0.111111111, 60, 2.5])
verifie("six clients sur dix (ch. 11)", [*deux_prix(.6), *deux_prix(.5, .75), informes(8)], [112, 88, 116, 100, 0.6])
verifie("file (ch. 12)", [*foule(100)[[0, 2, 99]], foule(100).sum(), foule(100, 19).sum()], [0.666666667, 0.740740741, 0.8, 79.52, 89.69678], 0.001)
print(n, "tests réussis")
