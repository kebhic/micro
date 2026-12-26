# Boîte à outils de « Économie de l'information », en R de base.
racine <- function(f, a, b) uniroot(f, c(a, b), tol = 1e-12)$root

# --- Chapitres 1 à 3 : ce que vaut une information
# g : actes x états ; s : états x signaux
source_vaut <- function(g, p, s) {
  sum(apply(g %*% (p * s), 2, max)) - max(g %*% p)
}
reserve <- function(F, cout, haut = 1000) {   # F : part des prix sous p
  G <- function(x) integrate(F, 0, x, subdivisions = 2000)$value
  racine(function(x) G(x) - cout, 0, haut)
}
persuader <- function(seuils, gains, p, pas = 1000) {   # gains en escalier
  q <- sort(unique(c((0:pas) / pas, seuils)))
  u <- c(0, gains)[1 + findInterval(q + 1e-12, seuils)]
  bas <- which(q <= p); haut <- which(q >= p); mieux <- NULL
  for (i in bas) {                         # couper l'avis p en deux avis
    m <- ifelse(q[haut] > q[i], (p - q[i]) / (q[haut] - q[i]), 1)
    v <- m * u[haut] + (1 - m) * u[i]; j <- which.max(v)
    if (is.null(mieux) || v[j] > mieux[1] + 1e-12)
      mieux <- c(gain = v[j], avis_bas = q[i],
                 avis_haut = q[haut][j], chance = m[j])
  }
  mieux
}

# --- Chapitres 4 à 7 : ce que l'un sait et que l'autre ignore
vider <- function(theta, v, n = rep(1, length(theta))) {   # n : quantités
  o <- order(theta); theta <- theta[o]
  prix <- cumsum((n * v)[o]) / cumsum(n[o])
  prix[theta <= prix + 1e-9 & prix < c(theta[-1], Inf) - 1e-9]
}
silence <- function(theta, cout = 0, preuve = 1) {   # à chances égales
  s <- m <- mean(theta)
  repeat {
    tait <- theta <= s + cout + 1e-12
    t <- ((1 - preuve) * m + preuve * mean(theta * tait)) /
      ((1 - preuve) + preuve * mean(tait))
    if (abs(t - s) < 1e-9) return(t)
    s <- t
  }
}
trier <- function(p, q, W, D, u = sqrt) {  # p : prudents ; q : exposés
  V <- function(r, a, b) (1 - r) * u(a) + r * u(b)
  contrat <- function(a, r) (W - r * D - (1 - r) * a) / r   # juste prix
  a <- racine(function(a) V(q, a, contrat(a, p)) - u(W - q * D), W - p * D,
              min(W, (W - p * D) / (1 - p) - 1e-12))
  b <- contrat(a, p); U <- V(p, a, b)
  commun <- function(h) { r <- (1 - h) * p + h * q
    haut <- min(W, (W - r * D) / (1 - r) - 1e-12)         # garder b >= 0
    optimize(function(a) V(p, a, contrat(a, r)), c(W - r * D, haut),
             maximum = TRUE, tol = 1e-10)$objective }
  c(a = a, b = b, couvert = 1 - (a - b) / D, utilite = U,
    seuil = racine(function(h) commun(h) - U, 1e-6, 1 - 1e-6))
}
obliger <- function(w, c) {                # deux droites : ordonnée, pente
  S <- function(t) (w[1] - c[1]) * t + (w[2] - c[2]) * t^2 / 2
  arret <- function(pente) {               # où w passe sous le coût
    if (pente >= 0) return(as.numeric(w[1] >= c[1]))
    min(max((w[1] - c[1]) / -pente, 0), 1)
  }
  marche <- arret(w[2] - c[2] / 2)         # coût moyen
  mieux <- arret(w[2] - c[2])              # coût du dernier
  if (w[2] >= c[2]) mieux <- as.numeric(S(1) > 0)
  c(marche = marche, mieux = mieux,
    S_marche = S(marche), S_mieux = S(mieux), S_tous = S(1))
}

# --- Chapitres 8 à 10 : ce que l'on fait sans être vu
soin <- function(e, p, q, W, D, u = sqrt, phi = function(y) y^2) {
  g <- e / (q - p); m <- W - p * D
  K <- function(M) (1 - p) * phi(M + p * g) + p * phi(M - (1 - p) * g)
  M <- racine(function(M) K(M) - m, u(W - D), u(W))
  a <- phi(M + p * g); b <- phi(M - (1 - p) * g)
  c(a = a, b = b, franchise = a - b, utilite = M - e,
    tient = as.numeric(M - e > u(W - q * D)))
}
preter <- function(X, p, part) {           # à quelle somme R prêter ?
  B <- function(R) { v <- X >= R
    R * sum((part * p)[v]) / sum(part[v]) }
  R <- sort(unique(X)); b <- sapply(R, B); i <- which.max(b)
  c(R = R[i], rend = b[i], servis = sum(part[X >= R[i]]))
}
chomage <- function(y, b, e, d, s, rho) {
  u <- s * e / d / (y - b - e - rho * e / d)
  if (u <= 0 || u >= 1) return(c(u = 1, w = NA, attente = NA))
  c(u = u, w = b + e + e / d * (rho + s / u), attente = 1 / (s / u - s))
}

# --- Chapitres 11 et 12 : l'information de tous
deux_prix <- function(mu, pi = 0.5, bas = 80, haut = 120) {
  f <- function(x) bas + (haut - bas) * pi * x / (pi * x + (1 - pi) * (1 - x))
  c(A = f((1 + mu) / 2), B = f((1 - mu) / 2))
}
informes <- function(cout, bas = 80, haut = 120)        # part informée
  max(0, 1 - 2 * cout / (haut - bas))
foule <- function(N, isoles = 0, p = 2/3) {   # bon choix, par rang
  k <- -N:N; loi <- as.numeric(k == 0); bon <- numeric(N)
  for (i in 1:N) {
    parle <- i <= isoles | abs(k) < 2; bouge <- loi * parle
    bon[i] <- sum(loi * ifelse(parle, p, k > 0))
    loi <- loi * (!parle) + p * c(0, head(bouge, -1)) +
      (1 - p) * c(bouge[-1], 0)
  }
  bon
}
