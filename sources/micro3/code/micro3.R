# Boîte à outils de « Microéconomie avancée » (R de base)
# --- Retrouver les goûts : une ligne par ticket ---
ecarts <- function(p, x) p %*% t(x) - rowSums(p * x)
mene <- function(a) {                       # relations directes, puis chaînes
  R <- a <= 1e-9
  for (k in seq_len(nrow(a))) R <- R | (R[, k] %o% R[k, ] > 0)
  R
}
generalise <- function(p, x) {              # l'axiome généralisé
  a <- ecarts(p, x)
  !any(mene(a) & t(a) < -1e-9)
}
afriat <- function(p, x) {                  # un niveau, un poids par ticket
  stopifnot(generalise(p, x))
  a <- ecarts(p, x); R <- mene(a); reste <- seq_len(nrow(a)); groupes <- list()
  while (length(reste) > 0) for (t in reste) {
    E <- reste[R[t, reste]]
    if (all(R[E, t])) {
      groupes <- c(list(E), groupes); reste <- setdiff(reste, E); break
    }
  }
  U <- l <- rep(NA, nrow(a)); haut <- c()
  for (E in groupes) {
    if (is.null(haut)) { U[E] <- 0; l[E] <- 1 } else {
      U[E] <- min(U[haut] + l[haut] * a[haut, E, drop = FALSE])
      for (t in E) l[t] <- max(1, (U[haut] - U[t]) / a[t, haut])
    }
    haut <- c(haut, E)
  }
  cbind(niveau = U, poids = l)
}
# --- Décider dans le risque : utilité d'aversion relative r ---
certain <- function(x, p, r)                # équivalent certain
  if (r == 1) exp(sum(p * log(x))) else sum(p * x^(1 - r))^(1 / (1 - r))
couvrir <- function(w, perte, p, q, r)      # q : prix d'un dinar couvert
  optimize(function(z)
    certain(c(w - perte + (1 - q) * z, w - q * z), c(p, 1 - p), r),
    c(0, perte), maximum = TRUE, tol = 1e-8)$maximum
comparer <- function(x, p, y, q) {          # la loi (x, p) domine-t-elle ?
  t <- sort(unique(c(x, y)))
  F <- function(x, p) sapply(t, function(s) sum(p[x <= s]))
  S <- function(x, p) sapply(t, function(s) sum(p * pmax(s - x, 0)))
  if (all(F(x, p) <= F(y, q) + 1e-12)) return(1)
  if (all(S(x, p) <= S(y, q) + 1e-9)) return(2)
  0
}
pire <- function(f, C) min(C %*% f)         # une probabilité par ligne de C
# --- Partager : une famille par ligne, un état par colonne ; ln ---
partage <- function(w, P) {
  q <- rep(1 / ncol(w), ncol(w))
  for (i in 1:5000) {                       # prix = dépense / ressources
    q <- colSums(P * as.vector(w %*% q)) / colSums(w); q <- q / sum(q)
  }
  list(prix = q, parts = t(t(P * as.vector(w %*% q)) / q))
}
arbre <- function(S, u, d, r, n, gain) {    # prix de gain(S final)
  pt <- (1 + r - d) / (u - d)
  V <- gain(S * u^(0:n) * d^(n:0))
  for (k in seq_len(n)) V <- (pt * V[-1] + (1 - pt) * V[-length(V)]) / (1 + r)
  V
}
# --- L'information et l'intérêt commun ---
dons <- function(m, k = 1, public = 0) {    # utilité ln x + (1/k) ln G
  f <- function(G) public + sum(pmax(m - k * G, 0)) - G
  G <- uniroot(f, c(1e-9, sum(m) + public + 1), tol = 1e-10)$root
  list(total = G, dons = pmax(m - k * G, 0))
}
clarke <- function(v) {                     # v : valeurs nettes annoncées
  d <- sum(v) >= 0; autres <- sum(v) - v
  list(decision = as.integer(d), paie = pmax(autres, 0) - autres * d)
}
menu <- function(theta, n, cout) {          # utilité theta q - q^2 / 2
  K <- length(theta); M <- rev(cumsum(rev(n))) - n
  psi <- theta - c(diff(theta), 0) * M / n
  g <- seq_len(K)
  repeat {                                  # regrouper les voisins renversés
    m <- tapply(n * psi, g, sum) / tapply(n, g, sum); u <- unique(g)
    i <- which(diff(m) < 0)[1]; if (is.na(i)) break
    g[g == u[i + 1]] <- u[i]
  }
  q <- pmax(as.vector(m[as.character(g)]) - cout, 0)
  rente <- cumsum(c(0, diff(theta) * q[-K]))
  paie <- theta * q - q^2 / 2 - rente
  list(quantites = q, paie = paie, profit = sum(n * (paie - cout * q)))
}
recette <- function(n, r = 0)               # valeurs de 0 à 100
  integrate(function(v) (2 * v - 100) * n * (v / 100)^(n - 1) / 100,
            r, 100, rel.tol = 1e-10)$value
contrat <- function(p, q, e, U) {           # p avec effort, q sans ; sqrt(w)
  l <- 1 - q / p; info <- sum(p * l^2)
  u <- U + e + e / info * l
  stopifnot(u >= 0)
  list(salaires = u^2, secret = e^2 / info)
}
part <- function(theta, k, r, sigma) {      # fixe et part de la production
  b <- theta^2 / (theta^2 + r * k * sigma^2)
  c(part = b, effort = b * theta / k, gain = b * theta^2 / (2 * k))
}
