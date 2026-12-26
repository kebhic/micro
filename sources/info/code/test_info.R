# Tests de info.R : les valeurs attendues sont celles du livre.
# À lancer depuis ce dossier : Rscript test_info.R
source("info.R")
n <- 0
verifie <- function(nom, obtenu, attendu, tol = 1e-6) {
  a <- as.numeric(unlist(obtenu))
  if (length(a) != length(attendu) || any(abs(a - attendu) > tol)) stop(nom, " : ", paste(a, collapse = " "))
  n <<- n + 1
}
verifie("bulletin juste 8 fois sur 10 (ch. 1)", source_vaut(rbind(c(100, 0), c(40, 40)), c(.5, .5), rbind(c(.8, .2), c(.2, .8))), c(10))
verifie("bulletins timide et inquiet (ch. 1)", c(source_vaut(rbind(c(100, 0), c(40, 40)), c(.5, .5), rbind(c(.6, .4), c(0, 1))), source_vaut(rbind(c(100, 0), c(40, 40)), c(.5, .5), rbind(c(1, 0), c(.4, .6)))), c(8, 12))
verifie("prix de 0 à 100 (ch. 2)", reserve(function(p) punif(p, 0, 100), 2), c(20))
verifie("prix de 25 à 75 (ch. 2)", reserve(function(p) punif(p, 25, 75), 2), c(39.142135624), 0.001)
verifie("laboratoire (ch. 3)", persuader(.5, 1, .3), c(0.6, 0, 0.5, 0.6))
verifie("deux seuils (ch. 3)", persuader(c(.4, .8), c(1, 3), .5)[1], c(1.875))
verifie("trois qualités (ch. 4)", vider(c(20, 50, 90), c(40, 80, 110)), c(40, 60))
verifie("le silence se défait (ch. 5)", silence(0:100), c(0))
verifie("montrer coûte (ch. 5)", silence((1:1e5 - .5) / 1000, cout = 10), c(10), 0.01)
verifie("preuve une fois sur deux (ch. 5)", silence((1:1e5 - .5) / 1000, preuve = .5), c(41.421356237), 0.01)
verifie("tri (ch. 6)", trier(1/4, 1/2, 100, 72), c(96.648, 38.057, 0.18626, 8.915, 0.184), 0.002)
verifie("obligation (ch. 7)", obliger(c(120, -90), c(100, -60)), c(0.333333333, 0.666666667, 5, 6.666666667, 5))
verifie("contrat de soin (ch. 8)", soin(.5, .25, .5, 100, 72), c(90.5139, 56.4584, 34.0555, 8.5139, 1), 0.002)
verifie("au-delà du seuil (ch. 8)", soin(1, .25, .5, 100, 72)[5], c(0))
verifie("deux projets (ch. 9)", preter(c(130, 150), c(.9, .5), c(.8, .2)), c(130, 106.6, 1))
verifie("trois projets de même moyenne (ch. 9)", preter(c(120, 150, 240), c(1, .8, .5), rep(1/3, 3)), c(240, 120, 0.333333333))
verifie("atelier (ch. 10)", chomage(60, 40, 10, .5, .05, .05), c(0.111111111, 60, 2.5))
verifie("six clients sur dix (ch. 11)", c(deux_prix(.6), deux_prix(.5, .75), informes(8)), c(112, 88, 116, 100, 0.6))
verifie("file (ch. 12)", c(foule(100)[c(1, 3, 100)], sum(foule(100)), sum(foule(100, 19))), c(0.666666667, 0.740740741, 0.8, 79.52, 89.69678), 0.001)
cat(n, "tests réussis\n")
