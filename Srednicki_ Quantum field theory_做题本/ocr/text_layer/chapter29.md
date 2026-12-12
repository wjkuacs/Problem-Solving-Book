# Chapter 29: Effective field theory

## Problem 29-1

Consider a theory with a single dimensionless coupling $g$ whose beta function takes the form $\beta(g)=b_1g^2+b_2g^3+\ldots$. Now consider a new definition of the coupling $\tilde g$; in the regime where eq.\ (29.40) holds, it can be a function only of $g$. We assume that the couplings agree at lowest order, so that we have $\tilde g=g+c_2g^2+\ldots$.

a) Show that $\beta(\tilde g)=b_1\tilde g^2+b_2\tilde g^3+\ldots$.

b) Generalize this result to the case of multiple dimensionless couplings.

## Problem 29-2

Consider $\phi^3$ theory in six euclidean spacetime dimensions, with lagrangian
\[
\mathcal L=\frac12Z(\Lambda_0)\partial^\mu\phi\partial_\mu\phi
+\frac1{24}Z^{3/2}(\Lambda_0)g(\Lambda_0)\phi^3.
\qquad\text{(29.40)}
\]
We assume that we have fine-tuned to keep $m^2(\Lambda)\ll\Lambda^2$, and so we neglect the mass term.

a) Show that
\[
\begin{aligned}
\frac1{Z(\Lambda)}={}&\frac1{Z(\Lambda_0)}\left(1+\frac12g^2(\Lambda_0)\frac{d}{dk^2}
\left[\int_\Lambda^{\Lambda_0}\frac{d^6\ell}{(2\pi)^6}
\frac1{(k+\ell)^2\ell^2}\right]_{k^2=0}+\ldots\right),\\
g(\Lambda)={}&\frac{Z^{3/2}(\Lambda_0)}{Z^{3/2}(\Lambda)}g(\Lambda_0)
\left(1+g^2(\Lambda_0)\int_\Lambda^{\Lambda_0}\frac{d^6\ell}{(2\pi)^6}
\frac1{(\ell^2)^3}+\ldots\right).
\end{aligned}
\]
Hint: note that the tree-level propagator is $\tilde\Delta(k)=[Z(\Lambda_0)k^2]^{-1}$.

b) Use your results to compute the beta function
\[
\beta(g(\Lambda))\equiv\frac{d}{d\ln\Lambda}g(\Lambda),
\qquad\text{(29.41)}
\]
and compare with your result in problem 28.1.
