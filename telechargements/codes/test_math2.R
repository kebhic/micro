# Tests de math2.R : chaque valeur attendue est calculée à la main
# dans le livre. À lancer depuis ce dossier : Rscript test_math2.R
source("math2.R", encoding = "UTF-8")
n <- 0
verifie <- function(nom, obtenu, attendu, tol = 1e-3) {
  obtenu <- as.vector(unname(obtenu))
  ok <- length(obtenu) == length(attendu) && all(abs(obtenu - attendu) < tol)
  if (!ok) stop(nom, " : obtenu ", paste(round(obtenu, 5), collapse = " "))
  n <<- n + 1 }
F <- function(p) p^3 + 10 * p^2 - 1000
verifie("dichotomie (ch. 1)", dichotomie(F, 7, 8)[1], 7.548777, 1e-6)
verifie("Newton (ch. 2)", newton(F, \(p) 3 * p^2 + 20 * p, 8)[1], 7.548777, 1e-6)
f <- function(x) sqrt(x[1] * x[2])
verifie("gradient (ch. 6)", gradient(f, c(100, 64)), c(0.4, 0.625), 1e-6)
verifie("hessienne (ch. 6)", hessienne(f, c(100, 64)),
        c(-0.002, 0.003125, 0.003125, -0.004883), 1e-5)
verifie("trapèzes (ch. 3)", trapezes(\(x) 1 / x, 1, 2, 10), 0.693771, 1e-6)
verifie("Lagrange (ch. 9)", newton_systeme(\(v) c(4 - v[3] * v[2] / (2 * f(v)),
        9 - v[3] * v[1] / (2 * f(v)), 6 - f(v)), c(8, 5, 10)), c(9, 4, 12))
verifie("point fixe (ch. 10)", point_fixe(\(p) sqrt(1000 / (p + 10)), 5, 0.2722),
        c(7.548777, 11), 1e-5)
r <- iterer_valeur(cbind(c(100, 70, 30), 20), cbind(c(2, 3, 3), 2), 0.9)
verifie("machine (ch. 10)", r$valeur, c(516.842, 463.158, 436.842))
verifie("plan (ch. 10)", r$action, c(1, 1, 2))
verifie("substituts (ch. 11)", range(tous_max(\(x) 2 * x + (1200 - 30 * x) / 15,
        seq(0, 40, 0.5))), c(0, 40))
cat(n, "tests réussis\n")
