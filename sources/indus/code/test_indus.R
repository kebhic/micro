# Tests de indus.R : les valeurs attendues sont celles du livre.
# À lancer depuis ce dossier : Rscript test_indus.R
source("indus.R")
n <- 0
verifie <- function(nom, obtenu, attendu, tol = .06) {
  stopifnot(length(obtenu) == length(attendu), all(abs(obtenu - attendu) <= tol))
  n <<- n + 1
}
verifie("perte critique (ch. 1)", critique(.05, .5), .0909, 1e-4)
verifie("chacun à son bout (ch. 2)", places(0, 0, 20), c(20, 20, .5))
verifie("deux qualités (ch. 3)", c(qualites(1, 2), qualites(8/7, 2)),
        c(14.286, 57.143, 408.2, 3265.3, 14.286, 50, 416.7, 2916.7))
verifie("avec la norme (ch. 3)", qualites(1.5, 2), c(11.5, 30.8, 355, 1893.5))
verifie("le même produit, de 30 à 100 (ch. 4)", annonces(10, 20, 100), c(2.079, .875, 43.8))
verifie("deux, trois dates (ch. 5)", c(durable(2, .8), durable(3, .8)), c(45, 2250, 41.3, 2063.2))
verifie("sans dernière date (ch. 5)", durable(400, .8), c(30.9, 1545.1))
verifie("capacité (ch. 6)", capacite(405, 120, 30)[c(1, 3)], c(49.75, 2002.4), .1)
verifie("guerre (ch. 7)", guerre(700, 200, 1825, .8), 3)
verifie("brevet (ch. 8)", brevet(40, .1, 20)[3], 4129, .6)
verifie("trois vendeurs (ch. 9)", patience(3), 2/3, 1e-9)
verifie("marge et report (ch. 10)", economie(30, .5), 30)
verifie("quatre maillons (ch. 11)", chaine(4, 100, 20), 95)
verifie("dédit (ch. 11)", dedit(100, 50), c(75, 50, 6.25))
verifie("menu (ch. 12)", c(menu(20, 40, .5, 100), menu(20, 40, .75, 100)), c(20, 60, 800, 20, 100, 0))
cat(n, "tests réussis\n")
