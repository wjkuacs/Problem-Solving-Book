# Chapter 80: The Feynman rules for \texorpdfstring{$N\times N$}{N x N} matrix fields

## Problem 80-1

Show that the color-ordered Feynman rules, and the rules for component fields given after eq. (80.6), agree in the case $N=1$.

## Problem 80-2

Verify the results quoted after eq. (80.12).

## Problem 80-3

Compute $\sum_{a_1,a_2,a_3,a_4}|\operatorname{Tr}(T^{a_1}T^{a_2}T^{a_3}T^{a_4})|^2$ for the case of traceless $T^a$s.

## Problem 80-4

\textit{The large-$N$ limit.} Let $\lambda=cg^2$, where $c$ is a number of order one. Now consider evaluating the path integral, without sources, as a function of $g$ and $N$,
\[
Z(g,N)=e^{iW(g,N)}=\int\mathcal{D}B\,e^{i\int d^dx\,\mathcal L},
\qquad\text{(80.18)}
\]
where $W(g,N)$ is normalized by $W(0,N)=0$. As usual, $W$ can be expressed as a sum of connected vacuum diagrams, which we draw in the double-line notation. Consider a diagram with $V_3$ three-point vertices, $V_4$ four-point vertices, $E$ propagators or \textit{edges}, and $F$ closed single-line loops or \textit{faces}.
\begin{enumerate}[label=\alph*)]
\item Find the dependence on $g$ and $N$ of a diagram specified by the values of $V_3$, $V_4$, $E$, and $F$.
\item Express $E$ for a vacuum diagram in terms of $V_3$ and $V_4$.
\item Recall, derive, or look up the formula for the \textit{Euler character} $\chi$ of the two-dimensional surface of a polyhedron in terms of the values of $V\equiv V_3+V_4$, $E$, and $F$. The Euler character is related to the \textit{genus} $G$ of the surface by $\chi=2-2G$; $G$ counts the number of handles, so that a sphere has genus zero, a torus has genus one, etc.
\item Consider the limit $g\to0$ and $N\to\infty$ with the \textit{'t Hooft coupling} $\overline\lambda=g^2N$ held fixed (and not necessarily small). Show that $W(\overline\lambda,N)$ has a \textit{topological expansion} of the form
\[
W(\overline\lambda,N)=\sum_{G=0}^{\infty}N^{2-2G}\,W_G(\overline\lambda),
\qquad\text{(80.19)}
\]
where $W_G(\overline\lambda)$ is given by a sum over diagrams that form polyhedra with genus $G$. In particular, the leading term, $W_0(\overline\lambda)$, is given by a sum over diagrams with spherical topology, also known as \textit{planar diagrams}.
\end{enumerate}
