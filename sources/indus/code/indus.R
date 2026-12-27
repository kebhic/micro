# Outils d'Économie industrielle. R de base suffit.
critique <- function(h, m) h / (h + m)               # ch. 1

places <- function(a, b, t) {                        # ch. 2, trajet t d^2
  l <- 1 - a - b
  c(marge1 = t * l * (1 + (a - b) / 3), marge2 = t * l * (1 - (a - b) / 3),
    part1 = (3 + a - b) / 6)
}

qualites <- function(s1, s2, V = 100, N = 100) {     # ch. 3
  k <- 4 * s2 - s1
  p1 <- V * s1 * (s2 - s1) / k; p2 <- 2 * V * s2 * (s2 - s1) / k
  h <- (p2 - p1) / (s2 - s1)                         # client qui hésite
  c(p1 = p1, p2 = p2, profit1 = N * p1 * (h - p1 / s1) / V,
    profit2 = N * p2 * (V - h) / V)
}

annonces <- function(b, c, V) {                      # ch. 4
  l <- log((V - c) / b)
  c(messages = l, informes = 1 - exp(-l), prix = c + b * l / (1 - exp(-l)))
}

durable <- function(dates, delta, V = 100, N = 100) { # ch. 5
  pente <- 1; gain <- 0
  for (i in seq_len(dates)) {                        # on part de la fin
    x <- pente / (2 * (pente - delta * gain))        # part qui reste
    gain <- (1 - x) * pente * x + delta * gain * x^2
    pente <- 1 - delta + delta * (prix <- pente * x)
  }
  c(prix = V * prix, profit = N * V * gain)
}

capacite <- function(cout_fixe, A, r) {              # ch. 6
  a <- A - r; K <- max(a - 2 * sqrt(cout_fixe), a / 2)
  c(capacite = K, credible = K <= (A + r) / 3, gain = K * (a - K))
}

guerre <- function(D, perte, M, delta)               # ch. 7
  floor(log((D + perte) / (M + perte)) / log(delta) + 1e-9)

brevet <- function(Q, r, g) {                        # ch. 8
  W <- function(z) { b <- z * Q / (r * g)
    (b * Q + (1 - z) * b^2 / 2) / r - g * b^2 / 2 }
  z <- optimize(W, c(0, 1), maximum = TRUE, tol = 1e-10)$maximum
  c(annees = -log(1 - z) / r, baisse = z * Q / (r * g), gain = W(z))
}

patience <- function(n, delai = 1, croissance = 1)   # ch. 9
  (1 - 1 / n)^(1 / delai) / croissance

economie <- function(marge, report) marge * report / (1 - report) # ch. 10

chaine <- function(N, A, c) A - (A - c) / 2^N        # ch. 11

dedit <- function(v, c) {                            # ch. 11
  P <- v - c * (v - c) / v
  c(prix = P, dedit = P - c / 2, gain = c^2 / (4 * v))
}

menu <- function(c1, c2, nu, A) {                    # ch. 12, demande A - p
  p2 <- min(c2 + nu / (1 - nu) * (c2 - c1), A)
  c(prix1 = c1, prix2 = p2, profit = (c2 - c1) * (A - p2))
}
