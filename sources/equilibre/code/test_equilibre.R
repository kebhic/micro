# Tests de equilibre.R : les valeurs attendues sont celles du livre.
# À lancer depuis ce dossier : Rscript test_equilibre.R
source("equilibre.R")
n <- 0
verifie <- function(nom, obtenu, attendu, tol = .006) {
  stopifnot(length(obtenu) == length(attendu), all(abs(obtenu - attendu) <= tol))
  n <<- n + 1
}
M <- rbind(c(0, 1, 0), c(0, 0, 1), c(1, 0, 0)) == 1
verifie("village (ch. 1)", chaine(M), TRUE)
M[1, 2] <- FALSE
verifie("une flèche de moins (ch. 1)", chaine(M), FALSE)
verifie("la famille (ch. 2)", alignes(c(.5, .25, .25), c(.25, .5, .25), c(.25, .25, .5)), FALSE)
verifie("maisons (ch. 3)", montee(rbind(c(8, 6, 3), c(9, 5, 4), c(7, 4, 1))), c(5, 2, 0))
verifie("copies (ch. 4)", coeur(c(1, 2, 3, 10, 100)), c(0, 4.14, 4.49, 4.87, 4.99))
verifie("géant (ch. 5)", geant(100), 5.01)
verifie("trois prix (ch. 6)", compter(2/7, 2/7), c(.125, 1, 8), 1e-6)
verifie("cadeau (ch. 7)", don(0, .3, -1, .6, .5, .1), c(5/3, -1/3), 1e-9)
verifie("crieur (ch. 8)", crieur(function(p) 5/p - 5, 1.1, .3, 4), c(1.1, .96, 1.02, .99, 1.005))
verifie("partage (ch. 9)", debreu(c(-4, 3), c(.6, .8), 10), c(1.28, -5.28, -.96, 3.96), 1e-9)
verifie("Badis (ch. 10)", sapply(c(0, 5, 10, 20, 40), function(t) 2 * patience(c(1, 1), c(.9, .8), t)[2]), c(1.33, 1.05, .76, .32, .04))
verifie("limites (ch. 11)", c(limite(0), limite(10), limite(100)), c(1.667, .75, 1.154, .571, 1.019, .51), 6e-4)
verifie("feuille (ch. 12)", feuille(.9, 3, 1, 5), c(.9, .75, .5, .25, .1, .04))
cat(n, "tests réussis\n")
