# Chapter 28: The renormalization group

## Problem 28-1

Consider $\phi^4$ theory,
\[
\mathcal L=-\frac12Z_\phi\partial^\mu\phi\partial_\mu\phi
-\frac12Z_m m^2\phi^2-\frac1{24}Z_\lambda\lambda\tilde\mu^\varepsilon\phi^4,
\qquad\text{(28.41)}
\]
in $d=4-\varepsilon$ dimensions. Compute the beta function to $O(\lambda^2)$, the anomalous dimension of $m$ to $O(\lambda)$, and the anomalous dimension of $\phi$ to $O(\lambda)$.

## Problem 28-2

Repeat problem 28.1 for the theory of problem 9.3.

## Problem 28-3

Consider the lagrangian density,
\[
\begin{aligned}
\mathcal L={}&-\frac12Z_\phi\partial^\mu\phi\partial_\mu\phi
-\frac12Z_m m^2\phi^2+Y\phi\\
&-\frac12Z_\chi\partial^\mu\chi\partial_\mu\chi
-\frac12Z_M M^2\chi^2\\
&+\frac16Z_g g\mu^{\varepsilon/2}\phi^3
+\frac12Z_h h\mu^{\varepsilon/2}\phi\chi^2,
\end{aligned}
\qquad\text{(28.42)}
\]
in $d=6-\varepsilon$ dimensions, where $\phi$ and $\chi$ are real scalar fields, and $Y$ is adjusted to make $\langle0|\phi(x)|0\rangle=0$. (Why is no such term needed for $\chi$?)

a) Compute the one-loop contributions to each of the $Z$s in the $\overline{\mathrm{MS}}$ renormalization scheme.

b) The bare couplings are related to the renormalized ones via
\[
g_0=Z_\phi^{-3/2}Z_g g\mu^{\varepsilon/2},
\qquad\text{(28.43)}
\]
\[
h_0=Z_\phi^{-1}Z_\chi^{-1/2}Z_h h\mu^{\varepsilon/2}.
\qquad\text{(28.44)}
\]
Define
\[
G(g,h,\varepsilon)=\textstyle\sum_{n=1}^\infty G_n(g,h)\varepsilon^{-n}
\equiv\ln\!\left(Z_\phi^{-3/2}Z_g\right),
\qquad\text{(28.45)}
\]
\[
H(g,h,\varepsilon)=\textstyle\sum_{n=1}^\infty H_n(g,h)\varepsilon^{-n}
\equiv\ln\!\left(Z_\phi^{-1}Z_\chi^{-1/2}Z_h\right).
\qquad\text{(28.46)}
\]
By requiring $g_0$ and $h_0$ to be independent of $\mu$, and by assuming that $dg/d\mu$ and $dh/d\mu$ are finite as $\varepsilon\to0$, show that
\[
\mu\frac{dg}{d\mu}=-\frac12\varepsilon g+\frac12g
\left(g\frac{\partial G_1}{\partial g}+h\frac{\partial G_1}{\partial h}\right),
\qquad\text{(28.47)}
\]
\[
\mu\frac{dh}{d\mu}=-\frac12\varepsilon h+\frac12h
\left(g\frac{\partial H_1}{\partial g}+h\frac{\partial H_1}{\partial h}\right).
\qquad\text{(28.48)}
\]

c) Use your results from part (a) to compute the beta functions $\beta_g(g,h)\equiv\lim_{\varepsilon\to0}\mu\,dg/d\mu$ and $\beta_h(g,h)\equiv\lim_{\varepsilon\to0}\mu\,dh/d\mu$. You should find terms of order $g^3$, $gh^2$, and $h^3$ in $\beta_g$, and terms of order $g^2h$, $gh^2$, and $h^3$ in $\beta_h$.

d) Without loss of generality, we can choose $g$ to be positive; $h$ can then be positive or negative, and the difference is physically significant. (You should understand why this is true.) For what numerical range(s) of $h/g$ are $\beta_g$ and $\beta_h/h$ both negative? Why is this an interesting question?
