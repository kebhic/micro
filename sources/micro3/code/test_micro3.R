# Tests de micro3.R : chaque valeur attendue est calculée à la main dans le livre.
# À lancer depuis ce dossier : Rscript test_micro3.R
source("micro3.R")
n <- 0
verifie <- function(nom, obtenu, attendu, tol = 1e-6) {
  a <- unname(unlist(obtenu)); if (!all(abs(a - attendu) <= tol)) stop(nom, " : ", paste(a, collapse = " "))
  n <<- n + 1
}
p <- rbind(c(30, 60), c(60, 30), c(40, 40)); x <- rbind(c(20, 10), c(10, 20), c(18, 18))
verifie("Afriat", as.vector(afriat(p, x)), c(-240, -240, 0, 1, 1, 1))
verifie("cycle", generalise(rbind(c(10, 20, 30), c(30, 10, 20), c(20, 30, 10)), rbind(c(2, 1, 2), c(2, 2, 1), c(1, 2, 2))), 0)
verifie("équivalents certains", sapply(c(.5, 1, 2), function(r) certain(c(100, 900), c(.5, .5), r)), c(400, 300, 180))
verifie("couverture", couvrir(900, 800, .25, .3, 1), 642.857, .01)
A <- list(c(300, 700), c(.5, .5)); B <- list(c(100, 500, 900), c(.25, .5, .25)); C <- list(c(100, 900), c(.5, .5))
cmp <- function(X, Y) comparer(X[[1]], X[[2]], Y[[1]], Y[[2]])
verifie("dominance", c(cmp(A, B), cmp(B, C), cmp(C, A), cmp(list(c(200, 900), c(.5, .5)), C)), c(2, 2, 0, 1))
D <- rbind(c(.8, .2), c(.4, .6)); verifie("pire cas", c(pire(c(400, 400), D), pire(c(900, 50), D)), c(400, 390))
e <- partage(rbind(c(900, 300), c(300, 500)), rbind(c(.6, .4), c(.6, .4)))
verifie("partage", c(e$prix, t(e$parts)), c(.5, .5, 720, 480, 480, 320))
appel <- function(s) pmax(s - 105, 0)
verifie("option", sapply(1:3, function(k) arbre(100, 1.2, .9, .05, k, appel)), c(7.143, 10.204, 15.290), .001)
verifie("dons", dons(c(120, 80)), c(200, 160, 40) / 3); verifie("impôt", dons(c(150, 30), public = 20)$total, 85)
verifie("Clarke", clarke(c(40, -10, -20)), c(1, 30, 0, 0)); verifie("refus", clarke(c(25, -10, -20)), c(0, 0, 5, 15))
verifie("menu", menu(c(8, 10, 12), c(3, 2, 1), 2), c(4, 7, 10, 24, 37.5, 48, 123))
verifie("regroupement", menu(c(8, 10, 12), c(3, 1, 4), 2), c(2, 2, 10, 14, 14, 62, 208))
verifie("réserve", c(recette(2), recette(2, 50), recette(3, 50)), c(100 / 3, 125 / 3, 53.125))
verifie("contrat", contrat(c(.8, .2), c(.4, .6), 2, 10), c(169, 64, 4))
verifie("trois résultats", contrat(c(.2, .3, .5), c(.4, .1, .5), 2, 10), c(36, 256, 144, 12))
verifie("part", part(20, 1, .01, 100), c(.8, 16, 160))
cat(n, "tests réussis\n")
