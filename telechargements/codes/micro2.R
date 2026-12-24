# Boîte à outils de Microéconomie 2 (R de base).
# Chaque fonction est justifiée par un énoncé du livre (annexe B).

demande <- function(b, c0, p, m) {            # u = somme b log(x - c0)
  panier <- function(s) pmax(c0 + b * s / p, 0)
  haut <- (m + sum(p * abs(c0))) / sum(b) + 1
  panier(uniroot(function(s) sum(p * panier(s)) - m,
                 c(0, haut), tol = 1e-12)$root) }

slutsky <- function(x, p, m, h = 1e-4) {      # x : fonction (p, m)
  E <- diag(length(p)) * h
  A <- sapply(seq_along(p), function(j)
    (x(p + E[, j], m) - x(p - E[, j], m)) / (2 * h))
  A + ((x(p, m + h) - x(p, m - h)) / (2 * h)) %o% x(p, m) }

juger <- function(S, p) c(poids = max(abs(S %*% p)),
  asymetrie = max(abs(S - t(S))),
  signe = max(eigen(S + t(S), symmetric = TRUE)$values) / 2)

mesures <- function(x, a, b, m, n = 5000) {   # x : fonction (prix, m)
  compenser <- function(a, b) { d <- (b - a) / n; r <- m
    for (k in 1:n) { s <- a + (k - 1) * d
      r <- r + x(s + d / 2, r + x(s, r) * d / 2) * d }
    r }
  c(E = m - compenser(b, a),
    aire = integrate(function(s) x(s, m), a, b)$value,
    C = compenser(a, b) - m) }

incoherent <- function(p, x, e = 1) {         # une ligne par achat
  cout <- p %*% t(x)
  R <- cout <= e * diag(cout) + 1e-9 & !(as.matrix(dist(x)) < 1e-9)
  for (k in seq_len(nrow(R))) R <- R | outer(R[, k], R[k, ], "&")
  any(diag(R)) }

efficacite <- function(p, x) {
  if (!incoherent(p, x)) return(1)
  bas <- 0; haut <- 1
  while (haut - bas > 1e-9) { e <- (bas + haut) / 2
    if (incoherent(p, x, e)) haut <- e else bas <- e }
  haut }

test_profit <- function(q, z) {               # prix ; plans (y, -x)
  M <- q %*% t(z); gain <- diag(M)
  all(M <= gain + 1e-9) && all(gain >= -1e-9) }

marches <- function(parts, totaux) {          # h possède le bien h
  v <- rep(1 / nrow(parts), nrow(parts))
  for (k in 1:2000) v <- as.vector(t(parts) %*% v)
  prix <- v / totaux
  list(revenus = v, prix = prix / prix[1]) }

leontief <- function(A, travail, finale) { B <- solve(diag(nrow(A)) - A)
  list(prix = as.vector(travail %*% B), quantites = as.vector(B %*% finale)) }

atkinson <- function(y, e) {
  ye <- if (e == 1) exp(mean(log(y))) else mean(y^(1 - e))^(1 / (1 - e))
  1 - ye / mean(y) }

menu <- function(ns, nb, ts, tb, c0) {        # demandes ts - p et tb - p
  qs <- max(0, ts - c0 - nb / ns * (tb - ts)); qb <- tb - c0
  Ts <- ts * qs - qs^2 / 2
  Tb <- tb * qb - qb^2 / 2 - (tb - ts) * qs
  c(qs = qs, Ts = Ts, qb = qb, Tb = Tb,
    profit = ns * (Ts - c0 * qs) + nb * (Tb - c0 * qb)) }

cournot <- function(cout, a, b = 1) {         # P = a - b Q
  g <- function(p) sum(pmax(p - cout, 0)) - (a - p)
  p <- uniroot(g, c(min(cout), a), tol = 1e-12)$root
  q <- pmax(p - cout, 0) / b
  list(prix = p, q = q, H = sum((q / sum(q))^2)) }
