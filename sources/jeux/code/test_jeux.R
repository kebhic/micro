# Tests de jeux.R : chaque valeur attendue est calculée à la main dans le livre.
# À lancer depuis ce dossier : Rscript test_jeux.R
source("jeux.R")
n <- 0
verifie <- function(nom, obtenu, attendu, tol = 1e-6) {
  a <- as.numeric(unlist(obtenu))
  if (length(a) != length(attendu) || any(abs(a - attendu) > tol)) stop(nom, " : ", paste(a, collapse = " "))
  n <<- n + 1
}
verifie("programme (Math. 3)", programme(c(2, 3), rbind(c(1, 1), c(1, 3)), c(4, 6)), c(9, 3, 1, 1.5, .5))
A <- rbind(c(4, 6, 1), c(1, 3, 3), c(2, 2, 0)); B <- rbind(c(4, 6, 1), c(5, 1, 0), c(5, 1, 6))
verifie("quatre coups (ch. 1)", eliminer(A, B), c(1, 2))
abc <- rbind(c(4, 0), c(0, 4), c(1, 1)); abcB <- rbind(c(3, 1), c(1, 0), c(0, 5))
verifie("mélange (ch. 1)", eliminer(abc, abcB), c(1, 1))
verifie("domine (ch. 1)", c(domine(abc, 3), domine(sqrt(abc), 3)), c(1, 0))
D <- rbind(c(3, 1, 2), c(1, 4, 0), c(2, 3, 1)); E <- rbind(c(2, 0, 3), c(1, 2, 1), c(4, 1, 0))
verifie("neuf cases (ch. 2)", purs(D, E), c(2, 1, 2, 3))
geste <- rbind(c(0, -1, 1), c(1, 0, -1), c(-1, 1, 0)); verifie("gestes (ch. 2)", length(purs(geste, -geste)), 0)
but <- rbind(c(50, 90), c(80, 60))
verifie("pénalty (ch. 3)", valeur(but), c(70, 1/3, 2/3, .5, .5), 1e-5)
P <- rbind(c(0, -1, 2), c(1, 0, -1), c(-2, 1, 0)); verifie("pierre double (ch. 3)", valeur(P), c(0, .25, .5, .25, .25, .5, .25), 1e-5)
verifie("pierre double, équilibres", equilibres(P, -P), c(.25, .5, .25, .25, .5, .25), 1e-5)
S1 <- rbind(c(2, 0), c(0, 1)); S2 <- rbind(c(1, 0), c(0, 2))
verifie("soirée (ch. 3)", t(equilibres(S1, S2)), c(1, 0, 1, 0, 0, 1, 0, 1, 2/3, 1/3, 1/3, 2/3), 1e-5)
C <- rbind(c(6, 2), c(7, 0)); verifie("carrefour (ch. 4)", correle(C, t(C)), c(.5, .25, .25, 0, 5.25, 5.25))
bo <- rbind(c(3, 0), c(5, 1)); verifie("boulangers (ch. 4)", correle(bo, t(bo))$gains, c(1, 1))
entree <- function(cout, aide) noeud(1, dehors = fin(0, 8 - cout), entrer = noeud(2, partager = fin(3, 3 - cout), casser = fin(-2, 1 - cout + aide)))
verifie("entrée (ch. 5)", remonter(entree(0, 0))$gains, c(3, 3))
verifie("machines (ch. 5)", remonter(noeud(2, rien = entree(0, 0), machines = entree(2, 3)))$gains, c(0, 6))
r <- rbind(c(1, 1), c(2, 2)); f <- function(e, x, y) if (e == 2 || x + y > 2) 2 else 1
verifie("rancune (ch. 6)", sapply(c(.49, .5, .9), function(d) tient(r, f, d, bo, t(bo))$tient), c(0, 1, 1))
r2 <- rbind(c(1, 1), c(2, 2), c(2, 2)); f2 <- function(e, x, y) if (e == 1) 1 + (x + y > 2) else c(3, 1)[e - 1]
verifie("deux jours (ch. 6)", sapply(c(.6, .62), function(d) tient(r2, f2, d, bo, t(bo))$tient), c(0, 1))
r3 <- rbind(c(1, 1), c(1, 2), c(2, 1), c(2, 2)); f3 <- function(e, x, y) 2 * (y - 1) + x
verifie("donnant-donnant (ch. 6)", sapply(c(.5, .7, .9), function(d) tient(r3, f3, d, bo, t(bo))$tient), c(0, 0, 0))
verifie("Nash (ch. 7)", partage_nash(identity, sqrt), 200/3, 1e-3)
verifie("désaccord (ch. 7)", partage_nash(identity, identity, c(20, 0)), 60, 1e-3)
verifie("offres (ch. 7)", c(sapply(1:4, function(k) offres(.9, .9, k)), offres(.95, .9), offres(.9, .9)), c(100, 10, 91, 18.1, 10/.145, 100/1.9))
verifie("offres, patiences inégales", offres(.95, .9, 400), offres(.95, .9))
P1 <- list(1:3, 4:6, 7:9); P2 <- list(1:4, 5:8, 9)
verifie("étages (ch. 8)", sapply(0:4, function(m) length(etages(1:8, list(P1, P2), m))), c(8, 6, 4, 3, 0))
verifie("atteint (ch. 8)", atteint(1, list(P1, P2)), 1:9)
U <- array(0, c(2, 1, 2, 3)); for (t in 1:2) for (a in 1:2) for (b in 1:3) {
  g <- if (b == 3 || a == b) a else NA; U[t, 1, a, b] <- if (is.na(g)) .5 else g == t }
G <- bayes(U, U, matrix(c(.5, .5))); verifie("vote (ch. 9)", c(G$A["12", ], purs(G$A, G$B)), c(.75, .75, 1, 2, 3))
u <- w <- array(0, c(2, 2, 2))              # types : fort, fragile ; café, lait ; laisser, défier
for (t in 1:2) for (g in 1:2) for (a in 1:2) { u[t, g, a] <- (t == g) + 2 * (a == 1); w[t, g, a] <- t == a }
verifie("petit déjeuner (ch. 10)", t(signal(u, w, c(.9, .1))), c(1, 1, 1, 2, 2, 2, 2, 1))
fc <- rbind(c(-1, 4), c(0, 2)); verifie("faucons (ch. 11)", sapply(c(1, 2, 5), function(T) repliquer(fc, c(.1, .9), T)[1]), c(.31, .49, .65), .005)
z <- regrets(but, 10000); verifie("regrets (ch. 11)", c(z$x[1], z$y[1], z$regret), c(.33, .51, .11), .005)
paires <- function(a, b, c, t) function(S) if (length(S) == 3) t else if (length(S) < 2) 0 else if (!3 %in% S) a else if (!2 %in% S) b else c
verifie("villages (ch. 12)", c(coeur(3, paires(60, 40, 30, 90))$faudrait, coeur(3, paires(60, 50, 40, 70))$faudrait), c(90, 75))
verifie("subvention (ch. 12)", coeur(3, paires(60, 50, 40, 70))$partage, c(35, 25, 15))
taxi <- function(S) max(0, c(6, 12, 42)[S]); gants <- function(S) if (1 %in% S && length(S) > 1) 12 else 0
verifie("Shapley (ch. 12)", c(shapley(3, taxi), shapley(3, gants), shapley(3, paires(60, 40, 30, 90))), c(2, 5, 35, 8, 2, 2, 110/3, 95/3, 65/3), 1e-5)
verifie("gants, cœur (ch. 12)", coeur(3, gants), c(0, 12, 12, 0, 0))
vote <- function(v, q) function(S) as.numeric(sum(v[S]) >= q)
verifie("vote pondéré (ch. 12)", c(shapley(3, vote(c(50, 49, 1), 51)), shapley(6, vote(c(4, 4, 4, 2, 2, 1), 12))), c(2/3, 1/6, 1/6, 7/30, 7/30, 7/30, .15, .15, 0), 1e-5)
cat(n, "tests réussis\n")
