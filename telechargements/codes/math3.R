# Boîte à outils de Mathématiques 3 (R de base, aucun paquet)

projeter_budget <- function(a, p, m) {   # sur {x >= 0, p.x <= m}
  cout <- function(l) sum(p * pmax(a - l * p, 0)) - m
  if (cout(0) <= 0) return(pmax(a, 0))
  l <- uniroot(cout, c(0, max(a / p)), tol = 1e-12)$root
  pmax(a - l * p, 0) }

farkas <- function(A, b) {               # A x = b, x >= 0 : oui, ou non ?
  mieux <- rep(0, ncol(A)); d <- sum(b^2)
  for (k in 1:min(dim(A))) for (J in combn(ncol(A), k, simplify = FALSE)) {
    M <- A[, J, drop = FALSE]
    if (qr(M)$rank < k) next
    x <- qr.solve(M, b); r <- sum((b - M %*% x)^2)
    if (all(x > -1e-12) && r < d - 1e-12) {
      mieux <- replace(rep(0, ncol(A)), J, x); d <- r } }
  if (d < 1e-10) list(solution = mieux)
  else list(certificat = as.vector(A %*% mieux - b)) }

sommets <- function(A, b) {              # sommets de {A x <= b}
  S <- NULL
  for (I in combn(nrow(A), ncol(A), simplify = FALSE)) {
    if (abs(det(A[I, , drop = FALSE])) < 1e-9) next
    x <- solve(A[I, ], b[I])
    if (all(A %*% x <= b + 1e-9)) S <- rbind(S, x) }
  S <- unique(round(S, 6)); rownames(S) <- NULL; S }

candidats <- function(H, c, G, b) {      # max c.x + x'Hx/2 sous G x <= b
  n <- ncol(G); R <- NULL                # rend x, puis les prix
  for (k in 0:n) for (I in combn(nrow(G), k, simplify = FALSE)) {
    A <- G[I, , drop = FALSE]
    M <- rbind(cbind(-H, t(A)), cbind(A, matrix(0, k, k)))
    if (abs(det(M)) < 1e-9) next
    z <- solve(M, c(c, b[I])); x <- z[1:n]; l <- z[-(1:n)]
    if (all(G %*% x <= b + 1e-9) && all(l >= -1e-9))
      R <- rbind(R, c(x, replace(rep(0, nrow(G)), I, l))) }
  unique(round(R, 6)) }

mineurs <- function(A, H) {              # D_{m+1}, ..., D_n
  A <- rbind(A); m <- nrow(A); n <- ncol(H)
  B <- rbind(cbind(matrix(0, m, m), A), cbind(t(A), H))
  sapply((m + 1):n, function(r) det(B[1:(m + r), 1:(m + r)])) }

tatonner <- function(exces, l, pas, etapes) {
  for (t in 1:etapes) l[t + 1] <- max(0, l[t] + pas * exces(l[t]))
  l }

simplexe <- function(A, b, c, bland = TRUE, maxi = 1000) {   # b >= 0
  m <- nrow(A); n <- ncol(A)
  T <- rbind(cbind(A, diag(m), b), c(-c, rep(0, m + 1)))
  base <- n + 1:m
  for (e in 1:maxi) {
    r <- T[m + 1, 1:(n + m)]
    if (all(r > -1e-9)) {
      z <- rep(0, n + m); z[base] <- T[1:m, n + m + 1]
      return(list(x = z[1:n], prix = unname(r[n + 1:m]),
                  valeur = unname(T[m + 1, n + m + 1]))) }
    k <- if (bland) which(r < -1e-9)[1] else which.min(r)
    d <- T[1:m, k]
    if (all(d < 1e-9)) stop("programme non borné")
    q <- ifelse(d > 1e-9, T[1:m, n + m + 1] / d, Inf)
    ex <- which(q < min(q) + 1e-12); l <- ex[which.min(base[ex])]
    T[l, ] <- T[l, ] / T[l, k]
    for (i in setdiff(1:(m + 1), l)) T[i, ] <- T[i, ] - T[i, k] * T[l, ]
    base[l] <- k }
  stop("trop d'étapes") }

portes <- function(couleur, n, N) {      # une pièce complète, ordre N
  pousse <- function(v, j) { v[j] <- v[j] - 1; v[j + 1] <- v[j + 1] + 1; v }
  V <- list(c(N, rep(0, n - 1))); neuf <- 1; etapes <- 1
  repeat {
    m <- length(V); C <- sapply(V, couleur)
    if (neuf > 0 && all(sort(C) == 1:m)) {
      if (m == n) return(list(piece = do.call(rbind, V), etapes = etapes))
      V <- c(V, list(pousse(V[[m]], m))); neuf <- m + 1
      etapes <- etapes + 1; next }
    r <- if (neuf == 0) which(C == m) else setdiff(which(C == C[neuf]), neuf)
    u <- if (r == 1) c(2, m) else if (r == m) c(1, m - 1) else c(r - 1, r + 1)
    w <- V[[u[1]]] + V[[u[2]]] - V[[r]]; etapes <- etapes + 1
    if (min(w) < 0) { V <- V[-m]; neuf <- 0 }
    else if (r == 1) { V <- c(V[-1], list(w)); neuf <- m }
    else if (r == m) { V <- c(list(w), V[-m]); neuf <- 1 }
    else { V[[r]] <- w; neuf <- r } } }

runge <- function(f, x, h, n) {          # x' = f(x), n pas de durée h
  for (k in 1:n) {
    a <- f(x); b <- f(x + h / 2 * a); c <- f(x + h / 2 * b); d <- f(x + h * c)
    x <- x + h / 6 * (a + 2 * b + 2 * c + d) }
  x }
