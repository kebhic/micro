# Boîte à outils : une fonction par chapitre (R de base)

chaine <- function(M) {            # ch. 1 : M[h, k] = h dépend de k ?
  A <- (M | diag(nrow(M)) == 1) * 1
  for (i in seq_len(nrow(M))) A <- (A %*% A > 0) * 1
  all(A > 0)
}
alignes <- function(a, b, c) {     # ch. 2 : trois partages alignés ?
  abs(det(rbind(a, b, c))) < 1e-9
}
montee <- function(V) {            # ch. 3 : V[famille, maison], entiers
  q <- numeric(ncol(V)); J <- seq_len(ncol(V))
  S <- unlist(lapply(J, function(k) combn(J, k, simplify = FALSE)),
              recursive = FALSE)
  repeat {
    G <- sweep(V, 2, q)
    M <- pmax(apply(G, 1, max), 0)
    trop <- Filter(function(s) sum(M > 0 & apply(G == M, 1, function(g)
      any(g) && all(which(g) %in% s))) > length(s), S)
    if (length(trop) == 0) return(q)
    q[trop[[1]]] <- q[trop[[1]]] + 1
  }
}
coeur <- function(r) {             # ch. 4 : le moins que A accepte
  s <- sqrt((r - 1) / r)
  10 * s / (1 + s)
}
geant <- function(r) {             # ch. 5 : le plus que garde un petit
  10 / (1 + sqrt(1 - 1 / r))
}
compter <- function(r, s) {        # ch. 6 : prix d'équilibre du blé
  t <- polyroot(c(-r, 1, -1, s))
  t <- Re(t[abs(Im(t)) < 1e-7])
  sort(t[t > 0])^3
}
don <- function(S, D, m, c, cA, cB) {  # ch. 7 : A donne 1 à B ; autres j
  c(A = -(S + sum(m * (c - cB))) / D, B = (S + sum(m * (c - cA))) / D)
}
crieur <- function(z, q, pas, n) { # ch. 8 : n annonces
  for (i in seq_len(n)) q <- c(q, q[i] + pas * z(q[i]))
  q
}
debreu <- function(z, p, theta) {  # ch. 9 : ligne i = échange de i
  p <- p / sqrt(sum(p^2))
  (z + theta * p) * (diag(length(p)) - outer(p, p))
}
patience <- function(s, beta, t) { # ch. 10 : part de chacun, date t
  a <- s * (1 - beta) * beta^t
  a / sum(a)
}
limite <- function(K) {            # ch. 11 : prix du blé, part de A
  c(prix = (5 + K) / (3 + K), part = 1 / 2 + 1 / (4 + K))
}
feuille <- function(v, y, o, n) {  # ch. 12 : valeurs du papier
  for (i in seq_len(n)) v <- c(v, o * v[i] / (y - 2 * v[i]))
  v
}
