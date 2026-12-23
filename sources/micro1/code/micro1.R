# micro1.R : boîte à outils de « Microéconomie 1 » (R de base)

# Équilibre : le prix où D(p) = S(p), cherché entre bas et haut
equilibre <- function(D, S, bas, haut) {
  p <- uniroot(function(p) D(p) - S(p), c(bas, haut), tol = 1e-10)$root
  c(p = p, q = D(p))
}

# Taxe t par unité : l'acheteur paie pa, le vendeur garde pa - t
taxe <- function(D, S, t, bas, haut) {
  e <- equilibre(D, function(p) S(p - t), bas, haut)
  pa <- e[["p"]]; q <- e[["q"]]
  c(pa = pa, pv = pa - t, q = q, recette = t * q)
}

# Élasticité de f au point p, par une petite variation h
elasticite <- function(f, p, h = 1e-5)
  (f(p + h) - f(p - h)) / (2 * h) * p / f(p)

# Surplus quand q unités s'échangent au prix p
# PD : prix de demande ; PS : prix d'offre
surplus <- function(PD, PS, q, p) {
  sc <- integrate(PD, 0, q)$value - p * q
  sp <- p * q - integrate(PS, 0, q)$value
  c(SC = sc, SP = sp, W = sc + sp)
}

# Perte sèche : l'aire entre les deux courbes, de q à qopt
perte <- function(PD, PS, q, qopt)
  integrate(function(x) PD(x) - PS(x), q, qopt)$value

# Monopole : meilleure quantité entre 0 et qmax. Une grille repère
# d'abord la bonne zone, pour ne pas s'arrêter à un maximum local.
monopole <- function(PD, C, qmax) {
  profit <- function(q) PD(q) * q - C(q)
  g <- seq(0, qmax, length.out = 1001)
  k <- which.max(profit(g))
  zone <- c(g[max(k - 1, 1)], g[min(k + 1, 1001)])
  q <- optimize(profit, zone, maximum = TRUE, tol = 1e-8)$maximum
  c(q = q, p = PD(q), profit = profit(q))
}
