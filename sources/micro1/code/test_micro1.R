# Tests de micro1.R : chaque valeur attendue est calculée à la main
# dans le livre. À lancer depuis ce dossier : Rscript test_micro1.R
source("micro1.R", encoding = "UTF-8")
n <- 0
verifie <- function(nom, obtenu, attendu, tol = 1e-3) {
  ok <- all(abs(unname(obtenu) - attendu) < tol)
  if (!ok) stop(nom, " : obtenu ", paste(round(obtenu, 4), collapse = " "))
  n <<- n + 1
}
D  <- function(p) 120 - 2 * p;  S  <- function(p) -30 + 3 * p
PD <- function(q) 60 - q / 2;   PS <- function(q) 10 + q / 3
C  <- function(q) 600 + 10 * q + q^2 / 6
verifie("équilibre (ch. 2)", equilibre(D, S, 10, 60), c(30, 60))
verifie("taxe (ch. 2, 3)", taxe(D, S, 10, 20, 60), c(36, 26, 48, 480))
verifie("élasticités (ch. 3)", c(elasticite(D, 30), elasticite(S, 30)),
        c(-1, 1.5))
verifie("surplus (ch. 9)", surplus(PD, PS, 60, 30), c(900, 600, 1500))
verifie("perte d'une taxe (ch. 9)", perte(PD, PS, 48, 60), 60)
verifie("monopole (ch. 10)", monopole(PD, C, 119), c(37.5, 41.25, 337.5))
verifie("perte du monopole (ch. 10)", perte(PD, PS, 37.5, 60), 210.9375)
cat(n, "tests réussis\n")
