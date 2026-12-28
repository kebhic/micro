# Tests de equilibre.py : les valeurs attendues sont celles du livre.
# À lancer depuis ce dossier : python test_equilibre.py
from equilibre import *

n = 0


def verifie(nom, obtenu, attendu, tol=.006):
    global n
    assert np.allclose(obtenu, attendu, rtol=0, atol=tol), nom
    n += 1


M = np.array([[0, 1, 0], [0, 0, 1], [1, 0, 0]])
verifie("village (ch. 1)", chaine(M), True)
M[0, 1] = 0
verifie("une flèche de moins (ch. 1)", chaine(M), False)
verifie("la famille (ch. 2)", alignes([.5, .25, .25], [.25, .5, .25], [.25, .25, .5]), False)
verifie("maisons (ch. 3)", montee([[8, 6, 3], [9, 5, 4], [7, 4, 1]]), [5, 2, 0])
verifie("copies (ch. 4)", coeur(np.array([1, 2, 3, 10, 100])), [0, 4.14, 4.49, 4.87, 4.99])
verifie("géant (ch. 5)", geant(100), 5.01)
verifie("trois prix (ch. 6)", compter(2/7, 2/7), [.125, 1, 8], 1e-6)
verifie("cadeau (ch. 7)", don(0, .3, [-1], [.6], .5, .1), [5/3, -1/3], 1e-9)
verifie("crieur (ch. 8)", crieur(lambda p: 5/p - 5, 1.1, .3, 4), [1.1, .96, 1.02, .99, 1.005])
verifie("partage (ch. 9)", debreu([-4, 3], [.6, .8], 10), [[1.28, -.96], [-5.28, 3.96]], 1e-9)
verifie("Badis (ch. 10)", [2 * patience([1, 1], [.9, .8], t)[1] for t in (0, 5, 10, 20, 40)], [1.33, 1.05, .76, .32, .04])
verifie("limites (ch. 11)", [limite(k) for k in (0, 10, 100)], [[1.667, .75], [1.154, .571], [1.019, .51]], 6e-4)
verifie("feuille (ch. 12)", feuille(.9, 3, 1, 5), [.9, .75, .5, .25, .1, .04])
print(n, "tests réussis")
