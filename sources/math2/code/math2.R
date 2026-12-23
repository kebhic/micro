# Boîte à outils de Mathématiques 2 (R de base, aucun paquet)

dichotomie <- function(f, a, b, tol = 1e-10) {
  if (f(a) * f(b) > 0) stop("f(a) et f(b) ont le même signe")
  n <- 0
  while (b - a > tol) {
    c <- (a + b) / 2; n <- n + 1
    if (f(a) * f(c) <= 0) b <- c else a <- c }
  c(racine = (a + b) / 2, etapes = n) }

newton <- function(f, df, x, tol = 1e-10, maxi = 50) {
  for (n in 1:maxi) {
    pas <- f(x) / df(x); x <- x - pas
    if (abs(pas) < tol) return(c(racine = x, etapes = n)) }
  stop("pas de convergence : changer de départ") }

gradient <- function(f, a, h = 1e-5) sapply(seq_along(a), function(i) {
  e <- replace(numeric(length(a)), i, h)
  (f(a + e) - f(a - e)) / (2 * h) })

hessienne <- function(f, a, h = 1e-3) sapply(seq_along(a), function(i) {
  e <- replace(numeric(length(a)), i, h)
  (gradient(f, a + e, h) - gradient(f, a - e, h)) / (2 * h) })

trapezes <- function(f, a, b, n) {
  y <- f(seq(a, b, length.out = n + 1))
  (b - a) / n * (sum(y) - (y[1] + y[n + 1]) / 2) }

newton_systeme <- function(F, x, tol = 1e-10, maxi = 50) {
  for (n in 1:maxi) {
    J <- t(sapply(seq_along(x), function(j) gradient(\(v) F(v)[j], x)))
    pas <- solve(J, F(x)); x <- x - pas
    if (max(abs(pas)) < tol) return(x) }
  stop("pas de convergence : changer de départ") }

point_fixe <- function(regle, x, k, eps = 1e-6) {   # k : rapport, k < 1
  n <- 0
  repeat {
    y <- regle(x); n <- n + 1
    if (max(abs(y - x)) <= eps * (1 - k) / k) return(c(y, etapes = n))
    x <- y } }

iterer_valeur <- function(gain, suivant, beta, eps = 1e-6) {
  V <- numeric(nrow(gain))               # une ligne par état,
  repeat {                               # une colonne par action
    Q <- gain + beta * matrix(V[suivant], nrow(gain)); W <- apply(Q, 1, max)
    if (max(abs(W - V)) <= eps * (1 - beta) / beta)
      return(list(valeur = W, action = max.col(Q, "first")))
    V <- W } }

tous_max <- function(f, grille, tol = 1e-9) {
  y <- sapply(grille, f); grille[y >= max(y) - tol] }
