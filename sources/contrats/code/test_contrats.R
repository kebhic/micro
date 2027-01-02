# Tests de contrats.R : les valeurs attendues sont celles du livre.
# À lancer depuis ce dossier : Rscript test_contrats.R
source("contrats.R")
n <- 0
verifie <- function(nom, obtenu, attendu, tol = .06) {
  stopifnot(length(obtenu) == length(attendu), all(abs(obtenu - attendu) <= tol))
  n <<- n + 1
}
p <- c(.2, .5, .8)
verifie("presser, trier (ch. 1)", c(effort(p, c(0, 1, 3), 2, 4), effort(p, c(0, 1, 3), 3, 4)), c(3.33, 27.8, 6.67, 56.1))
stopifnot(effort(p, c(0, 3, 4), 2, 4)["cout"] == Inf)
verifie("dettes de 40 et 60 (ch. 2)", c(dette(40), dette(60)), c(.6, 32, .4, 36), 1e-9)
verifie("un cinquième (ch. 3)", garantie(.2, 50, 2), 32, 1e-9)
verifie("deux, cinq, dix (ch. 4)", equipe(c(2, 5, 10)), c(.75, .36, .19), 1e-9)
verifie("se gêner (ch. 5)", sabotage(8, 10, 3), c(80, 5, 1.67))
verifie("la fenêtre (ch. 6)", c(fenetre(10, .5, .6, 15), fenetre(10, .5, .6, 8)), c(20, 12, 1, 20, 12, 0), 1e-9)
verifie("six jours (ch. 7)", secret(4, 6), 9.8, 1e-9)
verifie("cinq ans (ch. 8)", carriere(3, 5), c(.76, .51, .31, .14, 0), .005)
verifie("dix jours de chantier (ch. 9)", cache(10, 3, 6), 7)
stopifnot(parole(.5, 20, 20), !parole(.49, 20, 20), parole(.6, 20, 20, 5), !parole(.6, 20, 20, 7))
verifie("le moule (ch. 11)", c(moule(.5, 10), moule(.5, 10, 4)), c(5, 37.5, 7, 45.5), 1e-9)
verifie("un, deux, trois pressoirs (ch. 12)", c(apport(100, 150, .8, .5, 15), apport(100, 150, .8, .5, 15, 2), apport(100, 150, .8, .5, 15, 3)), c(20, 9.23, -.47), .01)
cat(n, "groupes de valeurs, aucun écart\n")
