# Boîte à outils de « Théorie des jeux », en R de base.
# Un jeu à deux : A, les gains du premier (lignes) ;
# B, ceux du second (colonnes).
petit <- 1e-9
arrondi <- function(x, k = 6) { x <- round(x, k); x[x == 0] <- 0; x }

# --- Programme linéaire : le plus grand c.x, avec A x <= b, x >= 0 (b >= 0)
programme <- function(c, A, b) {
  m <- nrow(A); n <- ncol(A); base <- n + seq_len(m)
  T <- unname(rbind(cbind(A, diag(m), b), c(-c, rep(0, m + 1))))
  repeat {
    j <- which(T[m + 1, 1:(n + m)] < -petit)[1]      # règle de Bland
    if (is.na(j)) break
    q <- ifelse(T[1:m, j] > petit, T[1:m, n + m + 1] / T[1:m, j], Inf)
    if (all(is.infinite(q))) stop("gain sans limite")
    i <- which(q <= min(q) + petit); i <- i[which.min(base[i])]
    T[i, ] <- T[i, ] / T[i, j]
    for (k in setdiff(1:(m + 1), i)) T[k, ] <- T[k, ] - T[k, j] * T[i, ]
    base[i] <- j
  }
  x <- rep(0, n + m); x[base] <- T[1:m, n + m + 1]
  list(gain = T[m + 1, n + m + 1], x = x[1:n], prix = T[m + 1, n + 1:m])
}

# --- Chapitres 1 à 4 : décider en même temps
valeur <- function(A) {                    # jeu à somme nulle
  k <- 1 - min(A); r <- programme(rep(1, ncol(A)), A + k, rep(1, nrow(A)))
  list(V = arrondi(1 / r$gain - k), x = arrondi(r$prix / r$gain),
       y = arrondi(r$x / r$gain))
}
domine <- function(M, s) {                 # la ligne s, par un mélange ?
  nrow(M) > 1 && valeur(sweep(M[-s, , drop = FALSE], 2, M[s, ]))$V > petit
}
eliminer <- function(A, B) {               # ce qui reste : lignes, colonnes
  I <- seq_len(nrow(A)); J <- seq_len(ncol(A))
  repeat {
    k <- which(sapply(seq_along(I), function(s)
      domine(A[I, J, drop = FALSE], s)))[1]
    l <- which(sapply(seq_along(J), function(s)
      domine(t(B[I, J, drop = FALSE]), s)))[1]
    if (is.na(k) && is.na(l)) return(list(lignes = I, colonnes = J))
    if (!is.na(k)) I <- I[-k] else J <- J[-l]
  }
}
purs <- function(A, B) {                   # équilibres sans hasard
  h <- rep(apply(A, 2, max), each = nrow(A))
  which(A >= h - petit & B >= apply(B, 1, max) - petit,
        arr.ind = TRUE, useNames = FALSE)
}
egaliser <- function(M, I, J) {            # chances sur J, à gains égaux
  E <- rbind(cbind(M[I, J, drop = FALSE], -1), c(rep(1, length(J)), 0))
  if (abs(det(E)) < petit) return(NULL)
  z <- solve(E, c(rep(0, length(I)), 1)); y <- rep(0, ncol(M))
  y[J] <- z[seq_along(J)]
  if (min(z[seq_along(J)]) <= petit) NULL else list(y = y, v = z[length(z)])
}
equilibres <- function(A, B) {             # un équilibre par ligne : x, y
  L <- NULL
  for (n in seq_len(min(dim(A))))
    for (I in combn(nrow(A), n, simplify = FALSE))
      for (J in combn(ncol(A), n, simplify = FALSE)) {
        p <- egaliser(A, I, J); q <- egaliser(t(B), J, I)
        if (is.null(p) || is.null(q)) next
        if (max(A %*% p$y) <= p$v + petit && max(q$y %*% B) <= q$v + petit)
          L <- rbind(L, arrondi(c(q$y, p$y)))
      }
  L
}
correle <- function(A, B, poids = c(1, 1)) {   # meilleur équilibre corrélé
  m <- nrow(A); n <- ncol(A); L <- NULL
  for (i in 1:m) for (k in setdiff(1:m, i)) {
    M <- 0 * A; M[i, ] <- A[k, ] - A[i, ]; L <- rbind(L, c(M)) }
  for (j in 1:n) for (k in setdiff(1:n, j)) {
    M <- 0 * A; M[, j] <- B[, k] - B[, j]; L <- rbind(L, c(M)) }
  G <- poids[1] * A + poids[2] * B; G <- G - min(G) + 1
  r <- programme(c(G), rbind(L, 1), c(rep(0, nrow(L)), 1))
  mu <- matrix(r$x, m)
  list(tirage = arrondi(mu), gains = arrondi(c(sum(mu * A), sum(mu * B))))
}

# --- Chapitres 5 à 7 : le temps
fin <- function(...) list(gains = c(...))
noeud <- function(joueur, ...) list(joueur = joueur, choix = list(...))
remonter <- function(a) {                  # arbre résolu par la fin
  if (!is.null(a$gains)) return(list(gains = a$gains, chemin = NULL))
  r <- lapply(a$choix, remonter)
  k <- which.max(sapply(r, function(x) x$gains[a$joueur]))
  list(gains = r[[k]]$gains, chemin = c(names(r)[k], r[[k]]$chemin))
}
tient <- function(jouer, suite, d, A, B) { # règle à états : écart unique
  n <- nrow(jouer); M <- diag(n); g <- matrix(0, n, 2)
  for (e in 1:n) {
    x <- jouer[e, 1]; y <- jouer[e, 2]; f <- suite(e, x, y)
    M[e, f] <- M[e, f] - d; g[e, ] <- (1 - d) * c(A[x, y], B[x, y])
  }
  V <- solve(M, g); ok <- TRUE
  for (e in 1:n) {
    x <- jouer[e, 1]; y <- jouer[e, 2]
    for (t in seq_len(nrow(A)))
      ok <- ok && petit + V[e, 1] >=
        (1 - d) * A[t, y] + d * V[suite(e, t, y), 1]
    for (t in seq_len(ncol(A)))
      ok <- ok && petit + V[e, 2] >=
        (1 - d) * B[x, t] + d * V[suite(e, x, t), 2]
  }
  list(tient = ok, gains = V)
}
partage_nash <- function(u1, u2, d = c(0, 0), M = 100) {
  P <- function(x) (u1(x) - d[1]) * (u2(M - x) - d[2])
  bas <- if (u1(0) >= d[1]) 0 else
    uniroot(function(x) u1(x) - d[1], c(0, M), tol = petit)$root
  haut <- if (u2(0) >= d[2]) M else
    uniroot(function(x) u2(M - x) - d[2], c(0, M), tol = petit)$root
  optimize(P, c(bas, haut), maximum = TRUE, tol = petit)$maximum
}
offres <- function(d1, d2, n = Inf, M = 100) { # part de qui parle d'abord
  if (is.infinite(n)) return(M * (1 - d2) / (1 - d1 * d2))
  x <- M                                   # la dernière offre prend tout
  for (k in rev(seq_len(n - 1))) x <- M - (if (k %% 2 == 1) d2 else d1) * x
  x
}

# --- Chapitres 8 à 10 : ce que l'on ne sait pas
case <- function(P, w) P[[which(sapply(P, function(b) w %in% b))]]
etages <- function(E, partitions, m) {     # états où E est su à m étages
  tous <- sort(unlist(partitions[[1]]))
  for (k in seq_len(m)) E <- Filter(function(w)
    all(sapply(partitions, function(P) all(case(P, w) %in% E))), tous)
  E
}
atteint <- function(w, partitions) {       # C(w), de case en case
  repeat {
    D <- sort(unique(unlist(lapply(partitions, function(P)
      lapply(w, function(x) case(P, x))))))
    if (length(D) == length(w)) return(D)
    w <- D
  }
}
bayes <- function(U1, U2, p) {             # U[t1, t2, choix 1, choix 2]
  k <- dim(U1)                             # une ligne par plan du premier
  X <- as.matrix(expand.grid(rep(list(1:k[3]), k[1]))[, k[1]:1, drop = FALSE])
  Y <- as.matrix(expand.grid(rep(list(1:k[4]), k[2]))[, k[2]:1, drop = FALSE])
  A <- B <- matrix(0, nrow(X), nrow(Y))
  for (i in seq_len(nrow(X))) for (j in seq_len(nrow(Y)))
    for (s in 1:k[1]) for (t in 1:k[2]) {
      A[i, j] <- A[i, j] + p[s, t] * U1[s, t, X[i, s], Y[j, t]]
      B[i, j] <- B[i, j] + p[s, t] * U2[s, t, X[i, s], Y[j, t]]
    }
  nom <- function(Z) apply(Z, 1, paste, collapse = "")
  dimnames(A) <- dimnames(B) <- list(nom(X), nom(Y))
  list(A = A, B = B)
}
signal <- function(U, W, p) {              # U, W[type, geste, réponse]
  k <- dim(U); L <- NULL
  S <- as.matrix(expand.grid(rep(list(1:k[2]), k[1]))[, k[1]:1])
  R <- as.matrix(expand.grid(rep(list(1:k[3]), k[2]))[, k[2]:1])
  for (i in seq_len(nrow(S))) for (j in seq_len(nrow(R))) {
    s <- S[i, ]; r <- R[j, ]; ok <- TRUE
    for (t in 1:k[1])                      # chaque type fait au mieux
      ok <- ok && all(sapply(1:k[2], function(g) U[t, g, r[g]]) <=
                        U[t, s[t], r[s[t]]] + petit)
    for (g in 1:k[2]) {                    # la réponse suit d'une croyance
      G <- t(matrix(W[, g, ], k[1]))       # une ligne par réponse
      ok <- ok && if (any(s == g)) {
        m <- G %*% (p * (s == g)); m[r[g]] >= max(m) - petit
      } else !domine(G, r[g])
    }
    if (ok) L <- rbind(L, c(s, r))
  }
  unname(L)
}

# --- Chapitres 11 et 12 : apprendre, s'associer
repliquer <- function(A, x, duree, h = 0.01) {
  f <- function(x) { u <- c(A %*% x); x * (u - sum(x * u)) }
  for (i in seq_len(round(duree / h))) {
    a <- f(x); b <- f(x + h/2 * a); c <- f(x + h/2 * b); d <- f(x + h * c)
    x <- x + h/6 * (a + 2*b + 2*c + d)
  }
  x
}
regrets <- function(A, T) {                # somme nulle : choix moyens
  suivre <- function(g) { r <- pmax(g, 0)
    if (sum(r) > 0) r / sum(r) else as.numeric(seq_along(r) == 1) }
  G <- X <- rep(0, nrow(A)); H <- Y <- rep(0, ncol(A))
  for (t in seq_len(T)) {
    x <- suivre(G); y <- suivre(H); v <- sum(x * (A %*% y))
    G <- G + c(A %*% y) - v; H <- H + v - c(x %*% A); X <- X + x; Y <- Y + y
  }
  list(x = X / T, y = Y / T, regret = max(G, H, 0) / T)
}
groupes <- function(n) unlist(lapply(1:n, function(k)
  combn(n, k, simplify = FALSE)), recursive = FALSE)
coeur <- function(n, v) {                  # ce qu'il faudrait, pour tenir
  L <- groupes(n)
  A <- sapply(L, function(S) as.numeric(1:n %in% S))
  r <- programme(sapply(L, v), A, rep(1, n)); g <- arrondi(v(1:n))
  list(vide = arrondi(r$gain) > g, faudrait = arrondi(r$gain),
       partage = arrondi(r$prix))
}
shapley <- function(n, v) {
  phi <- rep(0, n)
  for (S in c(list(integer(0)), groupes(n))) for (i in setdiff(1:n, S)) {
    s <- length(S)
    phi[i] <- phi[i] + factorial(s) * factorial(n - 1 - s) / factorial(n) *
      (v(sort(c(S, i))) - if (s) v(S) else 0)
  }
  arrondi(phi)
}
