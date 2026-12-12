# Chapter 21: The quantum action

## Problem 21-1

Show that
\[
\Gamma(\phi)=W(J_\phi)-\int d^dx\,J_\phi\phi,
\qquad\text{(21.20)}
\]
where $J_\phi(x)$ is the solution of
\[
\frac{\delta}{\delta J(x)}W(J)=\phi(x)
\qquad\text{(21.21)}
\]
for a specified $\phi(x)$.

## Problem 21-2

\textit{Symmetries of the quantum action.} Suppose that we have a set of fields $\phi_a(x)$, and that both the classical action $S(\phi)$ and the integration measure $\mathcal D\phi$ are invariant under
\[
\phi_a(x)\to\int d^dy\,R_{ab}(x,y)\phi_b(y)
\qquad\text{(21.22)}
\]
for some particular function $R_{ab}(x,y)$. Typically $R_{ab}(x,y)$ is a constant matrix times $\delta^d(x-y)$, or a finite number of derivatives of $\delta^d(x-y)$; see sections 22--24 for some examples.

a) Show that $W(J)$ is invariant under
\[
J_a(x)\to\int d^dy\,J_b(y)R_{ba}(y,x).
\qquad\text{(21.23)}
\]

b) Use eqs.\ (21.20) and (21.23) to show that the quantum action $\Gamma(\phi)$ is invariant under eq.\ (21.22). This is an important result that we will use frequently.

## Problem 21-3

Consider performing the path integral in the presence of a background field $\bar\phi(x)$; we define
\[
\exp[iW(J;\bar\phi)]\equiv\int\mathcal D\phi\,
\exp\!\left[iS(\phi+\bar\phi)+i\int d^dx\,J\phi\right].
\qquad\text{(21.24)}
\]
Then $W(J;0)$ is the original $W(J)$ of eq.\ (21.3). We also define the quantum action in the presence of the background field,
\[
\Gamma(\phi;\bar\phi)\equiv W(J_\phi;\bar\phi)-\int d^dx\,J_\phi\phi,
\qquad\text{(21.25)}
\]
where $J_\phi(x)$ is the solution of
\[
\frac{\delta}{\delta J(x)}W(J;\bar\phi)=\phi(x)
\qquad\text{(21.26)}
\]
for a specified $\phi(x)$. Show that
\[
\Gamma(\phi;\bar\phi)=\Gamma(\phi+\bar\phi;0),
\qquad\text{(21.27)}
\]
where $\Gamma(\phi;0)$ is the original quantum action of eq.\ (21.1).
