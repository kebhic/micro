# Outils de Théorie des contrats. R de base suffit.
effort <- function(p, c, a, U = 0) {              # ch. 1, utilité racine
  autres <- seq_along(p)[-a]
  e <- (c[a] - c[autres]) / (p[a] - p[autres])    # un écart par tentation
  g <- max(0, e[p[autres] < p[a]])
  G <- min(Inf, e[p[autres] > p[a]])
  possible <- g <= G && U + c[a] >= p[a] * g
  c(ecart = g, cout = if (possible)
    (U + c[a])^2 + p[a] * (1 - p[a]) * g^2 else Inf)
}

dette <- function(d, haut = 100, bas = 20, peine = 50) {   # ch. 2
  e <- min(1, max(0, (haut - max(d, bas)) / (2 * peine)))
  c(effort = e, rendu = min(d, bas) + e * (d - min(d, bas)))
}

garantie <- function(part, m, peine)              # ch. 3
  pmax(0, (1 - part) * (m - peine / part))

equipe <- function(n) 2 / n - 1 / n^2             # ch. 4

sabotage <- function(w, v, k) {                   # ch. 5, k > 1
  g <- v * (k - 1) / (k + 1)
  c(ecart = 2 * w * g, effort = g, nuit = g / k)
}

fenetre <- function(c, chance, kappa, f) {        # ch. 6
  r <- kappa * c / chance
  c(sanction = c / chance, prime = r, possible = r <= f)
}

secret <- function(s, n) s * sum(1 / seq_len(n))  # ch. 7

carriere <- function(rho, n)                      # ch. 8
  rev(cumsum(c(0, rev(1 / (rho + seq_len(n - 1))))))

cache <- function(jours, rente, E)                # ch. 9
  max(0, jours - 1 - floor(E / rente + 1e-9))

parole <- function(delta, c, S, ailleurs = 0)     # ch. 10
  c <= delta / (1 - delta) * (S - ailleurs) + 1e-9

moule <- function(part, a, ailleurs = 0) {        # ch. 11
  x <- ailleurs + part * (a - ailleurs)
  c(soin = x, gain = a * x - x^2 / 2)
}

apport <- function(I, X, p, q, B, n = 1)          # ch. 12, pour n projets
  n * (I - p * X + B / (1 - (q / p)^n))
