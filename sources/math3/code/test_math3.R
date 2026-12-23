# Tests de math3.R : chaque valeur attendue est calculée à la main
# dans le livre. À lancer depuis ce dossier : Rscript test_math3.R
source("math3.R", encoding = "UTF-8")
n <- 0
verifie <- function(nom, obtenu, attendu, tol = 1e-6) {
  obtenu <- as.vector(unname(unlist(obtenu)))
  ok <- length(obtenu) == length(attendu) && all(abs(obtenu - attendu) < tol)
  if (!ok) stop(nom, " : obtenu ", paste(round(obtenu, 5), collapse = " "))
  n <<- n + 1 }
verifie("projection (ch. 1)", projeter_budget(c(20, 30), c(30, 60), 1200), c(12, 14))
verifie("trois biens (ch. 1)", projeter_budget(c(10, 2, 8), c(2, 2, 1), 20), c(6.8, 0, 6.4))
A <- cbind(c(2, 1), c(1, 3))
verifie("Farkas, oui (ch. 2)", farkas(A, c(4, 7))$solution, c(1, 2))
verifie("Farkas, non (ch. 2)", farkas(A, c(1, 4))$certificat, c(0.3, -0.1))
G <- rbind(c(2, 1), c(1, 2), c(-1, 0), c(0, -1)); b <- c(100, 110, 0, 0)
verifie("sommets (ch. 3)", sommets(G, b) %*% c(5, 4), c(310, 250, 220, 0))
verifie("candidats (ch. 5)", nrow(candidats(diag(2, 2), c(0, 0), G, b)), 6)
verifie("marges (ch. 10)", candidats(diag(-0.1, 2), c(8, 8), G, b), c(30, 40, 2, 1, 0, 0))
verifie("mineurs (ch. 6)", mineurs(c(1, 1, 1), 1 - diag(3)), c(2, -3))
z <- function(l) max(0, 60 - 1.5 * l) + max(0, 60 - 3 * l) - 60
verifie("tâtonnement (ch. 7)", tail(tatonner(z, 0, 0.4, 100), 1), 40 / 3)
verifie("simplexe (ch. 8)", simplexe(G[1:2, ], b[1:2], c(5, 4)), c(30, 40, 2, 1, 310))
beale <- rbind(c(1/4, -60, -1/25, 9), c(1/2, -90, -1/50, 3), c(0, 0, 1, 0))
verifie("Beale (ch. 8)", simplexe(beale, c(0, 0, 1), c(3/4, -150, 1/50, -6))$valeur, 0.05)
M <- rbind(5:2, 2:5, 2, 1)
part <- function(k) { d <- which(M %*% k < 10 * k); if (length(d)) d[1] else which(k > 0)[1] }
verifie("portes (ch. 9)", portes(part, 4, 1000)$etapes, 1515)
scarf <- function(p) { r <- p / (p + p[c(2, 3, 1)]); r + r[c(3, 1, 2)] - 1 }
p <- runge(scarf, c(1.2, 1.05, 0.75), 0.1, 600)
verifie("Scarf (ch. 10)", c(sum(p^2), prod(p)), c(3.105, 0.945), 1e-5)
cat(n, "tests réussis\n")
